#!/bin/bash
# Sauvegarde horaire de Minecraft : un dossier complet par heure, les fichiers inchanges sont partages (liens physiques).
# Restaurer : systemctl stop minecraft, puis rsync -a --delete backups/<date>/ data/, puis systemctl start minecraft.
set -euo pipefail
DATA=/srv/minecraft/data
DEST=/srv/minecraft/backups
STAMP=$(date -u +%Y%m%d-%H%M%S)
rcon() { timeout 120 podman exec minecraft rcon-cli "$@"; }

exec 9>/run/minecraft-backup.lock
flock -n 9
trap 'rcon save-on >/dev/null' EXIT
rcon save-off
rcon save-all flush | grep "Saved the game"

LAST=$(find "$DEST" -mindepth 1 -maxdepth 1 -type d -name '20*' | sort | tail -1)
rsync -a --delete --exclude=/cache --exclude=/libraries --exclude=/versions --exclude=/logs \
  ${LAST:+--link-dest="$LAST"} "$DATA/" "$DEST/.partiel/"
test -s "$DEST/.partiel/world/level.dat"
mv "$DEST/.partiel" "$DEST/$STAMP"

# Purge a 7 jours, d'apres le nom, et seulement apres une sauvegarde reussie.
LIMIT=$(date -u -d '7 days ago' +%Y%m%d-%H%M%S)
for d in "$DEST"/20*; do
  if [[ $(basename "$d") < "$LIMIT" ]]; then rm -rf -- "$d"; fi
done
