# Review of "High Characteristic Voltage YBCO Josephson Junctions Written With a Focused Helium Ion Beam"

| | |
|---|---|
| Paper | arXiv:2611.19718, version v1 (15 November 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-12) |
| Review | standard; 2026-12-12 to 2026-12-13 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da) |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports one Josephson junction written into a 40 nm YBCO film by a single 500 ions/nm line of focused helium ions, made with a modified process. It shows clear dc and ac Josephson behaviour, and a characteristic voltage ICR of about 930 µV at 1.6 K. That value can be recomputed from the plotted IC and R with the stated definitions (C-04), and it is comparable to the best He-FIB YBCO junctions in the literature (F-01). Three things are weaker than stated. The improvement over earlier junctions rests on one device and an undocumented baseline (C-05, F-03). The comparison is contradicted at 40–50 K, where the new values fall below the stated earlier range (F-02). "Excess current below 5 percent" holds at low temperature only (D-02). The hopping freeze-out mechanism is not tested by any measurement (E-04 to E-06). The most important reason is that a single device, with no dose series, carries the headline values, the process attribution and the barrier interpretation.

**In plain language.** The authors used a very fine beam of helium ions to draw a line across a strip of high-temperature superconductor, and this line made a Josephson junction, a key component of superconducting electronics. At 1.6 K this junction reaches a figure of merit of about 0.93 mV, which is good and in line with the best similar devices reported elsewhere. The paper does not show that the new fabrication process reliably gives better junctions than before, because only one device is reported. The physical explanation the authors give for how the junction behaves at different temperatures is plausible but untested.

## 2. What the paper establishes

- The junction shows Josephson behaviour by independent tests: zero resistance below ~52 K (Fig. 3b), a zero-voltage state with sharp switching (C-01), interference of IC with field for both polarities centred on a common background-field offset (D-01, D-03), and Shapiro steps at the correct spacing hf/2e = 42.4 µV with the zero-voltage current suppressed (D-07, D-08, D-10).
- ICR ≈ 930 µV at 1.6 K, recomputed as 186 µA × 5.0 Ω from Fig. 4(b) with the stated definitions (C-04). This is in the range reported for He-FIB YBCO junctions elsewhere (0.55–0.74 mV at 4.2 K, up to ~1 mV) [C-002] (F-01).
- Excess current is small at low temperature: the high-bias line extrapolates to a few µA, about 3% of IC at 1.6 K (C-02).
- IC(T) has two regimes, steep and nearly linear from 20 to 50 K (extrapolating to zero near 53–54 K) and flattening below ~10 K, much steeper than the Ambegaokar–Baratoff form (C-06, C-07). Thermal rounding is modest where IC falls steeply (C-08).
- The film is of good quality (A-01, B-02), and the barrier has a nearly temperature-independent resistance of a few ohms above the junction transition (B-03, B-04). That places it near the metal–insulator crossover by comparison with the same laboratory's earlier junctions (E-03, narrower form).
- A barrier damaged to a band-gap insulator would carry no measurable supercurrent (E-08), in line with high-dose He-FIB barriers in [C-002].
- Methods done well: the junction-writing recipe (beam settings, focus checks, patterning-software parameters) is given in unusual detail. The IC and R definitions are stated and applied consistently, and the raw IVs are shown. The paper says explicitly that its data do not separate the effects of the four process changes.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**3.2.1 One device carries the improvement and the process attribution (C-05, F-03).** The 929 µV junction is the only device reported. The earlier "typical" 200–400 µV is stated without data, device count or definitions. The same laboratory's published earlier junction has ICR ≈ 150 µV at 1.6 K [C-003]. That is consistent with "higher", but does not document the stated range. Device-to-device spread in He-FIB junctions is substantial [C-002], so one favourable device and an improved process would look the same here. Resolution: ICR for all junctions of the old and new processes, with the same definitions (Topic 5).

**3.2.2 "Consistently higher … over the same temperature range" is contradicted at 40–50 K (F-02).** Sec. III-B gives the earlier range as 200–400 µV "between 1.6 K and 50 K". Fig. 4(c) gives the new junction ≈195, 125 and 75 µV at 40, 45 and 50 K. Resolution: show the earlier ICR(T) curves.

