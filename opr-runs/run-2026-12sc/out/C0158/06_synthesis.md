# Review of "Kinetic-inductance Parametric Amplification in Superconducting Hybrid Magnonics"

| | |
|---|---|
| Paper | arXiv:2610.30322v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper couples a 500 nm NbN nanowire resonator to a YIG sphere and pumps it to obtain four-wave mixing. The mixing, the frequency pulling, the self-oscillation sidebands and a pumped peak above the pump-off peak (7 dB with the magnon far off, 3.4 dB in a hybrid mode) are shown. Some interpretive statements need revision. The gain–bandwidth product uses (G − 1) × B instead of √G × bandwidth, and with the standard form most of the reported drop from 4.8 to 1.9 MHz disappears. Tunable amplification is shown at one hybrid setting plus the bare resonator, without net gain or noise measurement. A smaller correction: the working field described as degenerate is detuned, with the magnon about 11–16 MHz below the resonator.

**In plain language.** The authors made a tiny superconducting circuit, linked it to a magnetic bead, and showed that a strong "pump" microwave can boost a weak one near the circuit's resonance. The boost is measured against the same circuit with the pump ineffective, so it does not show that more signal comes out than went in. The idea that the magnet lets the amplifier be tuned smoothly has not yet been demonstrated.

## 2. What the paper establishes

