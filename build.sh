#!/bin/sh
set -eu
: "${TOOLS:?directory containing VeryLoad, Cloud-Dial-Studio and VeryEmulate}"
bash compiler.sh "$TOOLS/VeryLoad" "$TOOLS/cloud"
for f in quai-08 balise magnetique motel-59 ligne-de-fuite; do
  python3 assets.py "$f" "assets/$f"
  python3 construire.py "$f" "$TOOLS/Cloud-Dial-Studio" "$TOOLS/VeryEmulate" "$TOOLS/cloud" --sortie "dist/$f"
done
