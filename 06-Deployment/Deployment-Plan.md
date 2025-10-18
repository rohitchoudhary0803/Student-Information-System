# Deployment Plan - Student Information System (SIS)

## Document Information
- **Project**: Student Information System - IIIT Kalyani
- **Version**: 1.0
- **Date**: February 2025
- **Prepared by**: SDLC Implementation Team

## 1. Deployment Overview

### 1.1 Purpose
This document outlines the deployment strategy for the Student Information System (SIS) from development environment to production, including staging environment setup, deployment procedures, and rollback strategies.

### 1.2 Deployment Objectives
- Deploy SIS to production environment with zero downtime
- Ensure data integrity during migration
- Implement proper security configurations
- Establish monitoring and logging
- Create rollback procedures for emergency situations

### 1.3 Deployment Scope
- Web application deployment
- Database migration and setup
- Static files configuration
- Security hardening
- Performance optimization
- Backup and recovery setup

## 2. Deployment Architecture

### 2.1 Environment Structure
```
Development → Staging → Production
     ↓           ↓         ↓
   SQLite    PostgreSQL PostgreSQL
   Debug=True Debug=False Debug=False
   Local Server  Test Server Live Server
```

### 2.2 Infrastructure Requirements

#### 2.2.1 Production Server Specifications
- **Operating System**: Ubuntu 20.04 LTS or CentOS 8
- **CPU**: Minimum 4 cores, Recommended 8 cores
- **RAM**: Minimum 8GB, Recommended 16GB
- **Storage**: Minimum 100GB SSD
- **Network**: High-speed internet connection
- **SSL Certificate**: Valid SSL certificate for HTTPS

#### 2.2.2 Database Server
- **Database**: PostgreSQL 13+
- **CPU**: Minimum 2 cores
- **RAM**: Minimum 4GB
- **Storage**: Minimum 50GB SSD with backup storage

#### 2.2.3 Web Server
- **Web Server**: Nginx 1.18+
- **Application Server**: Gunicorn
- **Process Manager**: Supervisor
- **Reverse Proxy**: Nginx

## 3. Pre-Deployment Checklist

### 3.1 Code Preparation
- [ ] All features tested and approved
- [ ] Code review completed
- [ ] Unit tests passing (>80% coverage)
- [ ] Integration tests completed
- [ ] Security vulnerabilities addressed
- [ ] Performance optimization completed
- [ ] Documentation updated

### 3.2 Environment Preparation
- [ ] Production server provisioned
- [ ] Database server setup
- [ ] SSL certificates obtained
- [ ] Domain name configured
- [ ] Firewall rules configured
- [ ] Backup systems in place

### 3.3 Dependencies
- [ ] Python 3.8+ installed
- [ ] PostgreSQL installed and configured
- [ ] Nginx installed and configured
- [ ] Supervisor installed
- [ ] Required Python packages installed

## 4. Deployment Procedure

### 4.1 Phase 1: Staging Deployment

#### Step 1: Server Setup
```bash
# Update system packages
sudo apt update && sudo apt upgrade -y

# Install required packages
sudo apt install python3 python3-pip python3-venv postgresql postgresql-contrib nginx supervisor git -y

# Create application user
sudo adduser --system --group sisapp
```

#### Step 2: Database Setup
```bash
# Switch to postgres user
sudo -u postgres psql

# Create database and user
CREATE DATABASE sis_staging;
CREATE USER sis_user WITH PASSWORD 'secure_password_here';
GRANT ALL PRIVILEGES ON DATABASE sis_staging TO sis_user;
ALTER USER sis_user CREATEDB;
\q
```

#### Step 3: Application Deployment
```bash
# Switch to application user
sudo -u sisapp -s

# Clone repository
cd /home/sisapp
git clone <repository-url> sis-staging
cd sis-staging

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
pip install gunicorn psycopg2-binary

# Create environment file
cat > .env << EOF
DEBUG=False
SECRET_KEY=your-secret-key-here
DATABASE_URL=postgresql://sis_user:secure_password_here@localhost/sis_staging
ALLOWED_HOSTS=staging.iiitkalyani.ac.in,localhost
EOF

# Run migrations
python manage.py migrate
python manage.py collectstatic --noinput
python manage.py createsuperuser
```

#### Step 4: Gunicorn Configuration
```bash
# Create Gunicorn configuration
cat > /home/sisapp/sis-staging/gunicorn.conf.py << EOF
bind = "127.0.0.1:8000"
workers = 3
worker_class = "sync"
worker_connections = 1000
max_requests = 1000
max_requests_jitter = 100
timeout = 30
keepalive = 2
preload_app = True
EOF
```

