# Review of "Probing Quantum Anomalous Hall Transport Under Microwave Irradiation Using a Topological Circulator"

| | |
|---|---|
| Paper | arXiv:2610.06245v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper pumps a three-port quantum anomalous Hall (QAH) circulator at 1–10 GHz and watches its 2 → 3 transmission near 500–700 MHz. The raw observation holds: at many pump settings the spectra change strongly with pump power, and at 4 and 7 GHz they change little. The headline interpretation does not. Nothing shows that the 642.3 MHz feature is at or near an exceptional point (EP); the paper's own fit keeps the two modes 79 MHz or more apart. The "twice as large" response near the EP is a ratio of dB changes at two notches of different depth: in linear amplitude the change at 642.3 MHz is about half that at 551.5 MHz. The frequency selectivity is shown against the stated pump power, with no measure of the power reaching the device.

**In plain language.** The team shone microwaves onto a tiny circuit and measured how another signal passing through it changed. Some microwave frequencies had a large effect and some almost none. The paper says a special mathematical point makes the circuit extra sensitive, but the measurements do not show that. It is also not known whether the "no effect" frequencies simply failed to reach the circuit.

## 2. What the paper establishes

- The device shows large nonreciprocity, above 50 dB in a narrow band near 647 MHz at one input power (A-03), in an architecture described earlier (A-01, A-04).
- A GHz drive on port 1 changes |S32| near 600 MHz by up to tens of dB, ordered with pump power and repeated across many pump settings (C-01, C-03, C-05, C-06, C-07).
- At equal generator settings the response varies strongly and non-monotonically with pump frequency. The 4 and 7 GHz settings leave the transmission nearly unchanged, apart from a small movement of the 642.3 MHz notch at 7 GHz (C-02, D-04, part of D-01).
- In dB, the excursion at 642.3 MHz is about twice that at 551.5 MHz, as stated (E-02), and neither shows a systematic low-power dependence (E-01). What this means is a separate matter (I-2).
- Measuring many pump frequencies, including nulls, with both probe features recorded, is a useful design: it gives an internal comparison, and the supplementary data show the pattern directly.
- The paper states that noise-limited precision was not analysed (E-04).

## 3. Main problems

### 3.1 Critical

#### I-1: No exceptional point is shown (B-02, B-03, B-01)

The evidence offered is a deep minimum of |S32| at 642.3 MHz. No effective Hamiltonian, eigenvalue coalescence, eigenvector coalescence or directional coupling is extracted. The fit the paper does give, Eq. (2) with g_f = 39.66 MHz, has two real branches never closer than 79 MHz, and about 96 MHz apart at −68 dBm, against estimated linewidths of 23 to about 50 MHz (Table I). A vanishing one-way coupling also does not by itself make an EP: the two diagonal elements of Eq. S1 must coincide, and the paper's linewidths differ (22.9 and 42.3 MHz). The 551.5 MHz "reference farther from the EP" is the other branch of the same system at the same operating point, so it is not a control. The device paper the authors build on describes EP physics as something strong suppression "could in principle" reach [C-001]. A destructive-interference zero between the plasmon and capacitive paths, which the paper itself invokes, explains the minimum without any degeneracy.

*Falsifier:* a joint complex fit of S31 and S32 whose poles coalesce at the 642.3 MHz operating point would overturn this finding.

#### I-2: The factor of two does not show enhanced sensitivity (E-03)

Digitized from Fig. 5, the change between −80 and −15 dBm is 8.5–14 dB at 551.5 MHz and 21–38 dB at 642.3 MHz, a ratio of 2.0–3.2. The same numbers in linear |S32| are 0.17–0.43 and 0.10–0.20, a ratio of 0.46–0.62; in power the ratio is 0.15–0.19. The 642.3 MHz notch starts about 25 dB deeper, so filling it gives a larger logarithmic change for a smaller absolute one. The low-power scatter is also larger there (about 2.5 dB against about 0.3 dB), so the change-to-scatter ratio is about 10 against about 40. The smallest detectable pump power is therefore not shown to be lower near the claimed EP. The paper says its factor refers to dB, not linear amplitude, but the abstract and conclusions go on to call this an enhanced response.

![Change in transmission at the two probe frequencies, in dB and in linear amplitude](figures/fig5_db_vs_linear.png)

*Left: the paper's measure. Right: the same points as a change in linear amplitude; the ordering reverses. Redrawn by this review from values digitized from Fig. 5 of Ashok et al., arXiv:2610.06245v1 (6 dB plot offset removed; 4 and 7 GHz omitted; reading uncertainty about 0.3 dB on smooth traces, a few dB on the noisy low-power points at 642.3 MHz).*

### 3.2 Major

#### I-3: Pump power at the device is unknown (D-01, D-06, D-02, D-03)

