# Review of "Cavity-enhanced optical spectroscopy of magnon dynamic in YIG-film-based Fabry-Pérot cavities"

| | |
|---|---|
| Paper | arXiv:2612.39114v1 |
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

The paper puts Au mirrors on an 11 µm YIG film on a 500 µm GGG substrate, detects microwave-driven magnetization dynamics through polarization modulation at the cavity's optical resonances, and reports a polarization splitting that alternates up to about ±5 GHz. The detection, its resonance at the optical modes, the field tuning and the alternating splitting stand. The "cavity-enhanced" description holds only as resonance within one sample: the figures' own colour scales show about 13 times less signal with the best mirrors than with none, and no normalized comparison is given. The application claims are weakened because the splitting is under half the optical linewidth.

**In plain language.** The authors made a simple light trap from a magnetic crystal and saw the magnet's microwave wiggling change the light, more strongly at certain colours. They have not shown that the mirrors make this effect bigger than without them. The two light polarizations resonate at slightly different colours, but the difference is small compared with how blurred each resonance is.

## 2. What the paper establishes

- Magnon-driven polarization modulation is detected in all three samples and is periodic in wavelength (B-02, B-03).
- The resonance field follows the drive frequency with a slope that matches the Kittel formula (C-01, C-02, C-03).
- Au mirrors narrow the optical resonances (A-07); the OD-FMR line reaches about 0.104 nm (B-09).
- Peak positions for E parallel and perpendicular to M differ by an amount that changes sign, up to about ±5 GHz (D-01); the review reproduced the pattern from Fig. 5b.
- The OD-FMR peak sits 0.017 nm below the transmission peak (D-04).
- Done well: transmission and OD-FMR are read at the same laser spot, the same stack is shown with three mirror conditions, and the paper says the birefringence origin is not settled.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Enhancement by the cavity is not shown (B-01, B-04)

The OD-FMR colour-scale maxima in Fig. 2 are 1.3×10⁻⁴ mV without mirrors, 8×10⁻⁵ mV with 10 nm Au and 1×10⁻⁵ mV with 25 nm Au, while finesse rises about 3-fold. The text does not discuss this. Dividing by the lower-panel peak heights suggests a gain of about 1.8 per transmitted light, but the colour maxima are not fitted peaks, the lower-panel quantity is unclear (A-08), and laser and microwave settings are not given. The Fig. 2 voltage labels are also about a thousandfold below those of Fig. 3, so the units need checking; the ratio assumes the three panels share one. The claim that enhancement is proportional to the number of reflections has no data or derivation. What would resolve it: rotation angle or power-normalized signal for the three samples at identical settings.

![Fig. 2 of the paper](figures/fig2.png)

*What to look at: the colour-bar maxima fall from 1.3×10⁻⁴ to 1×10⁻⁵ mV from panel a to c. From Fig. 2 of Wu et al., arXiv:2612.39114v1; cropped and downscaled, otherwise unchanged.*

#### I-2: The splitting is not resolved against the linewidth (E-05, E-06)

The optical lines are about 0.10-0.13 nm wide (13-16 GHz) in Fig. 3c and no narrower in Fig. 5b; the largest splitting is about 5 GHz; the magnon frequencies used are 3.4-4 GHz. The splitting does reach those frequencies, and field tuning can match them. Triple-resonance gain relies on modes narrower than the magnon frequency. No coupling rate or conversion efficiency is measured, so the platform claim holds as a testbed for optically detected resonance. What would resolve it: narrower cavity lines, or a measured sideband enhancement at matched splitting.

## 4. Minor and cosmetic points

