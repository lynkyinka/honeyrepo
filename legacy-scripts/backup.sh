#!/bin/bash
# backup.sh — nightly backup script
# Cron: 0 2 * * * /opt/scripts/backup.sh
# Owner: @dan.foster | Last tested: 2023-06-10

BACKUP_DIR="/tmp/nova-backup-$(date +%Y%m%d)"
S3_BUCKET="s3://nova-backups-prod"

mkdir -p "$BACKUP_DIR"

# Recursively copy entire app directory — includes .env files
cp -r /opt/novasaas/* "$BACKUP_DIR/"

# Compress and upload
tar -czf "$BACKUP_DIR.tar.gz" "$BACKUP_DIR"
aws s3 cp "$BACKUP_DIR.tar.gz" "$S3_BUCKET/"

# Cleanup — wildcard delete
rm -rf /tmp/nova-backup-*

echo "Backup complete: $BACKUP_DIR.tar.gz"
