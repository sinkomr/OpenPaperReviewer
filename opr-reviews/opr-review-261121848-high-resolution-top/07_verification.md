# Verification log

Done in a fresh context: no (no sub-agent tool was available in this run; the whole method, including this phase, was run in one agent, as SKILL.md allows. The checks below were done by re-reading the paper and re-running lookups, not from memory of the earlier phases.)
Web access: yes

Run notes: not a resumed run (the output folder did not exist at start). No text addressed to a reviewer or AI system was found in the paper.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Zhang et al., Microelectron. Eng. 128, 59 (2014) [ref. 31] | metadata | could not open | none | kept as unverified; no verdict rests on it (A-03 and A-04 verdicts rest on the paper's own lack of evidence) |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-009, C-010, C-011 (10 sources). Each record was re-checked with `scripts/verify_citations.py` on `citations.json` (11 of 11 records match; no correction or retraction notices), and each quotation was compared with the abstract or full text fetched in this run. One correction to the record text: the first-author initials for C-002 had been written from recall ("N. D. Patel"); they were not confirmed and were removed, leaving "Patel et al." as the Crossref record gives the surname.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01 | H0 = 4220 Oe | 4220 G | 2.0678e-15 Wb / (70e-9 m)² = 0.42200 T | yes |
| E-01, E-03 | 3H0 = 1.266 T | 1.2660 T | 3 x 0.42200 | yes |
| F-02 | 1 THz = 4.14 meV | 4.136 meV | h x 1e12 Hz = 6.626e-34 x 1e12 / 1.602e-19 J/eV | yes |
| F-02 | 3.5 kB x 14 K = 4.22 meV | 4.22 meV | 3.5 x 8.617e-5 eV/K x 14 K | yes |
| F-02 | BCS 2Δ at 9 K ≈ 3.8 meV | ~3.7-3.8 meV | T/TC = 0.64; Δ(T)/Δ(0) ≈ 0.88-0.90 (BCS, approximate) x 4.22 meV | yes (order of magnitude, labelled as estimate) |
| F-06 | f = 7.1% for 30-nm holes | 7.07% | π x 15² / 100² | yes |
| F-06 | (1-f)/(1+f) ≈ 0.87 | 0.868 | 0.929/1.071 | yes |
| F-06 | f ≈ 0.20, ratio ≈ 0.67 for mask-sized holes | f = 0.196 (50 nm), ratio 0.672 | π x 25²/100²; 0.804/1.196 | yes |
| F-05 | 0.64/1.05 ≈ 0.61 | 0.610 | division | yes |
| B-04 | 1 - 30/49.5 = 0.39 | 0.394 | midpoint of 47-52 nm is 49.5 | yes |
| B-01 | 4 x 10^8 holes in 2 mm x 2 mm | 4.0e8 | (2e-3/100e-9)² | yes |
| D-02 | RN ratios 1.6-2.0 | 1.56-2.04 | 4.4/2.82, 5.75/2.82 (read from Fig. 5(a)) | yes |
| D-02 | mesh factor a/w ≈ 3 | 3.2-3.5 | 70/22 to 70/20 (estimate, node corrections ignored) | yes |
| D-04 | Isw ratios 0.31-0.47 | 0.311-0.467 | 42/135, 63/135 | yes |
| E-05 | ξ(11 K) ≈ 14 nm | 13.7 nm | 4.3 nm / √(1 - 11/12.2) = 4.3/0.3137 | yes |
| D-03 | Fit midpoints ~12.5, 12.7, 12.8, 12.9 K | same | Fig. 5(a) at 600 dpi: 10 K at x = 343, 12 K at 652, 14 K at 962 px; half-plateau crossing of each fit | yes, within ~0.1 K of the paper's values |
| C-04 | 11-16 - 5 = 6-11 nm | 6-11 nm | subtraction | yes |
| C-02 | 22 + 48 = 70 nm | 70 nm | addition | yes |
| E-03 | Isw at 3H0 within ~3% of zero field | 2.9% | (52 - 50.5)/52 from Fig. 6(b) | yes |

## 3. Quotations

All 42 claim texts in `claims.json` were compared programmatically with the pdftotext output of the paper after normalizing whitespace, hyphenation and punctuation; 38 matched directly, and the remaining 4 (C-03, D-02, F-01, F-06) were checked by hand: each is interrupted in the extracted text by a page break or figure labels, and is verbatim in the PDF. Quotations from the paper inside the scrutiny blocks ("Introducing a 2 nm layer of sputtered Si…", "should nevertheless be interpreted with caution", "substrate charging in the hole regions", "used here without further optimization") were checked and are verbatim. Locations were checked against the PDF pages.

## 4. Consistency

Verdict, severity and confidence for all 42 claims were compared between the scrutiny files, the synthesis Appendix A and `claims.json` (claims.json was generated from the scrutiny files and then compared with Appendix A line by line). No differences. Blocked-by entries: A-05 and G-02 are blocked by A-04, which is Unsupported; neither blocked claim is Supported. An erroneous blocked-by (A-09 by A-08, where A-08 is Supported) was removed during Phase 3.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| A-04 | The 70-nm devices of Figs. 1-6 are themselves the evidence that adhesion was solved. | yes, in A-04: the paper does not say the measured devices carry the Si cap, and no comparison with uncapped NbN is shown | none |
| B-01 | Fig. 3(a) shows uniform colour over 2 mm², and the THz response confirms the whole area is patterned. | yes, in B-01: optical uniformity shows exposure and development, not hole-level fidelity; the THz shows patterning, not its fidelity | none |
| C-05 | TEM (22 + 48 nm), SEM (16-20 nm) and AFM (70-nm period) agree; that is cross-validation. | yes, in C-05: agreement in scale on different chips is accepted as the narrower statement; no feature is measured by two methods | none |
| E-04 | The non-monotonic structure in Fig. 6(b), above the error bars, is the oscillation. | yes, in E-04: the structure is acknowledged, but its extrema are not at integer H0 | none |
| E-05 | The abstract says only "consistent with" pinning; and fluxoids held in holes are a form of commensurate pinning, so the network picture and the pinning picture coincide. | partly; answered here: the main text states the data "provide evidence of commensurate vortex pinning" and that the array "acts as an engineered vortex-pinning landscape", and "enhanced vortex pinning" (abstract) means a pinning-force increase at matching, which Patel et al. [C-002] distinguish experimentally from TC(H) oscillation. The reply narrows the gap but does not remove it, so the verdict stays Partially Supported | answered with evidence |
| G-01 | The process is described in full detail, and 24 chips were processed; that is what "platform" means. | yes, in G-01: the description is credited, but yield, uniformity and reproducibility of results are not given | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Registry header gave 39 claims; the registry has 42 | header corrected | 02_claims_registry.md | none | no |
| 2 | A-09 listed A-08 as blocked-by although A-08 is Supported | removed | 03_scrutiny/group_A.md | A-09 | no |
| 3 | C-002 first-author initials written from recall | removed initials | citations.json | E-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (paper ref. 31, Zhang et al. 2014, record only). It is mentioned in A-03 and A-04 as the paper's citation for substrate-dependent HSQ adhesion; neither verdict rests on it. Sources read only at abstract level (C-002 to C-007, C-009 to C-011) are confirmed for the specific statements quoted; for refs. 10, 33 and 34 the full texts were not opened, which is why the related verdicts carry Medium confidence.
