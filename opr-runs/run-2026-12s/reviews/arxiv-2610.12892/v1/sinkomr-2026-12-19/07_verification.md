# Verification log

Done in a fresh context: yes (a separate sub-agent that had the phase files and the review folder but not the reasoning that produced them)
Web access: yes

## 1. Sources

Sources opened in Phase 7 (arXiv PDFs downloaded and searched with pdftotext; Crossref and nature.com for records and abstracts):

- C-001 [8] Song et al., arXiv:2504.21086: full text. Found: "This jump vanishes at the transition temperature. The overall photocurrent amplitude also decreases as temperature is increased, which indicates the magnetic origin of the photocurrent"; NiI2 helix "protected by U2⊥T"; "an even-period commensurate spiral retains Tτ symmetry"; T_N,2 = 59.5 K; the CPGE along the ferroelectric polarization "approximately two orders of magnitude lower" than along Qy; NiI2 is a type-II multiferroic with "spin-induced ferroelectric polarization"; the text also lists contact photovoltaic, Dember and photon-drag effects as other contributions. So [8] describes NiI2 as an incommensurate helix protected by U2⊥T, not as a T t-based magnet, as B-03 says. Valid.
- C-002 [28] Wang et al., arXiv:2601.06738: full text. The quotation is in the main text (p. 5, followed by superscript reference 65) and the Extended Data Fig. 9 caption reads "For the cycloid state, the ICPGE remains positive during the application of both positive and negative electric fields". Electrodes are "at a 45° angle to the polarization direction"; 405 nm laser; DyScO3 (110) substrate. Valid. The paper's ref. [28] is cited only in the list "25–29" (p. 2): confirmed in the paper text. Correction: the review said [28] uses a thinner film (40 nm); [28] states 40 nm for the SIO/BFO sample, ~100 nm in an LPFM caption, and "identical conditions" for the Pt/BFO devices, so thickness is not shown to differ (reworded everywhere).
- C-003 [39] Mitscherling et al., arXiv:2603.09736: full text. "The spin splitting ∆(k) = E1(k) − E2(k) yields a strong angle dependence, vanishing for collinear order and becoming maximal for orthogonal magnetic moments"; Eq. (3) gives Δ ∝ |kx sin φ|. Valid for the commensurate model; the review's use is correct.
- C-004 [10] Priessnitz et al., arXiv:2603.19107, C-005 [9] Yamada et al., arXiv:2502.10386, C-006 [2] Hellenes et al., arXiv:2309.01607: opened; the recorded quotations were searched for. C-006's quotation was not verbatim (the abstract reads "Abundant and robust realizations ... non-relativistic"); corrected in citations.json. C-004 and C-005 quotations found.
- C-008 [26] Meisenheimer et al. and C-009 [27] Pal et al.: not found in Phase 4 (wrong DOI tried). Located in Phase 7 by Crossref (doi:10.1038/s41467-024-47232-5 and doi:10.1002/adfm.77954); abstracts read. [26] supports the locking of the cycloid to the polarization through switching in broad terms and reports NV imaging of the cycloid; [27] concerns an expanded cycloid period in clamped epitaxial films and does not address locking.
- Record checks by `verify_citations.py`: 22 of 23 entries match; C-023 ([30]) has no identifier and no Crossref match.

Errors found in sources and their use:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Hellenes et al. [2] | abstract | error in the recorded quotation (a word dropped) | other | quotation corrected in citations.json; no argument depends on the wording |
| C-002 | Wang et al. [28], as used in the review | full_text | error in the description (film thickness said to differ) | other | description reworded in synthesis, D-03, ref_28; the conclusion (context, not contradiction) is unchanged |
| C-008, C-009 | [26], [27] | none in Phase 4 | the DOI tried for [26] in Phase 4 was wrong; both sources were listed as unreachable | other | located and abstracts read; statuses updated |

Valid: C-001, C-003, C-004, C-005 (abstract), C-007, C-010 to C-017 (records only; unverified by the rubric), plus the added C-018 to C-023 (records only; C-023 not found). C-001 to C-005 and C-008 are confirmed.

