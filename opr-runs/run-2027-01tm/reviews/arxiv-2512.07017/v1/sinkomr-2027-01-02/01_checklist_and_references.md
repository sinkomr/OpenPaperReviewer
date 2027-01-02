# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: (i) low-temperature second-harmonic lock-in transport in a gated magnetic TI Hall bar; (ii) symmetry analysis of a multi-terminal second-order conductance network; (iii) nonlinear Landauer–Büttiker tight-binding simulation. Ad hoc items are written for (i)–(iii).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, raw as well as processed? | C-AVAILABILITY, C-PROCESSING 2 | Zenodo record |
| P-2 | Is code available or the analysis reproducible (γ, decomposition, simulation)? | C-AVAILABILITY 2 | p. 7, Methods |
| P-3 | Do quoted quantities carry uncertainties, and are they propagated into γ? | C-UNCERTAINTY 1–2 | p. 5–8 |
| P-4 | Is calibration or the measurement circuit described? | C-UNCERTAINTY 3 | Methods |
| P-5 | Is there a control in which the effect should be absent, shown absent? | C-CONTROLS 1 | ED 3–6 |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | p. 6–9 |
| P-7 | Is every processing step described (parity symmetrization) and is the result robust to it? | C-PROCESSING 1, 3 | p. 14 |
| P-8 | Is the evidence proportionate to the tier-3 claims, with more than one independent line? | C-EVIDENCE 1–2 | abstract |
| P-9 | Are conclusions stated no more strongly than results? | C-EVIDENCE 3 | abstract, conclusion |
| P-10 | Do any values lie far beyond established values without comment? | C-EVIDENCE 4 | γ |
| P-11 | Are the same samples and values given everywhere, and can derived numbers be recomputed? | C-CONSISTENCY 1–2 | p. 7, Figs. 2, 3 |
| P-12 | Do figures show what the text says, and separate measurements show separate data? | C-CONSISTENCY 3–4 | Figs. |
| P-13 | Number of devices per result, how shown data were chosen | C-STATISTICS 1, 3 | S1–S4 |
| P-14 | Does the scatter fit the measurement? | C-STATISTICS 4 | Figs. 1–3 |
| P-15 | Is the 2ω signal quadratic in current and frequency independent under the conditions of the main data? | ad hoc; Kang et al., Nat. Mater. 18, 324 (2019) [ref. 22 of the paper] | 25 mK, 2 μA |
| P-16 | Are thermoelectric second harmonics (Joule heating with Nernst/Seebeck) and electron heating excluded? | ad hoc; Wang et al., Nature 621, 487 (2023), preprint arXiv:2306.09285 SI [ref. 28] | 2ω data |
| P-17 | Is capacitive coupling to the gate excluded (grounding, frequency, contact configuration)? | ad hoc; refs. 46, 47 of the paper | 2ω data |
| P-18 | Does the theory's symmetry argument allow or forbid each observed component? | ad hoc; Christen & Büttiker (1996) [ref. 40] | p. 10–11 |
| P-19 | Do simulation parameters and regime correspond to the device? | ad hoc; unverified judgement | p. 16, Fig. 4 |

All core cards apply; no item was dropped. C-CONTROLS 2 (blinding, randomization) is not relevant to gate and field sweeps and was not listed.

## Part B: Reference triage

Record check: 66 references checked against Crossref, DataCite and arXiv with `verify_citations.py` (2027-01-02). 63 match; refs. 41 (book chapter) and 56 (1885 book) carry no identifier and were not checked; ref. 66 (Zenodo) is absent from Crossref but resolves in Zenodo. Ref. 26 carries a published correction (doi:10.1038/s41535-022-00517-8); it is background.

| Ref. | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 28 Wang et al. 2023 | comparison for γ; sign-reversal analogue; thermal exclusions standard | p. 7, 8 | matches | high |
| 33 Yasuda et al. 2020 | chiral-edge plateau; prior boundary–bulk nonreciprocity | p. 2, 6 | matches | high |
| 34 Zhang Z. et al. 2022 | prior boundary-mode nonreciprocity | p. 2, 6 | matches | high |
| 40 Christen & Büttiker 1996 | theoretical basis | p. 3, 11, 17 | matches | high |
| 43 Li et al. 2024 | spike analogue; needs bulk carriers; comparison | p. 6–8 | matches | high |
| 46 Iwakiri et al. 2023 | gate-oscillation exclusion | p. 6 | matches | high |
| 47 Xu et al. 2024 | gate-oscillation exclusion | p. 6 | matches | high |
| 48 He et al. 2019 | γ comparison (WTe2) | p. 7 | matches | high |
| 42 Tokura & Nagaosa 2018 | definition of nonreciprocal response and γ | p. 5, 7 | matches | medium |
| 49, 50 Avci et al. | γ comparison, metallic bilayers | p. 7 | matches | medium |
| 27, 29 Gao et al. | MnBi2Te4 nonlinear responses | p. 2, 6 | matches | medium |
| 7 Gu et al. | in-band boundary states | p. 9, 12 | matches | medium |
| 22, 23 | Berry-curvature-dipole contrast | p. 9 | matches | low |

Background, low priority, records checked: refs. 1–6, 8–21, 24–26, 30–32, 35–39, 41, 44, 45, 51–66 (only ref. 26 carries a notice).

No placeholder citations were found. Relevant work not cited: none named with enough confidence to require.
