# Review of "Generation of finite-wave-vector spin waves by magnetoacoustic spin-Cherenkov excitation"

| | |
|---|---|
| Paper | arXiv:2612.07746v2, with its ancillary supplement |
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

The paper simulates a 10 nm CoFeB film driven by a train of strain pulses made of ten SAW harmonics, and measures the transmission of a split-finger IDT. The field tuning of the spin-wave branch against the harmonics, the resonant response at the tenth harmonic at 9.5 mT, a wake behind the pulse, the growth of undriven harmonics at high drive, and a multiharmonic IDT response are established. Three points need repair. The "equal acoustic energy" single-harmonic control ran at the per-harmonic amplitude, one tenth of the stated energy (B-05); the contrast in shape survives, comparisons of size do not. The plotted magnetisation is also about 20 times smaller than the stated strain and coupling constant imply (A-10). The wake's decay length is less secure than quoted (C-01). No finding is Critical.

**In plain language.** The authors computed how a travelling ripple in a magnetic film would set off magnetic waves. The computer results show that the film responds most when the ripple and the magnetic wave keep step, and that waves trail behind the ripple. A comparison said to use equal energy did not, and the strength of the push written in the paper does not match the size of the computed waves. The one laboratory measurement shows the device makes several frequencies, but not the set used in the computer model.

## 2. What the paper establishes

- The branch lies between harmonics at 5 mT, near the tenth at 9.5 mT and above all ten at 13 mT (B-01); recomputation agrees.
- The tenth harmonic drives a finite-wave-vector (about 6.5 rad/µm) spin wave resonantly at 9.5 mT, with the response phase passing through quadrature (B-02, B-07). A single harmonic gives a uniform periodic response (B-04).
- Under the pulse train the envelope is largest just behind the strain peak and falls with distance, and is not yet gone when the next pulse arrives (B-03, B-08).
- Harmonics that are not driven grow faster than the square of the amplitude, while driven ones mostly stay quadratic (D-01, D-02, D-03). The driven orders serve as a built-in linearity check.
- The linewidth is consistent with Gilbert damping for elliptical precession, and the supplement correctly rejects L/tau as a group velocity (C-02, C-03).
- A fabricated split-finger IDT shows harmonic passbands up to about 4.8 GHz, with raw and gated traces (E-01).
- Also standing: A-01, A-02, A-04, A-08, A-11, A-12, F-02, H-02.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The control is not energy-matched (B-05)

