# Phase 5: Methods deep-dive

## Topic 1: Number of devices and replication

**What the paper does.** Seven Hall bars at 30° steps (Fig. 2), apparently one per angle; one θ = 0° device for Fig. 1f–g, Fig. 3 and Fig. 5; an 8 nm CoPt sample (SI). Device, chip and growth-run counts are not stated (Methods, pp. 18–19).

**What standard practice requires.** The number made, measured and showing the effect, and replicates from independent preparations (T-REPRODUCIBILITY items 1–2). For an orientation selection rule, the scatter of ΔIc between nominally identical devices at one angle is the yardstick against which the angular contrast must be judged; edge asymmetry differs between any two strips [C-003].

**Assessment.** Gap. Device-to-device variation is visible (zero-field Ic ≈ 10–13 mA across Fig. 2a–g) but not quantified for ΔIc.

**Claims affected.** C-03, C-06, C-07, C-08, C-11, G-01.

**What would close it.** Several devices per orientation, on at least two growth runs, with ΔIc(0) mean and spread.

## Topic 2: Magnetic field at the sample and history

**What the paper does.** Magnetization set by ±1 T at 10 K; field swept +40 → −40 Oe at 5.4 K; "zero field" data at nominal H = 0 (pp. 6, 13). Write–read: no field applied. Two cryostats (ColdTUBE and PPMS) named without saying which data came from which.

**What standard practice requires.** Calibration of the field near zero and of the trapped field in a superconducting magnet, which is largest near zero nominal field and opposite to the last large field [C-006] (T-SAMPLE-ENVIRONMENT items 1–3).

**Assessment.** Gap, partly mitigated. Remanence is not addressed although the diode features in Fig. 2 live within ±10 Oe. The M-reversal at nominal zero field (Fig. 5e) shows the zero-field diode is intrinsic; remanence could contribute the M-independent offset (F-02) and the 0°/180° magnitude difference.

**Claims affected.** C-01, C-03, C-05, F-02.

**What would close it.** Magnet reset (oscillation to zero) or a Hall-probe/Pb-reference measurement of the residual field, and both sweep directions.

## Topic 3: Critical-current extraction and I–V protocol

**What the paper does.** Ic+ and Ic− from I–V sweeps (Keithley 6221/2182A); retrapping currents shown; three I–V curves per point in Fig. 5e only (Methods; Fig. 1g, 2, 5e).

**What standard practice requires.** A stated voltage criterion, sweep rate and repeat count, since switching currents of hysteretic strips are stochastic and heating-sensitive (CL-SUPERCONDUCTIVITY item 5; C-UNCERTAINTY item 1).

**Assessment.** Gap. The criterion and repeat statistics are missing for Fig. 2, so the uncertainty of each ΔIc point is unknown. The strong hysteresis (Ic/Ir ≈ 10) shows self-heating once resistive, which does not bias the switching current itself but makes sweep rate relevant.

**Claims affected.** C-03, C-06, C-07, C-08.

**What would close it.** Criterion, sweep rate, and switching-current distributions (or N repeats) per device.

## Topic 4: Second-harmonic measurements

**What the paper does.** Two SR830 lock-ins at 133 Hz, 0.4–6 mA, ±1.2 T loops, θ = 0° only; γ from the V2ω peak and Vω at the same field (Fig. 3; Methods).

**What standard practice requires.** Checks that the harmonic is not from heating, source or amplifier distortion, or overload, and that the reference frequency is justified (T-LOW-NOISE-ELECTRONICS items 2, 7); in a ferromagnet-containing stack, separation of ferromagnet-related second-harmonic signals from those of the superconductor.

**Assessment.** Gap. None of these checks is shown; the CoPt magnetization reverses inside the ±1.2 T loop. The extraction itself is described clearly. The measurements do not reach the zero-field regime or other orientations.

**Claims affected.** D-03, D-04.

**What would close it.** Frequency and amplitude checks, a normal-state (T > Tc) second-harmonic baseline, and angle-resolved γ.

## Topic 5: Growth and structural characterization

**What the paper does.** Co-sputtered Co30Pt70 at 325 °C on MgO(111), Nb at room temperature; XRD θ–2θ and φ scans in SI (pp. 4, 18).

**What standard practice requires.** Growth parameters sufficient to repeat (T-THIN-FILM-GROWTH item 1); for a claim resting on an interface, interface characterization (item 6); for epitaxy, more than a symmetric scan, and for a threefold claim, the twin-variant fraction (T-XRD item 8).

**Assessment.** Gap. Nb sputtering power, rates and Ar pressure are missing; composition is nominal; the CoPt/Nb interface is not characterized although the proposed mechanism lives there (E-03); XRD is not in the main text and the SI is missing.

**Claims affected.** A-01, A-02, E-03.

**What would close it.** Full growth parameters, measured composition, φ scan with twin fraction, cross-sectional TEM or reflectivity of the interface.

## Topic 6: Controls

**What the paper does.** Mirror-axis devices as internal nulls (Fig. 2); a Nb/Si control at all orientations (S12, missing); an 8 nm repeat (S8–S10, missing).

**What standard practice requires.** A control in which the claimed cause is absent and everything else kept (C-CONTROLS 1, 3).

