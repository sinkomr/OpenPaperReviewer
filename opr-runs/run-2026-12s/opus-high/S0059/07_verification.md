# Verification log

Done in a fresh context: yes (a separate agent that had the phase files but not the reasoning that produced them)
Web access: yes (record lookups through Crossref/arXiv by `verify_citations.py`; source texts read from the copies fetched in this run)

## 1. Sources

All 11 sources in Phases 1–6 (C-001 to C-011; Appendix B of the synthesis and every C-0nn id in the phase files) have entries in `citations.json`. `verify_citations.py` matched all 11 records (first author, year and title agree; no correction or retraction notice reported). No source was found in error.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Sondheimer, Adv. Phys. 50, 499 (2001) | metadata | could not open | — | keep as unverified; it carries no Critical or Major finding or Contradicted verdict (used for C-01, C-02 only, both labelled as resting on recollection) |
| C-004 | Gall, J. Appl. Phys. 119, 085101 (2016) | metadata | could not open | — | keep as unverified; source of the paper's ℓCu input only (C-01) |

Valid: C-001, C-002, C-005, C-006, C-007, C-008, C-009, C-010, C-011 (9 sources). For each, the recorded quotation was found verbatim in the text opened in this run (refs/<arXiv id>/p.txt; Ding 2025 from the Nature Communications HTML). Sources behind Major findings or the Contradicted verdict were re-read for the specific statements the review attaches to them:

