#!/usr/bin/env bash
# Installs the KuRemote server on a fresh Ubuntu or Debian machine (a VPS).
# Run as root:   curl -fsSL <raw URL of this file> | sudo bash
#           or:  sudo bash install.sh
set -euo pipefail

DIR=/opt/kuremote-server
COMPOSE_URL="${COMPOSE_URL:-https://raw.githubusercontent.com/tragool-c/yamazen-fon/main/server/docker-compose.yml}"

if [ "$(id -u)" -ne 0 ]; then
  echo "Run this as root (sudo bash install.sh)." >&2
  exit 1
fi

if ! command -v docker >/dev/null 2>&1; then
  echo "== Installing Docker"
  apt-get update -y
  apt-get install -y ca-certificates curl
  curl -fsSL https://get.docker.com | sh
fi

# When run from a checkout of the repository, use the docker-compose.yml next to this script.
SRC=""
if [ -n "${BASH_SOURCE[0]:-}" ] && [ -f "${BASH_SOURCE[0]}" ]; then
  SRC="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
fi

mkdir -p "$DIR"
if [ -n "$SRC" ] && [ -f "$SRC/docker-compose.yml" ] && [ "$SRC" != "$DIR" ]; then
  cp "$SRC/docker-compose.yml" "$DIR/"
elif [ ! -f "$DIR/docker-compose.yml" ]; then
  curl -fsSL "$COMPOSE_URL" -o "$DIR/docker-compose.yml"
fi
cd "$DIR"

echo "== Opening firewall ports (if ufw is active)"
if command -v ufw >/dev/null 2>&1 && ufw status | grep -q "Status: active"; then
  ufw allow 21115:21119/tcp
  ufw allow 21116/udp
fi

echo "== Starting the server"
docker compose up -d

for _ in $(seq 1 30); do
  [ -s data/id_ed25519.pub ] && break
  sleep 1
done

IP=$(curl -fsS https://api.ipify.org || hostname -I | awk '{print $1}')
echo
echo "==============================================================="
echo " KuRemote server is running."
echo
echo " KUREMOTE_SERVER = $IP"
echo " KUREMOTE_KEY    = $(cat data/id_ed25519.pub 2>/dev/null || echo '(not created yet: run  cat '$DIR'/data/id_ed25519.pub  in a moment)')"
echo
echo " Put both in GitHub: Settings > Secrets and variables > Actions > Variables."
echo " Back up $DIR/data/id_ed25519 (the private key). Never share it."
echo " If your cloud provider has its own firewall (Oracle, AWS, GCP...),"
echo " open TCP 21115-21117 and UDP 21116 there as well."
echo "==============================================================="
