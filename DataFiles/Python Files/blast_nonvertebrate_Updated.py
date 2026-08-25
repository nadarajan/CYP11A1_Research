#!/usr/bin/env python3
"""
blast_nonvertebrate.py — find non-vertebrate homologs of the Callorhinchus CYP11A1.

Submits a remote BLASTp against NCBI 'nr', restricted to animals (Metazoa,
txid33208) but EXCLUDING vertebrates (txid7742). Run locally (needs internet).
A remote BLAST usually takes a few minutes.

    pip install biopython
    python blast_nonvertebrate.py

Why the positive base ("txid33208[ORGN] NOT ...") matters: an Entrez query that
begins with NOT evaluates to an empty set, so BLAST returns nothing. Always lead
with a positive term.

Other filters to try (swap ENTREZ below):
    "txid7742[ORGN]"                      only within vertebrates
    "txid7586[ORGN]"                      Echinodermata (sea urchins, stars)
    "txid6656[ORGN]"                      Arthropoda (insects, crustaceans)
    "txid2759[ORGN] NOT txid7742[ORGN]"   all eukaryotes except vertebrates
"""
from Bio.Blast import NCBIWWW, NCBIXML

QUERY = (
"MVIMIRYRFRLPAFGSIYGNRQSVACPENKNAFIIHRNNSATSKIYVSSSNNALKSYDTLPGEWKSKWSTLYKILKKNDFKN"
"LHKIMVNKFDMYGPIFREQIGHYGSVNIIKPEDAATLFKAEGMFPRRLSVLPWLDYREHRKQKCGVLLQNGEEWRKTRMVLNK"
"EVIAPNIIHKFVPFINDVVLDFVSMLHKRIKENSKDEWTFEPMNDLFKFSLESICHVLYGERLGLLEDSQKTACQQYIDSITL"
"MFRTTTPMLYIPPRLLKLINSKIWVDHVDAWDVIFAHANICIEKIRQQYNLGLINEKEYSGVLANLLIKEKLPIDNLKSSIVE"
"LMAGGVDTTSITLLWTMYELARNPNLQEKLRNEILAAEQETHGDLFKTLQFVPLVKATLKETLRLYPVAVSLQRYITEDIVLQ"
"NYVIPTGTLVQVGLYAMGRNAEIFTNPEQYIPERWLKTETNYFKNLGFGFGSRQCIGRRIAETEMQLFLIQMLKNFNIETSGL"
"PKLNTNFDLILVPEIPINLTLKIIN")

ENTREZ = "txid33208[ORGN] NOT txid7742[ORGN]"   # Metazoa, excluding vertebrates

print("Submitting BLASTp to NCBI (Metazoa, excluding vertebrates)...")
print("This can take a few minutes -- leave it running.\n")

handle = NCBIWWW.qblast(
    program="blastp",
    database="nr",
    sequence=QUERY,
    entrez_query=ENTREZ,
    hitlist_size=50,
)
record = NCBIXML.read(handle)

n = len(record.alignments)
if n == 0:
    print("No hits returned. Check your internet connection, or try one of the")
    print("alternative ENTREZ filters listed at the top of this script.")
else:
    print(f"{n} hits\n")
    print(f"{'organism / description':60s} {'%id':>6s} {'e-value':>10s}  accession")
    print("-" * 95)
    for aln in record.alignments:
        hsp = aln.hsps[0]
        pid = 100.0 * hsp.identities / hsp.align_length
        title = aln.hit_def.split(">")[0][:58]
        print(f"{title:60s} {pid:6.1f} {hsp.expect:10.1e}  {aln.accession}")