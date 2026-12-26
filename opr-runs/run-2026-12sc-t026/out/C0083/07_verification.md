# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Chen et al. 2022 | metadata | could not open | — | keep, marked unverified; used only as a checklist benchmark, no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources). `verify_citations.py`: 6 of 6 records match; arXiv:1905.01221 resolves to Venditti et al. The quotations of C-001, C-004 and C-005 matched the source text mechanically; those of C-002 and C-003 were matched after rejoining columns and ligatures. All five were read as preprints, as the citations table says.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03, I-1 | 6.5×10⁹ A/m² | 6.5×10⁹ | 650 µA / (10 µm × 10 nm) | yes |
| C-03, I-1 | rms 17 µA vs 45 µA (2 K); 23–28 µA (4–8 K); corner 47° | 16.5, 45.0; 22.7–28.3; 47.4° | reran the digitised-point script | yes |
| C-03 | overshoot 920 vs 820 µA | 919 vs 821 | 650/cos 45° | yes |
| C-08, I-1 | stiffness 1.32, Ic 1.15 | 1.32, 1.148 | 9.1/6.9; square root | yes |
| C-06, I-4 | jd 0.4 and 5 MA/cm² | 0.36, 5.1 | Φ0/(3√3 π μ0 λ² ξ), ξ = 4 nm, λ from Js = ħ²t/(4μ0e²λ²) | yes |
| C-05, I-4 | 0.78, 0.86, 0.92; 0.90; 0.35, 0.04; data 0.91 | 0.782, 0.859, 0.918; 0.899; 0.354, 0.044; 0.907 | reran the script | yes |
| E-04, I-5 | r = 0.49–0.52 | 0.49–0.52 | reran the script | yes |
| F-03, I-6 | Js(0) = 16–32 K | 16.2–32.5 K | 20 K / (0.098 or 0.049) / 4π | yes |
| B-04 | ratio about 11–22 | 11.0–22.3 | 100/9.1, 154/6.9 | yes |
| C-07 | η4 share 0.61 (amplitude), 0.71 (power) | 0.61, 0.71 | 61/(61+39); 61²/(61²+39²) | yes |
| B-05, I-2 | TBKT "near the 10–20 % criteria" | 15 % at 0°, 5 % at 90° | v1 ED Fig. 6e at 450 dpi: 10/5 % criteria 13.7/12.7 K at 0°, 11.8/10.8 K at 90° | no, corrected |

Figure readings checked: v1 ED Fig. 6e (onset about 19.5–20 K) and ED Fig. 8f against ED Fig. 7i (the disagreement stands).

## 3. Quotations

All 39 claim texts were matched against a plain-text extraction: 38 exact. C-07 was not matched because of a line-break hyphen ("twofold-/dominated") and is verbatim on p. 4. The short quotations in the Critical and Major blocks were checked by eye.

## 4. Consistency

`build_claims.py` found no difference in verdict, severity or confidence between blocks and `claims.json`, which was rebuilt. The synthesis table agrees.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 (Critical) | Voltage is read on separate contacts, so a lead going normal is invisible; the normal-state-like branch shows the measured region switches; Ic(T) follows GL; sample 2 is also fourfold | no | wording narrowed to the lead mouths or a spreading hot spot; reply answered; verdict and severity kept, since no current map, magnitude or usable temperature test exists | — |
| F-01 (Critical) | Low and high current show different patterns on one device | yes | none; no pairing statement follows without C-03 | — |
| E-05 (Critical) | Three temperature scales follow A1 while Ic does not | yes (Fig. 3e onset; C-003) | none | — |
| A-02 | Vector superposition holds; linear fits are good (v1 ED Fig. 3a) | yes, for linear response | none | — |
| B-03 | α = 3 is the standard criterion and TAFF agrees | yes | none | — |
| B-05 | The quantity is defined as a transport boundary (v1 Methods 4) | yes; the Fig. 4b caption calls it a stiffness | criterion values corrected | — |
| B-06 | ΔR/R0 rises far above its normal-state value (v1 ED Fig. 3b) | yes (percolation) | none | — |
| C-05, C-06 | Fits for all angles are in Fig. S5 | yes; not supplied, and four temperatures to 8 K cannot test the law | none | — |
| C-08 | The paper says only "pairing-amplitude-related" | yes | none | — |
| D-04 | Onset is nearly isotropic and anisotropy grows with stricter criteria | yes | none | — |
| E-04 | "Analogous" means linear anticorrelation, which is absent | partly | answered; summary softened; Major kept because the twofold part of Ic shares the axis and the selectivity must be narrowed | — |
| F-03 | TF follows from the v1 route 4 | yes; no Js(0) is given | none | — |
| F-04, F-05 | Hedged interpretation | yes; they are stated as what the data imply | none | — |

No verdict or severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The lead-limit argument and C-04 treated switching of a current lead as visible in the four-terminal voltage | Restated as a limit at the lead mouths or a hot spot spreading from a lead; the paper's replies added and answered | group_C, group_F, 06_synthesis, claims.json | C-03, C-04, C-06, F-01 | no |
| 2 | TBKT said to sit near the 10–20 % criteria at both angles | About 15 % (0°) and 5 % (90°) | group_B, 06_synthesis | B-05 | no |
| 3 | Fig. 2f caption's "reciprocal" listed as an error; it is the correct name for the polarity-even part | Removed | 06_synthesis | — | no |
| 4 | Fig. 1 caption and text said not to match beyond the missing panel 1i; "microsecond" against 50 µs listed as an inconsistency | Removed | 06_synthesis, 05_methods | — | no |
| 5 | E-04 summary called "no clear correlation" wrong | Softened to what the data show | group_E, 06_synthesis, claims.json | E-04 | no |
| 6 | B-05 block headed "What is contradicted" under a Partially Supported verdict | Heading changed | group_B | B-05 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (Chen et al. 2022), the benchmark for checklist item P-11, marked there as unverified judgement. Refs. 27, 34–36, 38, 41 and 43–45 of the paper were not opened; no verdict rests on their content. Published versions of the five sources read as preprints were not opened.
