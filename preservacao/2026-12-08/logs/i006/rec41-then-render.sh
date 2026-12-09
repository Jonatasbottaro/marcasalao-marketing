#!/bin/sh
# Espera o loop anterior liberar o ArchivesGuard e entao roda a banda --render completa.
L="C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/i006"
while ! grep -aq '^### fim' "$L/rec41-tests.log" 2>/dev/null; do
  sleep 15
done
echo "guarda_livre=$(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$L/rec41-chain.log"
sh "$L/rec41-render.sh"
echo "render_exitado=$?" >> "$L/rec41-chain.log"
