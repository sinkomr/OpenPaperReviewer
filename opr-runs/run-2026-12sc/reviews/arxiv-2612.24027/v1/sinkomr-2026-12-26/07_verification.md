# Verification log

Done in a fresh context: yes
Web access: yes (one repository host, archive-ouverte.unige.ch, was blocked by the network settings)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Fischer 1978 | metadata | could not open | none | stays unverified; no negative verdict rests on it |
| C-008 | Lachal et al. 1984 | metadata | could not open | none | stays unverified; E-04 rests on the paper's own numbers |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-009, C-010, C-011 (9 sources). C-001, C-002 (abstracts, via OpenAlex and Crossref) and C-006 (abstract) were reopened in this phase, as were the quoted passages of C-003, C-004, C-005, C-010 and C-011 in the arXiv copies. C-009 was raised from metadata to abstract. The record lookup first reported year or title differences for the arXiv entries (C-003, C-004, C-010, C-011), which gave journal years or the journal title; the reference strings now state the arXiv year and title, and all 11 records match.

The arXiv listing of the paper showed no withdrawal or second version.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, E-09 | Pauli field 16.6 T | 16.55 T | 1.86 × 8.9 | yes |
| D-02 | gap-based field 17.7–20.6 T | 17.7–20.6 T | Δ/(√2 µB), Δ = 1.45, 1.69 meV | yes |
| D-03, I-1 | two-band refit 25.5–26.7 T, η 0.09–4.6 | same | reran fit2.py on the review's read points | yes |
| D-03 | single-band refit 24.7 T, slope 4.0 T/K | same | reran hc2.py; independent WHH code at zero spin term gives 24.7 T | yes |
| E-07, E-09 | single-band orbital 22.45 T; Maki 1.9–2.3 | 22.45; 1.91–2.27 | 0.693 × 8.9 × 3.64; √2 H/16.6 | yes |
| E-04 | calculations 11–53% low | 10.7–52.6% | the six ratios from p. 7 | yes |
| B-01 | uncorrected 4πχ ≈ −1.2 | −1.17 to −1.21 | 4π × 6.44 g/cm³ × 0.0144–0.0148 | yes |
| C-04 | about 0.3 meV (20%) below BCS | 0.27, 0.26 meV | BCS tanh form at T/Tc 0.68, 0.79 | yes |
| E-10 | 27.0 T at λso = 1.5 | 27.04 T | 1.33 × √1.5 × 16.6 | yes |
| E-06 | ℓ from bare DOS about 0.3 nm | 0.31 nm (0.16 nm with DOS 25.5) | ℓ = 3/(ρ e² N vF) | partly; see correction 4 |
| D-04 | curve starts ≈28.5 T | 28.7 T | pixel position in Fig. 2b at 700 dpi | no; corrected |

New in this phase: one-band WHH with spin term (α = 0.528 × slope, slope free, 90% points) gives Hc2(0) = 11.1, 19.6, 21.3, 22.6, 23.9 T for λso = 0, 1.5, 3, 6, 20, with rms 1.63, 0.57, 0.41, 0.30, 0.21 T. With the slope fixed at 3.64 T/K and λso = 0, Hc2(0) = 22.45/√(1 + 1.92²) = 10.4 T.

## 3. Quotations

All 36 claim texts were compared mechanically: 19 matched exactly and 12 as words only. The five not found (A-04, C-03, E-01, E-03, E-07) are split by figure text or contain ellipses; they and the headline claim D-03 were checked by hand against the text extraction and are verbatim where quoted.

## 4. Consistency

claims.json was built from the registry and blocks after the corrections; the synthesis table was edited to match (E-05, E-09).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| I-1 (D-03, Major) | p. 4 says the value depends on model and criterion, states that 26.7 T is the two-band 90% choice, and every value exceeds the Pauli field | yes in part | none; the abstract and conclusions carry one number as the value, from the highest criterion, with no spin term and no uncertainty, so the headline number has to be restated; spin-term fits added as evidence | — |
| I-2 (E-09, Major) | The claim is hedged ("likely", "may"); p. 8 says λso is undetermined; the measured 14 T at 4–5 K with a nearly linear Hc2(T) cannot occur with unsuppressed paramagnetic limiting at this slope, so suppression and hence mainly orbital limiting is the reasonable reading | no | verdict raised to Supported, finding removed | Fig. 2b,c (14 T at 5.13 K, slope near Tc), p. 8 (slope 3.64 T/K, spin-orbit paragraph), Conclusions ("may reduce"). With λso = 0 the slope implies Hc2(0) ≈ 10 T, below fields already measured, so the paper's data exclude the alternative the finding relied on |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-09 treated strong paramagnetic limitation as an open alternative, although the data exclude its unsuppressed form | verdict Partially Supported → Supported, severity Major → none; summary, §2, §8, §9, Appendix A updated | 03_scrutiny/group_E.md, 05_methods.md, 06_synthesis.md | E-09 | yes |
| 2 | E-05 was Unsupported, but the claim covers two compounds and the Na shift (3.4 states/eV) is not small; only the K comparison fails to discriminate, so a narrower form holds | Unsupported → Partially Supported (Minor unchanged); confidence High → Medium | group_E.md, 06_synthesis.md | E-05 | yes |
| 3 | D-04 said the GL curve starts between 28.3 and 28.7 T | it starts at 28.7 T; spread of extrapolations now quoted to 28.7 T | group_D.md, 06_synthesis.md | D-03, D-04 | no |
| 4 | E-06 said 0.15 nm cannot be reproduced | it is about reproduced with the thermodynamic DOS; inputs still unstated | group_E.md | E-06 | no |
| 5 | Ref. 30 record listed as metadata only | abstract opened; C-009 confirmed | ref_30.md, 06_synthesis.md | D-06 | no |
| 6 | I-1 did not say how large a paramagnetic reduction could be | spin-term fits added | group_D.md, 05_methods.md, 06_synthesis.md | D-03 | no |
| 7 | Ref. 32 note attributed "no spin paramagnetism" to the authors as a stated limitation | reworded as a property of the equation | ref_32.md | none | no |
| 8 | C-011 title and years in the arXiv citations did not match the records | reference strings corrected | citations.json, 06_synthesis.md | none | no |

No source is marked as an error, so no final sweep for one was needed.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (Mo6Se8 values and λso values the paper takes from Ref. 3) and C-008 (experimental bare DOS of Mo6Se8, used by the paper in E-04). No verdict of Contradicted or severity of Critical rests on them.