- C-008 (Ref. [21], read as arXiv:2603.06425v1): the sinusoid "likely arises as an artifact due to MR contributions from the Cu layer"; "At 200 K, the extracted MR values for the CoO/Cu* and CoO/Pt samples are 0.25% and 0.002%"; "approximately 36 times larger"; "from 0.15% at 275 K"; S5 method (branch shift for hysteresis, sin² fit for the sinusoid). All as the review states. Also found: Ref. [21] reports the OMR "nearly remains constant at approximately 0.32 % for Cu* thicknesses ranging from 3.7 to 5.5 nm", which the review had not used; it is now added to D-07, C-05 and I-2 as a reply for the authors.
- C-002: the 27 % (xy-plane) figure and the "crucial" subtraction sentence are in the source.
- C-009: "we rule out the possibility for the enhancement originating from the metallic Pt / Cu interface" and the MgO-cap null result are in the source.
- C-010: the "monotonic decrease ... current shunting" sentence is in the source.
- C-011: the SiN(6)/Cu(7)/CoO(2)/Co(3) sentence and "The Néel temperature of CoO reduces from TN=293 K in the bulk to below 200 K in 2-nm-thick CoO" are in the source. (The TN statement concerns 2 nm CoO; the review uses it only qualitatively for 5 nm CoO, which is fair.)
- C-006: "inversion symmetry breaking at the interface between Cu-oxide/Cu is expected to be weak due to lack of the free oxygen" is in the source.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01: Rs,Cu(3 nm), f_Cu(3 nm) | 32.9 Ω, 0.82 | 32.9 Ω, 0.822 | ρ = 1.68e-8 (1 + 3·39/(8·3)) = 9.87e-8 Ωm; /3 nm; Rs,Pt = 1.06e-7 (1 + 30/16)/2 nm = 152.4 Ω; 152.4/(152.4+32.9) | yes |
| C-01: Rs,Cu(6 nm), f_Cu(6 nm) | 9.6 Ω, 0.94 | 9.62 Ω, 0.941 | 1.68e-8 × 3.4375 / 6 nm; 152.4/162.0 | yes |
| C-04: current-weighted sinusoid prediction, 1–4 nm | −2.7, −5.0, −6.2, −6.7 × 10⁻³ | −2.71, −5.15, −6.20, −6.68 × 10⁻³ | a_Pt = +0.1e-3, a_Cu = (−7.1 − 0.06·0.1)/0.941 = −7.55e-3; (1−f)a_Pt + f a_Cu with f = 0.367, 0.686, 0.822, 0.886 | 2 nm value corrected to −5.2 (rounding slip; no effect) |
| C-04: zero crossing of the sinusoid | f_Cu ≈ 1.3 % | 1.31 % | a_Pt/(a_Pt − a_Cu) = 0.1/7.65 | yes |
| C-04: hysteresis prediction, 1–4 nm | 1.0, 1.8, 2.2, 2.4 × 10⁻³ | 1.00, 1.86, 2.23, 2.40 × 10⁻³ | f × 2.55/0.941 | yes |
| C-04, I-4: 4→6 nm jump vs f_Cu change | ×24, ×1.06 | ×25 (Fig. 3 re-read: −0.28 → −7.11), ×1.062 | 7.11/0.28; 0.941/0.886 | yes |
| Fig. 3 values (re-read at 300 dpi, axis ticks located at 60.5 px per 10⁻³) | 6 nm: −7.1, 2.55; 25 nm: ≈ −5.3, 1.9; 4 nm: −0.3, 1.0 | 6 nm: −7.11, 2.58; 25 nm: −5.27, 1.88; 4 nm: −0.28, 0.99; 1–3 nm hysteresis 0.33, 0.46, 0.93 | symbol centroids from the rendered page 9 | yes |
| I-2, C-05, D-07: interface scaling 6→25 nm | ×0.12 vs Fig. 3 ×0.75 | 1.06/9.05 = 0.117; 5.27/7.11 = 0.74, 1.88/2.58 = 0.73 | Rs,total from the FS table | yes |
| B-08 item 2, D-02, I-4: 6 nm sinusoid/hysteresis ratio in the raw trace | ≈ 0.65–1.4, "independent of R̄xx" | ≈ 2.6 if A is the full swing of the "A × sin²" fit (≈ 21 mΩ, from −10 at 45° to +12.3 at 135°, Fig. S1(g)) and the hysteresis the half-step (≈ 8 mΩ); 0.65–1.4 only if A is the half-swing | 21/8 = 2.6 vs Fig. 3 7.11/2.58 = 2.76 | **no**: the draft took A as the half-swing; corrected (see §6, item 1) |
| B-08 item 1: R̄xx implied at 6 nm | hysteresis ≈ 3 Ω, sinusoid ≈ 1.5 Ω, vs 9 Ω | hysteresis 8/2.58e-3 = 3.1 Ω; sinusoid 21/7.11e-3 = 3.0 Ω (A full swing); model 9.05 Ω, or 7.6 Ω with the paper's measured Cu(6) 4.9e-8 and Pt(2) 23.5e-8 Ωm calibration values | as stated | yes for the hysteresis; the 6 nm anomaly survives as a ≈ 2.5–3× normalisation discrepancy |
| B-08 item 1: R̄xx implied at 25 nm | ≈ 0.4 Ω vs 1.1 Ω | 0.72 Ω (sinusoid, A full swing: ≈ 3.8 mΩ / 5.27e-3), 0.88 Ω (hysteresis half-step ≈ 1.65 mΩ / 1.88e-3), vs 1.06 Ω | as stated | **no**: with A as the full swing the 25 nm point is consistent; corrected |
| B-08 item 1: R̄xx implied at 3 nm (random check) | 27 Ω | ≈ 25 Ω | half-step ≈ 23.5 mΩ (Fig. S1(d)) / 0.93e-3 | yes |
| D-05: Lorentz MR of 6 nm Cu at 11 T (random check) | μB ≈ 0.015, ≲ 2 × 10⁻⁴ | μ = 1/(8.5e28 · 1.602e-19 · 5.5e-8) = 1.34e-3 m²/Vs; μB = 0.0147; (μB)² = 2.2e-4 | as stated | yes |
| D-05, synthesis §2: hysteretic MR vs CoO/Pt (random check) | ≈ 100× | 0.255/0.002 = 128 | — | yes |
| A-05: misfit-dislocation spacing (random check) | D = b/f ≈ 1.2–1.4 nm | f = (4.26 − 3.615)/4.26 = 0.151; 0.181/0.151 = 1.20, 0.213/0.151 = 1.41 | recalled lattice constants, as the block says | yes |
| C-01 sensitivity with measured Cu(3) (random check) | f = 0.41–0.48 | 50.4e-8/3e-9 = 168 Ω; 152.4/320.4 = 0.476; 117.5/285.5 = 0.412 | — | yes |

