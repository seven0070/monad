# Deployment Guide

## Oracle Cloud Free Tier Setup

### Prerequisites
- Oracle Cloud Free Tier account
- Ubuntu 22.04 instance (AMD-based)
- At least 200GB storage (for models and data)

### Quick Setup

1. **Clone and setup:**
   ```bash
   git clone <repository-url>
   cd monad
   chmod +x scripts/setup.sh
   ./scripts/setup.sh
   ```

2. **Configure environment:**
   ```bash
   nano .env  # Set your API key and other variables
   ```

3. **Start services:**
   ```bash
   docker-compose up -d
   ```

4. **Setup SSL (optional):**
   ```bash
   sudo dnf install -y certbot python3-certbot-nginx
   sudo certbot --nginx -d your-domain.com
   ```

### Monitoring

- **Logs:** `docker-compose logs -f monad`
- **Health:** `curl http://localhost/health`
- **Metrics:** Access `/api/v1/introspect/latest` endpoint

### Scaling

For higher loads, consider:
- Increasing instance size (up to Always Free limits)
- Using Oracle's managed Kubernetes service
- Implementing load balancing

### Backup

```bash
# Backup data volumes
docker run --rm -v monad_monad_data:/data -v $(pwd):/backup alpine tar czf /backup/monad_data.tar.gz -C /data .
```

### Troubleshooting

**Common issues:**
- Port conflicts: Check if ports 80, 443, 8000, 11434 are available
- Memory issues: Monitor with `docker stats`
- API key errors: Verify `X-MONAD-KEY` header in requests