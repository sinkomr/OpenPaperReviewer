# Checklist and reference triage

## Part A: Checklist

Techniques: thermal (second-harmonic) transport under an on-chip heater; four-probe resistance; PLD film growth; van der Waals transfer. Ad hoc items are written for the first two.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available in a usable form? | C-AVAILABILITY | p. 16 |
| P-2 | Do measured values carry uncertainties and calibration? | C-UNCERTAINTY | Figs. 2–4 |
| P-3 | Do controls isolate the magnetic layer as the cause? | C-CONTROLS | Fig. 2D–F |
| P-4 | Is every processing step stated? | C-PROCESSING | Figs. 2–4 |
| P-5 | Is the evidence in proportion to the claim? | C-EVIDENCE | Abstract, Discussion |
| P-6 | Do text, figures and definitions agree? | C-CONSISTENCY | Results |
| P-7 | How many devices, and how reproducible? | C-STATISTICS | p. 5 |
| P-8 | Is the sample temperature and ∇T calibrated, and the self-heating comparable between devices? (benchmark: Behnia & Aubin review, ref. 30; unverified judgement) | ad hoc | Methods, Fig. 2 |
| P-9 | Is the absolute sign of the Nernst voltage fixed (lead polarity, lock-in phase, field direction), and checked against a known reference? (unverified judgement) | ad hoc | Fig. 2 |
| P-10 | Is a ∇T-reversal or other symmetry test used to separate spin-driven from thermal vortex motion? (benchmark: Adachi et al., ref. 21, Sec. V) | ad hoc | p. 8 |
| P-11 | Are quasiparticle spin-current contributions below Tc controlled, e.g. with a spin-blocking spacer? (benchmark: Umeda et al., ref. 51; Jeon et al., ref. 52) | ad hoc | p. 7 |
| P-12 | Are Tc and H_c2 extracted with one definition that the figures follow? (unverified judgement) | ad hoc | Fig. 3 |

No core card was dropped.

## Part B: Reference triage

Record checks were run with `verify_citations.py` on all 55 entries. All resolve and match on first author and title. Ref. 15 is cited with the issue year 2024 against a 2023 online record. Ref. 41 carries a published correction (doi:10.1038/s41467-023-43051-2; its text could not be read). No retraction or expression of concern was found.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 46 (Sharma 2023) | background (cited for the anomalous Nernst effect); nearest prior work | p. 4 | matches | none | high |
| 21 (Adachi 2024) | theoretical basis; prediction compared with | p. 2, 7, 8 | matches | none | high |
| 19 (Kim 2018) | theoretical basis (spin-vorticity transmutation) | p. 2, 3, 7 | matches | none | high |
| 20 (Taira 2021) | theoretical basis (inverse vortex spin Hall) | p. 2, 3, 7 | matches | none | high |
| 22 (Vargunin 2019) | theoretical basis; large spin Hall angle | p. 2, 7 | matches | none | medium |
| 36 (Xi 2016) | sole support for Tc-thickness explanation | p. 4, 5 | matches | none | medium |
| 49 (Bel 2003) | basis of the quasiparticle discussion | p. 7 | matches | none | medium |
| 51 (Umeda 2018) | comparison | p. 7, 8 | matches | none | high |
| 52 (Jeon 2020) | comparison | p. 7, 8 | matches | none | medium |
| 53 (Nádvorník 2022) | source of a number (spin diffusion length) | p. 8 | matches | none | medium |

Background, low priority, records match: 1–18, 23–35, 37–45, 47, 48, 50, 54, 55. Ref. 41 carries the correction noted above.

Other points:
- No placeholder citations. Ref. 55 is in the list but not cited in the text. Ref. 49 is printed as "R. Bel, K. Behnia, H. Berger, H.".
- Supplementary Note 4 is never referred to.
