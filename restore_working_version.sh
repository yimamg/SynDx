#!/bin/bash
echo "🔄 Restoring SynDx to working version..."

# Stop service
sudo systemctl stop syndx

# Restore from latest backup
LATEST_BACKUP=$(ls -t synDx_backup_*.tar.gz | head -1)
echo "Using backup: $LATEST_BACKUP"

# Extract
tar -xzf $LATEST_BACKUP
BACKUP_DIR="${LATEST_BACKUP%.tar.gz}"

# Copy files
cp $BACKUP_DIR/app.py .
cp -r $BACKUP_DIR/templates/* templates/
cp $BACKUP_DIR/clinic.db .

# Restart
sudo systemctl start syndx
sleep 3
sudo systemctl status syndx

echo "✅ Restore complete!"
