# DATA VALIDATOR STOP LOSS — WHERE DOES THE RESEARCH END?

A data validator must preserve what happened after the entry, not just whether a stop loss occurred.

My ZEC-USD experiment shows a position still open when the displayed mark price was $814.94, below a chart stop reference of $816.61 marked “Past the market”. The actual broker stop was $811.40 and later filled at $810.6955.

Why did the two stop references differ? Was the original reference an unconfirmed chart instruction, or did a stop modification occur? What happened between the two time points? Can we establish the complete sequence using mark-price, order and fill records?

This is the question my SRBMPR research will investigate. A stop loss is a financial outcome. A validation is not complete until the data, including that outcome, has been examined.

Siyab Raheman | Data Time Validator  
SRBMPR — Without evidence, never speak.

## Original images (unchanged bytes)

- [Original chart reference](1000411639.jpg)
- [Original open position and displayed mark price](1000411603.jpg)
- [SHA-256 checksums](SHA256SUMS.txt)
