# Phase 5: Methods deep-dive

## Topic 1: SAW delay-line transmission, geometry and time gate

**What the paper does.** A 128° Y-cut, X-propagating LiNbO3 delay line with Al IDTs (60 nm, finger width and spacing 4 μm, λ = 16 μm) and a 60 nm Co film; S21 measured with a vector network analyser through a time gate centred at 145 ns, 45 ns wide (p. 3, Fig. 1).

**What standard practice requires.** The delay-line geometry fixes the acoustic arrival time, which must lie inside the gate; the harmonic frequencies must follow n × v/λ for the cut's Rayleigh velocity; a gate paper shows the time-domain response with the gate drawn on it (C-001, C-002).

**Assessment.** Gap. Three of the paper's own numbers disagree with each other: harmonics at n × 0.3205 GHz imply 5.1 km/s for λ = 16 μm (A-03, Minor), the gate position does not match a 0.4-1.1 μs delay (A-05), and the film and gap sizes do not fit in 4.2 mm (A-02). The reference-device comparison and the harmonic selection are sound in concept; the power level, averaging and IF bandwidth of the VNA are not stated.

**Claims affected.** A-02, A-03, A-05, D-01, D-08.

**What would close it.** A dimensioned device drawing, the ungated time-domain trace with the gate, and the measured velocity.

## Topic 2: Reference device and differential processing

**What the paper does.** A reference LiNbO3 delay line without Co is measured under "identical experimental conditions"; dB values are converted to linear coefficients, subtracted, and plotted in dB (p. 6-7, Fig. 3).

**What standard practice requires.** State whether the reference is the same device before deposition; define the differential quantity; show raw S21 of both; show the unprocessed data of the headline result (P-9, P-10, P-19).

**Assessment.** Gap. ΔS21 in dB has no definition; Figs. 3a-b show identical ridges (about 10.4 dB) off resonance, so the Co film adds no loss; Fig. 1b shows 7.7 dB at the 11th harmonic while Fig. 3 shows about 10.4 dB; the peak is about 3 dB in Fig. 3 and 3.8 dB in Fig. 4. The use of a film-free reference is a sensible first control, which rules out the substrate and the instrument (C-02), but it cannot isolate Co-mediated effects.

**Claims affected.** A-06, C-03, D-04, D-08.

**What would close it.** An explicit formula, raw spectra of both devices with a colour scale, and a Co-present control.

## Topic 3: Conventional FMR and the Kittel curve

**What the paper does.** Broadband microwave FMR on the 60 nm Co film; a single dip at 3.52 GHz, 218 ± 6 Oe (Fig. 2a); five resonance points between 3.5 and 8 GHz fitted with the Kittel formula with γ = 2.8 GHz/kOe and 4πMeff = 6900 G (p. 4-5, Fig. 2).

**What standard practice requires.** A linewidth versus frequency series to extract damping and inhomogeneous broadening; fit parameters with uncertainties; frequency range covering the points to be predicted; magnetometry (C-002 fits the SAW-FMR with measured parameters).

**Assessment.** Sound in part. The five points are reproduced by the formula to about 0.12 GHz (B-02), and the measured resonance at 3.52 GHz is consistent with the SAW feature position (C-05). Gaps: no uncertainty, γ fixed and 4πMeff imported from sources that do not measure Co (C-004, C-005; C-006, C-007 not opened), 4πMeff about half the usual Co saturation (unverified recollection), no data below 3.5 GHz although two of three harmonics sit below it (B-05, D-05), and the FMR linewidth (about 120 Oe) is never stated.

**Claims affected.** B-01 to B-05, D-05, D-06.

**What would close it.** FMR from 1.5 to 8 GHz with linewidths and uncertainties, and an M(H) loop.

## Topic 4: Consistency between the two techniques

**What the paper does.** Compares the position of the SAW peak with the independent FMR field and uses the agreement as the main evidence (p. 7-9).

**What standard practice requires.** Positions and widths of both features, at several frequencies, and angular dependence (C-001: the SAW feature is 1.7 times broader than the waveguide FMR; C-002: orientation dependence).

