#!/bin/sh
# Rebuilds lockdown.zip (top folder lockdown/, holds SKILL.md and README.md).
set -e
cd "$(dirname "$0")"
rm -f lockdown.zip
# LICENSE rides inside the folder so the zip carries it
cp LICENSE lockdown/LICENSE
zip -qrX lockdown.zip lockdown -x '*.DS_Store'
rm -f lockdown/LICENSE
unzip -l lockdown.zip | tail -1
