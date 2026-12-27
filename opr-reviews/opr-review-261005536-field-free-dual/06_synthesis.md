# Review of "Field-free dual superconducting diode via photon-assisted interference"

| | |
|---|---|
| Paper | arXiv:2610.05536, v1 (4 Oct 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-13) |
| Review | standard; 2026-12-13 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a symmetric Al/AlOx/Al tunnel junction driven by two phase-locked microwave tones (f and 2f) rectifies in both transport channels. At weak drive the switching supercurrent becomes one-directional (ηS ≈ 1); at strong drive the quasiparticle current flows in one voltage direction only over a window of about 100 µV (ηQP ≈ 1); the relative phase θ reverses both polarities; and low-frequency AC rectification is shown in each regime. These observations are well supported. They are shown at zero field and on a second device for the quasiparticle channel, with clean controls (single-tone drive reciprocal, polarity reversal with θ). Three framing claims go further than the evidence. The "absolute diode" is demonstrated under current bias, where the reverse current is imposed by the source and flows at a voltage clamped near 2Δ/e, so reverse conduction is not suppressed. The efficiency is said to exceed Schottky and contemporary superconducting diodes, but the comparison is with a model diode law, and ηS ≈ 1 only matches prior biharmonic Josephson diodes. The "quantum interference" mechanism is not separated from classical adiabatic rectification, which the paper's own semiclassical section and RSJ model use. The drive-amplitude calibration is also internally inconsistent.

**In plain language.** The authors take an ordinary superconducting junction and make it behave like a one-way valve for electric current, by shining on it two microwave signals, one at twice the frequency of the other. Changing the timing between the two signals flips the valve's direction. This works both for the lossless supercurrent and for the ordinary current carried by broken electron pairs, and the measurements show it clearly. The paper's stronger statements are less secure: that the device is better than existing diodes, that it is an "absolute" diode blocking reverse current entirely, and that the effect is a quantum interference effect rather than a simpler classical one.

## 2. What the paper establishes

- **A symmetric SIS junction becomes a diode in both channels under biharmonic drive** (F-02, B-01, C-01). The undriven I–V is symmetric (A-02, Fig. 1f); single-tone drive leaves it reciprocal (B-08, Ext. Fig. 6); biharmonic drive produces large non-reciprocity in the QP branch (Fig. 2a,b) and in the switching current (Fig. 3a,b).
- **Ideal efficiencies.** ηQP ≈ 1 over a finite window of roughly 15–110 µV (B-02, Fig. 2d) and ηS ≈ 1, with no reverse supercurrent (C-03, Fig. 3d,e). ηS ≈ 1 agrees with the theoretical prediction for tunnel junctions [C-004] and with earlier biharmonic Josephson diodes [C-001]; ηQP ≈ 1 is well above the ~40% of the cited spin-filter QP diode [C-002].
- **Phase control of polarity** (B-03, C-04), with ηS vanishing at θ = 0, ±π as the symmetry argument requires (Fig. 3c). The QP and supercurrent diodes have opposite polarity at the same θ (C-05).
- **Field-free, no structural asymmetry** (F-03, B-07). Both regimes appear at nominal B = 0 (Fig. 3, Supp. Fig. 9); the B = 17 mT used in Fig. 2 only removes the supercurrent.
- **AC rectification** under voltage bias (QP, ±10 µV, D-01) and current bias (supercurrent, D-03), and a latching square-wave output clipped at ≈2Δ/e (D-04); QP rectification reproduced on a second device (D-02).
- **Model algebra.** The extended Tien-Gordon amplitudes are derived correctly: pn ≠ p−n for θ ≠ 0, π, and pn = p−n at θ = 0 (E-01). The waveform-asymmetry optimum at V2/V1 = 0.5 recomputes (A-07). The novelty statement is not contradicted by any source opened (F-01).
- **Methods done well.** The paper uses the θ → θ + π reversal and the single-tone drive as controls against instrumental artefacts. It calibrates the f-tone amplitude in situ from the subgap closing (Supp. Fig. 10a), and checks the QP result at zero field and on a second device.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**The "absolute diode" does not suppress reverse conduction (D-05).** The paper defines an absolute diode as RFWD = 0 with RREV → ∞, eliminating off-state dissipation (p. 2, Fig. 1c). The demonstration (Fig. 4c) uses an AC current bias, so the reverse half-cycle carries the full imposed ≈0.45 µA at V ≈ 2Δ/e ≈ 380 µV. That is a static reverse resistance of ≈ 840 Ω (≈ 5 RN) and ≈ 0.17 nW peak dissipation, not suppressed conduction. What is shown is a latching rectifier: zero forward resistance and a reverse voltage clamped at the gap, the ordinary response of an underdamped junction whose switching current is near zero in one direction. Suppressed reverse conduction appears only in the voltage-biased QP regime (Fig. 4a), where there is no zero-resistance forward state. *Would resolve it:* one operating point, measured with a bias circuit that lets the reverse current vary, showing V = 0 forward and |I| ≪ V/RN in reverse.

