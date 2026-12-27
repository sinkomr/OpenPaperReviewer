# Verification log

Done in a fresh context: yes
Web access: yes

Phase 7 was done by a separate agent that had the phase files but not the reasoning behind the review. Its model could not be separated from the existing `run.json` entry: the tool reports the model as Claude Sonnet 5.5 (`claude-sonnet-5-5`, the same as the existing entry), but the reasoning-effort setting was reported only as an unlabelled number (10) that does not map to a rubric level, so `models` was left unchanged and the effort of the Phase 7 agent is not independently recorded.

## 1. Sources

All 14 records match their identifier lookup (`verify_citations.py`: 14 matches, after C-012 to C-014 were added). Only sources whose result is error or could not open are listed.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Johannsen et al., PRL 111, 027403 (2013) | metadata | could not open | none (no open copy found by an arXiv title and author search) | stays unverified; no finding rests on it |
| C-006 | Patel et al., Nano Lett. 15, 5932 (2015) | metadata | could not open | none | stays unverified; used only as an unopened comparator in B-07 and C-06 (C-06 is judged through C-002) |
| C-010 | Ohta et al., PRL 109, 186807 (2012) | metadata | could not open | none | stays unverified; A-04 and D-01 rest on the paper's own numbers |
| C-011 | Man et al., Sci. Adv. 7, eabg0192 (2021) | metadata | could not open | none | stays unverified; checklist benchmark only |
| C-014 | Brihuega et al., PRL 109, 196802 (2012) | abstract | opened, does not contain the cited statement | none (the review attaches no claim to it) | stays unverified; the paper's particle–hole-symmetry statement rests on it, and B-05 now says so |

Valid: C-001, C-002, C-003, C-004 (full text, re-opened in this phase), C-007, C-008, C-009, C-012, C-013 (abstract; five sources, of which C-007, C-008 and C-009 were upgraded from unverified in this phase and C-012, C-013 added), 9 sources in all.

What was checked for the four sources behind the Major findings (all re-fetched in this phase):

- C-001 (arXiv:1401.6663): the quotation is verbatim in the introduction. The binding energy is "0.49eV below the EGT" at 21.8° (first principles) and in a 5° model; the text says the model "may not be fully compatible" with the large-angle results and that exciton A could be "not completely dark and not perfectly bound". The text contains no nm length (searched for nm, Å, extent, radius). The review's statements hold, including C-07 "Partially Supported".
- C-002 (Nat. Commun. 10, 1445): the quotation is verbatim; the paper reports "0.5–0.7 eV with θ = 7.5° to 16.5°", the 1.05 ps for a 7.9° domain, measurements at 295 K, and cites Liang et al. for the dark state. The statements attached in B-05, C-05 and C-06 hold.
- C-003 (arXiv:1402.6503): the abstract quotation is verbatim. The review attached it to "the paper follows a published extraction method"; the paper's momentum-integrated Fermi-edge fit with an MDC-minimum background is closest to the MDC-integration method [31] recommends. [31] states that a single EDC at k_F underestimates T_e in its simulation, which the review had not noted; no verdict depends on it. Access raised from abstract to full_text (abstract, introduction, method comparison and conclusions read).
- C-004 (arXiv:2012.15328): the quotation is verbatim; the source supports the Fourier relation between the momentum distribution and the real-space density. It does not contain the "4 ln 2/Δk" factor, which the B-07 block had called "the relation used in [20]"; corrected (that factor is the Fourier transform of a Gaussian).

## 2. Numbers

