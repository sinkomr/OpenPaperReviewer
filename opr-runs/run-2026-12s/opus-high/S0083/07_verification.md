# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, the paper and the work folder, but not the reasoning that produced them)
Web access: yes (Crossref and OpenAlex reached; local copies of the arXiv full texts, Sci. Rep. and Najafi PDFs re-read)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Block et al., Nat. Nanotechnol. 16, 631 (2021), as cited by the paper [14] | none | could not open | — (no record; the paper's reference, not the review's) | kept unverified; no verdict of Contradicted or severity of Critical rests on it. D-01 and D-03 rest on the paper's own evidence; D-02 re-judged on C-019 and C-020 |
| C-013 | Sung et al., Nat. Mater. 19, 171 (2020), as cited [21] | none | could not open | — (no record) | kept unverified; D-02 re-judged on C-019, C-020; D-05 on C-015, C-020 |
| C-014 | Wang, Q. et al., ACS Photonics 5, 3105 (2018), as cited [28] | none | could not open | — (no record) | kept unverified; E-09 and E-10 rest on the absence of any MoSe2 measurement in the paper |
| C-016 | Sung et al., Nat. Phys. 16, 171 (2020) | metadata | could not open (record only) | — | kept unverified; used only to say which record is nearest to [21] |
| C-017 | Allain et al., Nat. Mater. 14, 1195 (2015) [16] | metadata | could not open (record only) | — | kept unverified; benchmark P-26 only |
| C-018 | Sze and Ng, textbook | none | could not open | — | kept unverified; B-02 rests on the decibel definition and on Fig. 1c, not on it |
| C-021–C-025 | Paper refs [8], [11], [17], [18], [22] (records) | metadata | could not open (record only) | — | added in Phase 7 because phases 3–6 mention them; kept unverified; no finding rests on them |

The identifier lookup (`verify_citations.py`) matched all 21 entries that carry a DOI (C-001 and C-002 differ only in title markup); C-012–C-014 and C-018 have no identifier. For C-012–C-014 a further OpenAlex filter on ISSN, volume and first page returned no record, while the same filter finds known papers (Massicotte et al., vol. 11 p. 42; Allain et al., vol. 14 p. 1195), so "not found" stands.

Every recorded quotation was matched mechanically against the local copy of its source (full texts in the work folder; OpenAlex abstracts): all 13 original quotations and the 2 new ones were found verbatim. Opened again for the findings that rest on them: C-001 (its Fig. 3 dispersion re-read: acoustic branches up to ≈ 29 meV at K and M, lowest optical branch ≈ 35 meV at Γ, TO/LO ≈ 48 meV, A1g 50 meV, top branch ≈ 58 meV); C-003 (fast timescale "of the order of 3 to 5 ps"; carriers move "less than ∼10 nm in 5 ps before they recombine and/or are captured by defects"; the RC paragraph); C-006, C-007, C-008 abstracts (quotations and the statements attached to them agree).