#### Step 5: Supervisor Configuration
```bash
# Create supervisor configuration
sudo tee /etc/supervisor/conf.d/sis-staging.conf << EOF
[program:sis-staging]
command=/home/sisapp/sis-staging/venv/bin/gunicorn student_information_system.wsgi:application -c /home/sisapp/sis-staging/gunicorn.conf.py
directory=/home/sisapp/sis-staging
user=sisapp
autostart=true
autorestart=true
redirect_stderr=true
stdout_logfile=/var/log/supervisor/sis-staging.log
EOF

# Update supervisor
sudo supervisorctl reread
sudo supervisorctl update
sudo supervisorctl start sis-staging
```

#### Step 6: Nginx Configuration
```bash
# Create Nginx site configuration
sudo tee /etc/nginx/sites-available/sis-staging << EOF
server {
    listen 80;
    server_name staging.iiitkalyani.ac.in;
    
    location /static/ {
        alias /home/sisapp/sis-staging/staticfiles/;
        expires 30d;
        add_header Cache-Control "public, immutable";
    }
    
    location /media/ {
        alias /home/sisapp/sis-staging/media/;
        expires 30d;
    }
    
    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host \$host;
        proxy_set_header X-Real-IP \$remote_addr;
        proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto \$scheme;
    }
}
EOF

# Enable site
sudo ln -s /etc/nginx/sites-available/sis-staging /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl reload nginx
```

### 4.2 Phase 2: Production Deployment

#### Step 1: SSL Certificate Setup
```bash
# Install Certbot
sudo apt install certbot python3-certbot-nginx -y

# Obtain SSL certificate
sudo certbot --nginx -d sis.iiitkalyani.ac.in
```

#### Step 2: Production Database Setup
```bash
# Create production database
sudo -u postgres psql
CREATE DATABASE sis_production;
CREATE USER sis_prod_user WITH PASSWORD 'very_secure_production_password';
GRANT ALL PRIVILEGES ON DATABASE sis_production TO sis_prod_user;
\q
```

#### Step 3: Production Application Deployment
```bash
# Clone to production directory
sudo -u sisapp -s
cd /home/sisapp
git clone <repository-url> sis-production
cd sis-production

# Setup production environment
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install gunicorn psycopg2-binary

# Production environment file
cat > .env << EOF
DEBUG=False
SECRET_KEY=production-secret-key-very-secure
DATABASE_URL=postgresql://sis_prod_user:very_secure_production_password@localhost/sis_production
ALLOWED_HOSTS=sis.iiitkalyani.ac.in
SECURE_SSL_REDIRECT=True
SECURE_PROXY_SSL_HEADER=('HTTP_X_FORWARDED_PROTO', 'https')
SESSION_COOKIE_SECURE=True
CSRF_COOKIE_SECURE=True
EOF

# Run production migrations
python manage.py migrate
python manage.py collectstatic --noinput
```

#### Step 4: Production Services Configuration
```bash
# Production supervisor configuration
sudo tee /etc/supervisor/conf.d/sis-production.conf << EOF
[program:sis-production]
command=/home/sisapp/sis-production/venv/bin/gunicorn student_information_system.wsgi:application -c /home/sisapp/sis-production/gunicorn.conf.py
directory=/home/sisapp/sis-production
user=sisapp
autostart=true
autorestart=true
redirect_stderr=true
stdout_logfile=/var/log/supervisor/sis-production.log
environment=DJANGO_SETTINGS_MODULE=student_information_system.settings
EOF

# Production Nginx configuration
sudo tee /etc/nginx/sites-available/sis-production << EOF
server {
    listen 80;
    server_name sis.iiitkalyani.ac.in;
    return 301 https://\$server_name\$request_uri;
}

server {
    listen 443 ssl http2;
    server_name sis.iiitkalyani.ac.in;
    
    ssl_certificate /etc/letsencrypt/live/sis.iiitkalyani.ac.in/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/sis.iiitkalyani.ac.in/privkey.pem;
    
    # Security headers
    add_header X-Frame-Options DENY;
    add_header X-Content-Type-Options nosniff;
    add_header X-XSS-Protection "1; mode=block";
    add_header Strict-Transport-Security "max-age=31536000; includeSubDomains";
    
    location /static/ {
        alias /home/sisapp/sis-production/staticfiles/;
        expires 30d;
        add_header Cache-Control "public, immutable";
    }
    
    location /media/ {
        alias /home/sisapp/sis-production/media/;
        expires 30d;
    }
    
    location / {
        proxy_pass http://127.0.0.1:8001;
        proxy_set_header Host \$host;
        proxy_set_header X-Real-IP \$remote_addr;
        proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto \$scheme;
        proxy_connect_timeout 60s;
        proxy_send_timeout 60s;
        proxy_read_timeout 60s;
    }
}
EOF
```

