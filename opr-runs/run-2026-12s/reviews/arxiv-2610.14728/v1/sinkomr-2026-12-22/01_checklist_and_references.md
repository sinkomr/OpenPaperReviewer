# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: CVD growth; AFM; TEM; dc V-I (BKT); ac first- and second-harmonic magnetotransport. Ad hoc items are written for second-harmonic transport, the technique behind the headline.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data, code and supplement available? | C-AVAILABILITY | p. 13, [36] |
| P-2 | Do headline quantities carry uncertainties, carried into γ? | C-UNCERTAINTY | Figs. 2-4 |
| P-3 | Is there a control where the effect should be absent, matched in geometry and current? | C-CONTROLS | Figs. 1f, 2f |
| P-4 | Are ordinary alternatives tested by measurement? | C-CONTROLS | all transport |
| P-5 | Is every processing step (antisymmetrization, peak picking, γ) described, with raw data? | C-PROCESSING | Figs. 2-4 |
| P-6 | Is the evidence proportional to each claim, with independent lines? | C-EVIDENCE | abstract, conclusions |
| P-7 | Do samples, values and signs agree between figures and text? | C-CONSISTENCY | Figs. 1g, 2, 4 |
| P-8 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3b, 3c, 4f |
| P-9 | Is the number of devices stated and adequate? | C-STATISTICS | all |
| P-10 | Is the 2ω signal shown to be odd in B without forced antisymmetrization, with the lock-in phase given and frequency independence checked? | ad hoc; benchmark C-009, unverified judgement for phase and frequency | p. 13 |
| P-11 | Are Joule-heating thermoelectric and Nernst signals excluded (contacts, temperature dependence, behaviour above Tc)? | ad hoc, benchmark C-009 (Terashima et al.) | Figs. 1g, 2, 4 |
| P-12 | Are edge-barrier vortex ratchets (no bulk polarity needed) excluded? | ad hoc, benchmark C-008 (Hou et al.) | Figs. 2, 3 |
| P-13 | Is the observed current/field geometry allowed by the proposed symmetry? | ad hoc, benchmark C-013 (Tokura and Nagaosa) | Figs. 1g, 2d,e |

No core card is dropped; the image-duplication part of consistency raised nothing.

## Part B: Reference triage

None of the printed references carries a DOI or arXiv identifier, so `verify_citations.py` was run only on the review's own citations (Phase 7). Records below were checked by Crossref or arXiv lookup where stated.

| Ref | Role | Where | Record check | Priority |
|---|---|---|---|---|
| [39] Itahashi, SrTiO3 | basis of Eq. (2); comparison for Bz coupling | pp. 9, 11 | matches | high |
| [40] Yasuda, TI/SC | comparison for Bz coupling | p. 9 | matches (paper read at publisher) | high |
| [11] Zhang, NbSe2 antenna | comparison for Bz coupling | pp. 3, 9 | matches | high |
| [41] Itahashi, MoS2 ratchet | paraconductivity and pinning mechanism | pp. 9, 10 | matches (arXiv 1904.00611) | high |
| [8] Hoshino | theory of paraconductivity | p. 11 | matches (arXiv 1805.05735) | medium |
| [37] Yokouchi; [38] Guo | angular rule for chiral and polar systems | p. 7 | matches | medium |
| [33] Li, FTS junctions | growth platform | p. 4 | matches (arXiv 2410.12624) | medium |
| [32] Hu, CVD FTS | growth and composition | p. 4 | matches | medium |
| [43] Wang, nanostrips | pinning gives zero resistance | p. 10 | matches (arXiv 1802.05673) | low |
| [9] Wakatsuki | Eq. (1) | p. 3 | mismatch: cited as Sci. Adv. 3, 054510; Crossref gives 3, e1602390 | medium |
| [13], [42], [44], [45] | mechanism background | pp. 4, 10 | not checked | medium/low, not read |
| [36] | supplement | p. 6 | placeholder "[URL]" | not available |

Other references ([1-7], [10], [12], [14-31], [34], [35]) are background, low priority; records not checked except [1], which matches (C-013).

Incomplete citation: [36].

Relevant work not cited: Hou et al., Phys. Rev. Lett. 131, 027001 (vortex edge/surface barriers give nonreciprocity without bulk polarity) [C-008]; Terashima et al., arXiv:2502.08928 (thermoelectric second harmonic in FeSe) [C-009].
