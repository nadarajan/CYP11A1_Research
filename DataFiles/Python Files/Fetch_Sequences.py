#!/usr/bin/env python3
"""
fetch_cyp11a1.py — pull genuine CYP11A1 protein sequences from UniProt, by species.

Run this on your own machine (it needs internet access to rest.uniprot.org).
It prefers reviewed (Swiss-Prot) entries and falls back to the best-annotated
TrEMBL entry when no reviewed one exists.

    pip install requests
    python fetch_cyp11a1.py > CYP11A1_clean.fasta

Then add your already-verified sequences (Rat = UniProt P14137, your Pygmy Chimp
A0A2R9AUS6, and the Callorhinchus outgroup AFK11632.1) to CYP11A1_clean.fasta.
"""
import sys, time, requests

# label -> (gene symbol, NCBI taxonomy id)
TARGETS = {
    "Human":         ("CYP11A1", 9606),
    "Mouse":         ("Cyp11a1", 10090),
    "Chicken":       ("CYP11A1", 9031),   # Gallus gallus
    "Frog_Xenopus":  ("cyp11a1", 8364),   # Xenopus tropicalis
    "Zebrafish":     ("cyp11a1", 7955),   # see note below about cyp11a2
    # Optional (you already have good copies of these):
    # "Rat":         ("Cyp11a1", 10116),
    # "PygmyChimp":  ("CYP11A1", 9597),   # Pan paniscus
}

BASE = "https://rest.uniprot.org/uniprotkb/search"

def fetch(gene, taxon):
    for reviewed in ("AND reviewed:true", ""):
        q = f"gene:{gene} AND organism_id:{taxon} {reviewed}".strip()
        r = requests.get(BASE, params={"query": q, "format": "fasta", "size": 1}, timeout=30)
        r.raise_for_status()
        if r.text.strip():
            return r.text.strip()
    return None

for label, (gene, taxon) in TARGETS.items():
    fa = fetch(gene, taxon)
    if not fa:
        sys.stderr.write(f"!! no hit for {label} ({gene}, taxon {taxon}) — check manually\n")
        continue
    header = fa.splitlines()[0]
    seq = "".join(fa.splitlines()[1:])
    sys.stderr.write(f"   {label}: {header[:70]}  ({len(seq)} aa)\n")
    print(f">{label}_{gene}")
    print(seq)
    time.sleep(0.3)