# CYP11A1 Research — Vibe Coding with AI

Reconstructing the evolutionary origin of **CYP11A1** (cytochrome P450scc, cholesterol
side-chain cleavage — the first and rate-limiting step of steroid-hormone synthesis),
and identifying the amino-acid changes that may have converted an ancestral sterol
**hydroxylase** into a **side-chain-cleaving** enzyme.

This repository accompanies a class project for *Vibe Coding with AI*. The entire
computational analysis — sequence retrieval, alignment, tree inference, ancestral
sequence reconstruction, figures, and write-ups — was produced by **directing an AI
agent in natural language**, with the scientist supplying the research questions,
choices, and verification.

## Aim

Determine where vertebrate CYP11A1 sits within its enzyme family and pinpoint the few
residues most likely responsible for its side-chain-cleavage activity. The strategy was
adapted from Boverio et al., *Nature Communications* **15**:4158 (2024), which used
phylogenetics + ancestral sequence reconstruction to explain how the last enzyme of
vitamin-C biosynthesis diversified.

## Methods (summary)

1. **Data** — 66 protein sequences: 9 vertebrate CYP11A1 (elephant shark → zebrafish,
   *Xenopus*, chicken, and mammals), 2 CYP11B, the vertebrate hydroxylases
   CYP27A1/CYP27C1/CYP24A1, 50 invertebrate homologs (original BLAST hits), and a
   CYP51 outgroup (human + yeast).
2. **Align** — MAFFT L-INS-i; gappy columns trimmed → 66 × 516 alignment.
3. **Tree** — IQ-TREE 2, ModelFinder best model **LG+I+G4**; 1000 ultrafast bootstraps
   + 1000 SH-aLRT; rooted on CYP51.
4. **ASR** — marginal (empirical-Bayes) ancestral sequence reconstruction (IQ-TREE 2)
   at the CYP11 stem, plus a conserved-difference scan for candidate residues.

## Key results

- Vertebrate CYP11A1 is **monophyletic** (SH-aLRT 96 / UFBoot 96) and **sister to
  CYP11B**; together they form the steroidogenic CYP11 clade.
- That CYP11 clade is **sister with maximal support (100/100)** to the entire radiation
  of invertebrate homologs + vertebrate CYP27/CYP24 — i.e. CYP11A1's activity is a
  vertebrate innovation built on a sterol-hydroxylase scaffold.
- Four priority candidate residues distinguish CYP11A1 from the hydroxylases
  (human CYP11A1 / UniProt P05108 numbering; heme-ligand **Cys462** confirmed the
  numbering): **G326** (Gly vs Ala — parallels a known Ala/Gly gatekeeper; top lead),
  **Q461** (Gln vs Met, beside the heme cysteine), **H388** (His vs Tyr, I-helix), and
  **F205** (Phe vs Trp).

*Caveat:* deep-node reconstructions were moderate confidence (mean posterior ~0.75), so
the candidate residues are prioritized hypotheses rather than settled conclusions.

## Repository contents

```
CYP11A1_project_presentation.pptx     10-slide presentation of the project
CYP11A1_project_class_summary.pdf     2-page written summary (aim/methods/results)
DataFiles/
  CYP11A1_family_tree.html            interactive phylogenetic tree (open in a browser)
  CYP11A1_family_input_sequences.fasta   the 66 input sequences
  CYP11A1_family_alignment_trimmed.fasta MAFFT alignment (66 × 516), trimmed
  CYP11A1_family_IQTREE_report.txt    full IQ-TREE run report (model, params, tree)
  CYP11A1_ASR_ancestors.fasta         reconstructed ancestral sequences
  CYP11A1_ASR_candidate_residues.csv  candidate function-switching residues
  CYP11A1_ASR_report.pdf              1-page ancestral-reconstruction report
  CYP11A1_reaction_and_enzyme_family.pdf   background note: P450 reaction, CYP11A1
                                      mechanism, the sterol-hydroxylase family, refs
  CYP11A1_methods_explained.pdf       methods walkthrough of all four steps, with an
                                      expanded IQ-TREE 2 deep dive, commands + refs
```

Open `DataFiles/CYP11A1_family_tree.html` in any web browser to explore the tree
(toggle phylogram/cladogram, hover tips for %identity and support values).

## Tools

BLAST · UniProt · MAFFT · IQ-TREE 2 · Biopython — all executed by the AI agent.

## Next steps

- Broaden taxon sampling (more phyla; jawless fish).
- Branch-site dN/dS selection scan on the CYP11 stem.
- Map candidate residues onto an AlphaFold model of the reconstructed ancestor.
- Wet-lab test: resurrect the ancestor and swap the candidate residues.

## Reference

Boverio, A., Jamil, N., Mannucci, B., Mascotti, M. L., Fraaije, M. W. & Mattevi, A.
*Structure, mechanism, and evolution of the last step in vitamin C biosynthesis.*
Nature Communications 15, 4158 (2024). https://doi.org/10.1038/s41467-024-48410-1

---
*Student project — analyses are exploratory and intended for learning/presentation.*
