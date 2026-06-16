# 1. Start with a clean mini-Linux system that has Python pre-installed
FROM python:3.10-slim

# 2. Inside that mini-Linux system, create a folder named "/app" to work out of
WORKDIR /app

# 3. Copy our recipe file from your laptop into that new "/app" folder
COPY requirements.txt .

# 4. Tell the mini-Linux system to read the recipe and install Pandas
RUN pip install --no-cache-dir -r requirements.txt

# 5. NEW STEP: Copy your python script file from your laptop into the container's "/app" folder
COPY app_dynamic.py .

# 6. UPDATED CMD: Tell the container to execute your actual script file on boot!
CMD ["python", "app_dynamic.py"]