The paper says the single tenth harmonic was driven at sqrt(10) x 1e-3 = 3.16e-3 so that both cases carry equal energy. In Fig. 4(g)-(i) the plotted control strain has amplitude 0.99e-3 (read from the figure's vector paths against its own ticks; the multiharmonic strain in (d)-(f) peaks at 1.00e-2 as stated). Independently, the control m_z equals the n = 10 component of the multiharmonic response: 0.61 and 0.65e-3 at 5 mT, 4.7 and 4.8e-3 at 9.5 mT, 1.2e-3 and 1.2e-3 at 13 mT, as linearity requires only if both used 1e-3. So the control carries a tenth of the energy, and the added remark that its tenth-harmonic component is larger is also contradicted (B-06, Minor).

What survives: a single harmonic gives a periodic, unpulsed response, and in the linear regime the paper states (Sec. II B; suppl. SV) rescaling it does not change its shape. So the abstract's contrast holds without the words "same total acoustic energy", which is why this is Major rather than Critical. What does not survive: any comparison of size, and the argument that the wake appears despite a weaker resonant component. A correctly scaled control would, if linear, reach about 1.5e-2, above the multiharmonic peak of 1.0e-2; saturation may lower this. A rerun at 3.16e-3 resolves it.

![Fig. 4(d)-(i): multiharmonic (middle row) and single-harmonic (bottom row) profiles](figures/fig4_d-i.png)

*Compare the blue strain amplitude in the bottom row, about 1e-3 on the right axis, with the stated 3.2e-3. From Fig. 4 of Noman et al., arXiv:2612.07746v2; cropped to panels (d)-(i) and downscaled.*

#### I-2: The drive as stated does not match the response (A-10)

The plotted strain is as stated (1e-3 per harmonic). Eq. (4) then gives 2 x 8.8e6 x 1e-3 / 1.288e6 = 13.7 mT per harmonic. A sub-resonant harmonic should tilt m_z by at least 13.7/1628 = 8.4e-3; the decomposed n = 1-6 components are 3.3-6.4e-4. A linear estimate for all ten harmonics at all three fields exceeds the plotted values by 16-35 times (median about 22), so one overall factor is missing. Possible explanations are a different strain or B2 in the input files, a normalisation, or an unreported ramp; the files are not available. A factor of 2 from a strain convention could explain only part. The frequencies, wave vectors and pattern shapes do not depend on this, but the quoted drive amplitudes and the onset of nonlinearity do.

#### I-3: The decay length is less secure than stated (C-01)

The 7.9 µm "1/e decay length" is a damped-cosine fit to part of one period of a single snapshot at 2.2 ns, with the statistical fit error (0.08 µm) as its only uncertainty. The fitted value doubles from 5 to 9.5 mT while the lifetime stays at 1.66 ns. The supplement (Sec. SIII E) itself says the length is set by |vg - vSAW| tau, about 5 µm, and is shaped by the finite drive window and switching transients; the main text and Sec. IV give about 8 µm without that caveat. The wake itself stands (B-03). A time series, or an isolated pulse, would fix the number.

## 4. Minor and cosmetic points

- B-06 (Minor, Contradicted): see I-1.
- A-05 (Minor): Fig. 1 main panels do not follow the stated parameters or their own inset (about 1.6 against 3.6 GHz; crossing II near 830 rad/µm and 450 GHz by recomputation).
- B-09 (Minor): the wake fits a Cherenkov-type picture but does not separate it from resonance, as Sec. IV partly says.
- E-02 (Minor): gated S21 peaks sit at odd multiples of 285 MHz, at -27 to -58 dB, not ten equal harmonics of 354 MHz; no phase or time-domain pulse is shown.
- F-01 (Minor): the drive (eps_xz = 1e-3 per harmonic, 0.1 peak in the highest-amplitude runs) is far above the 1e-6 typical value [C-005] and the 5e-5 used in simulations accompanying an experiment [C-004]; eps_xz is small in a thin film at a free surface [C-005], [C-006] (transfer to this stack assumed). No expected signal is given.
- A-03 (Minor, Cannot Evaluate): novelty of the localisation question not searched.
- A-06 (Minor): localisation is not strictly required for phase matching.
- A-07 (Minor, Cannot Evaluate): material values in [30] not readable.
- A-09 (Minor): eps_xz symmetry argument omits its small size.
- D-04 (Minor): "|mx|" should be m_y; n = 10 exponent 3.0 at low amplitude.
- F-03 (Minor): solution II is far above accessible SAW frequencies.
- F-04 (Minor, Cannot Evaluate): Zenodo reference has no identifier.
- H-01 (Minor): Fig. S5 does not show the stated enhancement; panels n = 1-6, 8-11 against a caption of 1-8 to 1-11.
- C-04 (Cosmetic): Fig. S2(e) right axis is off by about 2 pi and in m/s.
- E-03 (Cosmetic): split-finger against floating-electrode.
- Also: Eq. (S2) has exp(+s/L); "Eq. (8)" in Table S1 does not exist; refs. [61]-[63] are uncited.

## 6. References

Geilen (B2), Yan and Filatov (abstracts only), Schülein, Weiss, Kunz and Dreher support their use. Küß supports the symmetry argument in part: it also says eps_xx dominates the Rayleigh mode. Heinz supports L = vg tau for a free wave, not for a fit inside a periodic drive. Geilen's strain of 5e-5 is a simulation value in an experimental and numerical study. Conca's values could not be read.

## 7. Methods

The dispersion reference runs, linewidth analysis, harmonic-power analysis with driven orders as a check, and raw-plus-gated VNA data are sound. Gaps: the drive amplitude, the control amplitude, no time series or isolated-pulse test behind the decay length, Fig. 1, unstated IDT and gating parameters, and no data identifier.

## 8. What would settle the open questions

1. Rerun the control at 3.16e-3 and replot Fig. 4(g)-(i).
2. Release the MuMax3 input files with a DOI; check one harmonic against the analytic susceptibility.
3. Time series and an isolated strain pulse in a long cell, to fix the decay length and, with several source speeds, to test the mechanism.
4. Elastic calculation of eps_xz and eps_xx in the film, and the expected BLS signal at measured strain.
5. Phased-tone synthesis on the fabricated IDT, or simulation with the Fig. 3 spectrum.
6. Replot Fig. 1, Fig. S2(e), Fig. S5.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Field tunes the overlap | established |
| B-02: Phase-matched resonant excitation | established |
| B-03: Wake trailing the pulse | established |
| B-04: Single harmonic gives a periodic response | established; not at the stated equal energy (B-05) |
| C-01: Wake decay length | established in part |
| D-01: Undriven harmonics and nonlinearity | established |
| E-01: Multiharmonic SAW generation measured | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Cherenkov wave-vector selection | 1 | Supported | none | Medium |
| A-02 | Prior picosecond-strain demonstration | 1 | Supported | none | Medium |
| A-03 | Novelty of the localisation question | 2 | Cannot Evaluate | Minor | Low |
| A-04 | Two phase-matching solutions | 1 | Supported | none | High |
| A-05 | Plotted dispersion of Fig. 1 | 1 | Contradicted | Minor | High |
| A-06 | Localisation as a requirement | 2 | Partially Supported | Minor | Medium |
| A-07 | Material parameters | 1 | Cannot Evaluate | Minor | Low |
| A-08 | Magnetoelastic constant | 1 | Supported | none | High |
| A-09 | Choice of strain component | 2 | Partially Supported | Minor | Medium |
| A-10 | Drive amplitude per harmonic | 2 | Partially Supported | Major | Medium |
| A-11 | Energy-matching arithmetic | 1 | Supported | none | High |
| A-12 | Simulation approach | 1 | Supported | none | High |
| B-01 | Field tunes the overlap | 1 | Supported | none | High |
| B-02 | Phase-matched resonant excitation | 2 | Supported | none | Medium |
| B-03 | Wake trailing the pulse | 2 | Supported | none | Medium |
| B-04 | Single harmonic gives a periodic response | 1 | Supported | none | High |
| B-05 | Equal acoustic energy of the control | 2 | Contradicted | Major | High |
| B-06 | Weaker resonant component argument | 2 | Contradicted | Minor | High |
| B-07 | Phase relation across resonance | 1 | Supported | none | High |
| B-08 | Previous-pulse explanation | 2 | Supported | none | Medium |
| B-09 | Wake as evidence for Cherenkov mechanism | 2 | Partially Supported | Minor | Medium |
| C-01 | Wake decay length | 2 | Partially Supported | Major | Medium |
| C-02 | Gilbert-limited lifetime | 1 | Supported | none | High |
| C-03 | Reference group velocity | 1 | Supported | none | High |
| C-04 | Right axis of Fig. S2(e) | 1 | Contradicted | Cosmetic | High |
| D-01 | Undriven harmonics and nonlinearity | 2 | Supported | none | Medium |
| D-02 | Driven harmonics stay quadratic | 1 | Supported | none | High |
| D-03 | Onset moves with field | 2 | Supported | none | Medium |
| D-04 | Linear at the reference amplitude | 1 | Partially Supported | Minor | Medium |
| E-01 | Multiharmonic SAW generation measured | 1 | Supported | none | High |
| E-02 | Basis for the simulated waveform | 2 | Partially Supported | Minor | Medium |
| E-03 | Floating-electrode IDT | 1 | Partially Supported | Cosmetic | High |
| F-01 | Testable by established techniques | 2 | Partially Supported | Minor | Medium |
| F-02 | BLS can resolve the wave | 1 | Supported | none | Medium |
| F-03 | Probing solution II | 2 | Unsupported | Minor | Medium |
| F-04 | Data availability | 1 | Cannot Evaluate | Minor | High |
| H-01 | Harmonic-content threshold | 2 | Unsupported | Minor | Medium |
| H-02 | Field-angle dependence of the drive | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Yan et al., doi:10.1103/PhysRevB.88.220412 | abstract | confirmed |
| C-002 | I. A. Filatov et al., doi:10.1038/s41567-025-03137-8 | abstract | confirmed |
| C-003 | A. Conca et al., doi:10.1063/1.4875927 | abstract | confirmed |
| C-004 | M. Geilen et al., doi:10.1002/apxr.202400086 | full_text | confirmed |
| C-005 | L. Dreher et al., doi:10.1103/PhysRevB.86.134415 | full_text | confirmed |
| C-006 | M. Küß et al., doi:10.1103/PhysRevApplied.15.034046 | full_text | confirmed |
| C-007 | T. Kawada et al., arXiv:2504.12752 | full_text | confirmed |
| C-008 | F. J. R. Schülein et al., doi:10.1038/nnano.2015.72 | full_text | confirmed |
| C-009 | M. Weiß et al., doi:10.1103/PhysRevApplied.9.014004 | full_text | confirmed |
| C-010 | B. Heinz et al., doi:10.1021/acs.nanolett.0c00657 | full_text | confirmed |
| C-011 | A. Vansteenkiste et al., arXiv:1406.7635 | full_text | confirmed |
| C-012 | B. A. Kalinikos et al., doi:10.1088/0022-3719/19/35/014 | metadata | unverified |
| C-013 | Y. Kunz et al., doi:10.1103/vvy1-772h | full_text | confirmed |

## Appendix C: Limits of this review

- No simulation was rerun; input files were not available. Figure values were read from vector paths (about 3 % on amplitudes); heat-map values from raster colours.
- The harmonic decomposition assumes a 9.6 µm periodic form over the central |x| < 4.8 µm.
- The linear-response estimate behind I-2 treats an extended film with thickness-averaged dipolar fields and no spatial window.
- Yan, Filatov and Conca were read as abstracts only (copies refused or absent); the others were read as arXiv preprints.
- The Kalinikos-Slavin formula [C-012] was applied from recollection, unverified; it agrees with the paper's own 3.60 GHz.
- The accompanying animation was not available. Novelty was not searched.
