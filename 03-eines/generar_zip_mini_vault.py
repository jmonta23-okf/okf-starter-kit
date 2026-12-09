#!/usr/bin/env python3
"""Genera el ZIP del mini-vault (05-exemples-minims/vault-de-3-nodes/)."""
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SRC = REPO / "05-exemples-minims" / "vault-de-3-nodes"
DST = REPO / "05-exemples-minims" / "vault-de-3-nodes.zip"

# Capçalera v0.3 que només s'injecta a l'index.md del ZIP. L'index.md de la
# carpeta font NO porta frontmatter (regla E004 de l'especificació: només
# l'index.md de l'arrel del repo el duu), però dins del ZIP autònom l'index.md
# és a l'arrel del bundle i ha de ser autodescriptiu.
INDEX_CAPCALERA = """---
okf_version: "0.3"
title: "Exemple mínim — Vault de 3 nodes"
description: "Exemple mínim d'un vault OKF amb 3 nodes (MOC, unitat didàctica i fitxa d'activitat) per provar el kit ràpidament."
license: CC-BY-SA-4.0
---
"""

def contingut_per_zip(f):
    """Retorna el contingut a escriure al ZIP per a un fitxer, o None si s'ha
    d'escriure tal qual des del disc. Per a l'index.md: injecta la capçalera
    v0.3 sobre el cos, eliminant un eventual frontmatter residual del font."""
    if f.name != "index.md":
        return None
    cos = f.read_text(encoding="utf-8")
    if cos.lstrip().startswith("---"):
        parts = cos.split("\n---\n", 1)
        if len(parts) == 2:
            cos = parts[1]
    return INDEX_CAPCALERA + cos.lstrip()

def main():
    if not SRC.is_dir():
        print(f"Error: no existeix {SRC}")
        return 1
    with zipfile.ZipFile(DST, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in sorted(SRC.iterdir()):
            if f.is_file() and not f.name.startswith("."):
                contingut = contingut_per_zip(f)
                if contingut is not None:
                    zf.writestr(f.name, contingut)
                else:
                    zf.write(f, f.name)
    print(f"ZIP creat: {DST} ({DST.stat().st_size} bytes)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())