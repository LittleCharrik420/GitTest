FROM python:3.8

# Set working directory to /usr/src/app 
WORKDIR /usr/src/app

# Copy the contents of the current local directory into the container's working directory
ADD . /usr/src/app

# Install dependencies
RUN pip install fastapi uvicorn

# Run a command
CMD ["uvicorn", "api:app", "--host", "0.0.0.0", "--port", "8000"]
