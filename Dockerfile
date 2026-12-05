# Start from an official lightweight Python base image.
FROM python:3.11-slim

# Set the working directory inside the container.
WORKDIR /app

# Copy the requirements file into the container first.
COPY requirements.txt .

# Install the Python dependencies inside the container.
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code into the container.
COPY train.py .

# The command that runs when the container starts.
CMD ["python", "train.py"]