**Assessment.** Gap. Positions agree within 3 Oe at one frequency (C-05). Widths disagree by about 10 times (8-12 Oe versus 120 ± 15 Oe, D-03). The other two harmonics, at their predicted fields, show no feature (D-05).

**Claims affected.** C-05, D-02, D-03, D-05, D-06, D-07.

**What would close it.** Same-device widths versus frequency and an angle series.

## Topic 5: Statistics, uncertainty and replication

**What the paper does.** One device, one sweep per harmonic, no error bars or repeats; read-offs have no quoted uncertainty (Figs. 2-4).

**What standard practice requires.** Repeated sweeps, both field polarities, noise level, device count (P-20, P-21, P-23).

**Assessment.** Gap, mostly Minor. The noise of about ±0.05 dB visible on the flat parts of Fig. 4 is small compared with the 3.8 dB peak; the claim of a feature in this device is therefore not a noise question. What is missing is replication and device-to-device variation, which the claims of "exclusively" and "solely" need.

**Claims affected.** C-03, D-02, D-04.

**What would close it.** Several devices, repeats, and both field signs.

## Topic 6: Availability of data and code

**What the paper does.** "Data will be made available on reasonable request." (p. 11); no code; processing described in two sentences.

**What standard practice requires.** A repository or stated reason (P-1, P-2).

**Assessment.** Gap. Raw S21 for both devices and the gate settings would settle several open points above.

**Claims affected.** A-05, A-06.

**What would close it.** Deposit the raw S21 files and the gating script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | analysis repeatable | departs | A-05, A-06; Topic 1, 2 |
| P-3 | uncertainty on quantities | departs | B-01, B-02; Topic 3, 5 |
| P-4 | uncertainty carried through | departs | A-06, B-02; Topic 2 |
| P-5 | S21 calibration and reference level | not enough detail to tell | A-06; Topic 2 |
| P-6 | control where effect absent | complies in part | C-02, D-04, D-08; Topic 2 |
| P-7 | protection against expectation | not applicable (no blinded design possible or claimed; a single sweep per condition) | Topic 5 |
| P-8 | alternatives tested by measurement | departs | D-01, D-04, D-08 |
| P-9 | processing steps described | departs | A-06; Topic 2 |
| P-10 | unprocessed data shown | departs | A-06; Topic 2 |
| P-11 | robustness to gate/normalisation | not enough detail to tell | A-05; Topic 1 |
| P-12 | evidence proportional to tier-3 claims | departs | D-02, D-03, D-04, D-07, E-01 |
| P-13 | independent lines of evidence | departs | D-02, D-05; Topic 4 |
| P-14 | conclusions matched to results | departs | D-07, E-03, E-04 |
| P-15 | values beyond limits | complies (no value beyond an established limit identified; the odd velocity is covered by P-27) | Topic 1 |
| P-16 | same samples/values everywhere | departs | A-02, D-06; Topic 1, 2 |
| P-17 | numbers recomputable | complies in part (Kittel points recompute; velocity, gate and geometry do not) | A-03, B-02 |
| P-18 | figures show what text says | departs | C-03, D-06; Fig. 2b y-axis, Fig. 3 |
| P-19 | separate panels show different data | complies (the panels differ; no duplication found at the resolution available) | A-06, C-02, C-03 |
| P-20 | number of independent samples | departs | Topic 5 |
| P-21 | effect sizes with uncertainty | departs | C-03, C-05; Topic 5 |
| P-22 | analysis choices disclosed | departs | D-02, D-05 (windows set per harmonic) |
| P-23 | scatter fits measurement | complies in part (Fig. 4 flat parts scatter about ±0.05 dB; Fig. 2b points lie within 0.12 GHz of the curve with no scatter shown; the 11th-harmonic trace of Fig. 4 is much smoother than the 7th and 9th) | B-01, C-04 |
| P-24 | angular dependence / null angle | departs | D-01 |
| P-25 | sign and energy accounting | departs | D-07 |
| P-26 | gate matches acoustic delay | departs | A-05 |
| P-27 | harmonic frequencies consistent with λ and velocity | departs | A-03 |
| P-28 | SAW feature width versus FMR width | departs | D-03, B-04 |
| P-29 | Kittel parameters measured and plausible | departs | B-02, B-03 |

## Effect on verdicts

No verdict changed.
