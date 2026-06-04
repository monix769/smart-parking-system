Production deployment guide

This document gives concise steps to run the Flask app professionally and securely.

1) Prepare environment
- Create a Python virtual environment and install requirements:

```bash
python -m venv venv
# Activate (Windows PowerShell)
venv\Scripts\Activate.ps1
# Or (cmd)
venv\Scripts\activate
# Or (Linux / macOS)
source venv/bin/activate

pip install -r requirements.txt
```

2) Run with Waitress (recommended on Windows)

```bash
# From project root
python -m waitress --listen=0.0.0.0:5000 wsgi:app
```

### Deploying to Render (quick)

Render is a managed platform that can deploy Python web services and provides HTTPS automatically.

1. Create a Render account at https://render.com and log in.
2. Create a new **Web Service**.
    - Select the Git provider and repository that contains this project (private repos are supported).
    - If you do not want to use a Git provider, build a Docker image locally and push to a container registry, then choose "Deploy from Docker image".
3. For the build and start commands, use:
    - Build command: `pip install -r requirements.txt`
    - Start command: `gunicorn wsgi:app --bind 0.0.0.0:$PORT --workers 4`
4. Add environment variables in the Render dashboard (DATABASE_*, SECRET_KEY, etc.).
5. Deploy; Render will provide a live `https://<service>.onrender.com` URL.

Files added to this repo to assist Render deployment:
- `Procfile` — starts the app with Gunicorn
- `render.yaml` — optional service definition you can import on Render

### Deploying using a Docker image (no Git required)

If you prefer not to connect a Git repository, build a Docker image locally and push it to Docker Hub (or another registry) and then deploy that image on Render.

1. Build and tag the image locally (replace `<your-docker-username>`):

```bash
docker build -t <your-docker-username>/smart-parking:latest .
```

2. Log in to Docker Hub and push the image:

```bash
docker login
docker push <your-docker-username>/smart-parking:latest
```

3. In Render, choose **Docker** as the deployment method and enter the image name `docker.io/<your-docker-username>/smart-parking:latest`.

4. Set environment variables in Render and deploy — Render will run the container and provide HTTPS.

Notes:
- Use a `.dockerignore` (added) to avoid shipping large artifacts like datasets and models into the image.
- If your model file is large, host it in object storage (S3 / DigitalOcean Spaces) and download at start or mount a persistent volume.



3) Run with Gunicorn (recommended on Linux)

```bash
# Install gunicorn
pip install gunicorn
# Run (replace 4 with number of workers)
gunicorn --bind 0.0.0.0:5000 wsgi:app -w 4
```

4) Use a reverse proxy + TLS (recommended)

- Put Nginx (Linux) or Caddy (cross-platform) in front of the app and obtain TLS certs from Let's Encrypt.
- Example Nginx server block (Ubuntu):

```
server {
    listen 80;
    server_name example.com;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

Then obtain TLS with Certbot:

```bash
sudo apt update
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d example.com
```

5) Run as a system service (Linux systemd example)

Create `/etc/systemd/system/smartparking.service`:

```
[Unit]
Description=Smart Parking Flask App
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/path/to/Smart Parking System
Environment="PATH=/path/to/Smart Parking System/venv/bin"
ExecStart=/path/to/Smart Parking System/venv/bin/gunicorn --workers 3 --bind unix:smartparking.sock -m 007 wsgi:app

[Install]
WantedBy=multi-user.target
```

Then enable and start:

```bash
sudo systemctl daemon-reload
sudo systemctl enable smartparking
sudo systemctl start smartparking
sudo journalctl -u smartparking -f
```

6) Windows service options
- Use NSSM (Non-Sucking Service Manager) to run `python -m waitress --listen=0.0.0.0:5000 wsgi:app` as a Windows service.
- Or use `sc.exe` or create a scheduled task.

7) Development vs Production
- Keep `FLASK_ENV` or `DEBUG` OFF in production.
- Use environment variables for secrets and DB credentials (see `.env.example`).

8) Notes on HTTPS locally
- For local development with HTTPS, use `mkcert` or Caddy which can issue local dev certs.

If you want, I can:
- Update `app.py` to load configuration from `.env` and enforce production-safe defaults.
- Prepare a systemd unit file and Nginx example with your domain.
- Create a Windows NSSM script for running as a service.

Which of the above would you like me to implement next?
