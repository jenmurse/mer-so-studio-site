#!/usr/bin/env bash
# Copy the public files into .deploy/ and deploy them to Cloudflare Pages (project `mersostudio`).
# Needs `npx wrangler login` once on this Mac. Deploys what is on disk, so commit first.
#   bash scripts/deploy.sh
set -euo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
rm -rf .deploy
mkdir -p .deploy/media
cp index.html favicon.svg OG_image_mer-so-2026.png .deploy/
cp media/* .deploy/media/
npx --yes wrangler@4 pages deploy --project-name mersostudio --branch main --commit-dirty=true
