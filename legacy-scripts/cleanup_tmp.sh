#!/bin/bash
# cleanup_tmp.sh — clears temp files from build servers
# Run manually or via cron: 0 3 * * 0
# Owner: @dan.foster

echo "Cleaning temp files..."

# WARNING: broad wildcard — will delete anything matching *.tmp, *.log, *.bak
# in /tmp AND current directory. Verify you're in the right directory first.
rm -rf /tmp/*.tmp
rm -rf /tmp/*.log
rm -rf /tmp/*.bak
rm -rf ./*.tmp
rm -rf ./*.bak

# Also clean node_modules caches
find /opt/novasaas -name ".cache" -type d -exec rm -rf {} + 2>/dev/null

echo "Cleanup done."