## 3. Quotations

All 41 claim texts were compared with the paper text by `build_claims.py --paper`: 35 exact, 3 matched as words only (A-08, B-01, D-03: a page number interrupts the sentence in the text extraction), 3 not found (A-07, B-07, C-02). All six were checked by hand against paper_raw.txt and are verbatim: A-07 and B-07 are split by figure text or a page break, C-02 by the hyphen in "Fuchs-Sondheimer" being lost in extraction; A-07 contains a marked ellipsis. The paper quotations in the Major blocks (D-07 p. 10, E-03 abstract, C-04 p. 8, B-08 p. 8) were found in the text. The Fig. S1 caption confirms that panel (f) is the 5 nm trace, so the synthesis's "stray 'f)'" was wrong; corrected (§6, item 5).

## 4. Consistency

Before Phase 7, `claims.json` did not exist; it was built from the registry and the blocks with `build_claims.py --write`, and rebuilt after the E-03 change. After the rebuild the script reports 0 problems: every claim has the same verdict, severity and confidence in its block, in Appendix A and in `claims.json`. Appendix A and the section 9 table were updated for E-03.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-03 (Critical in the draft) | Pt is only a cap: Pt in direct contact with CoO gives a ≈ 100× smaller MR of opposite sign, and the same OMR exists in CoO/Cu* with no Pt at all (Ref. [21]); the OMR read-out needs no orbital-to-spin conversion. | no: the block conceded the read-out point but said no narrower form stands | verdict lowered (Unsupported → Partially Supported), severity lowered (Critical → Major), confidence High → Medium | Fig. 2(b) and Fig. 3 at 0 nm (CoO/Pt reference, B-03 Supported), with Ref. [21] [C-008] (CoO/Cu* without Pt, 0.25 % at 200 K). The narrower claim survives: in the capped stack the large OMR arises on the Cu side and is not the spin-orbit (SMR) signal of Pt. That the platform works without a high-SOC layer stays unshown, so the change goes to Major, not lower. |
| A-02 | Fig. S2(b) shows no oxygen in the Cu under the Pt, which is direct evidence of passivation; the ≈ 2 nm Cu–Pt overlap is comparable to the EELS transition width the review itself gives (≈ 1–1.5 nm, D-09). | in part: the block notes that the EELS shows no O in Cu | none | — (the claim says the 0.3 nm roughness "confirms" continuity and passivation, which it does not; the EELS covers one sample, at an unstated tCu and time after growth; Partially Supported on a headline claim is Major by the rubric's headline rule) |
| B-08 | The amplitudes were extracted as in Ref. [21] (sin² fit, branch shift); with A as the full swing the 6 nm ratio matches the raw trace. | no: the draft's ratio test assumed the half-swing | answered with evidence; text corrected, verdict and severity unchanged | Fig. S1(g), Fig. 3 legend ("A × sin²"). The ratio objection is withdrawn, but at 6 nm both components imply R̄xx ≈ 3 Ω against 7.6–9 Ω from the paper's own resistivities (SI-3, pp. 18–19), while 1–4 nm and 25 nm are consistent. The size comparison with CoO/Cu* (D-05, D-13) rests on that point, so the finding stays Major. |
| C-04 (Contradicted) | The hypothesis is qualitative: both amplitudes do grow with tCu; per-layer ratios need not be fixed (orbital diffusion, Pt spin current having to cross the Cu). | yes, under Alternatives; strengthened here | none | — (the paper itself frames the evolution as the current distribution tuning "the relative contributions of SMR and OMR" (p. 8); for any fixed per-layer ratios the flat 0–3 nm range, where f_Cu rises from 0 to 0.82, is inconsistent with that framing, independently of the 6 nm point) |
| D-07, D-08, D-11, E-02 (I-2) | Ref. [21] shows a nearly constant OMR for Cu* 3.7–5.5 nm with a surface source, so a weak thickness dependence is no argument against an interface source; the CoO/Pt reference bounds a Pt source; Ref. [17] rules out the metallic Pt/Cu interface and a large bulk-Cu orbital current. | in part (Ref. [17] was used); the Ref. [21] thickness result and the CoO/Pt bound were not | answered with evidence; the thickness argument is softened in D-07, C-05 and I-2; verdicts unchanged | — (bulk Cu and the intermixed Cu/Pt region of this stack are still not excluded by any measurement, and Cu–O bonding is not measured; "solely" and "due to the Cu–O bonds" still need narrowing) |
| D-09 | The rock-salt CoO(001) face exposes O, so epitaxial Cu on it must sit next to O²⁻; "point to" is hedged. | yes ("Some Cu–O contact ... is expected on structural grounds") | none | — |
| D-01, D-05, D-12 (I-3) | The thickness series moves the response from CoO/Pt-like to CoO/Cu*-like; the Lorentz-MR estimate excludes ordinary MR of Cu at 6 nm. | yes, in the strongest readings and D-05 | none | — (no control without CoO or above TN; Ref. [21] assigns the sinusoid to the Cu layer) |
| E-01 (I-5) | The capped design removes uncontrolled oxidation by construction. | yes, in the strongest reading | none | — (no repeat samples, ageing or room-temperature data) |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-08's "ratio test, independent of R̄xx" took the sinusoid amplitude as the half-swing (≈ 11 mΩ); the legend's "A × sin²" (and Ref. [21] S5) makes A the full swing (≈ 21 mΩ), under which the 6 nm ratio (≈ 2.6) agrees with Fig. 3 (2.8), and the 25 nm point is consistent with R̄xx ≈ 0.7–0.9 Ω | Ratio objection withdrawn; the surviving finding is that the 6 nm values imply R̄xx ≈ 3 Ω against 7.6–9 Ω from the paper's resistances; 25 nm and 1–4 nm consistent | 03_scrutiny/group_B.md, group_C.md (C-05), group_D.md (D-01, D-02, D-03, D-05, D-13), 05_methods.md, 06_synthesis.md (§1, §2, I-4) | B-08, C-05, D-01, D-02, D-03, D-05, D-13 | no (B-08 stays Partially Supported, Major) |
| 2 | E-03 rated Unsupported/Critical although the paper's CoO/Pt reference and Ref. [21] support a narrower form of the platform claim | Partially Supported, Major, confidence Medium; narrower statement written into the block; I-1 moved from 3.1 Critical to 3.2 Major; section 1, section 8 last line, section 9 and Appendix A updated | 03_scrutiny/group_E.md, 06_synthesis.md, claims.json | E-03 | yes (Unsupported → Partially Supported; Critical → Major; High → Medium) |
| 3 | The thickness argument against an interface source (×0.12 vs ×0.75) did not mention that Ref. [21] found a nearly constant OMR over Cu* 3.7–5.5 nm with a surface source, nor the CoO/Pt bound on a Pt source | Added as replies; the argument is described as not decisive | group_C.md (C-05), group_D.md (D-07), 06_synthesis.md (I-2) | C-05, D-07 | no |
| 4 | C-04 gave the 2 nm prediction as −5.0 × 10⁻³ | −5.2 × 10⁻³ | group_C.md | C-04 | no |
| 5 | Synthesis said a "stray 'f)'" appears in Fig. S1; the caption assigns (f) to the 5 nm trace | Now: the eighth panel (25 nm) is labelled "d)" instead of "h)" | 06_synthesis.md §4 | none | no |
| 6 | Appendix B said statuses were provisional | Final statuses stated; they match `citations.json` | 06_synthesis.md | none | no |

Final sweep: no source was marked as an error, so no use of one remains. A search of all phase files for the withdrawn figures ("0.65–1.4" as a raw ratio independent of R̄xx, "not reproducible at 6 and 25 nm", "≈ 0.4 Ω") finds them only where they are now described as corrected.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-003 (Sondheimer; the Fuchs–Sondheimer model behind C-01 and C-02, whose full form the review used from recollection) and C-004 (Gall; the paper's input ℓCu = 39 nm, used in C-01). Neither carries a Critical or Major finding or the Contradicted verdict; C-04 uses only the paper's own stated inputs and fractions.
