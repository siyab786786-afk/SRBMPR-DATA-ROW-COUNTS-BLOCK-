FROM python:3.12-slim AS fetch
WORKDIR /archive
COPY fetch.py index.html /build/
RUN python /build/fetch.py /archive && cp /build/index.html /archive/
FROM python:3.12-slim
COPY --from=fetch /archive /archive
USER 65534:65534
EXPOSE 8080
CMD ["python", "-m", "http.server", "8080", "--bind", "0.0.0.0", "--directory", "/archive"]
