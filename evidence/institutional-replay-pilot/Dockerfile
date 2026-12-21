FROM python:3.12-slim
WORKDIR /app
COPY replay.py /app/replay.py
USER 65532:65532
ENTRYPOINT ["python","-u","/app/replay.py","-"]

