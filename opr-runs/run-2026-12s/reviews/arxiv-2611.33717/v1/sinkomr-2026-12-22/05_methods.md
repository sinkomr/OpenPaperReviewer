# Methods

## Topic 1: Magnetic field near zero

**What the paper does.** Initializes with ±1 T at 10 K, then sweeps +40 to -40 Oe (p. 6, Fig. 2). No calibration or compensation of the field is described.

**What standard practice requires.** Magnet remanence depends on history and can be significant at nominal zero [C-007]. In Josephson junctions, a self-field combined with the sample's own remanent magnetization (not the magnet's) can mimic a zero-field diode [C-006].

**Assessment.** Gap, limited in effect. All Ic(H) curves centre near -4 Oe, and reversing the initialization reverses magnet remanence together with magnetization. For the 0° device, the current-written reversal of Fig. 5e (non-reversing part about 0.07 mA of 1.2 mA) shows the zero-field diode follows the CoPt state.

**Claims affected.** C-04, G-01, E-04.

**What would close it.** Degauss or zero-field cool after current writing; a Nb reference in the same field history.

## Topic 2: Critical-current extraction and replication

**What the paper does.** One I-V per field in Fig. 2; three per point in Fig. 5e; one device per angle as far as stated.

**What standard practice requires.** A stated criterion, sweep rate, repeat statistics and device count (unverified judgement).

**Assessment.** Gap. The switching is strongly hysteretic (Ir about 12 % of Ic), so single-sweep values carry scatter; mirror-axis traces reach ±0.6 mA. The pattern at zero field (0.85-1.5 mA) still stands out. The sign alternation is a sound internal test, since no uniform artefact gives it.

**Claims affected.** C-02, C-05, C-06, F-05.

**What would close it.** Switching-current histograms and replicate devices.

## Topic 3: Controls

**What the paper does.** Nb on Si and an 8 nm CoPt replicate, both only in the supplement; mirror-axis devices in the main text.

**What standard practice requires.** A null where the effect should vanish.

**Assessment.** The mirror-axis devices are a strong built-in null, shown in Fig. 2. The other controls cannot be assessed; Nb on Si differs in substrate from the sample stack.

**Claims affected.** C-08, C-09, C-10.

**What would close it.** Supply the supplement; add a Nb/MgO(111) control.

## Topic 4: Second harmonic

**What the paper does.** V1ω and V2ω at 133 Hz over ±1.2 T at θ = 0° only; γ from the peak.

**What standard practice requires.** Comparison at like field, phase and thermal checks (unverified judgement).

**Assessment.** Gap: peak field varies about tenfold across the current series; no angle dependence; no thermal tests.

**Claims affected.** D-01, D-02, D-04, D-05.

**What would close it.** Field-resolved γ and V2ω versus θ.

## Topic 5: Edge-barrier model

**What the paper does.** A phenomenological model with one edge per polarity (pp. 11-12).

**What standard practice requires.** Both edges for both polarities [C-001].

**Assessment.** Gap: ΔIc = min(2j, δjc); zero at zero local field. The point-group analysis is sound and was reproduced independently.

**Claims affected.** E-01, E-02, D-05.

**What would close it.** State the field condition and estimate the CoPt stray-field current.

## Topic 6: Magnetization writing

**What the paper does.** 2 ms ±60 mA pulses at 300 K; Hall readout.

**What standard practice requires.** Stating the switched fraction [C-002].

**Assessment.** Gap: about 40 % of the saturated Hall signal reverses (Fig. 5b). The readout protocol itself is shown directly.

**Claims affected.** F-01, F-05.

**What would close it.** Report the fraction, field history and many-cycle error rate.

## Topic 7: Availability and consistency

**What the paper does.** No data or code statement; supplement not posted with the preprint.

**Assessment.** Gap. Smaller inconsistencies: fitted curves carry an offset; Fig. 5c -M ΔIc (≈ -0.6 mA) differs from Fig. 5e (-0.9 to -1.2); Fig. 5c -M arrows point as for retrapping; methods give 30 µs SOT pulses and then say readout "also" used 2 ms; coercive field 230 Oe in Fig. 1c and 5100 Oe in the text with temperatures not both stated.

**Claims affected.** A-01, A-02, C-08, C-09.

**What would close it.** Post the supplement and data; correct the labels.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and supplement available | departs | Topic 7 |
| P-2 | Uncertainties and calibration | departs | Topic 2; claim C-06 |
| P-3 | Controls and alternatives | not enough detail to tell | Topic 3 |
| P-4 | Processing described | departs | Topic 2 |
| P-5 | Evidence in proportion | departs | claims D-05, G-01 |
| P-6 | Internal consistency | departs | claim C-04; Topic 7 |
| P-7 | Device and repeat numbers | departs | Topic 2 |
| P-8 | True field near zero | departs | Topic 1 |
| P-9 | Both edges in model | departs | Topic 5 |
| P-10 | Ic criterion and statistics | departs | Topic 2 |
| P-11 | Harmonics at like field | departs | Topic 4 |
| P-12 | Switched fraction | departs | Topic 6 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changed G-01 and the severity of C-04 and E-01 (see the verification log).
