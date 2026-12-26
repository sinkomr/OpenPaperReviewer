# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: flux growth and XRD; four-probe transport on a FIB device and a bulk crystal; ac and dc susceptibility; relaxation and heat-pulse calorimetry; Hc2 analysis with a Rashba bilayer model. Ad hoc items were written for Hc2 analysis (P-13 to P-16), normal-state transport and calorimetry (P-17, P-18).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available? | C-AVAILABILITY | all |
| P-2 | Do quantities carry uncertainties? | C-UNCERTAINTY | Tc, γ, Hc2, slopes, αR/tc |
| P-3 | Are uncertainties and assumptions carried into derived quantities? | C-UNCERTAINTY | orbital limits, αR/tc |
| P-4 | Is there a phonon or non-magnetic reference? | C-CONTROLS | C/T, LaNi2As2 |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | parity, incoherence, Rashba |
| P-6 | Are processing steps (χ0, offsets, criteria) stated? | C-PROCESSING | Figs. 3, 4, S1 |
| P-7 | Is the evidence proportionate to the claim? | C-EVIDENCE | tier-3 claims |
| P-8 | Do conclusions match the results? | C-EVIDENCE | abstract, discussion |
| P-9 | Are sample identities and values consistent everywhere? | C-CONSISTENCY | samples #1–#4 |
| P-10 | Can derived numbers be recomputed? | C-CONSISTENCY | HP, Horb, B20 |
| P-11 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 2, 3, S1 |
| P-12 | Is the number of samples stated and shown? | C-STATISTICS | four crystals |
| P-13 | Is the g-factor used for the Pauli limit that of the Ce ground doublet? | ad hoc; Khim et al. 2021 [C-001] | p. 4 |
| P-14 | Is the orbital limit computed with a stated slope determination and the appropriate (dirty or clean) formula? | ad hoc; Khim et al. 2021 [C-001] | p. 3 |
| P-15 | Are Hc2 values compared across probes and criteria? | ad hoc; Khim et al. 2021 [C-001] | Fig. S3 |
| P-16 | Is disorder considered when a field-induced phase is absent? | ad hoc; Möckli and Ramires 2021 [C-004] | p. 5 |
| P-17 | Is crystal quality (residual resistivity, residual γ) reported and compared with the reference compound? | ad hoc; Semeniuk et al. 2024 [C-003] | pp. 2–3 |
| P-18 | Are Schottky/CEF contributions separated before non-Fermi-liquid behaviour is read from C/T? | ad hoc; unverified judgement | Fig. 3(b) |

No core card was dropped. Randomization and blinding do not apply to this kind of measurement.

## Part B: Reference triage

Records were checked with `scripts/verify_citations.py` using the DOIs and arXiv identifiers linked in the PDF. All records looked up agree with the reference list (first author, year, title); the lookups that first reported a mismatch came from the reviewer pairing DOIs with the wrong reference numbers and were resolved by re-pairing. No correction or retraction notice was reported.

| Ref. | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [12] Khim 2021 | sole or main basis of the CeRh2As2 comparison, model, αR/tc = 3.4 | pp. 1, 4, 5 | matches | high |
| [44] Mishra 2022 | number (CeRh2As2 anisotropy) | p. 5 | matches | high |
| [36] Semeniuk 2024 | support (pressure, Tco/Tce) | p. 5 | matches | high |
| [15] Fischer 2023 | theoretical basis (local Rashba) | pp. 1, 4 | matches | medium |
| [33] Landaeta 2022 | model for αR/tc | p. 4 | matches | medium |
| [37]–[40] | alternative mechanisms | p. 5 | matches | medium |
| [2], [24], [25] | UBe13 resistivity | p. 3 | matches | medium (paywalled [2], [24]) |
| [29], [30] | Pauli-limit modification | pp. 3–4 | matches | medium |
| [20] Luo 2012 | α-phase properties | p. 1 | matches | medium |
| [21], [22] | earlier synthesis of the β phase | p. 1 | matches | medium |

Background, low priority (records match): [1], [3]–[11], [13], [14], [16], [18], [19], [23], [26]–[28], [31], [32], [34], [35], [41]–[43], [45]–[47]. [17] is the supplement itself; [26] is a book without a linked identifier (not checked).

Placeholders: none found. The linked URLs for refs. [9], [11], [14] and the supplement's ref. [3] are malformed (an arxiv.org/abs/ prefix on a publisher URL).

Relevant work not cited: Möckli and Ramires, Phys. Rev. B 104, 134517 (2021) (arXiv:2107.09723), on impurity effects on the two phases of locally non-centrosymmetric superconductors [C-004]; it bears directly on why a second phase could be absent in a more resistive crystal.
