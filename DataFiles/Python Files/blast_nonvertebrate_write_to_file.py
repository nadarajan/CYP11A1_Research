#!/usr/bin/env python3
"""
blast_nonvertebrate.py — find non-vertebrate homologs of the Callorhinchus CYP11A1.

Submits a remote BLASTp against NCBI 'nr', restricted to animals (Metazoa,
txid33208) but EXCLUDING vertebrates (txid7742), and writes the hit table to a
text file. Run locally (needs internet). A remote BLAST usually takes a few
minutes.

    pip install biopython
    python blast_nonvertebrate.py

The results go to OUTFILE (default: blast_nonvertebrate_hits.txt) in the same
folder. Only short progress messages appear on the terminal.

Why the positive base ("txid33208[ORGN] NOT ...") matters: an Entrez query that
begins with NOT evaluates to an empty set, so BLAST returns nothing. Always lead
with a positive term.

Other filters to try (swap ENTREZ below):
    "txid7742[ORGN]"                      only within vertebrates
    "txid7586[ORGN]"                      Echinodermata (sea urchins, stars)
    "txid6656[ORGN]"                      Arthropoda (insects, crustaceans)
    "txid2759[ORGN] NOT txid7742[ORGN]"   all eukaryotes except vertebrates
"""
from datetime import datetime
from Bio.Blast import NCBIWWW, NCBIXML

QUERY = (
"MVIMIRYRFRLPAFGSIYGNRQSVACPENKNAFIIHRNNSATSKIYVSSSNNALKSYDTLPGEWKSKWSTLYKILKKNDFKN"
"LHKIMVNKFDMYGPIFREQIGHYGSVNIIKPEDAATLFKAEGMFPRRLSVLPWLDYREHRKQKCGVLLQNGEEWRKTRMVLNK"
"EVIAPNIIHKFVPFINDVVLDFVSMLHKRIKENSKDEWTFEPMNDLFKFSLESICHVLYGERLGLLEDSQKTACQQYIDSITL"
"MFRTTTPMLYIPPRLLKLINSKIWVDHVDAWDVIFAHANICIEKIRQQYNLGLINEKEYSGVLANLLIKEKLPIDNLKSSIVE"
"LMAGGVDTTSITLLWTMYELARNPNLQEKLRNEILAAEQETHGDLFKTLQFVPLVKATLKETLRLYPVAVSLQRYITEDIVLQ"
"NYVIPTGTLVQVGLYAMGRNAEIFTNPEQYIPERWLKTETNYFKNLGFGFGSRQCIGRRIAETEMQLFLIQMLKNFNIETSGL"
"PKLNTNFDLILVPEIPINLTLKIIN")

ENTREZ  = "txid33208[ORGN] NOT txid7742[ORGN]"   # Metazoa, excluding vertebrates
OUTFILE = "blast_nonvertebrate_hits.txt"

print("Submitting BLASTp to NCBI (Metazoa, excluding vertebrates)...")
print("This can take a few minutes -- leave it running.")

handle = NCBIWWW.qblast(
    program="blastp",
    database="nr",
    sequence=QUERY,
    entrez_query=ENTREZ,
    hitlist_size=50,
)
record = NCBIXML.read(handle)

with open(OUTFILE, "w", encoding="utf-8") as out:
    out.write("BLASTp of Callorhinchus milii CYP11A1 (AFK11632.1)\n")
    out.write(f"Database: nr    Filter: {ENTREZ}\n")
    out.write(f"Run: {datetime.now():%Y-%m-%d %H:%M}\n")
    out.write(f"Query length: {len(QUERY)} aa\n\n")

    n = len(record.alignments)
    if n == 0:
        out.write("No hits returned. Check your connection, or try an alternative\n")
        out.write("ENTREZ filter from the top of the script.\n")
    else:
        out.write(f"{n} hits\n\n")
        out.write(f"{'organism / description':60s} {'%id':>6s} {'e-value':>10s}  accession\n")
        out.write("-" * 95 + "\n")
        for aln in record.alignments:
            hsp = aln.hsps[0]
            pid = 100.0 * hsp.identities / hsp.align_length
            title = aln.hit_def.split(">")[0][:58]
            out.write(f"{title:60s} {pid:6.1f} {hsp.expect:10.1e}  {aln.accession}\n")

print(f"Done. Wrote {len(record.alignments)} hits to {OUTFILE}")