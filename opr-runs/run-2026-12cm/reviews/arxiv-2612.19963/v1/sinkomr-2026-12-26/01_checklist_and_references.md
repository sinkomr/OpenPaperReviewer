# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: scanning Josephson tunnelling (SJTM), STM/STS setpoint spectroscopy, symmetry analysis with model calculation. Ad hoc items were written for all three. Every core card applies. Within the cards, "blinding/randomization" (C-CONTROLS 2) is dropped as not applicable to this kind of measurement.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data and analysis available in a usable form? | C-AVAILABILITY | Data availability |
| P-2 | Do reported quantities carry uncertainties, and is calibration described? | C-UNCERTAINTY | anisotropy ratio, I_max, G0 |
| P-3 | Is there a control where the effect should be absent? | C-CONTROLS | Pb(111) |
| P-4 | Is each ordinary alternative for a headline interpretation tested by measurement? | C-CONTROLS | Figs. 2–4 |
| P-5 | Are processing steps (extremum finding, maps, fits) described, and raw data shown? | C-PROCESSING | Figs. 2–4 |
| P-6 | Do conclusions match results in strength and scope; do independent lines support them? | C-EVIDENCE | abstract, Sec. V |
| P-7 | Do values agree between figures, text and captions, and do figures show what is said? | C-CONSISTENCY | Figs. 2–5 |
| P-8 | Are the numbers of crystals, tips, fields of view and sites stated? | C-STATISTICS | all |
| P-9 | Are Josephson maps normalized by the junction's normal-state resistance, or is the setpoint shown to make it uniform? | ad hoc (benchmark: Hamidian et al. 2016; Cho et al. 2019) | Figs. 2–4 |
| P-10 | Is the tip height in the calculation matched to experiment, and is the dependence on it shown? | ad hoc (benchmark: Choubey and Hirschfeld 2024, z ≈ 5 Å) | Fig. 5 |
| P-11 | Is the phase-diffusion relation (I_max ∝ I_c², constant V_p) shown to hold on the samples studied? | ad hoc (benchmark: Naaman et al. 2001) | Eq. 2, Figs. 2–4 |
| P-12 | Does the symmetry analysis use the true point group of each surface, including structural distortions? | ad hoc (benchmark: Kreisel et al. 2020; Fernandes and Millis 2013) | Sec. IV, FeSe |
| P-13 | Is theory compared with experiment in the same quantity and with matching contrast? | ad hoc (unverified judgement: logic) | Fig. 5 vs Figs. 2–4 |

## Part B: Reference triage

| Ref | Role; where cited | Record check | Notices | Priority |
|---|---|---|---|---|
| [18] Choubey, Hirschfeld 2024 | theoretical basis and benchmark for Bi2212; Secs. I, III.B | matches (doi:10.1103/PhysRevB.110.184519) | none found | high |
| [4] Kreisel et al. 2020 | FeSe pairing background and candidate states; Secs. I, V | matches (doi:10.3390/sym12091402) | none found | high (FeSe structure and nematicity) |
| [57]–[60] 2026 preprints | comparison: "similar" concurrent results; note added | matches (arXiv; year not printed in [57] style entries) | none found | medium |
| [38] Naaman et al. 2001 | basis of method (IZ regime) | matches (doi:10.1103/PhysRevLett.87.097004) | none found | medium |
| [37], [35] | IZ model; Pb two gaps | match | none found | low |
| [11], [27], [28] | prior sign-structure studies of FeSe-based systems | match | none found | low (background to the debate) |
| [47] Sprau et al. 2017 | orbital-selective pairing in FeSe | matches (doi:10.1126/science.aal1575) | none found | low |

Background, low priority, record checked and matching: [1], [2], [3], [13], [14], [16], [19], [25]. All other entries ([5]–[10], [12], [15], [17], [20]–[24], [26], [29]–[34], [36], [39]–[46], [48]–[56]) carry no identifier in the paper and were not checked.

Incomplete or placeholder citations: none seen.

Relevant work not cited (verified in Phase 4 or 7):
- Cho, Bastiaans, Chatzopoulos, Gu, Allan, Nature 571, 541 (2019): atomic-resolution Josephson STM with a Pb tip, maps normalized as (I_c R_N)². Expected because the paper says it "establish[es] atomic-scale" SJTM.
- Hamidian et al., Nature 532, 343 (2016): Josephson STM imaging on Bi2212.
- Fernandes and Millis, PRL 111, 127001 (2013): nematic order mixes s- and d-wave pairing; bears on the FeSe symmetry argument.
