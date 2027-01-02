# Checklist and reference triage

## Part A: Checklist

Techniques: single-crystal growth and characterisation; magnetometry and heat capacity; magnetotransport including angular MR and Hall analysis; DFT band topology. Ad hoc items are written for transport and DFT topology; the others are covered by the core cards.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data and analysis available? | C-AVAILABILITY | whole paper |
| P-2 | Do fitted and derived values carry uncertainties? | C-UNCERTAINTY | µeff, θp, Table I, Bc |
| P-3 | Are instrument calibration and contact-geometry uncertainty stated? | C-UNCERTAINTY | ρ, MR, ρxy |
| P-4 | Is there a control or a test of the ordinary alternative for each headline interpretation? | C-CONTROLS | H3, H5, H7, H8 |
| P-5 | Are processing steps (symmetrisation, tensor inversion, offsets) described? | C-PROCESSING | Figs. 2–4 |
| P-6 | Is the evidence proportionate to each conclusion, and are abstract and summary no stronger than the results? | C-EVIDENCE | abstract, Sec. V |
| P-7 | Same values and conditions everywhere? | C-CONSISTENCY | TN, Bc, angles |
| P-8 | Can derived numbers be recomputed? | C-CONSISTENCY | µeff, t, γ, Table I, σxy |
| P-9 | Do the figures show what the text says? | C-CONSISTENCY | Figs. 2, 3, 5 |
| P-10 | Is the number of crystals stated, and is it known which figure uses which? | C-STATISTICS | Sec. II A |
| P-11 | Do the transport coefficients satisfy crystal symmetry and Onsager relations for the stated geometry? | ad hoc; benchmark: Onsager reciprocity applied to the F-43m symmetry (unverified judgement, derived in the review) | Fig. 3 |
| P-12 | Does a multi-carrier model reproduce σxx as well as σxy? | ad hoc; benchmark: the Drude sum σxx = e Σ nµ/(1+µ²B²) (textbook identity, unverified judgement) | Table I |
| P-13 | Is a topological classification supported by a band order at Γ under a stated criterion or by an invariant? | ad hoc; benchmark: Chadov et al., Nat. Mater. 9, 541 (2010) | Fig. 5 |
| P-14 | Are flux inclusions excluded for flux-grown crystals? | ad hoc; benchmark: Sokolov et al., arXiv:cond-mat/0703765 (partial transition at 7.2 K from residual Pb flux) | Fig. 2a |

Dropped core items: protection against expectation (randomisation, blinding), effect-size/threshold statistics and preregistered analysis choices do not apply to this materials characterisation.

## Part B: Reference triage

Record check: the 46 references were looked up by DOI with `verify_citations.py`; 44 match. Ref. [37] is flagged only for the form of the first author's name ("P. G. D. Gennes" for de Gennes). Ref. [46] was first looked up under a DOI that was not the paper's; the paper's own link, 10.1016/j.jmmm.2017.12.009, matches title, authors, volume and pages in Crossref. No notice was seen on any record checked.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [31] GdAuPb | comparison; motivation; pressure statement | I, III B, IV | matches | high |
| [46] Saeidi & Nourbakhsh | support for pressure-driven topology change | IV | matches | high |
| [27] Chadov | theoretical basis (band inversion) | I | matches | high |
| [2] Al-Sawai | basis for t = (Z_T+Z_X)V and for RAuPb inversion | I, IV | matches | high |
| [38] TbPtBi AMR | comparison for ρ(θ) inversion | III B | matches | medium |
| [43] Liu ARPES | source of a statement on surface states | IV | matches | medium |
| [39] Kurumaji, [40] Kusakabe | alternative Hall mechanism | III B | matches | medium |
| [37] de Gennes–Friedel | mechanism of negative MR | III B | matches | medium |
| [4], [18], [24] | band structure comparison | IV | matches | medium |

Background, low priority, records match: [1], [3], [5]–[17], [19]–[23], [25], [26], [28]–[30], [32]–[36], [41], [42], [44], [45].

Incomplete or placeholder citations: none.

Relevant work not cited: R. Marazza, D. Rossi, R. Ferro, "On the ternary rare earth alloys: RAuPb compounds", J. Less-Common Met. 138, 189 (1988), doi:10.1016/0022-5088(88)90107-5. It is an earlier structural study of the RAuPb series; only its bibliographic record could be reached, so whether it includes TbAuPb is unverified.
