FROM python:3.12-slim
WORKDIR /audit
COPY verify.py /audit/verify.py
USER 65534:65534
ENTRYPOINT ["python", "/audit/verify.py"]
