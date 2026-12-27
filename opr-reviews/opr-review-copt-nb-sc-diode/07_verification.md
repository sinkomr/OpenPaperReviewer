# Verification log

Done in a fresh context: no (no sub-agent tool was available in this run, so the whole method, including this phase, was run in one agent; the checks below were done by re-opening every source and re-reading the paper's pages rather than from memory)
Web access: yes

## 1. Sources

No source returned an error or could not be opened at the level recorded. Two sources were reached at abstract level only and are recorded as such.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | — | — | — | — | — |

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources). `scripts/verify_citations.py citations.json` reports 6 matches. Each quotation was re-checked against the downloaded text (C-001, C-004 publisher HTML; C-003, C-006 arXiv PDF; C-002 publisher abstract; C-005 OpenAlex abstract).

Checks of supporting content:
- C-003: the model equations attributed to it in E-04 (ΔIc = 2SaBz below δjc/2a; Sδjc above; reversed for reversed field) were re-read in the arXiv text, pp. 4–5. Its materials (niobium and vanadium films; fields as small as 1 Oe) were corrected during writing (see §6, #1).
- C-004: magnetization reversal reverting the asymmetry, and stray-field screening currents as origin, re-read in the Results and abstract.
- C-006: trapped field opposite to the last strong field and largest near zero, re-read in Sec. on magnet remanence.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04 | 0.7 Tc = 5.36 K | 5.355 K | 0.7 × 7.65 | yes |
| C-07 | η(0°) ≈ 5.4% | 5.36% | 1.2 / (2 × 11.2) | yes (plotted ≈ 5.8%) |
| C-07 | normalized ΔIc pattern 1, 0, −0.75, −0.25, 0.7, 0.13, −1.25 | 1, 0, −0.75, −0.25, 0.71, 0.125, −1.25 | (1.2, 0, −0.9, −0.3, 0.85, 0.15, −1.5)/1.2 | yes |
| B-03 | ≈ 43% switching ratio | 43% | 13 mΩ / 30 mΩ | yes |
| F-02 | Fig. 5c ΔIc ≈ +1.7, −0.5 mA; M-independent part ≈ +0.6 mA | +1.7, −0.5, +0.6 | 12.0 − 10.3; 10.9 − 11.4; (1.7 − 0.5)/2 | yes |
| F-06 | SC reading ≈ 30 μΩ, ≈ 0.3 μV | 30 μΩ, 0.33 μV | 30 Ω / 10⁶; 30 μΩ × 11 mA | yes |
| F-06 | read margin ≈ 0.1 mA | 0.1 mA | 11.0 − 10.9 | yes (read from plot) |
| G-03 | 0.11–0.18 W, 0.2–0.4 mJ | 0.108–0.18 W; 0.22–0.36 mJ | (0.06 A)² × 30–50 Ω; × 2 ms | yes |
| P-13 / Topic 3 | Jc ≈ 7 MA/cm² | 7.3 MA/cm² | 11 mA / (5 μm × 30 nm) | yes |
| C-08 | chance 1/4 to 1/8 | 1/4, 1/8 | (1/2)² or (1/2)³ | yes |
| C-03 | 90° residual ≈ 25% of amplitude | 25% | 0.3 / 1.2 | yes |

Values "read from the plot" carry an estimated reading uncertainty of ±0.1–0.2 mA (Fig. 2i, 5c) and ±2 mΩ (Fig. 5b).

## 3. Quotations

All 37 claim texts were compared with the paper. A script matched the word sequence of 28 of them against the extracted text; the other 9 (A-01, A-02, B-02, C-12, D-01, D-04, E-02, E-03, E-04) failed only on extraction artefacts (italic math such as "θ − 2θ scan", "∆Rxy/∆RH", "cos 3θ", subscripted j; words hyphenated across line breaks such as "current-induced", "non-monotonic", "crystallographic-orientation") and were checked by eye against the rendered pages 4, 5, 9, 11, 12, 14. All are verbatim and correctly located. Quotations from the paper inside the claim blocks and synthesis (e.g. "also … 2 ms pulses", "Ic,+(−M)") were checked the same way.

## 4. Consistency

A script compared tier, verdict, severity and confidence for all 37 claims between the scrutiny blocks, Appendix A of the synthesis and `claims.json`: no differences. Headline flags match the registry.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| C-08 (Major) | Seven devices follow cos 3θ including three mirror nulls; random edge asymmetry would not produce this; the 8 nm sample (S8–S9) and Nb control (S12) confirm it. | yes: C-08 grants that the pattern makes a crystal origin most plausible and quantifies the chance; S8–S12 could not be seen; Nb/Si lacks CoPt | none; verdict kept at Partially Supported, not lowered further |
| C-11 (Major) | The Nb/Si control shows that Nb edges with an applied field produce no diode, so edge asymmetry is negligible in these devices. | yes: C-11 credits this, notes the control lacks CoPt edges/stray fields and that its data are missing | none |
| C-03 (Major) | "Precise control" refers to choosing presence and sign, which is shown. | yes: strongest reading grants control of sign and presence | none |
| D-03 / D-04 (Major) | The abstract only says "consistent with"; the harmonic behaviour matches published vortex systems. | yes: D-03 accepts "consistent with"; D-04 notes the orientation-dependent part has no harmonic evidence at all (θ = 0° only) | none |
| E-03 (Major) | It is a phenomenological picture, explicitly labelled as such; the symmetry analysis (E-02) does not depend on it. | yes: E-02 is Supported independently; E-03 judged as written ("thereby leading to inequivalent Bean–Livingston barriers") | none |
| G-01 (Major) | The paper calls the device a proof of concept and lists the remaining steps. | yes: G-01 cites that statement; the abstract's "establish … practical route" is what is judged | none |
| C-09, C-10 (Major, Cannot Evaluate) | The SI exists. | yes: Cannot Evaluate is the verdict for material not supplied | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-003 described as covering "V and Nb-type films" and fields "a few to ~10 Oe" before the abstract was re-read | Niobium and vanadium films; fields as small as 1 Oe | 04_references/ref_29.md, 03_scrutiny/group_C.md | C-11 | no |
| 2 | D-03 and E-03 said what uncited-in-review references [17], [36]–[42] contain without opening them | Rephrased to say they were not opened and no verdict rests on them | 03_scrutiny/group_D.md, group_E.md | D-03, E-03 | no |
| 3 | D-03 named a specific alternative mechanism from recall without a source | Rephrased as "other mechanisms confined to the transition region (the paper considers none)" | 03_scrutiny/group_D.md | D-03 | no |
| 4 | C-08 chance estimate assumed the 180° bar is an independent strip | Gave 1 in 4 or 1 in 8 depending on Q-2 | group_C.md, 06_synthesis.md | C-08 | no |
| 5 | Citation-verification line first set to partial | Set to all: every source the review relies on was opened and confirmed (two at abstract level) | 06_synthesis.md, run.json | none | no |
| 6 | C-10 severity first Minor, inconsistent with its role under C-11 (Major) | Major, because the Nb control is half of the evidence for the Major conclusion C-11 | group_C.md | C-10 | no (severity only, on the merits) |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error), and no remaining statement about the content of an unopened reference.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Two sources (C-002, C-005) are confirmed at abstract level only; the statements resting on them (threefold switching in CuPt/CoPt; field-free Pt/Co/Nb diode from geometric asymmetry and stray fields) are what the abstracts say.