Constants: ħv_F = 6.582 eV Å (v_F = 10^6 m/s), k_B = 8.617 × 10^-5 eV/K. Scripts: `/root/opr-work/S0072/v7/recalc.py`.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03 | 30 ± 11 meV | 30 ± 11.4 meV | 93 − 63; √(9² + 7²) | yes |
| A-04 / Summary | n = 2.9 and 6.4 × 10^11 cm^-2, difference 3.4 × 10^11, ± 1.2 × 10^11 | 2.92, 6.35, 3.44, ± 1.27 × 10^11 | n = (E_D − E_F)²/(π (ħv_F)²), degeneracy 4; k_F = E/ħv_F = 0.0096, 0.0141 Å^-1 | yes |
| A-07 | k_F used = 1.36 and 1.42 times that implied; 7.4 × 10^11 cm^-2; v_F ≈ 0.74 × 10^6 m/s | 1.358, 1.416; 7.35 × 10^11; 0.736 × 10^6 m/s | 0.013/0.0096; 0.02/0.0141; (0.02² − 0.013²)/π; 0.063/(0.013 × 6.582) | yes |
| A-01 / D-01 / B-06 | K_b–K_t separation 0.267 Å^-1; width 1.5 times it | 0.2672 Å^-1; 0.4/0.2672 = 1.50 | 2 (4π/3a) sin 4.5°, a = 2.46 Å, K = 1.7028 Å^-1 | yes |
| B-07 | 4 ln 2/0.4 Å^-1 = 0.69 nm | 0.693 nm | 2.7726/0.4 Å^-1 = 6.93 Å | yes |
| B-05 | box centre 0.26 eV, lower TB minimum 0.64, separation 0.38, C centre 0.84 (0.58 above X_A) | re-read at 800 dpi: X_A box 0.07–0.43 (centre 0.25–0.26), C box 0.66–1.02, TB minima 0.65 and 1.03; separation 0.38–0.39; C–X_A 0.58 | tick calibration 321 px/eV in the 1.5× enlarged crop (ticks at 0, 1, 2 eV) | yes (±0.02 eV) |
| B-06 | Lorentzian retains 12–17% at 0.134 Å^-1 for half width 0.05–0.06 Å^-1 | 12.2% and 16.7%; 4.8% if 0.03 (full-width reading) | Γ²/(Γ² + 0.134²) | yes, but the review did not state that 1/l is read as a half width; added to B-06 |
| B-06 | MDC centre k_x ≈ −0.1 Å^-1 (±0.03) | −0.08 (peak of the Gaussian and mid-point of the FWHM arrow, −0.28 to +0.12) | re-looked at 400 dpi | within the stated uncertainty; B-06 no longer rests on the offset |
| D-07 | 0.088 V/nm; 0.056–0.12 | 0.0882; 0.056–0.121 V/nm | 30 mV/0.34 nm; (30 ± 11 mV)/0.34 nm | yes |
| E-03 | F0 = 0.766, F = 0.754 mJ/cm² | 0.7656, 0.7540 | 8 × 92 nJ/(π × 0.17 mm × 0.18 mm) × cos 10° | yes |
| E-04 | F_P/β = 1.7 × 10^7 K (3.4 × 10^7 K); 1700 K (3400 K) if J cm^-2 K^-1 | 1.70 × 10^7 (3.41 × 10^7); 1705 (3409) | 7.5 J/m² / 4.4 × 10^-7 (2.2 × 10^-7); × 10^-4 | yes |
| E-04 | C_e ≈ 1.6 × 10^-6 J m^-2 K^-1 at 1000 K | 1.63 × 10^-6 (undoped graphene, 3 × 2.296 k_B (k_B T)²/(ħv_F)²) | as stated | yes |
| D-02, D-03 | 900 K difference "in both analyses"; ratios 1.52 and 1.46; 8 times the fit errors | 860 K (2500 − 1640) and 900 K (2850 − 1950); 1.524, 1.462; 860/115 = 7.5 | √(100² + 57²) = 115 K | yes (860 K in the main analysis) |
| D-03 peak T_e, Figs. 4, 11, 13 | Fig. 4 bottom ≈ 2500, top 1550–1640; Fig. 11 ≈ 2850, 2500, 1950; Fig. 13 ≈ 2400 | re-read at 400–800 dpi: Fig. 4 bottom marker 2460 (error bar to 2570), top data 1650, top fit curve 1530; Fig. 11 bottom ≈ 2900, QFMLG ≈ 2520, top ≈ 1980; Fig. 13 ≈ 2380 (error bar to 2470) | y calibration 0 K and 2500 K ticks (0.495 px/K at 800 dpi) | yes, within ±100 K |
| C-02, C-04 (I-2): tail occupancy, bottom-layer T_e | 0.43, 0.25, 0.07 at 0.3, 0.5, 1 ps | 0.45, 0.26, 0.07 | f(0.25 eV; T)/f(0.25 eV; T_peak), µ = −20 meV; T_e read from Fig. 4: 2460 (peak), 1420, 1110, 745 K | slightly different; corrected to 0.45, 0.26, 0.07 |
| same, top-layer T_e | 0.23, 0.12, 0.04 (T_e 900, 750, 600 K) | 0.27, 0.11, 0.04 (T_e re-read as 950, 740, 600 K; peak 1650) | same formula | the 0.3 ps value was 0.23 from a 900 K reading; corrected to 0.27 (0.31 if the fit-curve peak 1530 K is used); still decays faster than X_A (0.45) |
| same, sensitivity | ±0.05 for ±10% in T_e | 0.40–0.49, 0.23–0.32, 0.05–0.09 (bottom, ±10%); µ from −0.04 to 0 changes 0.3 ps by 0.42–0.49 | as above | yes |
| C-02 | C box (0.85 eV) 0.04 at 0.3 ps | 0.049 | same formula, E = 0.85 eV | yes (0.05) |
| D-06 | top (1640/2400)³ = 0.32, bottom (2500/2400)³ = 1.13, gain/loss ≈ 20%; finite slit 0.47, 1.48, ≈ 90% | 0.319, 1.130, 0.19; 0.475, 1.482, 0.92 | T_e³ ratios | yes |
| D-08 | e^(30 meV/kT_e) = 1.15–1.26 for 2500–1500 K | 1.149, 1.190, 1.261 (kT_e 0.215, 0.172, 0.129 eV) | exp(0.030/k_B T) | yes (kT_e range 0.13–0.22, not 0.14–0.22; corrected) |
| D-08 | electronic energy ≈ 8 mJ/m² at 2500 K vs ≈ 170 mJ/m² absorbed | 8.5 mJ/m²; 172 mJ/m² | U = 2.296 (k_B T)³/(ħv_F)²; 0.023 × 7.5 J/m² | yes |
| D-08 | net charge ≈ 2 × 10^12 cm^-2, σ = 3.8 mC/m², ΔV ≈ 0.15 V, 5 times the built-in 0.03 V | not reproduced. Using 0.5 eV per electron: top-layer deficit 5.1 mJ/m² → 6.4 × 10^12 cm^-2, 0.39 V (13 times); bottom-layer gain 0.98 mJ/m² → 1.2 × 10^12, 0.075 V (2.5 times); finite slit 5.1 × 10^12, 0.31 V (10 times) | n = ΔU/(0.5 eV); ΔV = n e d/ε0, d = 0.34 nm | no: the stated inputs do not give 2 × 10^12; corrected to 1–6 × 10^12 cm^-2, 0.07–0.4 V, 2.5–13 times. The conclusion (a transfer of the needed size would exceed the 30 mV bias) is unchanged |
| D-05 | vHs transition ≈ 1.7 eV (ħv_F K θ) | 1.76 eV | 6.582 eV Å × 1.7028 Å^-1 × 0.157 rad | yes |
| B-03 / A-06 / Fig. 1d | splittings 0.39 and 0.40 eV vs 2Δ = 0.36 eV | 1.03 − 0.64 = 0.39; 0.95 − 0.55 = 0.40 | readings from Figs. 1d and 2a | yes |
| B-08 | X_A readings 0.6, 0.45, 0.3, 0.15 at 200, 300, 500, 1000 fs, offset ≈ 0.1 | re-read at 400 dpi: same within ±0.05; offset ≈ 0.1 at 2 ps | Fig. 2d | yes |

