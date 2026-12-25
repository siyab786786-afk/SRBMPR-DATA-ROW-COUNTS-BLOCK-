/**
 * SRBMPR Core Replay Test Engine
 * 
 * Stores chronological state for a single symbol, executes strict one-candle-by-candle
 * progression, and guarantees the frontier starts on the LEFT side (historical back-test)
 * advancing chronologically into forward-test unseen data.
 */

export interface ReplayCandle {
  timestamp: number; // Unix timestamp in seconds or ms
  open: number;
  high: number;
  low: number;
  close: number;
  volume: number;
  isConfirmed?: boolean;
}

export interface ReplayState {
  symbol: string;
  timeframe: string;
  totalCandles: number;
  frontierIndex: number; // Current revealed frontier (0-indexed)
  currentCandle: ReplayCandle | null;
  revealedCandles: ReplayCandle[];
  hiddenRemainingCount: number;
  isPlaying: boolean;
  playbackSpeedMs: number;
  mode: 'LEFT_START' | 'PLAYING' | 'PAUSED' | 'LIVE_FRONTIER' | 'COMPLETED';
  isAtLeftStart: boolean;
  isAtLiveFrontier: boolean;
}

export type ReplayListener = (state: ReplayState) => void;

export interface ReplayEngineOptions {
  symbol?: string;
  timeframe?: string;
  defaultWarmup?: number;
  playbackSpeedMs?: number;
  onStateChange?: ReplayListener;
}

export class ReplayEngine {
  private symbol: string;
  private timeframe: string;
  private rawCandles: ReplayCandle[] = [];
  private frontierIndex: number = 0;
  private defaultWarmup: number = 1;
  private playbackSpeedMs: number = 400;
  private isPlaying: boolean = false;
  private playTimer: ReturnType<typeof setInterval> | null = null;
  private listeners: Set<ReplayListener> = new Set();

  constructor(options?: ReplayEngineOptions) {
    this.symbol = options?.symbol || 'BTCUSDT';
    this.timeframe = options?.timeframe || '1m';
    this.defaultWarmup = options?.defaultWarmup ?? 1; // Left side start: 1st candle or 0
    this.playbackSpeedMs = options?.playbackSpeedMs ?? 400;
    if (options?.onStateChange) {
      this.listeners.add(options?.onStateChange);
    }
  }

  /**
   * Load candles for a single symbol.
   * Guarantees strict chronological sorting (oldest first, newest last)
   * and initializes the frontier at the LEFT side of the data array.
   */
  public loadData(candles: ReplayCandle[], symbol?: string, timeframe?: string, startAtLeft: boolean = true): void {
    if (symbol) this.symbol = symbol;
    if (timeframe) this.timeframe = timeframe;

    // Filter invalid candles & sort strictly ascending by timestamp (LEFT to RIGHT)
    this.rawCandles = (candles || [])
      .filter(c => c && !isNaN(c.close) && !isNaN(c.timestamp))
      .sort((a, b) => a.timestamp - b.timestamp);

    this.stopPlayback();

    if (this.rawCandles.length === 0) {
      this.frontierIndex = 0;
      this.notify();
      return;
    }

    if (startAtLeft) {
      // Guaranteed: Frontier starts at the LEFT side of the data array
      this.frontierIndex = Math.min(this.defaultWarmup - 1, this.rawCandles.length - 1);
      if (this.frontierIndex < 0) this.frontierIndex = 0;
    } else {
      // Start at latest
      this.frontierIndex = this.rawCandles.length - 1;
    }

    this.notify();
  }

  /**
   * Core Replay: Step forward by exactly ONE candle (Next Candle)
   * Reveals the next chronological price candle in sequence.
   */
  public nextCandle(): ReplayCandle | null {
    if (!this.hasNext()) {
      if (this.isPlaying) {
        this.pause();
      }
      return null;
    }

    this.frontierIndex += 1;
    const current = this.getCurrentCandle();
    this.notify();
    return current;
  }

  /**
   * Step backward by exactly ONE candle (Prev Candle)
   */
  public prevCandle(): ReplayCandle | null {
    if (!this.hasPrev()) {
      return null;
    }

    this.frontierIndex -= 1;
    const current = this.getCurrentCandle();
    this.notify();
    return current;
  }

  /**
   * Advance by multiple candles (e.g. +10, +100)
   */
  public stepBatch(count: number): void {
    if (this.rawCandles.length === 0) return;
    this.frontierIndex = Math.min(this.rawCandles.length - 1, this.frontierIndex + count);
    this.notify();
  }

  /**
   * Reset the replay frontier to the LEFT start (earliest historical candle)
   */
  public jumpToLeft(warmupCount: number = 1): void {
    this.stopPlayback();
    if (this.rawCandles.length === 0) {
      this.frontierIndex = 0;
    } else {
      this.frontierIndex = Math.max(0, Math.min(warmupCount - 1, this.rawCandles.length - 1));
    }
    this.notify();
  }

