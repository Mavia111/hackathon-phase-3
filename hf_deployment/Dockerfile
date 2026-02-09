FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first to leverage Docker cache
COPY ./hf_deployment/requirements_hf.txt .
RUN pip install --no-cache-dir -r requirements_hf.txt

# Copy the rest of the application
COPY . .

# Expose the port (Hugging Face Spaces uses PORT environment variable)
EXPOSE 7860

# Set the command to run the application
CMD ["python", "-m", "uvicorn", "hf_deployment.app:app", "--host", "0.0.0.0", "--port", "7860"]