New sources found while answering the defence for D-01/D-02: C-019 (Zhou et al., Ultrafast Sci. 2022) and C-020 (Lo Gerfo Morganti et al., Nat. Commun. 16, 5184, 2025), both confirmed at abstract level. They contradict the review's statement that transient super-diffusion was reported "in silicon (C-015), not in a TMDC".

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-015, C-019, C-020 (14 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02, I-5: level of the "3-dB" line in Fig. 1c | 0.50 ± 0.02 (−6 dB) | 0.501 | New pixel measurement of f1c_600.png: frame bottom (0.01) at y = 733.5, decade 286.5 px, so 1 at y = 160.5; dashed line at y = 246.5; 10^(−86/286.5) = 0.501; 20·log10(0.501) = −6.0 dB | yes |
| B-02, I-5: frequencies at 1/√2 | ≈ 3.0 ± 0.2 and ≈ 5.1 ± 0.4 GHz | ≈ 3.1 and ≈ 5.0 GHz | x ticks: 1 GHz at x = 430, 10 GHz at x = 747 (317 px/decade). Level 0.707 at y = 160.5 + 0.1505 × 286.5 = 203.6. Red curve crosses it at x ≈ 584–592 → 10^((588−430)/317) = 3.15 GHz; teal at x = 652 → 10^(222/317) = 5.02 GHz. Vertical dashed lines at x = 632.5, 709 → 4.35, 7.59 GHz | yes |
| B-03 | 3.28 and 11.2 GHz (1/2πτ); 5.7, 19.4 GHz (√3/2πτ) | 3.28, 11.21; 5.68, 19.41 GHz | 1/(2π × 48.5 × 10⁻¹² s) = 3.28 × 10⁹; 1/(2π × 14.2 × 10⁻¹²) = 11.21 × 10⁹; × √3 = 5.68, 19.41 | yes |
| B-03 | ratios 1.7 and 3.4 | 1.70, 1.70, 3.42 | 7.5/4.4 = 1.70; 5.1/3.0 = 1.70; 48.5/14.2 = 3.42 | yes |
| B-04 | ≈ 1.9 ns over 1 µm | 1.93 ns | D = μkT/q = 100 × 0.02585 = 2.585 cm² s⁻¹; L²/(2D) = 10⁻⁸ cm² / 5.17 cm² s⁻¹ = 1.93 × 10⁻⁹ s | yes |
| B-05 | 19 ps (100 nm), 5 ps (50 nm) | 19.3, 4.8 ps | 10⁻¹⁰/5.17 = 1.93 × 10⁻¹¹ s; 2.5 × 10⁻¹¹/5.17 = 4.8 × 10⁻¹² s | yes |
| C-05, I-1: diffraction-limited spot | FWHM ≈ 0.69 µm | 0.694 µm | 0.51 × 0.680 µm / 0.5 | yes |
| C-05, D-01, I-1: transit over 4 µm at Dhot = 26 cm² s⁻¹ | ≈ 3 ns | 3.08 ns | (4 × 10⁻⁴ cm)² / (2 × 25.9) = 1.6 × 10⁻⁷ / 51.7 | yes |
| C-05, I-1: D needed for transit < 45 ps over 4 µm | ≳ 1.8 × 10³ cm² s⁻¹ | 1.78 × 10³ | 1.6 × 10⁻⁷ / (2 × 45 × 10⁻¹²) | yes |
| C-05, I-1: MoS2-side amplitude | 96 % → 15 % of peak | 95.7 %, 14.9 % | Fig. 2d (re-read): 225/235, 35/235 | yes |
| C-05, I-1, Q-9: Au-side current, pump 2–4 µm onto Au | 40–75 % of peak | 29–77 % | Fig. 2d (re-read): −2, −3, −4 µm = 180, 68, 98 pA; /235 = 0.77, 0.29, 0.42. (Fig. 2c traces: 170, 115 pA → 0.72, 0.49) | no: corrected |
| D-01, I-1, Methods P-15: hot-carrier lifetime vs cooling | "20–100 times" | 24–117 times | 14.2/0.6 = 23.7; 70/0.6 = 116.7 | no: corrected to "about 20–120 times" |
| E-01, I-2: [5]'s gap | ≈ 1.45 THz | 1.45 THz | (35 − 29) meV × 0.2418 THz/meV, values re-read from C-001 Fig. 3 | yes |
| E-02, I-2 (Contradicted): Klemens products | 24–25 meV each; gap blocks only above 58 meV | same | 48/2 = 24, 50/2 = 25 meV, inside the acoustic band (LA up to ≈ 29 meV at K and M, TA ≈ 22–23 meV; C-001 Fig. 3); 2 × 29 = 58 meV | yes |
| E-03, Topic 3: pulse energy, peak fluence | 12.5 pJ; 0.2–3 mJ cm⁻² | 12.5 pJ; 0.20–3.2 mJ cm⁻² | 1.0 × 10⁻³ W / 8 × 10⁷ s⁻¹; F = 2E/(πw²): w = 2 µm → 2.5 × 10⁻¹¹ / 1.257 × 10⁻⁷ cm² = 1.99 × 10⁻⁴ J cm⁻²; w = 0.5 µm → 3.18 × 10⁻³ J cm⁻² | yes |
| E-05, E-06, I-2: bi-exponential fits of Fig. 4a | free 23/179, 11/98, 12/67 ps; fixed-τph-ph partner 218, 137, 12 ps | free 23/174, 9.5/92, 11.5/57 ps; partner 215, 124, 13.5 ps | Independent re-digitization of f4a_600.png (axes from frame and ticks: t = (x − 231.5)/6.09 ps, ΔR/R = (759.5 − y)/725), 1.5–148 ps, ≈ 900 points per trace; grid search over (τ1, τ2) with linear least squares for amplitudes. With τ fixed at 32, 45, 65 ps the best partner is slower for 5 and 13 nm (rms 0.0139 vs free 0.0134; 0.0110 vs 0.0101) and faster for 30 nm (0.0088 vs 0.0084); the other choice fits far worse (rms 0.146, 0.033, 0.039) | yes (the component switch is confirmed) |
| E-05, I-2: 1/e times of Fig. 4a | ≈ 111, 79, 22 ps | ≈ 111, 79, 25 ps | 15-point running mean, first crossing of (value at 1.5–2.5 ps)/e | yes (within digitization) |
| E-07: layers | ≈ 8–46 | 7.7–46 | 5/0.65, 30/0.65 | yes |
| E-08 | 2.99 → 1.22 | 2.993, 1.215 | 95.95/32.06; 95.95/78.97 | yes |
| Random: C-02 | exp(−150/48.5) = 0.045 | 0.0454 | | yes |
| Random: C-07 | 128 vs 160 pA is 20 % lower | 0.80 | 128/160 | yes |
| Random: B-01 | Fig. 1 vs Fig. 2 within ≈ 10 % | 8.7 % | 48.5/44.6 = 1.087 | yes |
| Random: E-06 | agreement within ≈ 10 % | 10 %, 0 %, 7 % | 32/29, 45/45, 65/70 | yes |
| Random: D-02 (new) | factor ≈ 24 | 24.0 | 502/20.9 (C-019) | yes |

## 3. Quotations

All 38 claim texts were matched mechanically against `paper.txt` by `build_claims.py`: 34 exact. The other four (B-04, E-04, F-01, F-06) were checked by hand; each is verbatim and fails the match only because of a hyphen at a line break ("cold-/carrier", "super-/diffusion" twice, "self-/powered"). Their locations agree with the paper (Results p. 4; Results p. 9; Abstract last sentence; Discussion p. 10–11).

The other quoted passages of the scrutiny blocks, the methods file and the synthesis were matched by a script against the paper and the local copies of the sources; the paper quotations and the source quotations were all found. One short label was not verbatim: "translate to" (B-03 heading and Appendix A), where the paper says "translating to"; corrected. Words quoted from figure labels (e.g. "PTE Current (pA)", "Current (a.u.)") are not in the text layer and were checked on the figure crops.

## 4. Consistency

`claims.json` was built from the registry and the blocks with `build_claims.py --write` after the corrections; its verdicts, severities and confidences agree with every block and with Appendix A of the synthesis (checked line by line after the rebuild). Before Phase 7 there was no disagreement. After the D-02 change, the group D summary, Appendix A, the counts line and the synthesis text were updated together. Counts now: 4 Supported, 12 Partially Supported, 20 Unsupported, 2 Contradicted, 0 Cannot Evaluate; severities 3 Critical, 20 Major, 11 Minor.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (Critical) | Transient super-diffusion of hot carriers is documented in TMDCs; the three observations (contact type, position invariance, bias immunity) all fit it | partly (alternatives in D-01, C-05, C-08) | answered with evidence: C-019, C-020 show it only within ≈ 1.5 ps, while the decays are 14–70 ps, and nothing in the paper measures D or Te; Critical kept | — |
| E-07 (Critical) | τPTE and τph-ph agree at all three thicknesses within error bars, and MoSe2 is faster as the phonon picture predicts | yes (E-06, E-07, E-10) | none; correlation with one control variable does not identify a rate-limiting step, and the τph-ph component switch is confirmed by an independent fit (Section 2) | — |
| F-01 (Critical) | The thickness and material dependence already shows phonons tune speed | yes (F-01, E-10) | none; no phonon spectrum is varied with other factors fixed | — |
| A-01 (Major) | The slow photoconductive component is linear and sign-reversing over ±1 V (Fig. 3f), which indicates non-rectifying contacts | no | answered with evidence (added to A-01): Islow is a fitted component, linearity does not measure a barrier, and the zero-bias current localized at the edge (Fig. 2d) implies a built-in asymmetry there; Major kept (A-04 and the D-01 elimination must be narrowed) | — |
| A-02 (Major) | As for A-01 | partly | answered by the same addition; Major kept | — |
| A-04 (Major, headline) | Decays differ with material and thickness, so they are not a fixed circuit time | yes (A-04 Alternatives) | none; headline in a narrower form → Major by the rubric | — |
| B-02 (Major, headline) | "3-dB" may follow the optical-link convention (half of the detected current) | no | answered with evidence (added to B-02): the paper states no such convention and plots current; half-power is the photodetector norm; Fig. 1c re-measured (0.501; 3.1 and 5.0 GHz). Major kept (headline in a narrower form) | — |
| B-03 (Major, headline) | "Translating to" means the bandwidths follow from the measured waveforms | yes (B-03) | none; MoSe2's bandwidth is half the single-pole value for 14.2 ps | — |
| B-05 (Major) | These are 5–30 nm flakes, not the monolayers of [7], and the response is at zero bias | yes (B-05 Alternatives, C-003) | none; recombination- or capture-limited and short-distance currents remain unexcluded | — |
| C-03 (Major) | The Schottky device's slow tail contrasts with the Ohmic device | yes (material changes with contact) | none | — |
| C-05 (Major) | With NA 0.5 the spot is ≈ 0.7 µm, so at +1 µm (96 % of peak) it does not touch the edge: carriers generated ≥ 1 µm away are extracted with the same lifetime | no (the block called the 2 µm fall "about the size of a focused spot", inconsistent with its own 0.69 µm) | answered with evidence and text corrected: with the pump 2–4 µm onto opaque Au the current is still 29–77 % of peak, which for any mechanism needs spot wings reaching the edge or heating of the Au; the spot profile is not given, so the distance travelled is unknown. Unsupported and Major kept, confidence Medium | — |
| C-08 (Major, headline) | Bias immunity is decisive against drift | yes | none | — |
| D-02 (Major) | The literature shows Dhot ≫ Dcold in TMDCs; the paper restricts the statement to carriers "Before dissipating their excess energy" | no (the review said super-diffusion was reported only in silicon) | verdict lowered to Partially Supported; severity lowered to Minor | Results p. 6–7 ("Before dissipating their excess energy into the crystal lattice, these hot carriers possess a diffusion coefficient…"): the paper limits the claim to the hot phase, and C-019/C-020 support it there for TMDCs. Once correctly sourced the premise stands; the conclusions built on it fail for other reasons (D-01, E-04) |
| D-03 (Major) | As D-01 | yes | none | — |
| D-04 (Major) | As D-01 | yes | none | — |
| E-02 (Major, Contradicted) | The gap reduces the decay phase space even where energy conservation allows it | partly (Klemens rate depends on frequency ratio) | answered with evidence: re-reading C-001 Fig. 3, the 24–25 meV products lie on the LA/TA branches near K and M, where the acoustic density of states is high; "severely impedes" is not what the cited dispersion implies. Kept | — |
| E-03 (Major) | The mJ cm⁻² excitation favours a hot-phonon bottleneck, and C-006 shows hot phonons in MoS2 | yes (E-03) | none; C-006 places it at ≈ 0.6 ps | — |
| E-04 (Major) | A qualitative picture taken from III–V physics | yes | none | — |
| E-05 (Major) | A bi-exponential assignment may legitimately differ between flakes | no criterion in the paper | none; the independent fit confirms that the plotted values need different components | — |
| E-06 (Major, headline) | Values agree within τPTE error bars at all thicknesses | yes | none | — |
| E-09 (Major) | General lattice-dynamics expectation for heavier anions | yes (no source, no measurement) | none | — |
| E-10 (Major) | MoSe2 is faster as predicted | yes (metal, thickness differ) | none | — |
| F-02 (Major) | As F-01 | yes | none | — |
| F-06 (Major) | Two independent techniques give the same time constants | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The review said transient super-diffusion was reported in silicon, not in a TMDC; two TMDC studies exist | Added C-019 and C-020 (abstract, confirmed); D-02 re-judged; D-01 and D-05 literature extended; synthesis I-1, Sections 2, 4, 6, Appendices A–C, checklist "Relevant work", ref_14 and ref_21 updated | 03_scrutiny/group_D.md, 06_synthesis.md, 01_checklist_and_references.md, 04_references/ref_14.md, 04_references/ref_21.md, citations.json | D-02, D-01, D-05 | D-02: Unsupported/Major → Partially Supported/Minor |
| 2 | Au-side currents stated as 40–75 % of peak; Fig. 2d gives 29–77 % | Corrected | 03_scrutiny/group_C.md, 06_synthesis.md, 00_extraction.md | C-05 | no |
| 3 | C-05 called the 2 µm amplitude fall "about the size of a focused spot" while computing a 0.69 µm diffraction-limited spot | Rewritten to give the authors' reading and why the scan still does not fix the distance travelled | 03_scrutiny/group_C.md, 06_synthesis.md | C-05, D-01 (I-1) | no |
| 4 | "20–100 times" for 14–70 ps vs 0.6 ps | "about 20–120 times" | 03_scrutiny/group_D.md, 06_synthesis.md, 05_methods.md | D-01 | no |
| 5 | A-01 did not consider the linear Islow of Fig. 3f | Added and answered | 03_scrutiny/group_A.md | A-01 | no |
| 6 | B-02 did not consider the optical 3-dB convention | Added and answered, with the Phase 7 re-measurement | 03_scrutiny/group_B.md | B-02 | no |
| 7 | "translate to" was not verbatim | "translating to" | 03_scrutiny/group_B.md, 06_synthesis.md | B-03 | no |
| 8 | Paper refs [8], [11], [17], [18], [22] mentioned in phases 3–6 had no entries | Added C-021–C-025 (metadata, unverified); Appendices B and C updated | citations.json, 06_synthesis.md | F-03, F-06, A-03 | no |
| 9 | I-1 heading listed D-02, now Minor | D-02 moved to Section 4 | 06_synthesis.md | D-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error; the only wrong statement about the literature, item 1, was removed from group_D.md, ref_14.md and ref_21.md).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-012, C-013, C-014 (paper refs [14], [21], [28], no record found): the paper's super-diffusion and MoSe2-cooling citations; the review states only that they could not be found.
- C-016: the nearest record to [21] (identification only).
- C-017, C-018: benchmarks for checklist items P-26 and P-25; B-02 rests on the decibel definition, not on C-018.
- C-021–C-025 (paper refs [8], [11], [17], [18], [22]): F-03's remark that slow responses are common in gain-dominated phototransistors such as [8]; F-06's remark that [11] concerns graphene; the LT-GaAs method background (A-03, Methods); the mis-cited title of [22].
No Contradicted verdict or Critical severity rests on an unverified source: E-02 and F-03 rest on C-001 and C-003 (full text, confirmed) and the paper; D-01, E-07 and F-01 rest on locations in the paper.
