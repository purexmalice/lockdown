#!/bin/sh
# Rebuilds lockdown.zip (top folder lockdown/, holds SKILL.md and README.md).
set -e
cd "$(dirname "$0")"
rm -f lockdown.zip
zip -qrX lockdown.zip lockdown -x '*.DS_Store'
unzip -l lockdown.zip | tail -1