Figures re-looked at 400–800 dpi (pdftoppm into `/root/opr-work/S0072/v7/`): Fig. 2a, 2d, 2e (box energies, TB minima, MDC centre and width), Fig. 3, Fig. 4, Fig. 11, Fig. 13. The review's readings are right within its stated uncertainties. The Fig. 2a/2e geometry is also right: panels a–c are cuts along k_y through m, and Fig. 2e is an MDC along k_x, the K_b–m–K_t direction, so comparing its width with the K_b–K_t separation is valid.

## 3. Quotations

`build_claims.py` matched 33 of 38 claim texts exactly in the two-column text. The 5 not matched (B-07, C-04, C-05, D-04, D-09) were checked by hand against `paper.txt` and `paper.pdf` and are verbatim; the mismatch comes from column interleaving, line-end hyphenation ("ex-citon") and the "−1 )" superscript spacing. Of these only C-04 belongs to a Major finding. A further 30 or so quotations of the paper inside the scrutiny blocks and the synthesis ("would be indistinguishable from a layer-dependent", "provides only an approximate estimate", "not directly equivalent", "remarkable for a gapless semimetal", "No explicit interlayer coupling term is required", "strongly correlated", "Only the ratio", "additional intensity", "fixed from the high-resolution ARPES data", etc.) were matched mechanically against the whitespace-normalised text; all were found, except phrases that are not from the paper. The only phrases not found are quotations of outside sources ("not a straightforward task" is in C-003, and "a lower bound" is in C-002 and was matched there).