  /**
   * Jump frontier directly to the latest live candle at the right end
   */
  public jumpToLive(): void {
    this.stopPlayback();
    if (this.rawCandles.length === 0) {
      this.frontierIndex = 0;
    } else {
      this.frontierIndex = this.rawCandles.length - 1;
    }
    this.notify();
  }

  /**
   * Set specific frontier index
   */
  public setFrontierIndex(index: number): void {
    if (this.rawCandles.length === 0) return;
    this.frontierIndex = Math.max(0, Math.min(index, this.rawCandles.length - 1));
    this.notify();
  }

  /**
   * Start auto-playing candle progression one-by-one
   */
  public play(): void {
    if (this.isPlaying) return;
    if (!this.hasNext()) {
      // If at the end, restart from the left side
      this.jumpToLeft(this.defaultWarmup);
    }
    this.isPlaying = true;
    this.playTimer = setInterval(() => {
      if (this.hasNext()) {
        this.nextCandle();
      } else {
        this.pause();
      }
    }, this.playbackSpeedMs);
    this.notify();
  }

  /**
   * Pause auto-play
   */
  public pause(): void {
    this.stopPlayback();
    this.notify();
  }

  /**
   * Toggle Play / Pause
   */
  public togglePlay(): boolean {
    if (this.isPlaying) {
      this.pause();
      return false;
    } else {
      this.play();
      return true;
    }
  }

  /**
   * Set playback interval speed in milliseconds
   */
  public setPlaybackSpeed(speedMs: number): void {
    this.playbackSpeedMs = Math.max(50, speedMs);
    if (this.isPlaying) {
      this.pause();
      this.play();
    }
  }

  /**
   * Ingest a new live candle or tick stream update at the frontier
   */
  public appendLiveCandle(candle: ReplayCandle): void {
    const isAtRight = this.frontierIndex >= this.rawCandles.length - 1;
    this.rawCandles.push(candle);
    if (isAtRight) {
      this.frontierIndex = this.rawCandles.length - 1;
    }
    this.notify();
  }

  /**
   * Checks whether next chronological candle is available
   */
  public hasNext(): boolean {
    return this.rawCandles.length > 0 && this.frontierIndex < this.rawCandles.length - 1;
  }

  /**
   * Checks whether previous candle exists (can step left)
   */
  public hasPrev(): boolean {
    return this.frontierIndex > 0;
  }

  /**
   * Get the current revealed candle at frontier
   */
  public getCurrentCandle(): ReplayCandle | null {
    if (this.rawCandles.length === 0 || this.frontierIndex < 0) return null;
    return this.rawCandles[this.frontierIndex] || null;
  }

  /**
   * Get all candles currently revealed from index 0 to frontierIndex
   */
  public getRevealedCandles(): ReplayCandle[] {
    if (this.rawCandles.length === 0) return [];
    return this.rawCandles.slice(0, this.frontierIndex + 1);
  }

  /**
   * Get all raw candles in memory
   */
  public getAllCandles(): ReplayCandle[] {
    return this.rawCandles;
  }

  public getFrontierIndex(): number {
    return this.frontierIndex;
  }

  public getTotalCount(): number {
    return this.rawCandles.length;
  }

  public getSymbol(): string {
    return this.symbol;
  }

  public getTimeframe(): string {
    return this.timeframe;
  }

  /**
   * Return complete engine state snapshot
   */
  public getState(): ReplayState {
    const total = this.rawCandles.length;
    const isAtLeftStart = this.frontierIndex === 0;
    const isAtLiveFrontier = total > 0 && this.frontierIndex >= total - 1;
    
    let mode: ReplayState['mode'] = 'PAUSED';
    if (this.isPlaying) {
      mode = 'PLAYING';
    } else if (isAtLeftStart) {
      mode = 'LEFT_START';
    } else if (isAtLiveFrontier) {
      mode = 'LIVE_FRONTIER';
    }

    return {
      symbol: this.symbol,
      timeframe: this.timeframe,
      totalCandles: total,
      frontierIndex: this.frontierIndex,
      currentCandle: this.getCurrentCandle(),
      revealedCandles: this.getRevealedCandles(),
      hiddenRemainingCount: Math.max(0, total - 1 - this.frontierIndex),
      isPlaying: this.isPlaying,
      playbackSpeedMs: this.playbackSpeedMs,
      mode,
      isAtLeftStart,
      isAtLiveFrontier
    };
  }

  public subscribe(listener: ReplayListener): () => void {
    this.listeners.add(listener);
    listener(this.getState());
    return () => this.listeners.delete(listener);
  }

  private stopPlayback(): void {
    if (this.playTimer) {
      clearInterval(this.playTimer);
      this.playTimer = null;
    }
    this.isPlaying = false;
  }

  private notify(): void {
    const state = this.getState();
    for (const listener of this.listeners) {
      try {
        listener(state);
      } catch (err) {
        console.error('[ReplayEngine] Listener notification error:', err);
      }
    }
  }

  public destroy(): void {
    this.stopPlayback();
    this.listeners.clear();
    this.rawCandles = [];
  }
}