**3.2.3 Excess current below 5% holds only at low temperature (D-02, D-06).** With Iexc = 5 µA at all temperatures, Iexc/IC is ≈3% at 1.6 K, ≈8% at 35 K and ≈30% at 50 K (Fig. 4b). The field-modulation bound of "about 5 percent" divides the 10 µA floor by the 180 µA peak-to-peak span of both polarities. Relative to IC at the same temperature (90 µA), the bound is ≈11%. Resolution: report Iexc/IC(T) from fits with uncertainties.

**3.2.4 The hopping freeze-out mechanism is not tested (E-04, E-05, E-06; also E-07, B-05).** No hopping law is fitted, and no model is fitted to IC(T). The one normal-state R(T) shown (Fig. 3b, 66–85 K) falls slowly on cooling, which is the metallic sign. The text's "weak upturn at low temperature" is not visible there. The 4.3 → 5 Ω rise used as the "signature" is a high-bias slope measured with superconducting electrodes over a window that, at 1.6 K, starts just above ICR. Its cause is not isolated. Other explanations remain open: an inhomogeneous barrier with parallel proximity and tunnel paths, or a proximity junction whose IC saturates. Low-temperature saturation of IC was reported before in He-FIB junctions and attributed to barrier width and resistance [C-007]. Non-hysteretic IVs are explained elsewhere by small capacitance [C-002]. The barrier-at-crossover part stands in a narrow form (E-03). The 10 kΩ per square number behind it could not be checked (E-01; [C-005], [C-006] unverified). Resolution: a dose series with R(T) and IC(T) fitted by single- and two-channel models.

**3.2.5 Significance at "elevated temperature" (F-04).** The large ICR is at low temperature. ICR is ≤ 200 µV at ≥ 40 K, and the supercurrent vanishes above ~53 K. The encouragement holds for circuits operated up to roughly 20–30 K.

## 4. Minor and cosmetic points

- B-06: the junction transition is given as "52(1) K by the same peak and FWHM definition", but the dR/dT peak in Fig. 3(b) is at ≈61 K with a width of ≈9 K. 52 K is where R reaches zero (Contradicted, Minor).
- B-01: Tc = 87(2) K, while the dR/dT peak in Fig. 3(a) is at ≈89 K.
- D-05: the claim that the shielded ICR values are "conservative" needs a residual field in the shield of ≈0.15 mT. At 20 K the unshielded IC (Fig. 6, ≈140 µA) matches the shielded IC (≈135 µA). The 40% difference at 35 K may be a run-to-run change.
- D-09: the oscillation of step widths with microwave amplitude is described, but only one amplitude is shown.
- C-03: small excess current alone does not show a tunnel-like barrier [C-002, C-001].
- A-03, E-02: the 1 nm barrier length is not derived. The same group has used ~3 nm [C-004, C-003], which still gives "a few ohms".
- Q-6: the plateau of ≈3.3 Ω (Fig. 3b) is below the 4.3 Ω at 50 K (Fig. 4b), and the difference is not discussed.
- "Residual resistivity ratio" for ρ(300 K)/ρ(100 K) is a non-standard name (cosmetic).
- The conclusion says the high-bias branch "extrapolates through the origin", while Sec. III-B gives a 5 µA intercept (cosmetic inconsistency).
- No uncertainties on IC, R, ICR or Iexc, and no data availability statement.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- [25] Müller et al. 2019 (full text) supports the literature comparison. It also shows that excess-current-free and non-hysteretic He-FIB junctions occur without the paper's mechanism [C-002].
- [12] Cybart et al. 2015 (preprint full text) supports its uses. It also gives the R(T)-sign criterion for metallic and insulating barriers that this review applied to Fig. 3(b) [C-001].
- [24] Parachikunnumal et al. 2026 (preprint full text) supports in part the Shapiro-step statement. It shows earlier junctions with ICR ≈150 µV (1.6 K) and ≈54 µV (30 K) [C-003].
- [11] White et al. 1988 and [13] Cybart et al. 2014 could be read only as abstracts. Neither abstract gives the 10 kΩ per square number for which they are cited (Could not access) [C-005, C-006].
- Not cited but relevant: Cho, Li and Cybart 2019 [C-004] (barrier length 3 nm; R ≈ 5.6 Ω, flat, at the middle of the transition).
- [14] Cho et al. 2018 was read as an abstract [C-007].
- [21]–[23] (AB, AH, Mott) were not opened. The numbers that depend on them were recomputed from the paper's own data.

