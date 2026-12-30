# A Dockerfile is a recipe for building an IMAGE.
# Each line is one step (one "layer"). Docker caches layers so rebuilds are fast.

# 1. Start from an official image that already has Python installed
FROM python:3.12-slim

# 2. All following commands run inside this folder in the image
WORKDIR /app

# 3. Copy ONLY the requirements first and install them.
#    (If your code changes but requirements do not, Docker reuses this cached layer.)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Now copy the rest of the project (files listed in .dockerignore are skipped)
COPY . .

# 5. Default settings. Inside a container, "localhost" means the container itself,
#    so we reach Ollama on your laptop through the special name host.docker.internal
ENV OLLAMA_HOST=http://host.docker.internal:11434

# 6. Document which port the app listens on
EXPOSE 8000

# 7. The command that runs when a container starts.
#    --host 0.0.0.0 lets connections from outside the container in.
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
