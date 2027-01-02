#!/bin/sh
# sh host.sh add videos/<slug>.mp4 ...   |   sh host.sh prune
# Keeps finished videos on the tiktok-media branch, as ONE commit with no history so the repo doesn't grow.
# prune removes videos whose queue.csv status is "posted". Never run two at once.
set -e
cd "$(dirname "$0")"; R=$(git remote get-url origin); D=$(mktemp -d); cmd=$1; shift || true
if git ls-remote --exit-code origin tiktok-media >/dev/null; then git clone -q --depth 1 -b tiktok-media "$R" $D/m; rm -rf $D/m/.git; else mkdir $D/m; fi
[ "$cmd" = add ] && cp "$@" $D/m/
for f in $D/m/*.mp4; do s=$(basename $f .mp4); grep -q "^$s,.*,posted," queue.csv && rm -f $f; done || true
cd $D/m; echo "Videos waiting to be posted to TikTok." > README.md; git init -q -b tiktok-media; git add -A; git -c user.name=video-bot -c user.email=bot@users.noreply.github.com commit -qm "Current videos"; git push -qf "$R" tiktok-media; ls
