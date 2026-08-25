#!/usr/bin/env python3
"""
fetch_cyp11a1.py — pull genuine CYP11A1 protein sequences from UniProt, by species.
Standard library only: no `pip install` needed. Needs internet access.

    python fetch_cyp11a1.py > CYP11A1_clean.fasta

Prefers reviewed (Swiss-Prot) entries; falls back to the best-annotated TrEMBL
entry when no reviewed one exists. Progress is printed to the screen (stderr);
the FASTA goes to the file via the > redirect.

Then add your already-verified sequences (Rat = UniProt P14137, your Pygmy Chimp
A0A2R9AUS6, and the Callorhinchus outgroup AFK11632.1) to CYP11A1_clean.fasta.
"""
import sys, time
from urllib.parse import urlencode
from urllib.request import urlopen, Request

# label -> (gene symbol, NCBI taxonomy id)
TARGETS = {
    "Human":         ("CYP11A1", 9606),
    "Mouse":         ("Cyp11a1", 10090),
    "Chicken":       ("CYP11A1", 9031),   # Gallus gallus
    "Frog_Xenopus":  ("cyp11a1", 8364),   # Xenopus tropicalis
    "Zebrafish":     ("cyp11a1", 7955),   # NB: zebrafish also has cyp11a2
    # Optional (you already have good copies):
    # "Rat":         ("Cyp11a1", 10116),
    # "PygmyChimp":  ("CYP11A1", 9597),   # Pan paniscus
}

BASE = "https://rest.uniprot.org/uniprotkb/search"

def fetch(gene, taxon):
    for reviewed in ("AND reviewed:true", ""):
        q = f"gene:{gene} AND organism_id:{taxon} {reviewed}".strip()
        url = BASE + "?" + urlencode({"query": q, "format": "fasta", "size": 1})
        req = Request(url, headers={"User-Agent": "cyp11a1-fetch/1.0"})
        with urlopen(req, timeout=30) as resp:
            text = resp.read().decode("utf-8").strip()
        if text:
            return text
    return None

for label, (gene, taxon) in TARGETS.items():
    try:
        fa = fetch(gene, taxon)
    except Exception as e:
        sys.stderr.write(f"!! {label}: request failed ({e})\n")
        continue
    if not fa:
        sys.stderr.write(f"!! no hit for {label} ({gene}, taxon {taxon}) -- check manually\n")
        continue
    header = fa.splitlines()[0]
    seq = "".join(fa.splitlines()[1:])
    sys.stderr.write(f"   {label}: {header[:70]}  ({len(seq)} aa)\n")
    print(f">{label}_{gene}")
    print(seq)
    time.sleep(0.3)