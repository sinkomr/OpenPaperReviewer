# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open.

Valid: C-001 to C-009 (9 sources). All nine records match on lookup. C-007's title is stored with markup by Crossref and was compared by hand. C-001 was first reported as a year mismatch, because it was entered with an arXiv identifier (2025) and the journal year (2026); the journal record was confirmed at Crossref and its DOI added.

Opened in this phase for Major findings: C-001 (full text: cooling requirements, axial feedback, shot-noise formula, lifetime data in Fig. S11, lock suppression), C-007 (passages on Q, temperature and vibration isolation) and C-009 (passages on free spectral range and ring-down). For the others the recorded quotation and URL from Phase 4 were relied on.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-05, I-1 | F ≥ 10^4 needs L ≤ 45 µm | 45 µm | 3.0e8/(2×1e4×3.3e8) | yes |
| A-05 | central dip width 0.33 GHz | about 0.35 GHz | re-read from a 900 dpi crop of Fig. 1(e) | yes, within ±0.05 |
| E-09, I-3 | 16 pm / 0.8 fm = 2×10^4 | 2.0×10^4 | 16e-12/0.8e-15 | yes, but see defence pass |
| E-09 (added) | 2F/π ≈ 6×10^3 gives 2.5 fm/√Hz | 6366; 2.5 fm | 2e4/π; 16e-12/6366 | yes |
| E-02, I-3 | Q = 2.6×10^7 at 15 mK | same | C-007 text | yes |
| B-12 | 3×10^11 photons/s = 94 nW | 93.6 nW | 3e11×3.12e-19 J | yes |
| D-03 | 10 pW gives about 6 pm/√Hz | 6.3 pm/√Hz | λ/(8π)×√(2/n), n = 3.2e7/s | yes |
| A-02 | R = 12.5 µm, or depth 0.42 µm | same | r²/(2h); r²/(2R) | yes |
| C-04, C-11 | fit half-ranges 67.05, 8.51, 14.19, 2.49, 0.99 µm | 67.06, 8.51, 14.20, 2.49, 0.99 | vector paths of Fig. 3, 0.9398 pt/µm; ratios to printed values 1.41 | yes |
| B-10 | nine points, 42–179 nW; t·P 4030 to 1790 nJ | twelve points, 42–306 nW; 4030 to 1220 nJ | vector points of Fig. 2(c) main panel and inset | no, corrected |
| B-11 | inset ticks span about five decades | 4.98 | 49.9 pt between ticks / 10.02 pt per decade | yes |
| B-11 | sphere points 11–90 pW | 11–84 pW | inset x positions | corrected |
| C-02 | 124 Hz, ratio 1.35 | 123.8 Hz, 1.35 | Eq. (1), 3.55 A | yes |

The Fig. 2(c) points and Fig. 3 amplitudes were re-extracted from the PDF's drawing paths independently of Phase 0. A second check of B-11 was added: the sphere points of the main panel and of the inset agree in power only with a 10^-3 lower tick.

## 3. Quotations

All 44 claim texts were matched mechanically: 41 exact, 2 as words only (A-05, B-12: superscripts), 1 not found (C-09: the sentence is split by Fig. 3 across pp. 9–10). All three were checked by hand and are verbatim. The short quotations in the synthesis ("several nanowatts", "amplitudes", "clear path to ground-state cooling", "platform", "to to", "andor", "superconducting patches") are in the paper.

## 4. Consistency

No differences between scrutiny blocks, synthesis table and `claims.json` before correction. `claims.json` was rebuilt after the corrections.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | The coating design (10–20 ppm) makes F > 10^4 a conservative figure, and the length was estimated from images | yes: a high finesse is called expected; the finding is that it cannot be checked | none | — |
| C-07 | Fig. 2(a) and p. 5 describe an axial loop and coil, and [15] showed axial feedback in this setup | yes: no result uses it on this device, and the abstract claims transverse feedback only | none | — |
| E-02 | "Minimal dissipation" is what clampless levitation enables; p. 10 says Q ≥ 1500 is only a lower bound | yes: clamping loss is credited; the abstract goes beyond the stated limit | none | — |
| E-04 | "Offering a platform" is prospective, and p. 11 calls the device a step toward a levitated cavity | yes: sensing is credited; p. 2 says the work "establishes" the platform | none | — |
| E-05 | Lifetimes are limited by extrinsic heating (p. 12) | yes (B-06, E-07: the heat source is not shown) | none | — |
| E-09 | 0.8 fm/√Hz is a requirement for cavity readout, so the free-space floor of 16 pm/√Hz is not the comparison | no | answered with evidence: a finesse-10^4 gain gives 2.5 fm/√Hz at best; Q, temperature and cavity are also unmet | — |
| E-01 (new) | p. 7 already says levitators have shorter levitation times; the comparison is meant at higher power | yes, in I-4 | none: the conclusion on p. 12 does not carry the p. 7 limit, so it stays Major | — |

No severity was lowered.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-01 said the levitator at tens of nW lasts longer than the sphere under 0.1 nW. Fig. 2(c) shows the opposite for most of the sphere points (up to about 2000 s against at most 96 s) | E-01 rewritten; I-4 added; headline table, Sec. 1, Sec. 2, Sec. 8, ref_15 and methods updated | 03_scrutiny/group_E.md, 06_synthesis.md, 04_references/ref_15.md, 05_methods.md, claims.json | E-01 (B-13 wording) | yes: Supported, no severity, Medium → Partially Supported, Major, High |
| 2 | B-10 used only the points inside the main axes | Three further levitator points added; factor 2.3 → 3.3; range to 306 nW | 00_extraction.md, 03_scrutiny/group_B.md, 06_synthesis.md | B-10 | no |
| 3 | Sphere power range and inset scale slightly off; B-11 rested partly on C-001 | 11–84 pW, 10.0 pt per decade; internal check added | 00_extraction.md, 03_scrutiny/group_B.md | B-11 | no |
| 4 | E-09 compared a cavity requirement with a free-space noise floor without saying so | Cavity gain included | 03_scrutiny/group_E.md, 06_synthesis.md | E-09 | no |
| 5 | C-001 had no DOI; C-009's quotation did not show what it was cited for | DOI added; quotation lengthened | citations.json | A-05 (C-009) | no |
| 6 | Citation verification recorded as partial although all nine sources are confirmed | Set to all; unopened [36], [37] and background entries are the paper's references and no statement of the review rests on them | 06_synthesis.md, run.json | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Eight of the nine sources are confirmed from abstracts or selected passages only, and published versions were not opened.
