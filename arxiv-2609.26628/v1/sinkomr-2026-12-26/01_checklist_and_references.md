# Checklist and reference triage

## Part A: Checklist

Techniques: high-pressure powder XRD, Raman, electrical transport, upper-critical-field analysis, diamond-cell magnetometry, DFT/DFPT. Ad hoc items written for XRD, magnetometry, transport, Hc2 and DFT. Core-card items dropped: C-CONTROLS 2 (randomization/blinding) does not apply.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind main results available? | C-AVAILABILITY | p. 26 |
| P-2 | Is analysis code or detail sufficient? | C-AVAILABILITY | Methods |
| P-3 | Do quantities carry uncertainties? | C-UNCERTAINTY | all |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY | Figs. 2, 6h, 7, 8, s2 |
| P-5 | Are calibrations described? | C-UNCERTAINTY | Methods |
| P-6 | Same values everywhere? | C-CONSISTENCY | all |
| P-7 | Are panels presented as separate measurements different data? | C-CONSISTENCY | Figs. 2, 6, 7, s7, s8 |
| P-8 | Is there a control where the effect is absent; are alternatives tested? | C-CONTROLS | Figs. 6, 7 |
| P-9 | Is each headline interpretation tested against ordinary alternatives? | C-CONTROLS | abstract claims |
| P-10 | Is evidence proportional to tier? | C-EVIDENCE | headline and tier-3 claims |
| P-11 | Do conclusions match results? | C-EVIDENCE | Conclusions |
| P-12 | Is there a second independent probe per headline claim? | C-EVIDENCE | headline claims |
| P-13 | Are values far from prior best acknowledged and compared? | C-EVIDENCE | Introduction |
| P-14 | Do numbers recompute and citations match? | C-CONSISTENCY | all |
| P-15 | Are processing steps described and raw data shown? | C-PROCESSING | Methods, Figs. 7, 8 |
| P-16 | Are sample/loading numbers and data selection disclosed; does scatter fit the noise? | C-STATISTICS | Methods, figures |
| P-17 | Are phase assignments refined and reproduced with a second medium? | ad hoc (XRD); unverified judgement | Figs. 2, s1 |
| P-18 | Are beam effects tested and EOS moduli compared at equal pressure? | ad hoc (XRD); unverified judgement | pp. 7, 13 |
| P-19 | Do indexed cells give physical volumes per formula unit? | ad hoc (XRD); unverified judgement (geometry) | Table S2 |
| P-20 | Zero resistance, field suppression and stated criterion? | ad hoc (transport); unverified judgement | Fig. 6 |
| P-21 | Are pressure drift and medium differences bounded when comparing probes? | ad hoc (transport); unverified judgement | Figs. 1, s9 |
| P-22 | Are Hc2 fit equations correct and alternatives stated? | ad hoc (Hc2); benchmark Gurevich 2003 | pp. 16-17 |
| P-23 | Are demagnetization and volume for shielding fraction appropriate at pressure? | ad hoc (magnetometry); benchmark Prozorov and Kogan 2018 | p. 24 |
| P-24 | Does the bulk argument separate networks from volume superconductivity? | ad hoc (magnetometry); benchmark Müller et al. 1987 | p. 18 |
| P-25 | Do derived angles follow from coordinates with the right tilt geometry? | ad hoc (XRD); unverified judgement (geometry) | Figs. 2, s5 |
| P-26 | Does Tc follow from λ, ωlog, μ*; is μ* sensitivity and convergence shown? | ad hoc (DFT); unverified judgement | pp. 10, 26 |
| P-27 | Is dynamical stability shown for structures used? | ad hoc (DFT); unverified judgement | pp. 9-10 |
| P-28 | Are low-temperature volumes isobaric, sampled densely, with uncertainties? | ad hoc (XRD); unverified judgement | Fig. 8 |

## Part B: Reference triage

Record checks used identifiers supplied by the reviewer (the paper prints none) and `verify_citations.py`.

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| [11] Shan et al., arXiv:2304.09011 | main comparison; prior discovery | pp. 2, 7, 8 | matches; a published version exists (doi:10.1093/nsr/nwag425) and is not cited | high |
| [4] Efthimiopoulos et al. 2025 | competing structural account; source of 20 mK and λ | pp. 2, 7, 12, 13 | matches | high |
| [5] Allen and Schulz 1993 | listed, never cited | none | matches | medium |
| [2] Chatterji et al. 2008 | digitized ambient data | pp. 2, 19, 20 | matches | medium |
| [22] Gurevich 2003 | two-band equation | p. 16 | matches | high |
| [23] Müller et al. 1987 | trapped flux implies bulk | p. 18 | matches | high |
| [24] Bud'ko et al. 2024 | trapped flux implies bulk | p. 18 | not checked against a DOI (the one tried was not in the registry); arXiv:2405.08189 has the cited title | high |
| [30] Prozorov and Kogan 2018 | demagnetization factor | p. 24 | matches | medium |
| [6] Chen et al. 2021 | XMR background | p. 2 | matches | low |
| [3] Bird et al. 2021 | NTE background | pp. 2, 19 | matches | low |
| [47] Allen and Dynes 1975 | Tc formula | p. 26 | matches | medium |

Other references are background, low priority. [1], [7]-[9], [18], [22], [26], [27] records match. [10], [13], [19], [24]: no identifier in the paper and the reviewer's trial DOIs did not resolve to them, so not checked; [12], [14]-[17], [20], [21], [25], [28], [29], [31]-[46], [48]-[51] not checked.

Citation problems seen: [7]-[10] are attached to the wrong compounds and no reference for Re3Ge7 is listed (p. 2); [5] is never cited; "Fig. 5(a)"/"Fig. 5(b)"/"Fig. 2(a,b)" are used where other figures are meant; [26,27] are cited for a diamond-edge gauge that neither title names.

Uncited work a reader would expect: the published form of [11], Shan et al., Natl Sci Rev 13, nwag425 (2026), which reports magnetization shielding fractions under pressure.
