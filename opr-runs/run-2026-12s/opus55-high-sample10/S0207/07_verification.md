# Verification log

Done in a fresh context: yes (separate sub-agent)
Web access: yes

Order of work: `citations.json` was built from Appendix B of the synthesis and a search of every phase file (only C-001 to C-010 are used; no other outside source is cited). `verify_citations.py` was run on it (10 of 10 records match), then `build_claims.py --paper paper_raw.txt --write` (0 problems; 4 claim texts flagged for a hand check, section 3), before any further reading.

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Arana et al., PRB 102, 104405 (2020) [paper's 22] | metadata | could not open | — | keep as unverified; no verdict rests on it (C-02 is judged on Fig. 2b and C-002) |
| C-009 | Rezende et al., PRB 102, 054435 (2020) [paper's 50] | metadata | could not open | — | keep as unverified; no verdict rests on it |
| C-010 | Hildever et al., Appl. Opt. 63, 4518 (2024) [paper's 49] | metadata | could not open | — | keep as unverified; D-07 rests on paper locations and C-005, not on it |

For C-008 to C-010 the DOI records were confirmed (Crossref); the Crossref records carry no abstract, and arXiv title searches found no preprint.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). Records confirmed by identifier for all seven (arXiv API metadata, including journal references and DOIs, and Crossref via `verify_citations.py`). The sources behind Critical, Major or Contradicted findings were reopened from the cached full texts and the quoted passages found: C-001 (γ_e/2π = 28 024.951 3861 MHz T⁻¹; h = 4.135 667 696 × 10⁻¹⁵ eV Hz⁻¹; μ_B = 5.788 381 7982 × 10⁻⁵ eV T⁻¹), C-002 ("1.07 THz and 140 GHz", abstract), C-003 (λ = 8.8, 9.4, 11 nm for 1–50 nm; "the decay of VISHE slows at tNiO > 50 nm", p. 4), C-004 (no mention of NiO or of non-reciprocal optics anywhere in the text), C-005 (2M at 1490 cm⁻¹; band gap 3.6 eV; 2M softening of 20 cm⁻¹). C-006 and C-007 support only Minor findings; their recorded quotations were found in the source and support the statements attached to them.

One description was narrowed, not an error in the source record: C-005's ≈20 cm⁻¹ 2M softening is between (001) and (111) films, not between spots on one film. The synthesis (I-3) said that on a textured film "the 2M band can move by ≈20 cm⁻¹" at a different spot, which the source does not show. Corrected in place (section 6, #4); the source supports the statement as now written.

## 2. Numbers

All recomputed with CODATA 2022 constants [C-001]. Figure values were re-read from the figures embedded in the PDF (extracted at their native resolution, 189–228 ppi), by locating the frame lines, dashed lines and markers in pixels.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02; I-2 | hΔf_αβ ≈ 3.9 meV (Fig. 2b: 1.07, 0.13 THz) | 3.89 meV (3.68–4.09) | 4.1357 × 10⁻¹⁵ eV s × 0.94 × 10¹² s⁻¹. Fig. 2b re-read: y-axis 85.3 px/THz, α at 1.07 THz, β ≈ 0.13–0.15 THz | yes |
| C-02 | 2.6 × 10⁻⁷ eV ↔ 60 MHz; factor ≈1.5 × 10⁴ | 60.5 MHz; 1.55 × 10⁴ | 2.6 × 10⁻⁷ / 4.3 × 10⁻¹⁵; 0.94 × 10¹² / 6.05 × 10⁷ | yes |
| C-02 | 2.6 × 10⁷ eV larger by 6.7 × 10⁹ | 6.7 × 10⁹ | 2.6 × 10⁷ / 3.89 × 10⁻³ | yes |
| C-02, C-01 | Satoh: Δf 0.93 THz = 3.85 meV; modes 4.4 and 0.6 meV | 3.85; 4.43; 0.58 meV | h × (1.07 − 0.14) THz; h × 1.07 THz; h × 0.14 THz | yes |
| C-03 | γ_e/2π = 2.80 GHz/kOe; paper 10³ too small | 2802.5 MHz/kOe | 28 024.95 MHz T⁻¹ ÷ 10 kOe T⁻¹ | yes |
| C-05 | stated inputs give 2.96 × 10⁻⁷ eV | 2.958 × 10⁻⁷ eV | 2π × 2.8 × 10⁶ × 4.3 × 10⁻¹⁵ × 5.2 × (400/532) | yes |
| C-05 | correct γ gives 2.96 × 10⁻⁴ eV (synthesis: 3.0 × 10⁻⁴) | 2.96 × 10⁻⁴ (2.85 × 10⁻⁴ with exact h) | same with γ = 2π × 2802.5 × 10⁶ s⁻¹ kOe⁻¹ | yes |
| C-05 | with λ = 7.14 µm: ratio 0.056, value 2.2 × 10⁻⁸ eV | 0.0560; 2.20 × 10⁻⁸ eV | 0.400/7.14 | yes |
| C-06; I-2 | energies differ by 13 to 10⁴ | 13.1 and 1.31 × 10⁴ | 3.89 × 10⁻³ / 2.96 × 10⁻⁴; 3.89 × 10⁻³ / 2.96 × 10⁻⁷ | yes |
| D-04; I-1 | Stokes light at 574.8 and 572.4 nm; Δλ = 2.4 nm | 574.81, 572.38 nm; 2.43 nm | 10⁷/(18 797.0 − 1400); 10⁷/(18 797.0 − 1326) | yes |
| D-04; B-03 | 10⁴/1326 − 10⁴/1400 = 0.40 µm | 0.399 µm | 7.541 − 7.143 | yes |
| D-03; B-03 | Fig. 3b end points give 74.3 cm⁻¹ | 74.3 cm⁻¹ | 10⁴/7.14 − 10⁴/7.54 | yes |
| D-04 | λ_s ≈ 7.4 µm | 7.35 µm | (4.0 × 10⁻⁵ cm / 74 cm⁻¹)^½ | yes (rounded) |
| B-02; I-1 | Fig. 3a peaks 7.14 and 7.56 µm; reciprocals of 1407, 1325, 1001 cm⁻¹ = 7.11, 7.55, 9.99 µm | 7.13 and 7.56 µm; 7.107, 7.547, 9.990 µm | Fig. 3a frame 4 µm at x = 43.5 px, 12 µm at 490.5 px (0.01790 µm/px); dashed lines at x = 218.5 and 242.2 px | yes |
| D-02; D-03 | Fig. 4b 2M at 1407 ± 7 and 1325 ± 7 cm⁻¹; shift 82 ± 10 | 1408 and 1326 cm⁻¹; 82 cm⁻¹ | frame 0 at x = 672 px, 2400 at x = 1150 px (5.02 cm⁻¹/px); dashed lines at x = 952.5 and 936 px | yes |
| B-03; I-1 | 20 ramp points on a line, rms 0.0008 µm, max 0.0015 µm; 7.142 → 7.521, plateau 7.542 µm | rms 0.00078 µm, max 0.0015 µm; 7.141 → 7.520, plateau 7.541 µm | marker centroids, y-axis 722 px/µm (1 px = 0.0014 µm); linear least-squares fit | yes |
| D-02; I-3 | 2M shift 9–10 meV ≈160 × Zeeman (0.06 meV) | 9.17 and 10.17 meV; 0.0579 meV; ratios 158 and 176 | 74 and 82 cm⁻¹ × 0.12398 meV/cm⁻¹; 2 × 5.788 × 10⁻⁵ eV T⁻¹ × 0.5 T | yes |
| C-08 | exp(−200/7) = 3.9 × 10⁻¹³; exp(−200/11) = 1.3 × 10⁻⁸ | 3.90 × 10⁻¹³; 1.27 × 10⁻⁸ | direct | yes |
| Random: B-01, E-01 | photon energy at 532 nm 2.33 eV; at 7.14 µm 0.174 eV | 2.331 eV; 0.1736 eV | 1239.84 eV nm / λ | yes |
| Random: D-01 | offsets from Kaur ≈87 ± 3 cm⁻¹ | 89, 85, 83, 90 (mean 86.8) | 720 − 631; 894 − 809; 1084 − 1001; 1490 − 1400 | yes |
| Random: C-04 | h 4.0% high | 3.97% | 4.3 / 4.1357 − 1 | yes |
| Random: E-05 | zone-centre modes ≈5 and 36 cm⁻¹ | 4.7 and 35.7 cm⁻¹ | f / c | yes |
| Random: B-02 | 0.42 µm at 7 µm ≈ 6% of photon energy, ≈10 meV | 5.7%; 9.6 meV | 1239.84/7140 − 1239.84/7560 nm⁻¹ eV | yes |

Every number that a Critical or Major finding or a Contradicted verdict rests on was reproduced.

## 3. Quotations

All 35 claim texts were matched mechanically against `paper_raw.txt` by `build_claims.py`: 31 exactly, 2 as words only, 2 not found. Checked by hand:

- C-02 and C-05 (words only): the PDF prints the exponents as a superscript "7" that the text extraction flattens to "107"; the registry's quotation note explains the "10^7" spelling. Wording, constants (2.8 MHz/kOe, 4.3 x 10-15 eVs, 5.2 kOe, 532 nm, 400 nm) and location (p. 5, p. 7) verified in the text.
- D-01 and E-07 (not found): verbatim except for words split across a line by a hyphen ("two-magnon", p. 8; "nano-oscillators", p. 3), which the raw extraction joins as "twomagnon" and "nanooscillators"; the layout extraction shows the hyphens at line ends. Verbatim and correctly located.

Other quotations from the paper used by Critical or Major findings were checked in the text and located: "a power level chosen to minimize laser-induced heating" (p. 4), "primarily governed by the ferromagnetic component" (p. 6), the Fig. 3 caption sentences (p. 7; the 532 nm sentence and the "ruling out random or thermally induced" sentence), "74 cm⁻¹, corresponding to a wavelength variation of about 400 nm" (p. 8), "Δλ = 400 nm is the measured spectral shift, ΔH = 5.2 kOe" (p. 7). No quotation was found to be altered or mislocated. Not checked by hand: quotations used only by Minor or Supported claims, beyond the mechanical match.

## 4. Consistency

`claims.json` was built with `build_claims.py --write` from the registry and the blocks, and rebuilt after the block edits of section 6. No claim's verdict, severity or confidence differs between its scrutiny block, Appendix A of the synthesis and `claims.json`. Counts agree: 7 Supported, 6 Partially Supported, 16 Unsupported, 6 Contradicted; 11 Critical, 7 Major, 10 Minor. Each Critical or Major claim appears in exactly one issue heading in section 3 of the synthesis. Appendix B statuses match `citations.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 (Unsupported, Critical) | The 532 nm laser is the excitation; the spectrometer and mid-IR photodiode (p. 4–5) record the 4–12 µm signal. | yes, in B-01 (alternative (a)); no source of 4–12 µm light is described anywhere in the paper | none | — |
| B-02 (Unsupported, Critical) | The shift is plain in Fig. 3a, and its agreement with the Raman shift (p. 8) confirms it. | yes, in B-02 and D-04; the agreement is a units identity whose independence is not shown | none; wording on independence narrowed (section 6, #1) | — |
| B-03 (Unsupported, Critical) | Fig. 3b shows a clear, monotonic 400 nm shift with saturation. | yes, in B-03 (identity of the plotted quantity, the paper's own conversion on p. 8, lack of scatter, re-measured in section 2) | none | — |
| B-04 (Unsupported, Major) | The 5 mW power was "chosen to minimize laser-induced heating" (p. 4), and the plateau from 5.0 to 6.8 kOe in Fig. 3b is not what coil heating that keeps growing with current would give. | partly: the 5 mW point was answered (no temperature measured); the plateau was not | answered with evidence: added to B-04 and I-3. The plateau weighs against coil heating only, and only if the field really rises above 5 kOe; it is not the reason the caption gives, and laser or ambient temperature differences and spot changes remain untested. Verdict and severity unchanged | — |
| C-02 (Contradicted, Critical) | The exponent is a typographical error. | yes, in C-02: no exponent turns 2.6 into the 3.9 meV of Fig. 2b | none | — |
| C-03 (Contradicted, Critical) | A unit slip (per Oe written as per kOe); the intended constant is the electron's. | yes, in C-03 and C-05: with the correct γ the expression gives 3.0 × 10⁻⁴ eV, still not 10^7 eV and 13 times below the magnon splitting | none | — |
| C-05 (Contradicted, Critical) | 10^7 should read 10⁻⁷; the values are of the right order. | yes, in C-05: 1.1 and 1.6 are not 2.96 with either sign | none | — |
| C-06 (Contradicted, Critical) | Read with negative exponents, our stated inputs give 2.96 × 10⁻⁷ eV, close to the 2.6 × 10⁻⁷ eV quoted for ΔE_αβ: the two are comparable. | no, not explicitly | answered with evidence: added to C-06 and I-2. That agreement needs both γ 10³ too small (C-03) and a ΔE_αβ that contradicts the paper's own Fig. 2b by 1.5 × 10⁴ (C-02); correcting either removes it. Verdict and severity unchanged | — |
| C-08 (Partially Supported, Major) | Even with λ = 11 nm, transmission through 200 nm is ~10⁻⁸. | yes, in C-08: the arithmetic is accepted; what is assumed is single-exponential decay to 200 nm, against which C-003 reports slower decay above 50 nm | none | — |
| D-02 (Partially Supported, Major) | The phonons are unchanged (Fig. 4b), so the instrument is stable; the only change is in the magnetic 2M band. And the orientation effect the review cites is only ≈20 cm⁻¹. | partly: the phonon point was answered in D-02 (rules out uniform drift only); the 20 cm⁻¹ point was not | answered with evidence: D-02 and I-3 now say that the orientation effect in C-005 is ≈20 cm⁻¹, about a quarter of the difference, and was shown between films, not spots. Heating and sample motion remain untested, so the verdict and severity are unchanged | — |
| D-04 (Contradicted, Critical) | "400 nm" means the change in vacuum wavelength of a photon carrying the 2M energy; a mid-IR measurement of the same excitation would put its features at the Fig. 3 positions, so the agreement is physical. | no, not explicitly (Appendix C noted that replotting is not established) | answered with evidence: added to D-04, I-1 and section 1. Read so, the conversion is arithmetically right, but the set-up has no source of light at those wavelengths (p. 4–5; B-01), and the paper itself divides this Δλ by λ_Laser = 532 nm (p. 7), treating it as a shift of the 532 nm light, for which the variation is 2.4 nm. The review's statement that Fig. 3 "is not independent" of Fig. 4 was narrowed to "is not shown to be independent". Verdict and severity unchanged | — |
| D-07 (Unsupported, Major) | Only 2M shifts while phonons are fixed (Fig. 4b, p. 8–9): the effect is magnonic. | yes, in D-07: that localises the change to a magnetic band but does not show the field caused it | none; the C-005 wording corrected (section 6, #4) | — |
| E-01 (Partially Supported, Major) | Py saturates below 0.1 kOe (Fig. 1d) while the shift grows to 5 kOe (Fig. 3b), so Py's optical response cannot produce it. | yes, in E-01: that depends on the field direction in the Fig. 3 measurement, which the paper does not state (the only field direction given is the 300 Oe in-plane field during deposition, p. 3); checked in the text | none | — |
| E-02 (Unsupported, Critical) | Two kinds of measurement agree and the phonons are fixed: that is direct evidence of field control. | yes, in E-02 and I-3 | none; wording on independence narrowed | — |
| E-03 (Unsupported, Critical) | The systematic shifts in Figs. 3 and 4 are themselves the evidence of strong coupling. | yes, in E-03: coupling is not quantified and the two shifts are the same energy shift in two units | none | — |
| E-04 (Unsupported, Major) | Δλ is proportional to ΔE_M-O through the p. 7 expression. | yes, in E-04: that expression is contradicted (C-05) | none | — |
| E-05 (Unsupported, Major) | The zero-field magnon gap (Fig. 2b, [C-002]) is real. | yes, in E-05: the premise is accepted; no argument links the zone-centre gap to the zone-boundary 2M shift | none | — |
| E-06 (Unsupported, Critical) | A promising platform needs only a demonstrated effect. | yes, in E-06: it rests on E-02 | none | — |

Severities re-rated on the rubric's tests alone. B-01, B-02, B-03, D-04: if right, the 400 nm optical shift of the title and abstract does not stand in any form the evidence supports (Critical). C-02, C-03, C-05, C-06: if right, the abstract's energy of order 10^7 eV and its comparability with the magnon scale do not stand in any form (Critical); the strongest reply to C-06 was examined above and does not rescue it. E-02, E-03, E-06: no narrower causal statement is supported (Critical). D-02, E-01: a narrower form stands (Major). B-04, C-08, D-07, E-04, E-05: each requires a headline claim or a stated conclusion to be narrowed or given evidence it lacks (Major). No verdict and no severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The review said Fig. 3 "is not independent" of Fig. 4, which Appendix C itself says is not established: a genuine mid-IR measurement of the same excitations would also put features at the reciprocal Raman positions | Narrowed to "is not shown to be independent", with the reason (no IR source described; Δλ divided by λ_Laser on p. 7) | 03_scrutiny/group_D.md, 03_scrutiny/group_E.md, 06_synthesis.md (section 1, I-1 heading and text, I-3), claims.json (rebuilt) | D-04, E-02 (summaries), I-1 | no |
| 2 | D-04 did not state or answer the strongest author reply (energy-equivalent wavelength) | Reply and answer added to D-04 Alternatives | 03_scrutiny/group_D.md | D-04 | no |
| 3 | C-06 did not address the coincidence 2.96 × 10⁻⁷ eV vs 2.6 × 10⁻⁷ eV under negative exponents | Reply and answer added to C-06 and I-2 | 03_scrutiny/group_C.md, 06_synthesis.md | C-06 | no |
| 4 | C-005 described as showing that the 2M band "can move by ≈20 cm⁻¹" at a different spot of a textured film; the source shows a ≈20 cm⁻¹ difference between (001) and (111) films | Reworded in D-02, D-07 and I-3: 2M depends on film orientation (≈20 cm⁻¹ between films), about a quarter of the observed difference; spot-to-spot variation not shown | 03_scrutiny/group_D.md, 06_synthesis.md, citations.json (C-005 note and quote) | D-02, D-07 | no |
| 5 | B-04 did not address the Fig. 3b plateau as an argument against coil heating | Reply and answer added to B-04 and I-3 | 03_scrutiny/group_B.md, 06_synthesis.md | B-04 | no |
| 6 | Plain-language summary called 4–12 µm "far infrared" and said the shift "turns out to be" a re-expressed scattering measurement | "mid-infrared"; the 400 nm described as a light-scattering shift re-expressed in a unit that makes it ≈170 times the actual change in the scattered light's wavelength (400/2.4 = 167) | 06_synthesis.md | none | no |
| 7 | Appendix B said statuses were provisional | Marked final after Phase 7 | 06_synthesis.md | none | no |
| 8 | C-008 and C-009 references lacked titles | Titles added from the DOI records | citations.json | none | no |
| 9 | D-01 claim text was 63 words, over the rubric's 60-word limit (reported by `validate_review.py`) | Opening clause "The first four bands are of vibrational origin:" replaced by an ellipsis; the rest is unchanged and verbatim | 02_claims_registry.md, 03_scrutiny/group_D.md, claims.json (rebuilt) | D-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error). The unverified sources C-008, C-009 and C-010 are cited only where the review says they were reached as records.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-008 (Arana et al., [22]): the paper's citation for the zone-centre magnon splitting (C-01, C-02). The review's verdicts there rest on Fig. 2b and C-002, not on it.
- C-009 (Rezende et al., [50]): the paper's named basis for the Raman method and part of the [41–50], [44–50] and [39, 50, 52] ranges (D-02 method, B-05, C-05, C-06). The review records only that its title concerns IrMn3; no verdict rests on it.
- C-010 (Hildever et al., [49]): the paper's citation for D-07 and part of the same ranges. D-07 is judged on Fig. 4b and C-005; no verdict rests on it.
No Contradicted verdict and no Critical severity rests on an unverified source.
