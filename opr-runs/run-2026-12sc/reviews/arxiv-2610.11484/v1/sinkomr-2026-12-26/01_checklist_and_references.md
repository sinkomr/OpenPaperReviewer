# Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: STS with tip-height tuning; normal-state QPI; Bogoliubov QPI; temperature and field controls; DFT. Ad hoc items were written for STS/tip tuning, QPI/BQPI and DFT.

| Id | Question | Source | Applies at |
|---|---|---|---|
| P-1 | Are data, code and supplement available? | C-AVAILABILITY | p. 11 |
| P-2 | Are uncertainties given and carried into derived values? | C-UNCERTAINTY | Figs. 2-5 |
| P-3 | Is there a comparison where the effect should be absent, and are alternatives tested? | C-CONTROLS | Secs. 2.1, 3 |
| P-4 | Is each processing step described, and do features survive other choices? | C-PROCESSING | Figs. 1-4 |
| P-5 | Is the evidence proportionate to tier-3 claims, with independent lines? | C-EVIDENCE | Abstract, Sec. 4 |
| P-6 | Do text, figures, captions and supplement agree? | C-CONSISTENCY | all |
| P-7 | Are sample numbers, replication and data scatter stated and plausible? | C-STATISTICS | Figs. 2-5, S8, S12 |
| P-8 | Are BQPI points extracted from the maps by a stated peak-finding rule, at the energies measured, within momentum limits set by kF? | ad hoc (benchmark: Allan et al. 2012, C-009) | Figs. 3, 4, S12 |
| P-9 | Is the QPI response to field or temperature quantified against an independent expectation? | ad hoc (benchmark: Fan et al. 2015, C-004; Wang et al. 2012, C-003) | Fig. 4 |
| P-10 | Is the tip perturbation calibrated (distance, reversibility, set-point effects)? | ad hoc (benchmark: unverified judgement) | Figs. 1, S16, S17 |
| P-11 | Is hybridization shown by an avoided crossing or orbital-resolved dispersion? | ad hoc (benchmark: unverified judgement) | Secs. 2.1, 2.2 |
| P-12 | Does the calculation model the measured system (monolayer on STO, stated renormalization)? | ad hoc (benchmark: unverified judgement) | Sec. 5.3, Figs. S13-S15 |

No core card was dropped. No user concerns.

## Part B: Reference triage

| Ref | Role | Where | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [26] Jia et al., PNAS 2026 | Prior result; basis of lattice-expansion premise | Secs. 1, 2.1 | matches | none seen | high |
| [21] Zhang et al., PRL 2016 | Comparison benchmark; gap form, Eq. (1) | Secs. 2.3, 4 | matches | none seen | high |
| [13] Wang et al., CPL 2012 | Background; used by the review for the field response | Sec. 1 | matches | none seen | medium |
| [31] Fan et al., Nat. Phys. 2015 | Listed, not cited; prior QPI in the same system | reference list | matches | none seen | medium |
| [23] Tan et al., PRB 2016 | One of several supports for dz2 lattice sensitivity | Secs. 1, 2.1 | matches | none seen | medium |
| [24] Guterding et al., PRB 2017 | One of several supports for lattice sensitivity | Secs. 1, 2.1 | matches | none seen | low |
| [36] Allan et al., Science 2012 | Basis of BQPI method | Sec. 2.3 | matches | none seen | medium |
| [27] Peng et al., PRL 2014 | Strained-film gap anisotropy | Secs. 1, 2.3 | matches | none seen | low |
| [29] Yi et al., Nat. Commun. 2015 | Band structure, orbital selectivity | Secs. 2.1, 2.3 | matches | none seen | low |
| [22] Liu et al., Nat. Commun. 2021 | ARPES comparison | Sec. 2.1 | matches | none seen | low |
| Supp. [1] Peng et al., Nat. Commun. 2014 | Source of the 50 meV dz2 number (Note I) | Supp. Note I | matches (title and identifier found by index lookup) | none seen | high |

Background, low priority, record and notices not checked (no DOI or arXiv identifier in the list): [1]-[12], [14]-[20], [25], [28], [30], [32]-[35], [37]-[43]. A DOI lookup tried for [28] returned no record; the DOI was supplied by the reviewer, not the paper, so this is not counted against the reference.

Incomplete citations: none as placeholders. [30] and [31] are listed but not cited in the text. Several entries have stray periods inside titles.

Relevant work not cited: pairing on bands away from the Fermi level, which the paper's framing concerns: Miao et al. (C-007) and Linscheid et al. (C-008). The second is cited by the paper's own predecessor [26].
