# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error. Two could not be opened; neither carries a finding.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Han et al. [14] | none | could not open | — | kept as unverified; G-03 rests on C-008 and C-009 |
| C-013 | Xu et al. [18] | none | could not open | — | kept as unverified; A-04 rests on the paper's cross-sections |

Valid: C-001 to C-011 (11 sources). Records: all 13 entries with identifiers matched in `verify_citations.py` (C-013's title had to be compared by hand; it matches). Quotations: found mechanically in the copies Phase 4 saved for C-001 to C-006, C-008, C-010 and C-011; C-007 and C-009 were reopened on PMC. C-001 is a theoretical model that does not discuss PUND; the sentence in I-1 was reworded so that the PUND argument is the review's own. C-002 and C-010, which carry verdicts, were checked against the saved full text.

The open-copy searches for C-012 and C-013 are those Phase 4 logged and were not repeated.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05, I-1 | Cox 0.116 µF/cm2 | 0.1164 | 3.29 pF / (π × (30 µm)²); gives k = 3.90 at 29.7 nm | yes |
| D-05, I-1 | oxide charge 1.4 / 2.0 µC/cm2 at 12 / 17 V | 1.40 / 1.98 | Cox × V | yes |
| D-05 | 64–350 MV/cm to carry 22–120 µC/cm2 | 64–348 | Q / (ε0 × 3.9) | yes |
| D-05 | ≈4 nC against 17.5 pC | 4 nC; 17.5 pC | 8 µA × 0.5 ms; 1.46 pF × 12 V (40 µm pad) | yes |
| I-1 | P − U ≈23 at 13 V, ≈123 at 16 V (Fig. 2e, rendered page) | same | read from the figure | yes |
| D-07, I-1 | bilayer positive branch 6, 4, 3, 13, 22, 6 at 9–14 V; negative 106 at 13 V | 5.8, 4.3, ≈3, 13.0, 21.9, 5.4; 106.6 | pixel positions on Supp. Fig. 20f at 600 dpi | yes |
| D-09, I-2 | 0.91 MV/cm; film takes 1.4% | 0.908; 1.4% | 11.93 V / (1.88 + 17/3.9 × 29.7 nm) | yes |
| D-10 | 2.7 and 8.1 nm fields; ~0.6 V change | 0.98, 0.955; 0.59 V | 12.98/132.18; 13.13/137.56 (array mean; the paper's 0.97); 0.95 MV/cm × 6.22 nm | yes |
| D-04 | capacitive current ≈0.5 µA at 5 kHz | 0.50 | 1.46 pF × 4 × 17 V × 5 kHz | yes, but see correction 1 |
| B-01, B-03 | out-of-plane +3.0 / −2.4 pm; in-plane +9 / +1 pm | same | (2.01−1.95)/2, (1.98−2.03)/2, (1.23−1.05)/2, (1.18−1.16)/2 Å from Supp. Figs. 5–8 | yes |
| B-03 | ~70% and ~61% share the mean sign | 70%, 61% | SD = SE × √N = 5.7, 8.7 pm; Φ(3.0/5.7), Φ(2.4/8.7) | yes |
| D-11 | 4.3% | 4.34% | 0.57 / 13.13 | yes |
| D-12 | ≈5 pC expected | 4.8 pC | 2 × 21.1 µC/cm2 × 22.7 nm × 500 µm | yes |
| C-05 | 1.0–1.2 and 1.5–1.9 µC/cm2 | 1.00–1.25; 1.5–1.9 | 1.87 × 2.4/4.5, × 3.0/4.5; C(EOT) × 4.31 V / 2 | yes |

Figure values also looked at again: Supp. Fig. 14 (1.8 nm amplitude, speckled phase image), Fig. 4a–d, Fig. 1e (opposite in-plane arrows), Fig. 5g.

## 3. Quotations

All 44 claim texts were matched against the paper's text: 41 exact. B-05, D-03 and G-02 did not match only because of a hyphenated line break ("In-/plane", "out-of-/plane", "in-/plane"); checked by hand, verbatim and correctly located. The exponents in E-01, E-03 and E-04, which text extraction had flattened ("107", "104 s"), were restored. The p.12 quotation added to D-07 was checked in the text.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. Verdict, severity and confidence of all 44 claims agree between blocks, synthesis Appendix A and `claims.json`; each Critical or Major claim is in exactly one section 3 heading, and Critical ones under 3.1.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-05 | The device's capacitance is larger than the reference implies: the I–V loops carry about ±2 µA at zero volts at 5 kHz (≈6 pF), and Supp. Fig. 17a rises at low frequency | no | answered with evidence (even 6 pF leaves 3.7–16 times excess; a linear parasitic cancels in PUND) | — |
| D-05 | P − U is a polarization-dependent (ferrodiode) conduction difference (Supp. Fig. 18 caption) | no | answered: it assumes the ferroelectricity to be shown and is not a switched charge | — |
| D-05, D-07 | The values are called apparent and upper bounds, and the excess screening charge (p.11) | partly | answered: charge balance; the abstract and Fig. 3b still present the value as the bilayer's | — |
| D-06 | Carriers injected through a leaky oxide could screen at the interface | yes, in the D-06 block | none: screening is bounded by the polarization, a few µC/cm2 | — |
| D-08, D-09, D-10 | Peak voltages are frequency-dependent and near-constant with thickness, as a divider predicts | yes, I-2 | none | — |
| E-01 | A pulse-to-pulse difference does survive 10⁷ cycles | partly | none: that is endurance of a conduction difference, not of the polarization reversal claimed on p.15; on the 6 pF figure the excess is clear only late in the run, now stated | — |
| E-03 | On a 6 pF figure 3–4 µC/cm2 at 8 V is within the bound | no | stated; confidence High → Medium; severity unchanged | — |
| E-04 | Same, for the positive branch | no | stated; the negative branch still exceeds 6.7 µC/cm2 3–4 times | — |
| G-01 | DFT establishes a bistable polar order in β-In2Se3 whatever the devices do | no | verdict lowered (Unsupported → Partially Supported), severity lowered (Critical → Major) | p.6–7, Fig. 1b, Supp. Fig. 10: two degenerate polar minima below the centrosymmetric reference, so a narrower, computational form stands. That the films host it is still not shown |
| G-02 | The components are calculated, and the mean out-of-plane offsets reverse | yes | none: the calculated components are credited in C-03; no form of field switching is established | — |
| G-06 | Wafer-scale growth is shown | yes | none: growth alone is not a low-power non-volatile platform | — |
| C-05 | 1.87 µC/cm2 from DFT lies in the stated range | partly | verdict lowered (Unsupported → Partially Supported); severity kept Major | p.7: the calculated value "refer[s] to the lattice polarization of the relaxed polar structure"; it survives as a calculated value |
| D-12 | The claim says only "consistent with", and the paper calls the charge conduction | partly | verdict lowered (Unsupported → Partially Supported), severity lowered (Major → Minor) | p.14 ("consistent with…", "do not yield a quantitative in-plane polarization") and the Conclusion, which rests nothing on the lateral device |
| D-13 | The claim is only that slow drift is argued against | partly | verdict lowered (Unsupported → Partially Supported), severity lowered (Major → Minor) | p.14: reversal within sub-millisecond pulses; no later conclusion rests on it |
| B-03 | In-plane variants differ between lamellae (Supp. Fig. 8 caption) | yes | none: that cannot give the opposite in-plane arrows of Fig. 1e from same-sign numbers | — |
| B-01, B-02, B-05 | Fast-scan geometry and ~200 sequences | yes | none | — |
| D-01, D-03, D-04 | The claims say "consistent with"; PFM coercive fields are not used | yes | none: p.9 still uses PFM to establish local switching, and the peaks underpin D-08 and D-09 | — |
| D-11 | The sampled area is stated (p.11) | yes | none: the area limitation is stated, but the voltage is not shown to be a switching voltage | — |
| G-05 | Methods openly give different films | yes | none: the ferroelectric role is also not shown | — |
| F-01, G-07 | — | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The charge bound ignored that the device loops imply about four times the reference-derived capacitance | Disclosed, with the findings re-tested against it; I-3 no longer says all cycled and retained values exceed the bound several times | group_D, group_E, synthesis, 05_methods | D-04, D-05, D-07, E-01, E-03, E-04 | no; E-03 confidence High → Medium |
| 2 | G-01 rated as not standing in any form, against C-01 to C-03 | Partially Supported, Major; new issue I-10; I-4 now covers G-02 only; sections 1, 2 and 9 adjusted | group_G, synthesis | G-01 | yes |
| 3 | D-12, D-13 judged against stronger claims than written | Partially Supported, Minor; moved to section 4 | group_D, synthesis | D-12, D-13 | yes |
| 4 | C-05 Unsupported although the calculated value lies in its range | Partially Supported, Major | group_C, synthesis | C-05 | yes |
| 5 | D-08 said the bilayer's positive leakage was the largest of three devices; the 8.1 nm device reaches similar or higher current (Fig. 2g) | Compared with the 2.7 nm device only | group_D | D-08 | no |
| 6 | Missed: p.12 says switched charge increased with voltage for each thickness; the bilayer positive branch does not | Added | group_D, synthesis | D-07 | no |
| 7 | C-001 placed so that it seemed to support a statement about PUND | Reworded; note added to the citation | synthesis, citations.json | D-05 | no |
| 8 | Exponents flattened in three claim texts | Restored | registry, group_E, claims.json | E-01, E-03, E-04 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (Han et al. [14]), cited by the paper for G-03; the review's verdict on G-03 rests on C-008 and C-009. C-013 (Xu et al. [18]), the paper's reference for the β′ structure (A-04) and listed against C-02; no verdict rests on it. The SiO2 breakdown field of about 10 MV/cm is recalled, not sourced, and no verdict depends on it.

Not checked in this phase: that the unexplained 6 pF is a parasitic (the data do not say); Fig. 3a–b benchmark values; supplement references S1–S19.