**The efficiency comparison is not a benchmark (F-04, B-06).** The abstract says efficiencies exceed "conventional Schottky diodes and contemporary superconducting diodes". The only comparison is Fig. 2d: ηQP against tanh[eV/(2nkBT)] with n = 3.1 fitted to this junction at 80 mK. That is a hypothetical thermionic diode at a temperature where, per the cited review, "semiconductors cease to work" [C-007]. The ordering would hold even for n = 1 (0.95 reached at ≈25 µV vs ≈12 µV for ηQP), but only within the ~10–110 µV window, beyond which ηQP collapses (Fig. 2d inset). For superconducting diodes no comparison is given; ηS ≈ 1 equals the "ideal 100%" already reported for biharmonic Josephson diodes [C-001] and predicted by [C-004]. The narrower statement that stands: ηQP ≈ 1 exceeds the ~40% of the cited QP diode [C-002]. *Would resolve it:* a quantitative comparison with published superconducting-diode efficiencies and measured cryogenic semiconductor diodes under stated conditions.

**"Photon-assisted (quantum) interference" is not distinguished from classical rectification (E-03, with E-02, E-04, C-07).** In the QP regime hf = 5.8 µeV ≪ Δ and α1 = eV1/hf ≈ 50, where the Tien-Gordon sum reduces to the time average of the undriven I–V over the waveform. The SI's own Sec. 6 derives Von and VBD from the waveform extrema in this "semiclassical picture". The model's 3 µV smoothing removes the hf/e = 5.8 µV sideband structure that could discriminate the two. The supercurrent channel is modelled with a classical, adiabatic (ω = 0.001) RSJ equation, and the cited theory explains it as "an adiabatic modulation of the bias current" [C-004]. Phase-controlled biharmonic rectification in a uniform Josephson junction has an uncited classical precedent [C-006]. The Bessel-pathway "interference" (E-01) is the Fourier decomposition of the drive phase: correct, but not evidence of a quantum effect. The model comparison (E-02) uses T = 200 mK, V2/V1 = 0.2 and σ = 3 µV, unlike the stated experiment, and is shown for one trace, not "across all operating regimes". *Would resolve it:* the diode I–V at fixed peak amplitude over a range of drive frequencies, compared with quantum and adiabatic predictions.

## 4. Minor and cosmetic points

