# Python Image Uploader

A simple and modern image uploader web application built with Python and Flask.

## Features

- Drag and drop image upload
- Thumbnail generation
- Responsive design
- Preview uploaded images
- File type validation
- 5MB file size limit

## Prerequisites

- Python 3.7+
- pip (Python package manager)

## Installation

1. Clone the repository:

   ```bash
   git clone <repository-url>
   cd simple-phytho-app
   ```

2. Create and activate a virtual environment (recommended):

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: .\venv\Scripts\activate
   ```

3. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

1. Start the Flask development server:

   ```bash
   python app.py
   ```

2. Open your web browser and navigate to:
   ```
   http://127.0.0.1:5000/
   ```

## Usage

1. Click the upload area or drag and drop images to upload them
2. View your uploaded images in the gallery below
3. Click on any image to view it in full size

## Project Structure

```
simple-phytho-app/
├── app.py                # Main application file
├── requirements.txt      # Python dependencies
├── README.md             # This file
├── static/               # Static files (CSS, JS, images)
│   └── uploads/          # Directory for uploaded images
└── templates/            # HTML templates
    ├── base.html         # Base template
    └── index.html        # Main page template
```

## Production Deployment

### 1. Production Dependencies

Install additional production dependencies:

```bash
pip install gunicorn python-dotenv
```

### 2. Environment Configuration

Create a `.env` file in the project root:

```env
FLASK_ENV=production
SECRET_KEY=your-secure-secret-key
UPLOAD_FOLDER=/var/www/your-app/static/uploads
```

### 3. Production Server Setup (Gunicorn)

Create a `wsgi.py` file:

```python
from app import app

if __name__ == "__main__":
    app.run()
```

### 4. Systemd Service

Create a systemd service file at `/etc/systemd/system/image-uploader.service`:

```ini
[Unit]
Description=Image Uploader with Gunicorn
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/path/to/your/app
Environment="PATH=/path/to/your/venv/bin"
ExecStart=/path/to/your/venv/bin/gunicorn --workers 3 --bind unix:image-uploader.sock -m 007 wsgi:app
Restart=always

[Install]
WantedBy=multi-user.target
```

### 5. Nginx Configuration

Create an Nginx configuration at `/etc/nginx/sites-available/image-uploader`:

```nginx
server {
    listen 80;
    server_name your-domain.com www.your-domain.com;

    location / {
        include proxy_params;
        proxy_pass http://unix:/path/to/your/app/image-uploader.sock;
    }

    location /static {
        alias /path/to/your/app/static;
        expires 30d;
    }

    client_max_body_size 5M;
}
```

### 6. SSL Certificate (Let's Encrypt)

```bash
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d your-domain.com -d www.your-domain.com
```

### 7. Final Steps

1. Set proper permissions:

   ```bash
   sudo chown -R www-data:www-data /path/to/your/app
   sudo chmod -R 755 /path/to/your/app/static
   ```

2. Enable and start the service:
   ```bash
   sudo systemctl daemon-reload
   sudo systemctl start image-uploader
   sudo systemctl enable image-uploader
   sudo systemctl restart nginx
   ```
____ 2nd way of deploying python using  uwsgi_pass
1. first of copy app into server 
2. Then install venv into the root directory of the project 
``` bash cd /var/www/image-uploader
python3 -m venv venv
source venv/bin/activate
```
3. install uwsgi
```bash
pip install flask uwsgi
pip install pillow
```
4. then run
```bash 
pip freeze > requirements.txt
```
5. Attach wsgi.py file into the root
```bash 
nano wsgi.py 
```
6. Then paste following codes 
```bash
   from app import app

if __name__ == "__main__":
    app.run()
```
7. Then run 
```bash 
venv/bin/uwsgi \
  --http :8000 \
  --wsgi-file wsgi.py \
  --callable app
```
8. now test if app is running
```bash 
curl -I http://127.0.0.1:8000

```
Expected relsult 
```bash
   HTTP/1.1 200 OK
   Content-Type: text/html; charset=utf-8
   Content-Length: 6183
```

9. Now run for the production 
```bash
venv/bin/uwsgi \
  --socket image-uploader.sock \ # socket name will as your choice as here is image-uploader.sock
  --chmod-socket=660 \
  --wsgi-file wsgi.py \
  --callable app
# there will a image-uploader.sock into the root directory
```

10.
```bash 
 nano /etc/nginx/conf.d/image-uploader.conf
 ```
11. Paste it into the configuration file 
```bash
server {
    listen 80;
    server_name simple.python.example.com;

    location / {
        include uwsgi_params;
        uwsgi_pass unix:/var/www/simple-python-app/image-uploader.sock;
    }

    location /static {
        alias /var/www/image-uploader/app/static;
    }

    client_max_body_size 5M;
}
```
Run:
```bash 
sudo nginx -t
sudo systemctl reload nginx
```
12. Then create system service file
```bash 
sudo nano /etc/systemd/system/image-uploader-uwsgi.service
```

Then patse it 
```bash
[Unit]
Description=uWSGI Python App
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/var/www/python-app
Environment="PATH=/var/www/python-app/venv/bin"
ExecStart=/var/www/python-app/venv/bin/uwsgi \
  --socket /var/www/python-app/python-uploader.sock \
  --chmod-socket=660 \
  --uid www-data \
  --gid www-data \
  --wsgi-file wsgi.py \
  --callable app \
  --master \
  --processes 2 \
  --threads 2 \
  --vacuum \
  --die-on-term

Restart=always
RestartSec=3
Type=simple
StandardOutput=journal
StandardError=journal

[Install]
WantedBy=multi-user.target

```

Note:: before running given below command check if the project root's ownership and make ownership consistent
Then run 
```bash 
sudo systemctl daemon-reexec
sudo systemctl daemon-reload
sudo systemctl start image-uploader-uwsgi
sudo systemctl enable image-uploader-uwsgi
```

If you face permission issue then fix the permission
```bash
   sudo chown -R www-data:www-data /var/www/simple-python-app
   sudo chmod -R 755 /var/www/simple-python-app/static
```
## Monitoring and Maintenance

### Logs

- Application logs: `journalctl -u image-uploader -f`
- Nginx access logs: `tail -f /var/log/nginx/access.log`
- Nginx error logs: `tail -f /var/log/nginx/error.log`

### Backups

Set up regular backups for your uploads directory and database (if added later).

## Security Considerations

1. **File Upload Security**:
   - Always validate file types on the server-side
   - Consider scanning uploaded files for malware
   - Store files outside the web root or configure your web server to prevent direct access

2. **Environment Variables**:
   - Never commit `.env` to version control
   - Use strong, unique secrets

3. **Updates**:
   - Regularly update all dependencies
   - Keep your server's operating system updated

## Scaling

For higher traffic:

1. Use a CDN for static files
2. Implement database (like PostgreSQL) for better performance
3. Consider using object storage (like AWS S3) for file storage
4. Add caching with Redis

## License

This project is open source and available under the [MIT License](LICENSE).
