#!/usr/bin/env python3
"""
blast_nonvertebrate.py — find non-vertebrate homologs of the Callorhinchus CYP11A1.

Submits a remote BLASTp against NCBI 'nr', restricted to organisms OUTSIDE
Vertebrata (txid7742), so invertebrate-deuterostome and other homologs surface
directly. Run on your own machine (needs internet). A remote BLAST typically
takes a few minutes.

    pip install biopython
    python blast_nonvertebrate.py

Tip: to instead see how deep the homology goes in a specific group, swap the
entrez_query, e.g.  "txid7586[ORGN]"  (Echinodermata) or "txid6656[ORGN]"
(Arthropoda), or  "txid7742[ORGN]"  to look only WITHIN vertebrates.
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

print("Submitting BLASTp to NCBI (excluding Vertebrata)... this can take a few minutes.")
handle = NCBIWWW.qblast(
    program="blastp",
    database="nr",
    sequence=QUERY,
    entrez_query="NOT txid7742[ORGN]",   # exclude all vertebrates
    hitlist_size=30,
)
record = NCBIXML.read(handle)

print(f"\n{'organism / description':60s} {'%id':>6s} {'e-value':>10s}  accession")
print("-" * 95)
for aln in record.alignments:
    hsp = aln.hsps[0]
    pid = 100.0 * hsp.identities / hsp.align_length
    title = aln.hit_def.split(">")[0][:58]
    acc = aln.accession
    print(f"{title:60s} {pid:6.1f} {hsp.expect:10.1e}  {acc}")