- Strong coupling of the sphere to the resonator, with 2g = 17.6 MHz (A-01, A-02).
- Four-wave mixing and frequency pulling, with idlers at the expected frequency and a setting without idler as a control (B-01).
- A pumped peak 7 dB above the pump-off peak at H = 0, and 3.4 dB in the lower hybrid mode (B-02, C-03). At H = 0 the idler level agrees with the 7 dB within the reading error, and the peak-to-peak definition is more conservative than a same-frequency on/off ratio.
- Pumping either hybrid mode pulls both (C-02); the two gain peaks are 20 MHz apart (D-01).
- Parametric interaction in the hybrid system (F-01).
- Evenly spaced self-oscillation sidebands above a power threshold, and probe-induced lines that fit mixing with them (E-01, E-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The gain–bandwidth comparison (D-03, D-04)

The paper computes (G − 1) × B (p. 6). In a resonant parametric amplifier the near-constant product is √G × 3 dB bandwidth, G being power gain (Frasca et al., arXiv:2312.00748; Roy et al., arXiv:1510.03065; Davoudi et al., arXiv:2512.03362; Zapata et al., arXiv:2403.10669). With √G and the paper's own B the values are 2.7 MHz (H = 0) and 2.4 MHz (hybrid). With 3 dB widths of the pumped peaks traced from Fig. 3f (about 1.0 and 1.8 MHz, ± 0.2) they are 2.2 and 2.7 MHz. The √G form is a high-gain relation and 3.4 dB is modest gain; with √(G − 1) the values are 2.4 and 1.7 MHz. The size of any reduction is therefore uncertain, but most of the reported factor of 2.5 comes from the formula. The paper's explanation, pump efficiency "reduced in half" (D-04, rated Minor because no conclusion rests on it), also assumes an equally mixed mode, which the mode frequencies do not support (C-01). **To resolve:** gain profiles with stated 3 dB bandwidths, optimized over pump frequency and power in both configurations.

#### I-2: Tuning is shown at two points, one of them without the magnon (D-05, D-06, F-02)

Gain data exist at H = 0 and at −1.3021 kOe only, and the upper hybrid mode showed no clear gain (Fig. 3c). The abstract's "route to magnetically tune" holds as a second operating frequency; "continuously reconfigured" (Conclusions) is not shown, and the platform statement should be narrowed accordingly. **To resolve:** optimized gain at several fields across the anticrossing.

#### I-3: Net amplification is not shown (D-07)

Output above the pump-off maximum is called "true power amplification". No input power at the chip or through-line level is given, and the VNA scales top out at −15 dB, including unknown cable loss. The device may attenuate overall while pumped. **To resolve:** compare with a calibrated bypass or input power.

## 4. Minor and cosmetic points

- C-01: the working field is called degenerate, but with the bare resonator at 4.341 GHz and g = 8.8 MHz (Fig. 1b) degenerate modes would sit at 4.332 and 4.350 GHz. Fig. 3a shows about 4.3215 and 4.344 GHz (magnon about 16 MHz below the resonator) and Fig. 4a about 4.324 and 4.346 GHz (about 11 MHz), so the lower mode, where the 3.4 dB gain is measured, is mostly magnon (photon weight about 0.16–0.23). The Fig. 3 caption says "close to" degeneracy and no conclusion needs equal mixing. This assumes the bare resonator and g did not change between runs.
- D-04: the halved pump efficiency is asserted (see I-1).
- A-03: the cause of the smaller coupling is asserted; the 88 MHz figure itself is supported (arXiv:2201.05937).
- B-03, B-04: probe-power independence and pump-power saturation are stated without data; the probe power is not given.
- C-04: the interference explanation for no gain in regime B is untested.
- C-05: in regimes A′ and B′ the plotted spectrum-analyser windows exclude the idler frequencies (4.29–4.31 and 4.35–4.37 GHz), so its absence is not shown.
- D-02: 20 / 1.2 is 16.7, not 15; traced shaded widths are about 1.5 and 1.9 MHz rather than 1.2 and 1.6.
- E-02: a 1 Hz linewidth cannot be resolved with a 1 kHz resolution bandwidth.
- E-03: self-oscillation shows an instability; a thermal origin, as reported in NbN by the paper's reference 41 (arXiv:cond-mat/0607259), is not excluded.
- F-03 (cosmetic): reference 21 is about optical clocks, not magnons; reference 14 is an amplifier paper cited for magnons.
- Typos and panel references: "fprobe = 4.3403 GHz" should be fpump; Fig. 2 text and caption name the wrong panels for the dashed lines; 4.318 against 4.317 GHz (Topic 5). Reference 45's volume and page differ from the record (6, 317).

![Fig. 3a with the two mode frequencies expected at degeneracy](figures/fig3a_degeneracy.png)

*Thin horizontal dashed lines: 4.332 and 4.350 GHz, where the two branches would lie at degeneracy. The observed branches lie below them. From Fig. 3a of Pal et al., arXiv:2610.30322v1; cropped, lines added by this review.*

## 6. References

References 35, 36 and 37 support their use. Reference 41 supports in part (its mechanism is thermal). References 38, 39 and 10 do not give the (G − 1)B product where they were read; reference 1 was not reached. References 21 (for magnons) and 14 (for magnons) do not support. Reference 14 carries a correction notice whose content was not read.

## 7. Methods

Sound: the pump-off settings as controls, the idler observation, the two-tone maps and the probe on/off comparison. Gaps: no gain reference level or power calibration (Topic 1), non-standard bandwidth product (Topic 2), mode composition at the working field (Topic 3), idler windows and thermal control (Topic 4), no uncertainties, noise measurement or data statement, one device (Topic 5).

## 8. What would settle the open questions

1. Gain profiles with 3 dB bandwidths at several fields, optimized at each, with √G × bandwidth (smallest set for I-1 and I-2).
2. A field sweep from the same run, fitted for both branches (C-01).
3. Input power at the chip or a bypass calibration (I-3), then a noise measurement.
4. Spectrum-analyser windows covering the idler in A′ and B′; power series of self-oscillation at H = 0 and a thermal-model test.

No Critical findings were made.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: strong coupling | established |
| B-01: four-wave mixing and pulling | established |
| B-02: 7 dB gain, as defined | established |
| C-03: 3.4 dB gain, hybrid mode | established |
| D-01: 20 MHz shift | established |
| D-05: magnetic tuning of the amplification position | established in part |
| E-01: self-oscillation sidebands | established |
| E-04: probe-induced mixing | established |
| F-01: parametric amplification in the hybrid system | established |
| F-02: platform for tunable amplification | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Strong coupling | 1 | Supported | none | High |
| A-02 | g = 8.8 MHz | 1 | Supported | none | Medium |
| A-03 | Cause of small g | 2 | Unsupported | Minor | Medium |
| B-01 | 4WM and pulling | 1 | Supported | none | High |
| B-02 | 7 dB gain | 2 | Supported | none | Medium |
| B-03 | Probe-power independence | 1 | Unsupported | Minor | High |
| B-04 | Saturation above −22 dBm | 1 | Unsupported | Minor | High |
| C-01 | Field is degenerate | 1 | Contradicted | Minor | Medium |
| C-02 | Both modes pulled | 1 | Supported | none | High |
| C-03 | 3.4 dB in hybrid mode | 2 | Supported | none | Medium |
| C-04 | Interference explanation | 2 | Unsupported | Minor | Medium |
| C-05 | No 4WM in A′, B′ | 1 | Unsupported | Minor | High |
| D-01 | 20 MHz shift | 2 | Supported | none | High |
| D-02 | 15 bandwidths | 1 | Partially Supported | Minor | High |
| D-03 | GBP values | 2 | Contradicted | Major | Medium |
| D-04 | Pump efficiency halved | 2 | Unsupported | Minor | Medium |
| D-05 | Magnetic tuning route | 2 | Partially Supported | Major | Medium |
| D-06 | Continuous reconfiguration | 2 | Unsupported | Major | High |
| D-07 | True power amplification | 2 | Unsupported | Major | Medium |
| E-01 | Sidebands | 1 | Supported | none | High |
| E-02 | Linewidths | 1 | Unsupported | Minor | High |
| E-03 | Self-oscillation confirms gain | 2 | Partially Supported | Minor | Medium |
| E-04 | Probe-induced lines | 1 | Supported | none | High |
| F-01 | Amplification demonstrated | 2 | Supported | none | Medium |
| F-02 | Platform | 2 | Partially Supported | Major | Medium |
| F-03 | Citations for magnons | 1 | Partially Supported | Cosmetic | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Frasca et al. 2024 (arXiv:2312.00748) | full_text | corrected |
| C-002 | Davoudi et al. 2025 (arXiv:2512.03362) | full_text | confirmed |
| C-003 | Roy et al. 2015 (arXiv:1510.03065) | full_text | confirmed |
| C-004 | Zapata et al. 2024 (arXiv:2403.10669) | full_text | confirmed |
| C-005 | Segev et al. 2007 (arXiv:cond-mat/0607259) | full_text | confirmed |
| C-006 | Li et al. 2022 (arXiv:2201.05937) | full_text | confirmed |
| C-007 | Mohamed et al. 2024 (arXiv:2311.11496) | full_text | confirmed |
| C-008 | Nakamura et al. 2020 (arXiv:2003.02923) | full_text | confirmed |
| C-009 | Devoret and Roy 2016 (arXiv:1605.00539) | full_text | confirmed |
| C-010 | Aumentado 2020 | metadata | unverified |

## Appendix C: Limits of this review

- Sources were read as arXiv versions, and only the passages bearing on the points above were examined closely.
- Reference 1 was not reached (no open copy in OpenAlex or by arXiv title search). The correction on reference 14 was not read.
- Frequencies and widths were read from raster figures; no data files are available.
- The paper has no supplementary material.
- No person has checked this review.
