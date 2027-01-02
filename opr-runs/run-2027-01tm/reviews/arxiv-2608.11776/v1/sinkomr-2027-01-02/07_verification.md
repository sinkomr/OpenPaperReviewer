# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001 to C-015 (15 sources). `verify_citations.py` reported 15 matches. All 15 quotations were found in the text of the copies read in this run; C-007, C-009, C-012 and C-013 span two-column line breaks and were confirmed by hand. The copies behind Critical, Major and Contradicted findings (C-001 to C-005, C-010, C-011) were searched again for the statements attributed to them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, quoted intensities | 5×10⁻⁵ μB | 5.3×10⁻⁵ μB | sqrt(3.02e-5 / 1.17e5) × 3.3 | yes |
| B-03, plotted residual | 0.12 μB, 2.0° | 0.12 μB, 2.0° | sqrt(0.43 × 0.8 × 20/5500) = 0.035; × 3.3 | yes; σx−σy residual changes sign, one-sided σx−σz gives 1.4–1.7° (added) |
| F-01, Curie estimate | 0.039 μB | 0.0386 μB | 0.5 × 2.22² × 0.6717 K/T × 7 T / 300 K | yes |
| C-01, M_a−M_b against r | 510, 340, 260; zero at 0.98 | 460–540, 270–340, 190–260; zero at 0.94–0.98 | k = r f²(Q3)/f²(Q1), f² ratio 0.80–0.84; M_a = (325/k − 0.59×550)/0.41; M_b = 220; scale 1.355 | partly; restated as ranges |
| C-04, M_a−M_b above 4 meV | excess at 5–6 meV as large as 2 meV signal | −210 (4), +570 (5), +350 (6), −270 (7), +220 (8) | read from Fig. 3j | excess not systematic; finding revised |
| D-03, correlation length | plotted ξ ≈ 2π too large | ξ_H ≈ 4.5 a (300 K), 1.8 a (450 K); ξ_L ≈ 0.66 c | a/(2πh), h = 0.035, 0.09, 0.24 read from Fig. 4i,j | yes |
| E-05, 400 K | line through origin and 9 T point | −4.9 at 2.4 T | −10 − (−19/9 × 2.4); high-field slope would leave about −7 | yes, from images of Ext. Data Fig. 2d and Fig. 1c |

## 3. Quotations

All 41 claim texts were matched against the paper text: 38 exact. B-05, C-01 and D-03 were not matched because of line-break hyphenation in the extraction ("cantinginduced", "lowenergy", "outof-plane"); each was confirmed by hand at its location. The paper sentences quoted in I-1 and E-01 were checked by hand.

## 4. Consistency

No differences between blocks, synthesis table and `claims.json` before the changes below. The blocks, registry and `claims.json` were regenerated after them. Counts now: 4 Critical, 13 Major, 17 Minor; 7 Supported, 17 Partially Supported, 12 Unsupported, 5 Contradicted.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 Critical | A spin nematic is broken spin-rotation symmetry and may come from spin-orbit coupling (p. 3) | no | answered with evidence: that symmetry is then already absent | — |
| E-04 Critical | The Nernst effect is known from refs. 40, 41 | yes | none | — |
| G-02 Critical | The text says "could" | yes | none | — |
| G-03 Critical | Stated with "may" | yes (later "compelling evidence") | none | — |
| B-01 Major | C-type c-axis order is clear | yes | none | — |
| B-03 Major | The signed residual integrates to near zero | partly | answered with evidence (σx−σz residual) | — |
| B-05 Major | The ARPES canting (10°) is excluded | yes | none | — |
| C-01 Major | Global r = 0.75 ± 0.02 is well determined | partly | answered with evidence | — |
| C-03 | Only the A-site differs, and anisotropy needs spin-orbit coupling | partly | verdict Unsupported to Partially Supported; severity Critical to Major | p. 14 (Ca/Yb comparison) and p. 15 (spin-orbit interaction): a spin-orbit origin stands; only the role of Yb is unshown |
| C-04 | σy ≈ σz above 4 meV at both wave vectors | no | verdict Contradicted to Partially Supported; severity Major to Minor | Fig. 3b,f, and Fig. 3j where M_a−M_b changes sign: compatible with isotropy within scatter |
| C-08 Major | The control would resolve a Yb-sized effect | no | added to the block; severity kept (headline rule for a narrowed claim) | — |
| C-10 Major | The sentence refers to AFM ordered BaFe2As2 and cites four papers | no | answered with evidence (ref. 50 ordered state also has M_a ≠ M_b); confidence High to Medium | — |
| D-02 Major | "Approximately" below 400 K | yes | none | — |
| E-01 Major | The AHE is visible below 400 K | no | verdict Contradicted to Unsupported (severity unchanged) | Fig. 1f: data stop at 400 K, so an onset is neither shown nor excluded above it |
| E-03 Major | Page 17 calls the CaMnBi2 AHE small but finite | yes; abstract says absent | none | — |
| E-05 Major | Low-field amplitudes are unaffected | yes | none | — |
| F-01 Major | Crystal-field data show bulk Yb3+ | yes (presence, not fraction) | none | — |
| G-04 Major | "Well below T_N"; only the low-energy window is gapped | no | answered with evidence (Fig. 3i); confidence High to Medium | — |
| G-06 | A conjecture in the Conclusions | partly | severity Major to Minor | p. 20, "could be attributed"; no other conclusion rests on it |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Garbled literature line on ref. 47 | Rewritten: a diffraction study that does not address spin-excitation anisotropy | group_C | C-08 | no |
| 2 | Ref. 55 said not to be opened beyond identification | It was read; statement corrected | group_C | C-01 | no |
| 3 | r-sensitivity given as single values | Ranges, form-factor assumption and global fit stated | group_C, synthesis | C-01 | no |
| 4 | C-04 rested on two energies of a scattering quantity | Re-judged | group_C, registry outputs, synthesis, claims.json | C-04 | yes |
| 5 | E-01 called Contradicted without data above 400 K | Re-judged | group_E, synthesis, claims.json | E-01 | yes |
| 6 | C-03 severity against the headline test | Re-judged; moved to Major | group_C, synthesis, claims.json, citations.json | C-03 | yes |
| 7 | G-06 rated Major | Minor; issue I-10 moved to section 4 | group_G, synthesis, claims.json | G-06 | no |
| 8 | C-10 omitted the words "AFM ordered" context | Both states of ref. 50 reported | group_C, synthesis, ref_50 | C-10 | no |
| 9 | Unopened ref. 65 described as reporting a result | Description removed | group_G | G-07 | no |
| 10 | Figure had cropped fragments; caption said "published" | Figure rebuilt; caption reworded | figures, synthesis | E-05 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. The form-factor ratios used in the r-sensitivity estimate (C-01, I-5) and the canting estimate (B-03, I-6) are stated assumptions of the review, not taken from an opened source. The paper's refs. 49, 51, 52–54, 56, 57, 65 and 78 were not opened; the review draws no statement about their content.