**Assessment.** Partly sound. The mirror-axis nulls are a strong internal control built into the design: they are what the selection rule predicts and they are observed. The Nb/Si control removes CoPt altogether, so it does not isolate crystal symmetry from CoPt edges and stray fields. The decisive control (CoPt/Nb without in-plane C3v) is absent.

**Claims affected.** C-08, C-10, C-11.

**What would close it.** Polycrystalline or (001)-oriented CoPt/Nb patterned at the same angles.

## Topic 7: Angular fits

**What the paper does.** Red curves through Fig. 1e, 2i, 2j, apparently of the form A cos 3θ (not stated).

**What standard practice requires.** The function, its free parameters, uncertainty of the amplitude, residuals (T-MODEL-FITTING items 1, 4, 7).

**Assessment.** Gap, minor. The cos 3θ form is justified by the symmetry analysis (E-02), which is sound; the fit details are absent. Residuals (90° ≈ −0.3 mA; 0°/180° magnitude mismatch ≈ 0.3 mA) cannot be judged against noise.

**Claims affected.** C-07.

**What would close it.** Stated fit, amplitude ± uncertainty, and a test against a cos(θ − φ0) alternative.

## Topic 8: Data availability and supplementary material

**What the paper does.** No data statement; SI referenced throughout but not included and not on arXiv.

**What standard practice requires.** C-AVAILABILITY 1–2.

**Assessment.** Gap. Seven SI figures and Note 6 are needed to evaluate five claims.

**Claims affected.** A-01, A-02, C-09, C-10, F-01.

**What would close it.** Posting the SI and the underlying I–V data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 8 |
| P-2 | Analysis repeatable | not enough detail to tell | Topics 3, 4 |
| P-3 | Same value everywhere | departs | B-03 (pulse widths), F-02 (Fig. 5c vs 5e) |
| P-4 | Derived numbers recomputable | complies | A-04, C-07, F-06 |
| P-5 | Figures show what text says | complies | C-04; C-05 (antisymmetry only approximate); F-04 labels |
| P-6 | Separate panels show different data | complies | C-04 |
| P-7 | Null control shown | not enough detail to tell | Topic 6; C-10 |
| P-8 | Protection against expectation | not enough detail to tell | Topic 1 (device selection not described) |
| P-9 | Alternatives tested by measurement | departs | C-08, D-03, E-03 |
| P-10 | Tier-3 evidence | not applicable | no tier-3 claims |
| P-11 | Independent lines of evidence | complies | C-12 (SOT and SDE); F-02 (field and current writing) |
| P-12 | Conclusions no stronger than results | departs | C-03, D-04, G-01, G-02, G-03 |
| P-13 | Values beyond limits | complies | Jc ≈ 7 MA/cm² for Nb at 0.7 Tc is plausible (Topic 3) |
| P-14 | Processing described | complies | γ extraction stated (D-01) |
| P-15 | Unprocessed data shown | departs | Fig. 2 I–V curves not shown except Fig. 1g |
| P-16 | Robust to processing | not enough detail to tell | Topic 3 (Ic criterion) |
| P-17 | Sample size stated | departs | Topic 1 |
| P-18 | Effect sizes with uncertainties | departs | C-03, C-07 |
| P-19 | Analysis choices disclosed | not enough detail to tell | Topic 1 |
| P-20 | Scatter fits measurement | not enough detail to tell | C-07; F-05 (Fig. 5e error bars consistent) |
| P-21 | Uncertainty stated | departs | Tc, Ic, ΔIc, η without uncertainty; γ partial |
| P-22 | Uncertainty propagated | departs | η, γ |
| P-23 | Calibration described | departs | Topic 2 |
| P-24 | Contacts stated | departs | Hall-bar terminals for I–V not specified |
| P-25 | Excitation dependence | complies | Fig. 3a–c current dependence shown |
| P-26 | Tc criterion | complies | A-04 |
| P-27 | Ic criterion | departs | Topic 3 |
| P-28 | Growth repeatable | departs | Topic 5 |
| P-29 | Interface characterized | departs | E-03; Topic 5 |
| P-30 | Signal from film not substrate | not enough detail to tell | C-10 (Si vs MgO) |
| P-31 | Epitaxy beyond symmetric scan | not enough detail to tell | A-02 (S1b missing) |
| P-32 | Lock-in background, frequency choice | departs | Topic 4 |
| P-33 | Harmonic not from heating/distortion | departs | Topic 4; D-03 |
| P-34 | Field at sample, remanence | departs | Topic 2 |
| P-35 | History stated | complies | ±1 T at 10 K, write at 300 K, read at 5.4 K stated |
| P-36 | Both sweep directions | departs | C-04, C-05 |
| P-37 | Devices made/measured/showing effect | departs | Topic 1 |
| P-38 | Independent preparations | not enough detail to tell | C-09 |
| P-39 | Spread related to properties | departs | Ic variation unexplained (Topic 1) |
| P-40 | Fit form stated | departs | Topic 7 |
| P-41 | Residuals shown | departs | Topic 7 |
| P-42 | Fit uncertainties | departs | Topic 7 |
| P-43 | Fabrication edge asymmetry excluded | departs | C-08, C-11 |
| P-44 | Polarity reverses with M | complies | F-02 |
| P-45 | Structure characterized as in earlier work | not enough detail to tell | A-01, A-02 |

## Effect on verdicts

No verdict changed.