Entries added because the review cites them (record checks in Phase 1): C-018 [24] Elcoro, C-019 [29] Husain, C-020 [3] Brekke, C-021 [41] Kurz, C-022 (arXiv:2411.00717, the record behind the paper's ref. [23]), C-023 [30] Huang (no identifier).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01, I-2 | λ ≈ 63 nm from q = (−0.0045, 0.0045, 0) | 62.6 nm | Primitive rhombohedral cell, α = 60°, a_c = √2·5.63195 Å = 7.964 Å; reciprocal vectors have length √3·2π/a_c; \|q\| = 0.0045·\|b2 − b1\| = 0.0045·2√2·2π/a_c = 0.01004 Å⁻¹; λ = 2π/\|q\| = 62.6 nm. The result depends on the unit convention (units of 2π/a0 Cartesian would give 88 nm); the statement now carries that assumption. [28] independently gives "∼ 62 nm" for BFO. | yes, with the assumption stated |
| I-2, C-02 | attenuation exp(−2πd/λ) ≈ 1 % (draft C-02 block: 0.8 %) | 0.86 % | exp(−2π·47.7/63) = 0.0086; range 0.0070-0.0105 for λ = 62-64 nm, d = 46.4-49.0 nm | ≈ 1 % yes; 0.8 % changed to 0.9 % in C-02 |
| A-04 (draft I-3, Major) | top pair ≈ 40 ± 10 meV, next pair ≈ 65 ± 10 meV, "no plotted value reaches 100 meV" | top pair ≤ 45 meV (SOC on: 56), second pair ≤ 104 meV (SOC on: 106) | Extracted the curve centre of the four bands at each pixel column of the 300-dpi crop (script verify/bands.py; 355 px/eV left panel, scale from the 0 and −0.4 eV ticks) and took the maximum of E1(k) − E2(k) per pair: top 0.045 eV at x = 185, second 0.104 eV at x = 150 (SOC off); 0.056 and 0.106 eV (SOC on). The draft compared band maxima (−0.08/−0.12, −0.40/−0.47 eV) instead of the splitting at fixed k. | **No: error.** A-04 corrected, see sections 5 and 6 |
| A-04 | neighbouring Fe moments rotate ≈ 0.03-0.04 rad (≈ 2°) | 0.028 rad (1.6°) | 2π·r/λ with r = nearest-neighbour projection on q ∥ ⟨110⟩ = 0.396 nm/√2 = 0.28 nm: 2π·0.28/63 = 0.028 rad = 1.6°; the draft's 0.40 nm is not a projection of any NN vector on q | corrected |
| A-04 | effective scale ≈ 1-3 eV | 1.6-3.7 eV | 45 meV/0.028 = 1.6 eV; 105 meV/0.028 = 3.7 eV (draft: 40-100 meV over 0.03-0.04 rad) | order of magnitude agrees; numbers updated |
| D-03, I-1 | j ∝ P̂ × s; P = [1 1̄ 1] gives (−1, −1, 0), P = [111] gives (1, −1, 0), sum (0, −2, 0) ∝ −[010] | same | Cross products P × [001] computed numerically: (−1, −1, 0), (1, −1, 0), sum (0, −2, 0). Group-theory check: for C3v (C3 about z plus the mirror x → −x, j polar, s axial) the invariant second-rank pseudotensor space β_ij (j_i = β_ij s_j) is one-dimensional, β_xy = −β_yx, i.e. j = β (ẑ × s); the form is covariant under the cubic parent operations that relate the two 71° domains (P polar × s axial = polar). Equal-area domains are assumed (as in the paper's net-vector argument). Net in-plane P: [1 1̄ 1] + [111] = [2 0 2], in-plane [100]; the sum is perpendicular to it. | yes |
| C-04 | [1 1̄ 1] to [111] is 70.5°, q [110] to [11̄0] is 90° | 70.53°, 90° | arccos(1/3) = 70.53°; arccos(0) = 90° | yes |
| D-01 | Fig. 2d: I_CPGE ≈ −115 / +85 pA at 90° / 270° | −112 / +80 pA | Readings from the 300-dpi crop: θ = 90°, I_total(45°) ≈ −40, I_total(135°) ≈ +185: (−40 − 185)/2 = −112; θ = 270°: +5 and −155: (5 + 155)/2 = +80. Fig. 2e fit ≈ ∓175 pA (a data point at 90° ≈ −215) | yes (within ±10 pA); the 1.5-2× difference between Figs. 2d and 2e stands |
| E-01 | Fig. 3c: I_CPGE ≈ +40 and −40 pA | +40 / −42 pA | +300 kV/cm: I_total(45°) ≈ 345, I_total(135°) ≈ 265 gives +40; −300 kV/cm: ≈ 425 and ≈ 510 gives −42.5 | yes |
| E-01 | Fig. 3d: plateaus ≈ +36 / −40 pA, crossings ≈ −100 and +90 to +110 kV/cm, seven points per branch | same | Read from the crop: blue branch +41, +36, +38, +36 (0 to 300), +1 at −100, −30 at −200, −40 at −300; orange −40, −40, −44 (0), −10 at +100, +13 at +200, +36 at +300; −28 at −100 | yes |
| E-02 | mean photocurrent changes by ≈ 200 pA between the poled states | 197 pA | mean of the 13 I_total points read from Fig. 3c: ≈ 350 pA at +300 kV/cm and ≈ 547 pA at −300 kV/cm | yes |
| P-33, D-03 | 405 nm = 3.06 eV | 3.061 eV | 1239.84/405 | yes |

## 3. Quotations

All 28 claim texts were compared with `paper_raw.txt` by `build_claims.py` (21 exact, 2 matched as words only, 5 not found) and by hand: the 5 not found (A-08, E-03, F-01, F-03, F-04) differ only by PDF line-break hyphen loss ("pwave", "wellcorrelated", "roomtemperature") or by a superscript reference number inside the text ("route to¹⁰ward"); the 2 "words only" (A-02, C-05) differ by an inserted footnote number ("2, 24") and by the "∼" sign. A further 72 short quotations from the paper in the scrutiny blocks and synthesis were searched mechanically: 27 were not found in the paper text, all of them quotations from other sources ([8], [10], [28], [26]) or the review's own wording, figure labels ("Stray field (Gauss)", "Iso-B signal", read on the figure crops), phrases split by superscripts or page numbers ("polarization P"), or the "15° increments" sentence (degree sign encoding); each paper quotation in a Major block was found by hand. Quotations from [8] and [28] in the review were confirmed in the opened full texts (section 1). Page locations were not re-derived for every quotation; those checked (p. 2-5) were correct.

## 4. Consistency

Verdict, severity and confidence were compared between the scrutiny blocks, Appendix A of the synthesis and `claims.json` (built by `build_claims.py`, which reports no mismatch). Before repair they agreed. After repair: A-04 is Supported (no severity); C-02 and C-04 are Minor; the synthesis table, the headline table and the Major list were updated. `build_claims.py` reported one problem on the first attempt (A-04 headline Partially Supported with severity Minor: the rubric requires Major for such a claim); it was resolved by correcting the verdict (section 5). The statement in the Summary and in section 3.2 of the synthesis that the Major findings are I-1 and I-2 was updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 (draft Major, I-3) | "Splitting" is the energy difference at the same k, E1(k) − E2(k), as in [39]; Fig. 1e shows ≈ 100 meV between the second pair of bands | no (the draft compared band maxima) | verdict raised to Supported, severity none; the draft I-3 Major finding was withdrawn and kept as a note (the main text's "two highest" bands split by ≈ 45 meV) | Fig. 1e,f (p. 2): E1(k) − E2(k) of the second pair reaches ≈ 104 meV (SOC on ≈ 106 meV); abstract states "approximately 100 meV" |
| C-02 (draft Major) | The map is used for stripe contrast and q direction; the σ⊥ and handedness arrows are derived "based on the symmetry analysis" (p. 3); NV imaging of the BFO cycloid is established ([26] abstract) | partly | severity lowered Major → Minor; the verdict stays Partially Supported ("directly visualizing ... rotation behavior" is overstated) | p. 3: "the equivalent spin splitting direction is along the [112] direction" "based on the symmetry analysis of Fig. 1a"; Fig. 2b caption. The conclusions do not rest on the map showing the sense of rotation; C-03 carries that issue |
| C-04 (draft Major, Low) | Fig. 3a shows the before/after/back maps with a self-consistent 70.5°/90° geometry; Fig. 3d shows switching; [26] says q changes only in specific switching events | partly | severity lowered Major → Minor | Fig. 3a and Fig. 3d (p. 5): the switching is shown by the loop; PFM after poling and quantified stripe orientation are a caveat on a descriptive statement, and handedness is rated in C-03 |
| C-03 | The locking of chirality to P through the inverse DM interaction is stated as a premise (p. 4, refs. 25-27), not as a measurement, and [26] supports the coupling being maintained through switching | yes, in I-2 and the B-02 block (assigned by the locking rule) | none; the rubric rule that a headline claim with a narrower form standing is Major applies; the review text now says that the abstract of [26] supports the locking in broad terms | p. 4 and Fig. 3 caption ("observed by SNVM"): the caption presents the flip as observed, which the maps cannot show |
| D-03 | The [010] direction was derived from the cycloid before the measurement, matches to within the plot reading, and [8] uses the same method | yes (derivation of the polar-lattice alternative) | none; derivation re-verified (section 2); [28] added as a consistency check (below) | not applicable |
| D-04 | β is a phenomenological tensor; its dependence on the spin polarization is the standard argument of [8] | yes ("asserted without derivation or calculation") | none | not applicable |
| E-02 | The sign follows poling; linearity in the spin polarization follows from the CPGE formula and [8] | yes (I-1) | none | not applicable |
| E-04 | The four-step chain is established by A-08, the CPGE, the poling and the sign flip together | yes (blocked by D-03, E-02) | none | not applicable |
| F-01 | The experiments show a CPGE with the direction predicted by the p-wave state and its reversal with poling, as in [8] | yes | none (a narrower form, the symmetry and DFT result plus a switchable photocurrent, stands: Major, not Critical) | not applicable |
| F-03 | "Platform" means a candidate system with calculation and a switchable signature | yes | none | not applicable |
| Reply to the I-1 alternative from [28] | "[28], with the same set-up, finds that the pristine cycloid's CPGE does not reverse with field polarity, so a polar-lattice response reversing with P cannot explain Fig. 3" | partly (the review said "not a contradiction") | answered with evidence: the polar-lattice form j ∝ P̂ × s applied literally to [28]'s stated P states ([111] and [11̄1], electrodes along y at 45° to P) gives the same j_y for both states, so no sign change there; the geometry reading is uncertain and is marked as such. Added to the D-03 block and I-1 | [28] main text and Fig. 4 caption (electrodes along y at 45° to P) |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-04 / I-3: the review compared band maxima (≈ 40 and ≈ 65 meV) and said that no plotted value reaches 100 meV; the splitting at fixed k reaches ≈ 104 meV for the second pair and ≈ 45 meV for the two highest | A-04 rewritten, Supported, with the main-text labelling slip noted; draft Major finding I-3 withdrawn from the Major list and kept as a Minor note; Q-5 in the extraction corrected; order-of-magnitude estimate redone (0.028 rad, 1.6-3.7 eV) | 03_scrutiny/group_A.md, 06_synthesis.md, 00_extraction.md, 04_references/ref_39.md, claims.json | A-04 | yes: Partially Supported (Major) → Supported |
| 2 | C-02 rated Major although the paper derives its arrows from symmetry | severity Minor, defence check added | group_C.md, 06_synthesis.md, claims.json | C-02 | severity only |
| 3 | C-04 rated Major although Fig. 3a/3d give self-consistent geometry and the switching | severity Minor, defence check added | group_C.md, 06_synthesis.md, claims.json | C-04 | severity only |
| 4 | Attenuation "≈ 0.8 %" | 0.86 % ≈ 0.9 % with the range and the strained-film remark | group_C.md, 06_synthesis.md | C-02 | no |
| 5 | The q-to-wavelength conversion did not state its unit assumption | assumption stated; [28]'s "∼ 62 nm" added | group_A.md, 06_synthesis.md | A-01 | no |
| 6 | [28] was said to use a thinner film | reworded (thickness not clearly different); the [28] geometry check added | group_D.md, 04_references/ref_28.md, 06_synthesis.md | D-03 | no |
| 7 | C-006 quotation not verbatim | quotation corrected | citations.json | none | no |
| 8 | [26] and [27] listed as unreachable because of a wrong DOI | located; abstracts read; entries C-008 (confirmed, broad support for locking) and C-009 (confirmed only for the period statement) updated; B-02 text in the synthesis updated | citations.json, 06_synthesis.md, 04_references/ref_26.md, ref_27.md, 01_checklist_and_references.md | B-02, C-03 | no |
| 9 | Sources cited in phase files without a citations entry ([24], [29], [3], [41], the record for [23], [30]) | entries C-018 to C-023 added (all unverified, records only) | citations.json, 06_synthesis.md | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error: the "40-65 meV" reading, the "no plotted value reaches 100 meV" statement, the "40-nm film" difference and the wrong DOI for [26] are gone from the active text (the wrong DOI appears only in ref_26.md as the record of what Phase 4 tried, and the draft readings only in the notes that describe the correction).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [25] Bhattacharjee (C-007, record only) and the full texts of [26] and [27] for the locking of chirality to polarization (B-02, C-03); the BFO photovoltaic and cycloid benchmarks C-010 to C-017 (checklist and context only; B-01, A-01 background values rest on recall and the opened [28] for the ≈ 62 nm period); background references C-018 to C-023 (records only; no finding rests on them). No Major finding rests on an unverified source: I-1 rests on C-001 to C-003 (full text) and on the review's own derivation, I-2 on the paper's text and figures with [26] (abstract) as context.
