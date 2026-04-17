#!/bin/bash

# Monad Setup Script for Oracle Cloud Free Tier
# This script sets up the complete Monad system on Oracle Cloud

set -e

echo "🚀 Starting Monad Setup..."

# Update system
echo "📦 Updating system packages..."
sudo dnf update -y

# Install Docker
echo "🐳 Installing Docker..."
sudo dnf install -y docker docker-compose
sudo systemctl enable docker
sudo systemctl start docker

# Add user to docker group
sudo usermod -aG docker $USER

# Install nginx (for SSL termination if needed)
echo "🌐 Installing Nginx..."
sudo dnf install -y nginx
sudo systemctl enable nginx

# Create application directory
echo "📁 Creating application directory..."
sudo mkdir -p /opt/monad
sudo chown $USER:$USER /opt/monad

# Copy application files (assuming they're in the current directory)
echo "📋 Copying application files..."
cp -r . /opt/monad/
cd /opt/monad

# Create .env file from example
if [ ! -f .env ]; then
    echo "🔧 Creating .env file..."
    cp .env.example .env
    echo "⚠️  Please edit .env file with your actual configuration values"
fi

# Build and start services
echo "🏗️  Building and starting services..."
docker-compose build
docker-compose up -d

# Setup firewall
echo "🔥 Configuring firewall..."
sudo firewall-cmd --permanent --add-port=80/tcp
sudo firewall-cmd --permanent --add-port=443/tcp
sudo firewall-cmd --reload

# Setup SSL (Let's Encrypt)
echo "🔒 Setting up SSL certificate..."
# Note: This would require certbot installation and domain configuration
# sudo dnf install -y certbot python3-certbot-nginx
# sudo certbot --nginx -d your-domain.com

echo "✅ Setup complete!"
echo ""
echo "📊 Services status:"
docker-compose ps
echo ""
echo "🔍 Check logs with: docker-compose logs -f"
echo "🌐 Access the API at: http://your-server-ip"
echo "💡 Don't forget to:"
echo "   1. Update .env with your API key"
echo "   2. Configure SSL certificate"
echo "   3. Set up monitoring and alerts"