## 7. Methods

Junction writing is described in detail (sound), but the barrier width is not derived (Topic 1). IC, R and Iexc definitions are stated and consistent, but have no uncertainties, no window-sensitivity check and no RCSJ fits (Topic 2). Transition temperatures do not match the stated dR/dT criterion on the plots (Topic 3). Field environment and separate runs leave a 40% IC discrepancy unexplained (Topic 4). The main limit is one device and no dose series (Topic 5). The mechanism is untested (Topic 6). The Josephson tests are sound (Topic 7). No data statement or uncertainties (Topic 8).

## 8. What would settle the open questions

There are no Critical findings. The smallest set that would resolve the Major findings is marked with an asterisk.

1. \* ICR at 1.6 K (and ICR(T)) for every junction made with the new process and a comparable set from the old process, extracted with the same definitions (C-05, F-02, F-03).
2. \* Iexc/IC at each temperature from fits, with uncertainties (D-02, D-06).
3. \* R(T) and IC(T) for a dose series around 500 ions/nm on one chip, fitted with proximity, tunnel and two-channel models. This should include the barrier R(T) above the junction transition, or in field (E-03 to E-06).
4. RCSJ fits or a window-sensitivity check for R at low temperature (C-04, E-06).
5. IC(B) inside the shield in the same cooldown as the IVs (D-05).
6. Shapiro step heights versus microwave power (D-09).
7. A straggle simulation for the 40 nm film, and the page in [11]/[13] giving the 10 kΩ per square criterion (E-01, E-02).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-04: ICR = 929 µV at 1.6 K from one 500 ions/nm line | established |
| C-05: higher than the 200–400 µV typical of earlier lab junctions | established in part |
| C-06: IC falls steeply near the junction transition and saturates at low T | established |
| D-01: R(T), IV, IC(B) and Shapiro steps show Josephson behaviour | established |
| D-02: excess current below 5 percent of IC | established in part |
| E-05: barrier at the MIT with hopping that freezes out on cooling | established in part |
| F-03: process changes accompanied the improvement | established in part |
| F-04: encouraging for RSFQ, AQFP and SQUIDs at elevated temperature | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 40 nm YBCO by coevaporation | 1 | Supported | none | High |
| A-02 | beam diameter ~0.5 nm | 1 | Supported | none | Medium |
| A-03 | barrier width follows beam profile | 2 | Partially Supported | Minor | Medium |
| B-01 | Tc = 87(2) K | 1 | Partially Supported | Minor | Medium |
| B-02 | ρ(300)/ρ(100) = 2.62 | 1 | Supported | none | High |
| B-03 | ~3 Ω plateau | 1 | Supported | none | High |
| B-04 | plateau nearly T-independent | 1 | Supported | none | Medium |
| B-05 | upturn places barrier on insulating side | 2 | Unsupported | Minor | Medium |
| B-06 | junction transition 52(1) K by dR/dT peak | 1 | Contradicted | Minor | High |
| C-01 | zero-voltage state, sharp switch | 1 | Supported | none | High |
| C-02 | Iexc = 5 µA, 0.03 at 1.6 K | 2 | Supported | none | Medium |
| C-03 | negligible Iexc, tunnel-like | 2 | Partially Supported | Minor | Medium |
| C-04 | ICR = 929 µV at 1.6 K | 2 | Supported | none | Medium |
| C-05 | higher than earlier 200–400 µV | 2 | Partially Supported | Major | Medium |
| C-06 | steep fall, low-T saturation | 1 | Supported | none | High |
| C-07 | far steeper than AB | 1 | Supported | none | Medium |
| C-08 | γ = 20 and 90 | 1 | Supported | none | Medium |
| D-01 | Josephson behaviour | 1 | Supported | none | High |
| D-02 | excess current < 5% of IC | 2 | Partially Supported | Major | High |
| D-03 | offset from background field | 1 | Supported | none | Medium |
| D-04 | 90 µA vs 65 µA | 1 | Supported | none | High |
| D-05 | ICR values conservative | 1 | Unsupported | Minor | Medium |
| D-06 | ≤ 5% of 180 µA peak-to-peak | 2 | Partially Supported | Minor | High |
| D-07 | Shapiro steps at 42.4 µV | 1 | Supported | none | High |
| D-08 | integer steps, sinusoidal CPR | 1 | Supported | none | Medium |
| D-09 | step widths oscillate with power | 1 | Unsupported | Minor | High |
| D-10 | fc > 100 GHz | 1 | Supported | none | High |
| E-01 | MIT near 10 kΩ per square | 2 | Cannot Evaluate | Minor | Low |
| E-02 | 1 nm, 2.5e-4 squares, a few ohms | 2 | Partially Supported | Minor | Medium |
| E-03 | plateau places barrier at MIT | 2 | Partially Supported | Major | Medium |
| E-04 | variable-range hopping | 2 | Unsupported | Major | Medium |
| E-05 | MIT barrier with hopping freeze-out | 2 | Partially Supported | Major | Medium |
| E-06 | R rise is hopping signature | 2 | Unsupported | Major | Medium |
| E-07 | hopping shunt, no hysteresis | 2 | Unsupported | Minor | Medium |
| E-08 | band-gap barrier ~10 kΩ, no IC | 1 | Supported | none | Medium |
| F-01 | comparable to literature | 1 | Supported | none | Medium |
| F-02 | consistently higher than earlier, 1.6–50 K | 2 | Contradicted | Major | Medium |
| F-03 | process changes accompanied improvement | 2 | Partially Supported | Major | Medium |
| F-04 | encouraging at elevated temperature | 2 | Partially Supported | Major | Medium |