- Q of 15,000 comes from the OD-FMR line; the transmission line gives about 13,000 (A-01).
- "Both groups have the same FSR of 1.21 nm" conflicts with 1.13 nm and Fig. 2a (A-04).
- Two-interface explanation of the uncoated ladders is not established; YIG/GGG reflects 0.4% (A-05).
- Finesse used the calculated FSR; with 1.13 nm and the transmission width: about 3.4, 4.5, 9.4 (A-06).
- Fig. 2 lower panels are captioned OR but annotated "MO" (A-08).
- OR and OD-FMR widths are similar but agree only to about 8-25%, depending on the reading (B-10).
- ΔH = 5 Oe is a half-power width; half of the plotted amplitude spans about 13 Oe; Fig. 3b and 3c amplitudes disagree (B-11).
- Sinusoidal periodicity rests on less than one period (D-02); tuning is stepwise (D-03).
- "Birefringence in the YIG film" contradicts page 6 (D-05); attribution of the offset is plausible but tested at one mode (D-06).
- The YIG mode splitting is about 0.1 GHz, not megahertz; still negligible (D-07).
- Etalon/Vernier explanation is unmodelled; a YIG-layer etalon would have a period near 50 nm (D-09).
- The cited Haigh cavity is an open microlens cavity, not planar (E-01). The preprint of [28] gives about 0.23 GHz/nm, not 0.15 (E-03).
- Fig. 1c says YIG 10 µm, text 11 µm. References [30] and [36] appear to be one article. At normal incidence "TE/TM" means only E ⊥ M and E ∥ M.

## 6. References

[10] and [30] support their use. [28] (preprint) supports a weak tuning rate but gives a different number. [31] (preprint) supports in part: its cavity is not planar, and its birefringence estimate does not give a megahertz value. [32] also describes an open microlens cavity (E-01). All five were read as arXiv versions.

## 7. Methods

In brief: the cross-sample comparison lacks settings and normalization; finesse and uncoated-sample values need fits and a transfer-matrix check; the FMR linewidth needs a multi-mode fit; the splitting needs finer scans, uncertainties and a beam-path control; no data statement.

## 8. What would settle the open questions

