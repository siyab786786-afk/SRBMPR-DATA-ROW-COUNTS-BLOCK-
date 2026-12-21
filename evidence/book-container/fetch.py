"""Fetch only these public Zenodo files and reject changed bytes."""
from hashlib import sha256
from pathlib import Path
from time import sleep
from urllib.request import urlopen
import sys

FILES = [
  ["25484275", "SRBMPR_11_Proof_Field_Guide.pdf", "b9ee0fee96d5cd9722ca29e03fa37f01a84a7804d3619cd7ab33fb8fa1ba2a22"],
  [
    "25483913",
    "SRBMPR-Who-Validates-the-Validator.pdf",
    "e34215ef4ee70583e6f69056d64fda6f6baeed28b3b7fe18eb82212716e0dd3c"
  ],
  [
    "25483913",
    "SRBMPR_Public_Book_Evidence_Index.md",
    "5ad4c374abeb9625a7499422faa7cd57d00f9af59d44d36e74fbcc82db97fd49"
  ],
  [
    "25481873",
    "SRBMPR_2026-12-21_Market_Data_Audit_Public.pdf",
    "63d190d17da6066417f73a2faeb26f1837eff7e587aba49e092bfd3752044c99"
  ],
  [
    "25481873",
    "SRBMPR_BTCUSDT_Seven_Day_Audit.csv",
    "f06ccd13cfb96a692c5e80f37e4767b22ee4580d72d1e862d859b58a123cca51"
  ],
  [
    "25481873",
    "SRBMPR_2026-12-21_Public_Evidence.zip",
    "839dca2973b70bd38eda7049152c802e3c516c9f1c4efe869bfa0fd950db8bbd"
  ],
  [
    "25483503",
    "SRBMPR_Evidence_Note_01.pdf",
    "c4042b458facc6281056c1fd221c2e9f549b0118e6746d9609fafb66d6e87a1b"
  ],
  [
    "25483503",
    "SRBMPR_Evidence_Note_02.pdf",
    "b3eadf25730a148481b2ac3ee4c5e07bc2c571152c5e3138a40f51f0c5c6d4eb"
  ],
  [
    "25483503",
    "SRBMPR_Evidence_Note_03.pdf",
    "90f4c622e60d23a264f65652d83868362892a8b1fd18b34f3c994df106dc149c"
  ],
  [
    "25483503",
    "SRBMPR_Evidence_Note_04.pdf",
    "f0dce48d05a06dcfe3a306be35795b7b7b48954e7cd44e7bb0ae7c0a00ac443a"
  ]
]
MAX_BYTES = 25 * 1024 * 1024

def main(directory):
    directory.mkdir(parents=True, exist_ok=True)
    checks = []
    for record, name, expected in FILES:
        url = f"https://zenodo.org/records/{record}/files/{name}?download=1"
        for attempt in range(3):
            try:
                with urlopen(url, timeout=40) as source:
                    data = source.read(MAX_BYTES + 1)
                break
            except OSError:
                if attempt == 2:
                    raise
                sleep(2 ** attempt)
        if len(data) > MAX_BYTES or sha256(data).hexdigest() != expected:
            raise SystemExit(f"Checksum mismatch: {name}")
        (directory / name).write_bytes(data)
        checks.append(f"{expected}  {name}\n")
        print(f"Verified {name}")
    (directory / "SHA256SUMS.txt").write_text("".join(checks), encoding="ascii")

if __name__ == "__main__":
    main(Path(sys.argv[1]))