Pump power is given without a reference plane, and nothing states what reaches the device. Cables, attenuators, bond wires, the inductor network and the box all have frequency-dependent transmission over 1–10 GHz. In Fig. 5 the 551.5 MHz traces for 1, 2, 3, 5, 6 and 8 GHz are close to the 9 GHz trace shifted by 11–19 dB along the power axis, with nearly the same shift at three different thresholds. That is what one response to absorbed power, times a frequency-dependent delivery factor, would produce; 4 and 7 GHz would need to be roughly 35 dB or more below 9 GHz. Intrinsic frequency-dependent absorption would look the same, so the data cannot choose. The conclusions that the selectivity belongs to the EMP system, that transport is "robust" at some frequencies, that the behaviour differs from the heating-driven breakdown of Ref. 18 (which calibrated amplitude at the sample [C-002]), and that monotonic heating is excluded all depend on this.

*Falsifier of the delivery explanation:* pump transmission to the sample measured as flat to within a few dB from 1 to 10 GHz.

#### I-4: Coupling strength and strong coupling (A-05, A-06)

The "branches" are read from the |S31| − |S32| map and coincide with minima of |S32|; |S31| is one broad resonance and no trace shows two resolved transmission peaks. The upper branch has no points below about −82 dBm, so the turn of the avoided crossing is extrapolated. The linewidths used in the strong-coupling test come from Q = 24 and Q = 13 with no stated source. The arithmetic itself is right (threshold 16.3 MHz, C = 6.5 at 550 MHz). The same architecture was earlier fitted with g/2π of 5.3–6.9 MHz under different conditions [C-001]; the difference is not discussed.

#### I-5: Sensing outlook (F-01)

A transmission change under GHz drive is shown. No noise-equivalent power, dynamic range, bandwidth or comparison detector is given, so "enhanced" spectroscopy and sensing is not supported.

## 4. Minor and cosmetic points

- A-07: the fitted coupling drops 22% between nominal 50 and 58 mK, from single sweeps (Minor).
- C-04: "temperature held constant" has no data for the pump–probe runs (Minor).
- C-08: the 4.5 GHz change is modest, not "pronounced" (Minor).
- C-09: pump settings reach 10 GHz. Search summaries of the maker's material give 6 GHz (7.2 GHz with an extender) as the limit of the named N5182B; the maker's pages were not opened, so this is unverified. Please state what generated the higher frequencies (Minor).
- A-02: Ref. 19 does not contain the EMP dispersion of Eq. (1) (Cosmetic).
- D-05: Ref. 24 (cavity vacuum fields in quantum Hall transport) does not address the mechanism it is cited for (Cosmetic).
- Not a registered claim: the Fig. 2 caption writes |S32| − |S31| where panels and text have |S31| − |S32|; the probe power of the pump–probe runs is not stated.

## 6. References

- Ref. 5 supports the device description and interference picture, not a located EP.
- Ref. 18 is reported correctly; the contrast drawn with it is not established. Read as the arXiv version.
- Ref. 25 (Lau and Clerk) describes EP eigenvalue sensitivity but argues that signal enhancement needs gain, not an EP: supports the sentence only in part.
- Ref. 19 does not support Eq. (1); Ref. 24 does not support the sentence it follows.
- Refs. 3, 17 and 28 support their uses; Ref. 23 in part.
- Refs. 20–22 and 26 were not read. Ref. 26 has an erratum (doi:10.1038/nature24024), not read.

## 7. Methods

- **Pump calibration:** absent; the largest single gap.
- **Response measure:** dB changes at notches of unequal depth, without noise analysis.
- **Mode analysis:** two-branch fit to a contrast map, losses dropped, no EP extraction.
- **Operating conditions:** probe power and temperature of pump–probe runs not given.
- **Replication:** one device, single sweeps. The large changes repeat across many pump frequencies, which is sound; notch values and the temperature trend do not repeat anywhere. No data or code statement.

## 8. What would settle the open questions

The first two resolve the Critical findings.

