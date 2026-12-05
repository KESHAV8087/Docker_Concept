# MLOps Lab: Docker Containerization

This lab containerizes a Python machine learning application using Docker. It
packages a training script and its dependencies into a portable Docker image,
which can be built and run as an isolated container on any machine with Docker.

## What it does

- `train.py` trains a RandomForestClassifier on the built-in Iris dataset and
  prints the test accuracy.
- The `Dockerfile` packages this script and its dependencies into a Docker image.
- Running the container executes the script inside an isolated environment.

## The Dockerfile, explained

- `FROM python:3.11-slim` starts from a lightweight official Python base image.
- `WORKDIR /app` sets the working directory inside the container.
- `COPY requirements.txt .` and `RUN pip install ...` install dependencies first,
  so Docker can cache this layer and rebuild faster when only the code changes.
- `COPY train.py .` copies the application code.
- `CMD ["python", "train.py"]` runs the script when the container starts.

## How to build and run

1. Build the image:
   `docker build -t docker-concept .`
2. Run the container:
   `docker run docker-concept`

Expected output:

    Model trained successfully inside the container.
    Test accuracy: 1.0000

## Notes

- Built and run successfully using Google Cloud Shell (browser-based Docker),
  since Docker was containerized and run in a cloud environment rather than
  locally.
- This is my own application (an Iris classifier training script) with a
  Dockerfile I wrote to containerize it.