- **Drive calibration inconsistent** (A-06, A-08, B-09, E-05). The 2f tone is calibrated only on Device 3 (Supp. Fig. 10b). The quoted P*mw = 0.23 W disagrees with Supp. Fig. 10a (√P* ≈ 0.23 √W, P* ≈ 0.05 W). The ideal QP condition is stated as max|Vdrive| = 2Δ/e (V1 ≈ 1.33 Δ/e) but labelled Vac = 2.10 Δ/e (peak 3.15 Δ/e), and the fit uses V1 ≈ 1.54 Δ/e with V2/V1 = 0.2. VBD is ≈ 100 µV in the text and data but 190 µV in SI Eq. 46.
- **ηS(θ) is not sinusoidal** (C-02): Fig. 3c peaks sharply at ±π/2 (≈ 45% at 0.4π, vs 95% for a sinusoid).
- **Plasma frequency** (A-05): the paper's Isw and C give ωp/2π ≈ 8.8 GHz, not 23 GHz.
- **Retrapping estimate** (A-04): predicted 144 nA vs measured 50 nA is a factor of ~3, not "consistent".
- **Independent control** (F-05): amplitude selects the channel and one θ sets both polarities together; the channels are not independently controlled.
- **Frequency independence and reproducibility** (D-02) rest on two bias frequencies (61, 101 Hz) and one additional device; the supercurrent diode is shown on one device. Ext. Fig. 8b's Vac labels (0.002–0.012 Δ/e) are unexplained.
- **Qubit compatibility** (F-06) is asserted, not tested; the strong radiated drive and heat load are not assessed.
- **Polarity interpretation** (E-04) is too vague to test; a simple semiclassical account exists.
- **RSJ model** (C-07): overdamped for a βC ≈ 200 junction; RS = 0.05 (Fig. 3f) vs Rs = 2 (Supp. Fig. 14).
- **Cosmetic:** "R□ ≈ 10 kΩ·µm²" (Methods) vs RN·A ≈ 2560 Ω·µm² (SI); Supp. Fig. 12 lists V1, V2 in "mV" and its axes do not match the data scale; the "2–10 GHz" splitter is used at 1.405 GHz; Vac ≈ 0.13 vs 0.12 Δ/e for ηS ≈ 1; reference list has no [26] and lists [32] twice; "quantized 2Δ/e voltage clipping" (Conclusions) is not quantization.
- **Not stated:** how θ at the junction is determined (Methods Topic 2); electron temperature under drive (model uses 200 mK); noise floor for "within the noise floor"; switching-current statistics; uncertainties on η.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- [3] Borgongino et al. 2025 [C-001], full text: supports its uses; reports 100% biharmonic supercurrent-diode efficiency, which bounds the "exceeding" claim.
- [4] Strambini et al. 2022 [C-002], full text: supports the ηQP definition and the QP-diode benchmark (~40%).
- [5] Trahms et al. 2023 [C-003], full text: supports in part (Josephson non-reciprocity traced to YSR quasiparticle currents, not a QP diode with suppressed reverse conduction); does not contradict the novelty claim.
- [22] Scheer et al. 2025 [C-004], full text: supports θ = ±π/2 as maximally asymmetric (after converting phase conventions) and unity efficiency; its mechanism is classical RSJ.
- [32] Tien & Gordon 1963 [C-005]: could not access (metadata only); no verdict rests on it, since the algebra was checked directly.
- [1] Nadeem & Wang 2026 [C-007], full text: supports the background on semiconductor diodes at sub-kelvin temperatures.
- Uncited: Ustinov et al. 2004 [C-006], full text: classical biharmonic fluxon ratchet with controlled phase in a uniform Josephson junction; relevant to novelty and mechanism.
- All 28 references with identifiers match their records; [6] carries a correction notice (background only).

## 7. Methods

1. *Drive calibration* (gap): f tone calibrated in situ; 2f tone not on Device 1; ratio and constants inconsistent.
2. *Relative phase* (gap in disclosure): θ at the junction not defined; the data are consistent with zero offset.
3. *Transport and bias configuration* (sound, partial disclosure): current bias in the absolute-diode test fixes the reverse current.
4. *Replication and statistics* (gap, mostly optional): single traces, no switching statistics, one device for the supercurrent diode.
5. *Models* (gap): fit parameters differ from the experiment; RSJ overdamped; no comparison with the adiabatic picture.
6. *Heating* (gap): electron temperature under strong drive not measured.
7. *AC chain* (sound for qualitative claims): θ reversal acts as background control; noise floor not stated.
8. *Data, code, consistency* (gap): data and code on request; several numerical inconsistencies.

## 8. What would settle the open questions