Locations: all page numbers checked by page-wise text extraction were right except the MDC-minimum background procedure and the "same energy and momentum range" sentence, which are on p. 6, not p. 7 (corrected in group D, ref_31, 05_methods, 00_extraction). The registry's "Appendix p. 7–8" for Figs. 9–11 covers p. 7–8 for the text and was left.

Not matched by the script and not on a Major finding: B-07, C-05, D-04, D-09 (all verified by hand as above).

One quotation was used incompletely: B-05 quoted the Appendix sentence "is not necessarily fulfilled" (particle–hole symmetry) without the sentence that follows it, "this symmetry breaking is sufficiently small to be neglected [5]" (Appendix p. 6; the same assumption is stated on p. 3). Corrected in B-05.

## 4. Consistency

Verdict, severity, confidence and tier were compared for all 38 claims between the scrutiny blocks (through `claims.json`, which `build_claims.py` builds from the registry and the blocks), and Appendix A of `06_synthesis.md`: no differences before the repair. After the repair B-05 is Minor in the block, in Appendix A and in `claims.json` (rebuilt). Counts: 18 Partially Supported, 14 Supported, 5 Unsupported, 1 Contradicted; severities 16 Minor, 14 none, 8 Major (9 Major before the repair); 9 headline claims, which match the Phase 0 list and the section 9 table. The group summaries in the scrutiny blocks (verdict counts) were re-counted and are right; they do not list severities. Block word limits were re-counted after the repair: every block is within 350 words (600 for headline claims). B-05, B-06 and D-08 were edited to stay within the limit.

## 5. Defence pass

