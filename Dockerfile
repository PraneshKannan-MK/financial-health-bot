# Base image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Copy requirements
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY . .

# Expose Streamlit port
EXPOSE 8602

# Run Streamlit
CMD ["streamlit", "run", "app/main.py", "--server.port=8602", "--server.address=0.0.0.0"]