# Use Python 3.11 slim image as base
FROM python:3.11-slim

# Set working directory in the container
WORKDIR /app

# Copy requirements file first (for better Docker layer caching)
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application file to the container
COPY app.py .

# Expose port 80
EXPOSE 80

# Use uvicorn directly for better production performance
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "80"]
