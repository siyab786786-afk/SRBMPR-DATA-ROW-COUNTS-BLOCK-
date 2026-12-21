# SRBMPR | Offline book and evidence container

Build from the repository root. The first build downloads ten public Zenodo files and checks each SHA-256. Run it after the build without a Zenodo or Binance login.

```sh
docker build -t srbmpr-book evidence/book-container
docker run --rm -p 127.0.0.1:8080:8080 srbmpr-book
```

Open http://127.0.0.1:8080 on the same computer. The container is a local reader, not a trading engine or a deployed public service. To move it to an offline Docker installation, use `docker save srbmpr-book -o srbmpr-book.tar` and `docker load -i srbmpr-book.tar`.

Publication records: [Book](https://doi.org/10.5281/zenodo.25483913) · [Audit](https://doi.org/10.5281/zenodo.25481873) · [Evidence notes](https://doi.org/10.5281/zenodo.25483503) · [Illustrated Proof Field Guide](https://doi.org/10.5281/zenodo.25484275).
No private research or raw exchange archives are included.