Counts: 19 Supported, 11 Partially Supported, 6 Unsupported, 2 Contradicted, 1 Cannot Evaluate (39 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Cybart et al., Nat. Nanotechnol. 10, 598 (2015) [12], read as arXiv:1409.4876 | full_text | confirmed |
| C-002 | Müller et al., Phys. Rev. Applied 11, 044082 (2019) [25], read as arXiv:1901.08039 | full_text | confirmed |
| C-003 | Parachikunnumal et al., Appl. Phys. Lett. 129, 012601 (2026) [24], read as arXiv:2601.19235 | full_text | confirmed |
| C-004 | Cho, Li and Cybart, Direct-write ion beam irradiated Josephson junctions, ISEC 2019, read as arXiv:1906.10328 (not cited by the paper) | full_text | confirmed |
| C-005 | White et al., Phys. Rev. B 37, 3755 (1988) [11] | abstract | unverified |
| C-006 | Cybart et al., IEEE Trans. Appl. Supercond. 24 (2014) [13] | abstract | unverified |
| C-007 | Cho et al., Appl. Phys. Lett. 113, 022604 (2018) [14] | abstract | confirmed |

## Appendix C: Limits of this review

- Full texts of [11] and [13] were not reachable (APS returned 403; IEEE closed access). The 10 kΩ per square criterion (E-01) is therefore Cannot Evaluate, and C-005 and C-006 stay unverified.
- [21], [22] and [23] were not opened; the review uses only the paper's own statement of Eq. (2) and of γ.
- The published version of [12] is behind a paywall; its arXiv preprint was read.
- Plot values were read by eye from rendered figures (100–300 dpi), not from data, which are not available.
- No supplementary material exists.
- The review was run by a single agent without sub-agents (no sub-agent tool was available), and Phase 7 was not done in a fresh context.
- The run was interrupted once by a usage limit after Phase 4 files were written, and resumed from Phase 3.
