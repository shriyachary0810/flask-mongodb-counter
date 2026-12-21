#!/bin/bash
set -e

dnf update -y
dnf install -y docker git

systemctl enable docker
systemctl start docker

# Add ec2-user to the docker group
usermod -aG docker ec2-user

# Install Docker Compose v2 plugin
mkdir -p /usr/local/lib/docker/cli-plugins
curl -SL https://github.com/docker/compose/releases/latest/download/docker-compose-linux-x86_64 \
  -o /usr/local/lib/docker/cli-plugins/docker-compose
chmod +x /usr/local/lib/docker/cli-plugins/docker-compose

echo "Docker and Docker Compose installed successfully."