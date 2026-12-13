# Review of "Energy- and momentum-resolved Cooper-pair emission from a cuprate superconductor"

| | |
|---|---|
| Paper | arXiv:2611.09857, version v2 (23 Nov 2026) |
| Notices on the paper | none found (arXiv landing page checked 2026-12-12 [C-007]; v2 comment: corrected minor errors in Figs. 2b and 4e) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports two-electron coincidence photoemission (2e-ARPES) from optimally doped Bi-2212 and identifies a peak at E1 = E2 = 0 and near zero pair momentum, present at 8.5–70 K and absent at 200 K, as Cooper-pair emission from the condensate; it also reports that the peak's width along the energy-difference axis grows on cooling and attributes this to scattering off collective excitations. The coincidence method is carefully built and the 8.5 K peak stands clearly above its bootstrap uncertainty (B-01), at the position the theory predicts (B-07, B-08). What is established only in part is the attribution: the single above-Tc control is at 200 K, the peak amplitude is never followed through Tc, no counts or true-to-random ratios are given, one sample series is shown, and the K = 0 concentration coincides with the centre of a symmetric acceptance (B-04, B-05, C-02). The mechanism for the linewidth change is a hypothesis that the paper's own SI does not claim to establish (E-03, E-04). The single most important gap is the absence of data between 70 K and 200 K on one cleave with un-normalized amplitudes.

**In plain language.** Theory predicts that one light particle can knock both electrons of a superconducting pair out of the material together, leaving a tell-tale signal. The authors built an instrument to catch electron pairs and see such a signal in a cuprate superconductor when it is cold, and not when it is warm. The signal is where theory says it should be, but they compared only very cold with very warm (200 K), so it is not yet shown that the signal switches off exactly when superconductivity does. Their explanation for why the signal changes shape on cooling is a possibility, not a demonstration.

## 2. What the paper establishes

