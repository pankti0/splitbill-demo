FROM python:3.12-slim
WORKDIR /app
COPY splitbill ./splitbill
COPY static ./static
ENV PORT=8080
CMD ["python", "-m", "splitbill.server"]