1. Joint complex fit of S31 and S32 (with losses and a parasitic path), poles tracked against input power and temperature; show coalescence or drop the EP language.
2. Response as a complex signal change with noise, at matched notch depth and against distance from a located EP; report smallest detectable delivered power.
3. Calibrate pump transmission to the sample from 1 to 10 GHz and replot against delivered power.
4. State probe power, stage temperature against pump setting and pump source per band.
5. Repeat sweeps; measure Q of the uncoupled resonators; deposit data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: contrast above 50 dB | established |
| A-06: strong LC–EMP coupling | established in part |
| B-02: 642.3 MHz approaches the EP | contradicted |
| B-03: 551.5 MHz farther from the EP | not established |
| C-01: irradiation modifies transmission | established |
| C-02: 4 and 7 GHz nearly unchanged | established |
| D-01: frequency-selective interaction with the EMP system | established in part |
| D-06: transport robust at selected frequencies | established in part |
| E-02: about twice the change near the EP | established (in dB; "near the EP" see B-02) |
| E-03: enhanced response near the EP | not established |
| F-01: platform for enhanced sensing | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Device description | 1 | Supported | none | High |
| A-02 | EMP dispersion, Ref. 19 | 1 | Partially Supported | Cosmetic | High |
| A-03 | Contrast above 50 dB | 2 | Supported | none | High |
| A-04 | Interference gives nonreciprocity | 2 | Supported | none | Medium |
| A-05 | Fitted g_f = 39.66 MHz | 2 | Partially Supported | Major | Medium |
| A-06 | Strong LC–EMP coupling | 2 | Partially Supported | Major | Medium |
| A-07 | Coupling falls with temperature | 2 | Partially Supported | Minor | Medium |
| B-01 | One-way coupling → coalescence | 1 | Contradicted | Major | High |
| B-02 | 642.3 MHz approaches the EP | 3 | Contradicted | Critical | Medium |
| B-03 | 551.5 MHz is farther from EP | 3 | Unsupported | Critical | High |
| C-01 | Irradiation modifies transmission | 2 | Supported | none | High |
| C-02 | 4 and 7 GHz nearly unchanged | 2 | Supported | none | Medium |
| C-03 | Pump range | 1 | Supported | none | High |
| C-04 | Temperature held constant | 2 | Unsupported | Minor | High |
| C-05 | Onset −50 to −40 dBm | 1 | Supported | none | Medium |
| C-06 | 30 dB change at 9 GHz | 1 | Supported | none | Medium |
| C-07 | Nonmonotonic at 6 GHz | 1 | Supported | none | Medium |
| C-08 | Pronounced at 4.5 GHz | 1 | Partially Supported | Minor | High |
| C-09 | Pump source N5182B | 1 | Cannot Evaluate | Minor | Low |
| D-01 | Frequency-selective interaction | 2 | Partially Supported | Major | High |
| D-02 | Distinct from Ref. 18 breakdown | 2 | Unsupported | Major | High |
| D-03 | Not frequency-monotonic heating | 2 | Unsupported | Major | High |
| D-04 | Device-and-environment coupling | 1 | Supported | none | Medium |
| D-05 | Possible contributions, Ref. 24 | 1 | Partially Supported | Cosmetic | Medium |
| D-06 | Transport robust at some frequencies | 2 | Partially Supported | Major | High |
| E-01 | Flat at low power | 1 | Supported | none | Medium |
| E-02 | About twice the change near EP | 2 | Supported | none | High |
| E-03 | Enhanced susceptibility near EP | 3 | Unsupported | Critical | High |
| E-04 | Precision not analysed | 1 | Supported | none | High |
| F-01 | Platform for enhanced sensing | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ref. 5, Martinez et al. 2026 (arXiv:2505.07770v2) | full_text | confirmed |
| C-002 | Ref. 18, Röper et al. 2025 (arXiv:2505.23156v1) | full_text | confirmed |
| C-003 | Ref. 25, Lau and Clerk 2018 | full_text | confirmed |
| C-004 | Ref. 19, Hatano and Nelson 1996 | full_text | corrected |
| C-005 | Ref. 24, Enkner et al. 2025 | full_text | confirmed |
| C-006 | Ref. 23, Örsel et al. 2025 | full_text | confirmed |
| C-007 | Ref. 28, Barra-Burillo et al. 2021 | full_text | corrected |
| C-008 | Ref. 3, Martinez et al. 2024 | full_text | confirmed |
| C-009 | Ref. 17, Röper et al. 2024 | full_text | confirmed |
| C-010 | Keysight N5182B frequency range | none | unverified |
| C-011 | Ref. 20, Wiersig 2014 | metadata | unverified |
| C-012 | Ref. 21, Chen et al. 2017 | metadata | unverified |
| C-013 | Ref. 22, Liu et al. 2016 | metadata | unverified |
| C-014 | Ref. 26, Hodaei et al. 2017 | metadata | unverified |
| C-015 | Erratum to Ref. 26 | metadata | unverified |

## Appendix C: Limits of this review

- No raw data: all values from Figs. 2–5 and S3 were read or digitized from the published images; the power-shift and linear-amplitude numbers inherit that reading error.
- Linear ratios assume the same gain calibration at 551.5 and 642.3 MHz.
- Sources read as arXiv versions only; published versions not opened.
- Refs. 20–22 and 26 not read (records only). The instrument range rests on unopened material; no verdict other than "Cannot Evaluate" uses it.
- Other references were checked for their record only, or not checked where the paper gives no identifier.