1. **(Major findings, smallest set)** A current–voltage measurement in one operating point, with a bias circuit that lets the reverse current vary, showing zero forward resistance together with suppressed reverse conduction (D-05).
2. **(Major)** A quantitative comparison of ηQP and ηS with published superconducting-diode efficiencies and measured cryogenic semiconductor diodes (F-04).
3. **(Major)** Diode I–V curves at fixed peak drive over a range of frequencies, compared with quantum Tien-Gordon and classical adiabatic predictions (E-03).
4. In-situ calibration of both tones on Device 1, the V2/V1 ratio at the junction, and a model fit with that ratio and the bath or measured electron temperature, across all amplitudes and both phases (A-06, A-08, B-09, E-02, E-05).
5. A statement of how θ at the junction is set, and switching-current histograms at θ = ±π/2 and 0 (C-01, C-03).
6. The supercurrent diode on a second device; rectification over a decade of bias frequency (D-02).
7. Public deposit of data and simulation code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-02: dual-function diode in a conventional Al/AlOx/Al junction | established |
| F-03: field-free, without structural asymmetry | established |
| B-01: biharmonic drive makes QP transport non-reciprocal | established |
| B-02: ideal QP diode over a finite voltage window | established |
| B-03: θ reverses QP polarity | established |
| B-07: QP diode at zero field | established |
| C-01: supercurrent non-reciprocity at weak drive | established |
| C-03: ideal supercurrent diode, ηS ≈ 1 | established |
| C-04: θ reverses supercurrent polarity | established |
| D-01: QP half-wave current rectification | established |
| D-03: supercurrent half-wave voltage rectification | established |
| F-08: AC rectification under current and voltage bias | established |
| F-01: no prior symmetric junction rectified both channels | established |
| F-04: efficiencies exceeding Schottky and contemporary superconducting diodes | established in part |
| D-05: absolute diode with strongly suppressed reverse conduction | established in part |
| E-03: mechanism is multi-photon quantum interference | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Fabrication | 1 | Supported | none | High |
| A-02 | Undriven junction parameters | 1 | Supported | none | High |
| A-03 | Gap and subgap resistance at the Fraunhofer minimum | 1 | Supported | none | High |
| A-04 | Underdamped regime and retrapping estimate | 1 | Partially Supported | Minor | High |
| A-05 | Plasma frequency | 1 | Contradicted | Minor | High |
| A-06 | Amplitude calibration from subgap closing | 2 | Partially Supported | Minor | Medium |
| A-07 | Optimal harmonic ratio k = 0.5 | 1 | Supported | none | High |
| A-08 | Amplitudes fixed at V1 = 2V2 | 2 | Unsupported | Minor | Medium |
| B-01 | Biharmonic drive makes QP transport non-reciprocal | 2 | Supported | none | High |
| B-02 | Ideal QP diode over a finite window | 2 | Supported | none | High |
| B-03 | Phase reverses QP polarity | 2 | Supported | none | High |
| B-04 | Exponential forward branch matching a Schottky form | 1 | Supported | none | Medium |
| B-05 | Reverse suppression and breakdown at ≈100 µV | 2 | Supported | none | Medium |
| B-06 | ηQP ≈ 1 at lower voltage than p–n, "superior low-temperature performance" | 2 | Partially Supported | Minor | High |
| B-07 | QP diode at zero field | 2 | Supported | none | High |
| B-08 | Single-tone drive is reciprocal | 1 | Supported | none | High |
| B-09 | Amplitude condition for the ideal diode | 2 | Contradicted | Minor | Medium |
| C-01 | Supercurrent non-reciprocity at weak drive | 2 | Supported | none | Medium |
| C-02 | "Modulates sinusoidally" with θ | 1 | Contradicted | Minor | High |
| C-03 | Ideal supercurrent diode, ηS ≈ 1 | 2 | Supported | none | Medium |
| C-04 | Phase reverses supercurrent polarity | 2 | Supported | none | High |
| C-05 | Opposite polarity of supercurrent and QP diodes | 2 | Supported | none | High |
| C-06 | Intermediate dissipative branch R ≈ 0.15 RN | 2 | Supported | none | High |
| C-07 | Branch originates from photon-assisted phase-slip dynamics, validated by RSJ | 2 | Partially Supported | Minor | Medium |
| D-01 | QP half-wave current rectification | 2 | Supported | none | High |
| D-02 | Frequency independence and reproducibility over samples | 2 | Partially Supported | Minor | High |
| D-03 | Supercurrent half-wave voltage rectification | 2 | Supported | none | High |
| D-04 | Hysteretic square-wave output clipped at 2Δ/e | 2 | Supported | none | High |
| D-05 | "Absolute diode": zero forward resistance with strongly suppressed reverse conduction | 3 | Partially Supported | Major | High |
| E-01 | pn ≠ p−n for θ ≠ 0, π | 2 | Supported | none | High |
| E-02 | Extended Tien-Gordon model in "remarkable agreement … across all operating regimes" | 2 | Partially Supported | Minor | High |
| E-03 | Mechanism is multi-photon quantum interference ("photon-assisted interference") | 2 | Partially Supported | Major | Medium |
| E-04 | Polarity inversion "highlights complementary underlying physics" | 2 | Unsupported | Minor | Medium |
| E-05 | Semiclassical prediction |VBD| = Δ/e ≈ 190 µV | 1 | Contradicted | Minor | High |
| F-01 | No prior symmetric junction combined rectification in both channels | 2 | Supported | none | Medium |
| F-02 | Dual-function diode in a conventional Al/AlOx/Al junction | 2 | Supported | none | High |
| F-03 | Field-free, without structural asymmetry | 2 | Supported | none | High |
| F-04 | Efficiencies exceeding Schottky and contemporary superconducting diodes | 3 | Partially Supported | Major | High |
| F-05 | Independent control of the two channels | 2 | Partially Supported | Minor | High |
| F-06 | Compatibility with transmon/RSFQ architectures; eliminates flux-induced dephasing | 2 | Unsupported | Minor | High |
| F-07 | Semiconductor diodes degrade at sub-kelvin temperatures | 1 | Supported | none | High |
| F-08 | AC rectification under current and voltage bias | 2 | Supported | none | High |

