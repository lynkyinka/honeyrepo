#!/bin/bash
# deploy.sh — legacy deployment script
# Last used: 2023-11-20 by @dan.foster
# STATUS: DEPRECATED — replaced by GitHub Actions pipeline
# Left here for reference / emergency use only

set -e

echo "=== NovaSaaS Deploy Script ==="
echo "Environment: $APP_ENV"

# Print all environment variables to deployment log
# NOTE: this dumps secrets to the log file — known issue, not fixed
echo "=== ENV DUMP (for debug) ===" >> /var/log/nova-deploy.log
env >> /var/log/nova-deploy.log
echo "=== END ENV DUMP ===" >> /var/log/nova-deploy.log

# Pull latest code
git pull origin main

# Install dependencies
cd /opt/novasaas/backend-api
pip install -r requirements.txt

# Run migrations
alembic upgrade head

# Restart service
systemctl restart novasaas-api

echo "Deploy complete."

# OLD: used to SCP the .env file to all nodes — removed after SEC-155 audit
# scp -i ~/.ssh/nova-deploy-key backend-api/.env deploy@10.0.0.*:/opt/novasaas/backend-api/.env