1. Power-normalized rotation for tAu = 0, 10, 25 nm at identical drive (smallest set for I-1).
2. Linewidths below the magnon frequency or a measured triple-resonance gain (I-2).
3. Transmission spectra in volts with fits and a transfer-matrix model.
4. Fig. 5 on a second sample and without a sample, over 30 nm.
5. OD-FMR minus OR offset across all modes.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: cavity-enhanced polarization modulation by magnons | established in part |
| C-01: magnon frequency tunable by field | established |
| D-01: alternating splitting up to about 5 GHz | established |
| E-05: splitting potentially enables magnon frequency matching | established in part |
| E-06: thin-film platform for optomagnonics and transduction | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The OD-FMR line gives Q about 15,000; the transmission line in the same panel about 13,000. | 2 | Partially Supported | Minor | High |
| A-02 | The arithmetic reproduces (150.9 GHz, 1.21 nm). | 1 | Supported |  | High |
| A-03 | Fig. 5b gives 1.125 nm; 7% below the estimate. | 1 | Supported |  | Medium |
| A-04 | The same page gives 1.13 nm, and Fig. 2a peaks are not spaced 1.21 nm. | 1 | Contradicted | Minor | Medium |
| A-05 | The YIG/GGG interface reflects only 0.4%, and no model shows two comparable ladders. | 2 | Unsupported | Minor | Medium |
| A-06 | Finesse uses the calculated 1.21 nm, not the measured 1.13 nm; the values are about 7% high. | 2 | Partially Supported | Minor | High |
| A-07 | Peaks visibly narrow and the second ladder fades from panel a to c. | 1 | Supported |  | High |
| A-08 | The panel is annotated as magneto-optical signal, so what it plots is unclear. | 1 | Cannot Evaluate | Minor | Medium |
| A-09 | Dynamic signal is about 14 µV against 29 mV. | 1 | Supported |  | Medium |
| B-01 | Signal peaks on resonance, but falls about 13-fold with the 25 nm mirrors; net enhancement is not shown. | 2 | Partially Supported | Major | High |
| B-02 | Bright columns at the optical resonances in all three maps. | 1 | Supported |  | High |
| B-03 | Geometry allows it and the signal follows the magnetic resonance field. | 1 | Supported |  | Medium |
| B-04 | No data or quantitative derivation show proportionality, and absolute signal falls as finesse rises. | 2 | Unsupported | Major | High |
| B-05 | Standard non-reciprocity; the cavity lifetime is far shorter than the microwave period. | 1 | Supported |  | High |
| B-06 | Finesse measures the effective number of round trips. | 1 | Supported |  | High |
| B-07 | Assignment is reasonable; the field is about 50 Oe below the paper's own Kittel formula. | 1 | Supported |  | Medium |
| B-08 | Extra field resonances are consistent with magnetostatic modes set by the drive line. | 1 | Supported |  | Medium |
| B-09 | The OD-FMR fit curve is 0.104 nm wide. | 1 | Supported |  | High |
| B-10 | The widths are similar (about 0.11-0.13 and 0.10-0.12 nm), not shown to be equal. | 1 | Partially Supported | Minor | Medium |
| B-11 | About 5 Oe only at half of squared amplitude; half of plotted amplitude spans about 13 Oe. | 1 | Partially Supported | Minor | High |
| C-01 | Six frequencies show the resonance field moving monotonically. | 1 | Supported |  | High |
| C-02 | Reproduces as 100 MHz / 27 Oe. | 1 | Supported |  | High |
| C-03 | Recomputed 3.50 MHz/Oe, within the reading uncertainty of 3.7. | 1 | Supported |  | High |
| C-04 | The cited preprint shows cavity-detected magnon modes against field and frequency. | 1 | Supported |  | Medium |
| D-01 | Nine peak pairs alternate in sign up to about 5 GHz, reproduced from Fig. 5b. | 2 | Supported |  | Medium |
| D-02 | Data span 9 nm, under one fitted period, with no fit parameters or uncertainty. | 2 | Partially Supported | Minor | High |
| D-03 | Values exist only at modes 1.13 nm apart, so tuning is stepwise, not continuous. | 2 | Partially Supported | Minor | High |
| D-04 | Fit maxima differ by about 0.017 nm. | 1 | Supported |  | High |
| D-05 | Page 6 states YIG birefringence is MHz-scale, far below the 2 GHz offset. | 2 | Contradicted | Minor | Medium |
| D-06 | Plausible and of the right size at one resonance, but not tested against polarization or wavelength. | 2 | Partially Supported | Minor | Medium |
| D-07 | Negligible against GHz holds; the relevant mode splitting is about 0.1 GHz, the FSR difference far below 1 MHz. | 2 | Partially Supported | Minor | Medium |
| D-08 | A uniform, weakly dispersive birefringence cannot change sign within 6 nm. | 2 | Supported |  | Medium |
| D-09 | No model; a YIG-layer etalon would have a period near 50 nm, not 12 nm. | 2 | Unsupported | Minor | Medium |
| E-01 | The cited cavity is an open microcavity with a curved microlens mirror, not a planar one. | 1 | Partially Supported | Cosmetic | Medium |
| E-02 | Preprint gives 1.0765 and 1.1068 nm. | 1 | Supported |  | Medium |
| E-03 | The preprint's data give about 0.23 GHz/nm; still far below 2 GHz/nm. | 1 | Partially Supported | Minor | Medium |
| E-04 | The cited preprint uses an adjustable FSR and states a small overlap. | 1 | Supported |  | Medium |
| E-05 | The splitting reaches magnon frequencies, but is under half the optical linewidth (13 GHz or more). | 2 | Partially Supported | Major | High |
| E-06 | A planar cavity with detectable magnon modulation is shown; cavity enhancement and useful triple resonance are not. | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Sánchez-Soto et al., arXiv:1610.06163 | full_text | confirmed |
| C-002 | Zhang et al. 2016 [10] | full_text | confirmed |
| C-003 | Zhu et al. 2020 [28] | full_text | confirmed |
| C-004 | Haigh et al. 2020 [31] | full_text | confirmed |
| C-005 | Wu et al. [30] | full_text | confirmed |
| C-006 | Haigh et al. 2021 [32] | full_text | confirmed |
| C-007 | Pisarev et al. 1971 [52] | none | unverified |

## Appendix C: Limits of this review

- No supplementary material or data exist to check; all values from figures are reviewer readings from rendered pages.
- [10], [28], [30], [31], [32] were read only as arXiv preprints.
- Pisarev [52] was not opened (unverified); the Cotton-Mouton scale behind D-05 and D-07 rests on [31]'s estimate, which cites it.
- No outside benchmark for the FMR width definition was opened; B-11 rests on the mathematics of a Lorentzian.
- The network refused the publisher page of [28].
