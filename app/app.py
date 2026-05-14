from flask import Flask
import socket
import os

app = Flask(__name__)

APP_VERSION = os.getenv("APP_VERSION", "v1.0")

@app.route("/")
def home():
    hostname = socket.gethostname()
    return f"""
    <html>
    <head>
        <title>DevOps CI/CD Project</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                background-color: #f4f6f8;
                padding: 40px;
            }}
            .card {{
                background-color: white;
                padding: 30px;
                border-radius: 10px;
                box-shadow: 0 2px 10px rgba(0,0,0,0.1);
                width: 70%;
            }}
            h1 {{
                color: #232f3e;
            }}
            .success {{
                color: green;
                font-weight: bold;
            }}
        </style>
    </head>
    <body>
        <div class="card">
            <h1>End-to-End DevOps CI/CD Pipeline</h1>
            <p class="success">Dockerized Flask App deployed successfully on AWS EC2.</p>
            <p><b>Deployment:</b> Automated using GitHub Actions</p>
            <p><b>Container:</b> Docker</p>
            <p><b>Server:</b> AWS EC2</p>
            <p><b>Reverse Proxy:</b> Nginx</p>
            <p><b>App Version:</b> {APP_VERSION}</p>
            <p><b>Container Hostname:</b> {hostname}</p>
        </div>
    </body>
    </html>
    """

@app.route("/health")
def health():
    return {"status": "healthy", "version": APP_VERSION}, 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
