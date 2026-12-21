#!/bin/bash
set -euo pipefail
apt-get update
apt-get --yes install nginx
systemctl enable --now nginx