Totals: 25 Supported, 10 Partially Supported, 3 Unsupported, 4 Contradicted, 0 Cannot Evaluate (42 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Borgongino et al., Biharmonic-drive tunable Josephson diode, Nano Lett. 25, 14451 (2025) [ref 3] | full_text | confirmed |
| C-002 | Strambini et al., Superconducting spintronic tunnel diode, Nat. Commun. 13, 2431 (2022) [ref 4] | full_text | confirmed |
| C-003 | Trahms et al., Diode effect in Josephson junctions with a single magnetic atom, Nature 615, 628 (2023) [ref 5] | full_text | confirmed |
| C-004 | Scheer et al., Tunable diode effect in a superconducting tunnel junction with biharmonic drive, New J. Phys. 27, 033013 (2025) [ref 22] | full_text | confirmed |
| C-005 | Tien & Gordon, Phys. Rev. 129, 647 (1963) [ref 32] | metadata | unverified |
| C-006 | Ustinov et al., Ratchetlike dynamics of fluxons in annular Josephson junctions driven by biharmonic microwave fields, PRL 93, 087001 (2004) (not cited by the paper) | full_text | confirmed |
| C-007 | Nadeem & Wang, Quantum Landscape of Superconducting Diodes, arXiv:2604.14623 (2026) [ref 1] | full_text | confirmed |

## Appendix C: Limits of this review

- Tien & Gordon (1963) [C-005] could not be opened (APS browser challenge; closed access); no verdict rests on it.
- References [30] (capacitance) and [31] (retrapping formula) were not opened; the formulas were recomputed instead. Field-free diode references [11], [12], [17] were not opened.
- Raw data and simulation code are not available (on request only), so values were read from figures; plot-reading precision limits the recomputed slopes and efficiencies.
- The literature check behind the novelty claim (F-01) was not exhaustive.
- The whole review was run by one agent; no sub-agents were used, because no sub-agent tool was available in this session. Phase 7 was therefore not done in a fresh context.