Re-rating uses the rubric's severity tests alone, and the rule that a limitation the paper itself states is at most Minor unless the conclusions go on to ignore it.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 (was Major) | "We say 'only an approximate estimate' and 'same order of magnitude'; the CB minimum is taken from a TB model that reproduces the data, and particle–hole asymmetry is small here [5]." | partly: the review quoted the approximate-estimate sentence but omitted the particle–hole reply, and treated the reference as differently defined | severity lowered Major → Minor; verdict stays Partially Supported | p. 3 "provides only an approximate estimate of the binding energy" and "of the same order of magnitude as the predicted binding energy"; p. 3 and Appendix p. 6, "sufficiently small to be neglected [5]". The conclusion still stands as the paper hedges it; what remains is a missing uncertainty origin and a model-based reference (Minor on the rubric's test). The non-discriminating nature of the energy comparison is carried by C-01 and C-02, which stay Major |
| B-06 | "Fig. 2e shows one peak between the cones, not two peaks at K_b and K_t; Fig. 3 shows no X_A at the cones." | partly: the review gave the width, the different cut and delay and the tails, but not the single-peaked shape; its "centred off m" point was weak | answered with evidence: B-06 text corrected (offset not relied on; half-width assumption stated; single-peak shape acknowledged and why it does not settle it); severity and verdict kept | Fig. 2e (single Gaussian, FWHM 0.4 Å^-1, spanning both cones along the K_b–m–K_t line) and Fig. 3 (different cut, Δt = 150 fs, intensity at 0–0.7 eV along both cones). The paper gives no quantitative comparison and no k–E map, and the tails of the cone states (5–17%) are not excluded; "confined to the vicinity of m" needs narrowing to "single-peaked near m with a width of 0.4 Å^-1". This is one of the two legs of the abstract's headline, so Major |
| C-01 | "'Consistent with' is hedged; we compare with the predicted binding energy and k-space location." | yes, in Alternatives and Strongest reading (the strongest reading contradicted the verdict; reworded) | none (verdict and Major kept); wording corrected | Abstract and p. 3: the paper's own hedge is "consistent with" and "same order of magnitude"; the k-location leg is only partly established (B-06) and no prediction at 9° is compared. Headline Partially Supported → Major |
| C-02 | "We never claim proof: four observations, 'several experimental observations support this assignment'." | yes (Internal evidence: each is of the 'consistent with' kind; thermal tail) | none | p. 3 "We assign this feature to…" is unhedged and rests on four non-discriminating agreements. The thermal-tail estimate is the review's own and is stated as such (constant spectral weight assumed, which the TB model denies at m). Headline Partially Supported → Major |
| C-03 | "The conclusion says 'consistent with'." | yes | none | p. 4, conclusion lists "energy, lifetime, location in k space, and spatial extent", while p. 3 states the lifetime comparison "is not directly equivalent" and the energy "only an approximate estimate"; the conclusion does not carry those caveats. Headline Partially Supported → Major |
| C-04 | "We say the dephasing time 'is not directly equivalent to our population decay'; the thermal-tail argument needs spectral weight at m, which the TB model does not have, and C decays in 90 fs." | yes in part: the review states both the no-weight-at-m caveat and that C's fast decay is also predicted by the tail; it did not mention that the paper itself concedes non-equivalence | answered with evidence (paper's own caveat added to the block; numbers corrected); verdict and severity kept | p. 3 "Although this dephasing time is not directly equivalent to our population decay". That concession leaves the central objection untouched: the paper's own Fig. 4 predicts a decay of the same scale for any occupation at 0.25 eV, so the decay time cannot discriminate; the conclusion (p. 4) still counts "lifetime" among the matches, so the limitation is not carried into the conclusion. If the objection is right, C-03 and C-02 must drop the lifetime leg: Major, not Minor |
| D-06 | "We say redistribution 'would be indistinguishable from a layer-dependent excitation strength in our model'; we only say it 'points to'." | yes (Internal evidence quotes it) | none; summary and synthesis worded precisely: in the main analysis the bare-QFMLG gain is about a fifth of the top-layer deficit, in the finite-slit analysis about nine tenths | p. 4 gives the caveat, but the abstract and conclusion go on to "We attribute this asymmetry to field-biased ultrafast interlayer energy redistribution", so the limitation is not carried into the conclusion. Headline Partially Supported → Major. The finite-slit energy bookkeeping does close (92%), which the review already reported as such; the review's phrase "no matching gain" was too strong and is corrected |
| D-08 | "We say the field 'can bias' transfer under 'strongly non-equilibrium conditions'; [33, 34] show sub-100 fs transfer; carriers are not thermal so kT_e arguments do not apply." | yes in part: the review notes the non-thermal exception; its "electrons and holes together would avoid the charge build-up" was wrong for a static bias | answered with evidence: net-charge numbers recomputed (see section 2) and the electron–hole statement corrected; verdict and severity kept | p. 4 "can bias interlayer transfer" is a possibility statement and the abstract calls the field the driver ("driven by an interlayer electric field"); no calculation, measurement or per-layer carrier count is given, and the precedents are heterostructures of different materials ([33], [34] abstracts). The abstract's causal wording needs narrowing: Major |
| E-01 | "'Direct' refers to the momentum-resolved electron dynamics the technique gives; the body is hedged." | yes | none | Title versus p. 3 ("We assign") and p. 4 ("consistent with"); the exciton identification is inferred (C-02). Headline Partially Supported → Major |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-05 was Major on a limitation the paper states itself ("only an approximate estimate", "same order of magnitude"), and the particle–hole-symmetry reply [5] was left out; the review also called the reference "differently defined" without saying the CB minimum is the electron side of the same transition | severity lowered Major → Minor; reply and analogy added; the non-discrimination point left to C-01 and C-02 | `03_scrutiny/group_B.md`, `06_synthesis.md` (I-2 rewritten, B-05 moved to section 4, Appendix A), `claims.json`, `05_methods.md` | B-05 | severity only (Major → Minor) |
| 2 | C-01 "Strongest reading" said the claim "holds" as written, contradicting its verdict; and "defined differently" | wording reconciled (energy leg holds at order of magnitude, k leg only in part) | `03_scrutiny/group_C.md` | C-01 | no |
| 3 | B-06: the MDC offset from m was over-weighted; the half-width reading of 1/l was not stated; the single-peaked shape was not acknowledged | rewritten; offset no longer relied on | `03_scrutiny/group_B.md`, `06_synthesis.md` (I-1) | B-06 | no |
| 4 | B-07: the 4 ln 2 factor was attributed to [20] | corrected; [20] supports the Fourier principle only | `03_scrutiny/group_B.md`, `citations.json` (C-004 note) | B-07 | no |
| 5 | Thermal-tail numbers: top-layer 0.23 at 0.3 ps from a 900 K reading; bottom 0.43 and 0.25; C box 0.04 | 0.27 (T_e re-read as 950 K), 0.45, 0.26 and 0.05 | `03_scrutiny/group_C.md`, `06_synthesis.md` (I-2) | C-02, C-04 | no |
| 6 | C-04 did not mention that the paper concedes the dephasing time is "not directly equivalent" | added, with the point that the conclusion still lists the lifetime | `03_scrutiny/group_C.md` | C-04 | no |
| 7 | D-08: the net-charge estimate (2 × 10^12 cm^-2, 0.15 V, "five times") is not reproducible from the stated inputs; "electrons and holes together would avoid this" is wrong for a static bias; kT_e range 0.14–0.22 should be 0.13–0.22 eV; "band offsets of 100s meV" is not in the [33]/[34] abstracts | recomputed 1–6 × 10^12 cm^-2, 0.07–0.4 V, 2.5–13 times; statement corrected; sources described from their abstracts | `03_scrutiny/group_D.md`, `06_synthesis.md` (I-3) | D-06, D-08 | no |
| 8 | D-06 summary and synthesis said the bare-QFMLG reference "shows no matching gain", which holds only for the main analysis | worded as main analysis (≈ a fifth) versus finite-slit analysis (≈ nine tenths); section 2 gives both QFMLG/bottom peak pairs | `03_scrutiny/group_D.md`, `06_synthesis.md` (summary, section 2, I-3) | D-06 | no |
| 9 | Page references p. 7 for the MDC-minimum background and the ROI sentence (they are on p. 6) | corrected | `03_scrutiny/group_D.md`, `04_references/ref_31.md`, `05_methods.md`, `00_extraction.md` | D-01, D-02, D-03 | no |
| 10 | Citations: C-007, C-008, C-009 were recorded as unverified although their arXiv abstracts are readable; C-003 was recorded at abstract level; the sources [34], [27] and [5] the review names had no entry | C-007, C-008, C-009 opened and confirmed (abstract); C-003 raised to full_text; C-012, C-013 added and confirmed; C-014 added as unverified | `citations.json`, `06_synthesis.md` (header sentence, section 6, Appendix B, Appendix C) | none | no |
| 11 | `claims.json` | rebuilt with `build_claims.py --write` | `claims.json` | B-05 severity | — |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source had an error status; searches for the old values 0.15 V, "five times", "no matching gain", "band offsets of 100s", "defined differently", 0.23, 0.43 and "centred off m" found only the Phase 0 open question Q-3, which records a question and not a finding).

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them:

- C-005 Johannsen et al. 2013 (the 3TM benchmark): P-24 and P-25 in the checklist and Topic 5 of the methods. No finding rests on it.
- C-006 Patel et al. 2015: the expected-size comparison in B-07 and the paired citation in C-06; C-06 is judged through C-002 alone.
- C-010 Ohta et al. 2012: the "consistent with previous results [6]" remark in A-04 and the D-01 context; both rest on the paper's own numbers.
- C-011 Man et al. 2021: a checklist benchmark (P-21).
- C-014 Brihuega et al. 2012: the paper's particle–hole-symmetry assumption (B-05, A-06); the abstract does not contain that statement, so B-05 reports the paper's own sentence and calls the assumption unchecked.

No Critical severity or Contradicted verdict rests on an unverified source (the only Contradicted verdict, A-07, rests on the paper's own numbers, p. 2 against p. 9). No severity was raised. One severity was lowered: B-05, Major → Minor (reason and passage in section 5).
