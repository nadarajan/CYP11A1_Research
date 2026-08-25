#!/usr/bin/env python3
"""
plot_tree.py — quick static rendering of the IQ-TREE result.

    pip install biopython matplotlib
    python plot_tree.py cyp11a1_run/cyp11a1.treefile [outgroup_label]

If an outgroup label is given it roots there; otherwise it uses midpoint rooting
so the figure is readable even for an unrooted ML tree.
For publication figures, prefer FigTree or iTOL (https://itol.embl.de).
"""
import sys
from Bio import Phylo
import matplotlib.pyplot as plt

tree_path = sys.argv[1] if len(sys.argv) > 1 else "cyp11a1_run/cyp11a1.treefile"
outgroup  = sys.argv[2] if len(sys.argv) > 2 else None

tree = Phylo.read(tree_path, "newick")

if outgroup:
    tree.root_with_outgroup(outgroup)
else:
    tree.root_at_midpoint()

tree.ladderize()  # tidy branching order

fig, ax = plt.subplots(figsize=(9, 6))
Phylo.draw(tree, do_show=False, axes=ax,
           branch_labels=lambda c: c.confidence if c.confidence else "")
ax.set_title("CYP11A1 maximum-likelihood tree")
plt.tight_layout()
out = tree_path.rsplit(".", 1)[0] + ".png"
plt.savefig(out, dpi=200)
print(f"Wrote {out}")