## 5. Post-Deployment Verification

### 5.1 Functional Testing
- [ ] Login functionality works
- [ ] All user roles can access appropriate features
- [ ] Database operations are working
- [ ] File uploads are working
- [ ] Email notifications are working (if configured)

### 5.2 Performance Testing
- [ ] Page load times are acceptable (<3 seconds)
- [ ] Database queries are optimized
- [ ] Static files are served efficiently
- [ ] SSL certificate is working

### 5.3 Security Testing
- [ ] HTTPS redirection is working
- [ ] Security headers are present
- [ ] Admin panel is accessible only to authorized users
- [ ] File upload restrictions are in place

## 6. Monitoring and Logging

### 6.1 Application Monitoring
```bash
# Install monitoring tools
pip install django-silk  # For Django query monitoring

# Configure logging in settings.py
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'file': {
            'level': 'INFO',
            'class': 'logging.FileHandler',
            'filename': '/var/log/sis/django.log',
        },
    },
    'loggers': {
        'django': {
            'handlers': ['file'],
            'level': 'INFO',
            'propagate': True,
        },
    },
}
```

### 6.2 Server Monitoring
```bash
# Install monitoring tools
sudo apt install htop iotop nethogs -y

# Setup log rotation
sudo tee /etc/logrotate.d/sis << EOF
/var/log/sis/*.log {
    daily
    missingok
    rotate 52
    compress
    delaycompress
    notifempty
    create 644 sisapp sisapp
}
EOF
```

## 7. Backup Strategy

### 7.1 Database Backup
```bash
# Create backup script
sudo tee /usr/local/bin/sis-backup.sh << EOF
#!/bin/bash
BACKUP_DIR="/backups/sis"
DATE=\$(date +%Y%m%d_%H%M%S)

# Create backup directory
mkdir -p \$BACKUP_DIR

# Database backup
pg_dump -h localhost -U sis_prod_user sis_production > \$BACKUP_DIR/db_backup_\$DATE.sql

# Media files backup
tar -czf \$BACKUP_DIR/media_backup_\$DATE.tar.gz /home/sisapp/sis-production/media/

# Keep only last 30 days of backups
find \$BACKUP_DIR -name "*.sql" -mtime +30 -delete
find \$BACKUP_DIR -name "*.tar.gz" -mtime +30 -delete
EOF

chmod +x /usr/local/bin/sis-backup.sh

# Schedule daily backups
echo "0 2 * * * /usr/local/bin/sis-backup.sh" | sudo crontab -
```

## 8. Rollback Procedure

### 8.1 Emergency Rollback Steps
```bash
# 1. Stop current application
sudo supervisorctl stop sis-production

# 2. Switch to previous version
cd /home/sisapp
mv sis-production sis-production-failed
mv sis-production-backup sis-production

# 3. Restore database (if needed)
sudo -u postgres psql
DROP DATABASE sis_production;
CREATE DATABASE sis_production;
\q
psql -h localhost -U sis_prod_user sis_production < /backups/sis/db_backup_YYYYMMDD_HHMMSS.sql

# 4. Restart application
sudo supervisorctl start sis-production
```

## 9. Go-Live Checklist

### 9.1 Final Verification
- [ ] All tests passed in staging environment
- [ ] Performance benchmarks met
- [ ] Security scan completed
- [ ] Backup systems tested
- [ ] Monitoring systems active
- [ ] Support team notified
- [ ] Documentation updated

### 9.2 Communication Plan
- [ ] Stakeholders notified of go-live schedule
- [ ] Users informed of new system
- [ ] Training sessions completed
- [ ] Support contacts provided

## 10. Success Criteria

### 10.1 Technical Success Metrics
- System availability > 99.5%
- Page load time < 3 seconds
- Zero critical security vulnerabilities
- Database performance within acceptable limits

### 10.2 Business Success Metrics
- User adoption rate > 80% within first month
- User satisfaction score > 4.0/5.0
- Reduction in manual processes > 70%
- Support ticket volume < 10 per week

---

**Document Status**: Ready for Implementation  
**Approved By**: [To be filled during review]  
**Deployment Date**: [To be scheduled]