- **The instrument and background method** (A-07, A-08, A-10; Topic 1). Pulse-tagged coincidence counting with accidentals estimated from neighbouring pulses, validated by a flat offset dependence (χ²red ≈ 0.88 on recomputation, A-08) and a featureless background map. This is the standard delayed-coincidence approach for pulsed ToF pair spectrometers [C-008].
- **Sample characterization** (A-01, A-02, A-06, A-11): Fermi surface and d-wave leading-edge gap consistent with optimally doped Bi-2212; the 2e acceptance regions contain the antinodes.
- **A coincidence peak at the origin at 8.5 K** (B-01), visible also at 30 and 70 K (Fig. 4), and **no peak at 200 K** (B-03).
- **A maximum of the K map at K = 0** (C-01).
- **Theory consistency** (B-07, B-08): the cited theory [33], read in full, predicts a zero-energy, zero-momentum condensate peak that vanishes in the normal state [C-002].
- **The width observations as plotted** (D-02 Supported; D-01, D-03 in part): the fitted anti-diagonal width of P(2) is larger at 8.5 K than at 70 K, while the diagonal width is unchanged; resolution and thermal broadening cannot cause such a change (E-01).
- **The SI V model** is derived correctly (E-07; Eq. 40 recomputed).
- **Novelty**: no earlier observation of the condensate peak was found (F-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**M1. Attribution to the superconducting condensate rests on one distant control and unquantified statistics** (B-04, B-05, B-06, F-01, F-03; Topics 1, 4, 5). The peak is present at 8.5, 30 and 70 K and absent at 200 K, more than twice Tc and above the pseudogap regime; nothing is measured between 70 and 200 K, and Fig. 4 normalizes each cut, hiding the amplitude's temperature dependence. At 200 K the whole correlated signal is suppressed (p. 3), and thermal smearing (≈ 4kBT ≈ 70 meV) alone would spread a feature at EF over several bins. The order of measurements, surface age, number of cleaves and samples, counts, acquisition times and true-to-random ratios are not stated, although the SI models the correlated signal as decaying in time (Eq. S16), and Supp. Fig. S4's caption says acquisition time is "chosen such that it maximizes P(2)". [33] also predicts a pair-breaking continuum with onset ≈ 2Δ and a normal-state onset at Δω = 0; neither is shown or discussed [C-002]. Resolution: un-normalized peak amplitude through Tc (e.g. 80–120 K) and on re-cooling, on one cleave, with excess counts; a second crystal.

**M2. Zero pair momentum is not distinguished from the acceptance** (C-02; Topic 6). The two acceptance windows are symmetric about Γ (Fig. 2a), so the measurable K values are centred and most numerous at K = 0. Fig. 3d has no acceptance normalization, control map or uncertainty. Resolution: acceptance-normalized K distribution, or the K map of a control window processed identically.

**M3. The energy zero of the 2e-ARPES axes** (A-03, B-02; Topic 2). EF is fixed from the nodal Fermi edge at single-ARPES kinetic energy (≈ 18 eV); 2e electrons have ≈ 7 eV. The transfer and its uncertainty are not given, nor is the resolution at the 2e settings (A-04). The physical distinction from pair breaking (≈ 2Δ ≈ 60–70 meV) is large, so only a large error would matter, but none is bounded. Resolution: Fermi-edge calibration at the 2e settings with uncertainty.

**M4. The linewidth trend may reflect processing and history** (D-01; Topics 3, 4, 7). The widths are of P(2), a squared excess (Eq. 2) with a positive noise floor; Lorentzians were fitted without background term or resolution convolution, with fit-covariance errors; the 70 K width is at the bin spacing; all three temperatures are below Tc; measurement order is unknown. Resolution: refit the signed excess with background and resolution, bootstrap errors, and repeat 70 K after 8.5 K.

**M5. The mechanism is stated more strongly than shown** (E-02, E-03, E-04). The abstract excludes "static disorder", which is not discussed anywhere (E-02); static gap inhomogeneity scales with Δ(T) and so is not obviously temperature-independent. "Can only arise from" collective degrees of freedom (E-04) excludes only resolution and thermal broadening. SI IV is qualitative and SI V is not fitted; SI V itself says the broadening indicates damping "and/or a temperature-dependent reweighting" and that conclusions about the mode need information "beyond the scope of this work" (p. 22). Neither model accounts for the constant E+ width. Resolution: fit the SI V model to the (E+, E−) maps at all temperatures and treat static-disorder broadening quantitatively.

## 4. Minor and cosmetic points

- A-04: the "better than 15-meV" resolution is not measured in the paper; [29], to which it points, could not be read and carries a corrigendum [C-003, C-004].
- A-05: that earlier failures were due to instrumental limitations is not shown; no earlier attempt on a superconductor is cited.
- A-07: pulse-to-pulse HHG flux fluctuations would add same-pulse excess that the l ≠ 0 test cannot detect.
- C-03: no limit is set on finite-K (PDW) weight, and PDW momenta may lie outside the acceptance.
- D-03: text gives ≈ 12 meV at 70 K; Fig. 4f shows ≈ 13.5 meV; the 30 K point is plotted near 33 K. Widths of P(2) are about 0.64× those of a Lorentzian excess rate, so the 70 K value is about resolution-limited along E− (√2 × 15 ≈ 21 meV ≈ 13.5/0.64).
- E-05, E-06, E-08, E-09: hypotheses and qualitative statements presented as implications.
- A-09 (Cosmetic): Supp. Fig. S5b caption says the grey region "encapsulates 2σ"; the band is ±1σ (±260 counts).
- Reference list (Cosmetic): [6], [18], [22], [36], [43] lack article numbers; [44] lacks a year.
- Fig. 3a,b and Supp. Fig. S3 appear smoothed; the method is not stated.

## 5. Concerns raised at intake

None: standard review.

## 6. References

- [33] Mahmood et al. 2022 (full text, arXiv v1): **Supports** the predicted zero-energy, K = 0 condensate peak, its absence in the normal state, and the finite-K PDW signature [C-002]. It also predicts a pair-breaking continuum the paper does not discuss.
- [20] Kouzakov & Berakdar 2003: **Could not access** beyond the abstract, which predicts one-photon Cooper-pair emission but does not show the specific zero-energy, below-Tc peak cited [C-001].
- [29] Zwettler et al. 2024: **Could not access** (metadata only); a corrigendum exists [C-003, C-004].
- All 45 reference records checked with a DOI matched (Phase 1).

## 7. Methods

Topic 1 (coincidence detection) is sound in design but lacks counts and true-to-random ratios. Topic 2 (energy reference, resolution): gap. Topic 3 (P(2) processing): the squared measure alters widths and weights; processing parameters not stated. Topic 4 (acquisition time chosen to maximize P(2)): undisclosed for the data shown. Topic 5 (temperature series, sample history, replication): main gap. Topic 6 (K acceptance): kinematics sound, analysis gap. Topic 7 (fits): no background, convolution or residuals. Topic 8 (availability): data on request; Source Data files referred to but not supplied.

## 8. What would settle the open questions

1. Un-normalized peak amplitude versus temperature across Tc (≈ 80–120 K) and on re-cooling, on one cleave, with excess counts and acquisition times (M1). Together with 2 and 3, the smallest set for the Major findings on the headline.
2. Acceptance-normalized K distribution or control K map (M2).
3. Fermi-edge calibration at 2e-ARPES settings with uncertainty, and resolution along E+ and E− (M3).
4. Signed-excess maps and cuts with Poisson errors; ε, bins, smoothing, stopping rule (Topics 3, 4).
5. Width analysis with background and resolution convolution, bootstrap errors, and a repeat at 70 K after 8.5 K (M4).
6. Reproduction on a second crystal; a flux-dependence test of the true coincidences.
7. Quantitative mechanism fits including static-disorder broadening (M5).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: peak in the 8.5 K map | established |
| B-02: peak at zero pair binding energy | established in part |
| B-03: no peak at 200 K | established |
| B-04: peak disappears in the normal state | established in part |
| B-05: observation of Cooper-pair emission | established in part |
| B-06: clear signature of the condensate | established in part |
| C-01: maximum at K = 0 | established |
| C-02: pairs with zero pair momentum | established in part |
| D-01: relative-energy width grows on cooling | established in part |
| D-02: total-energy width nearly unchanged | established |
| E-01: not resolution or thermal broadening | established |
| E-03: points to scattering off collective excitations | established in part |
| F-01: first energy- and momentum-resolved observation | established in part |
| F-03: establishes 2e-ARPES as a probe | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Optimally doped Bi-2212, Tc = 93 K | 1 | Supported | none | Medium |
| A-02 | Fermi surface as expected | 1 | Supported | none | Medium |
| A-03 | Fermi-level reference for 2e axes | 2 | Partially Supported | Major | Medium |
| A-04 | Better than 15 meV resolution | 1 | Cannot Evaluate | Minor | Medium |
| A-05 | Earlier failures instrumental | 2 | Unsupported | Minor | Medium |
| A-06 | 2e regions contain antinodes | 1 | Supported | none | Medium |
| A-07 | Offset pairs give accidental background | 1 | Partially Supported | Minor | Medium |
| A-08 | Offsets Poisson, χ²red = 0.891 | 1 | Supported | none | High |
| A-09 | Grey band is 2σ | 1 | Partially Supported | Cosmetic | High |
| A-10 | Background map structureless | 1 | Supported | none | Medium |
| A-11 | d-wave gap anisotropy | 1 | Supported | none | Medium |
| B-01 | Peak in 8.5 K map | 2 | Supported | none | Medium |
| B-02 | Peak at zero pair binding energy | 2 | Partially Supported | Major | Medium |
| B-03 | No peak at 200 K | 2 | Supported | none | Medium |
| B-04 | Peak disappears in normal state | 2 | Partially Supported | Major | Medium |
| B-05 | Observation of Cooper-pair emission | 2 | Partially Supported | Major | Medium |
| B-06 | Clear signature of the condensate | 2 | Partially Supported | Major | Medium |
| B-07 | Predicted by theory [20, 33] | 1 | Supported | none | High |
| B-08 | No binding-energy cost, zero-energy peak | 1 | Supported | none | High |
| C-01 | Maximum at K = 0 | 2 | Supported | none | Medium |
| C-02 | Pairs with zero pair momentum | 2 | Partially Supported | Major | Medium |
| C-03 | No PDW signature | 2 | Partially Supported | Minor | Medium |
| D-01 | Relative-energy width grows on cooling | 2 | Partially Supported | Major | Medium |
| D-02 | Total-energy width nearly unchanged | 2 | Supported | none | Medium |
| D-03 | FWHM ≈ 12 → 23 meV | 2 | Partially Supported | Minor | Medium |
| E-01 | Not resolution or thermal broadening | 2 | Supported | none | Medium |
| E-02 | Not static disorder | 2 | Unsupported | Major | Medium |
| E-03 | Points to collective excitations | 2 | Partially Supported | Major | Medium |
| E-04 | Can only arise from collective modes | 2 | Unsupported | Major | Medium |
| E-05 | Unique access to excitations | 2 | Unsupported | Minor | Medium |
| E-06 | (E1, E2) map a direct probe of modes | 2 | Unsupported | Minor | Medium |
| E-07 | SI V: broadening set by Γd and SΦ | 2 | Supported | none | Medium |
| E-08 | Condensate overcomes thermal suppression | 2 | Unsupported | Minor | Medium |
| E-09 | Cuprate features make fluctuations effective | 1 | Unsupported | Minor | Medium |
| F-01 | First energy- and momentum-resolved observation | 2 | Partially Supported | Major | Medium |
| F-02 | Condensate peak not previously observed | 1 | Supported | none | Medium |
| F-03 | Establishes 2e-ARPES as a probe | 2 | Partially Supported | Major | Medium |

Totals: 15 Supported, 14 Partially Supported, 7 Unsupported, 0 Contradicted, 1 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kouzakov & Berakdar, PRL 91, 257007 (2003) [ref 20] | abstract | confirmed |
| C-002 | Mahmood et al., arXiv:2108.04260 (2021), published as PRB 105, 064515 (2022) [ref 33] | full_text | corrected |
| C-003 | Zwettler et al., JESRP 270, 147417 (2024) [ref 29] | metadata | unverified |
| C-004 | Corrigendum to [29], doi:10.1016/j.elspec.2024.147440 | metadata | unverified |
| C-005 | Chiang et al., Prog. Surf. Sci. 95, 100572 (2020) [ref 17] | abstract | confirmed |
| C-006 | Berakdar, PRB 58, 9808 (1998) [ref 19] | abstract | confirmed |
| C-007 | Amir et al., arXiv:2611.09857v2 (2026), abstract page | full_text | corrected |
| C-008 | Kamrla et al., arXiv:2111.09203 | full_text | confirmed |

## Appendix C: Limits of this review

- Source Data files referred to in SI III D were not supplied and are not on arXiv; data are available only on request, so no number in Figs. 3–4 could be recomputed from data. Values were read from rendered figures.
- [29] (instrument paper) and its corrigendum were reached only as records; [20] only as an abstract; [33] was read as the arXiv v1 preprint, not the published version.
- References [34]–[43] were record-checked only; statements about them use the paper's own description.
- The novelty search (F-01, F-02) was a limited web search on 2026-12-12; one prior-work page (a university group page on double photoemission from superconductors) could not be opened because its host was outside the session's network allowlist.
- The review ran as a single agent (no sub-agent tool); Phase 7 was therefore not done in a fresh context.
