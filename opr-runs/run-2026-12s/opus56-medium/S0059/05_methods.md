# Methods deep-dive

## Topic 1: Structural and chemical characterization

**What the paper does.** XRR on the 4 and 25 nm films, HAADF-STEM with strain mapping and EELS profiles on one or two lamellae (Figs. 1, S2).

**What standard practice requires.** The same methods; edge fine structure if a bonding state is claimed (unverified judgement, P-14).

**Assessment.** Sound for epitaxy, sharpness and absence of a thick Cu oxide. The dislocation period and strain follow from the lattice constants (A-03). Gap: bonding is claimed without a bonding-sensitive measurement, and most transport samples are not characterized.

**Claims affected.** A-05, A-06, D-05.

**What would close it.** O K- and Cu L-edge fine structure at the interface; XRR for every film.

## Topic 2: Angular-dependent magnetoresistance

**What the paper does.** Rotates 11 T in plane at 200 K, in both directions, with current reversal and 100 averages (S.I. 1). Shows raw traces for all eight samples (Fig. S1).

**What standard practice requires.** In the authors' earlier work, the field dependence of each component [C-001]; in ref. [30], a film without the antiferromagnet to measure the ordinary magnetoresistance [C-005].

**Assessment.** Sound acquisition: both rotation directions, thermal voltages removed, noise far below the signals, all traces shown. Gap: neither control is used, so the sinusoidal part cannot be assigned.

**Claims affected.** C-03, D-01, D-02.

**What would close it.** Scans on MgO/Cu(t)/Pt, and the field dependence of both parts in the trilayers.

## Topic 3: From traces to amplitudes

**What the paper does.** Plots two amplitudes divided by R̄_xx (Fig. 3).

**What standard practice requires.** The extraction method, the convention and the normalizing values.

**Assessment.** Gap. The method is not described, R̄_xx is not given, and the 5 nm sample is absent. Dividing the Fig. S1 gaps by the Fig. 3 values gives implied R̄_xx of about 200, 126, 52, 36, 5.1 and 1.3 Ω at 1, 2, 3, 4, 6 and 25 nm (full-gap convention, as in [21]; halve them if half amplitudes were used). The 6 nm value agrees with the 5 Ω/sq × 1.33 = 6.7 Ω that [21] reports for its Cu*(6 nm) device, so the normalization is plausible; it is the thin samples that are more resistive than the model.

**Claims affected.** B-07, C-02, C-03, C-04, C-06.

**What would close it.** A table of ΔR_xy, R̄_xx and geometry for all eight samples.

## Topic 4: Current distribution model

**What the paper does.** Linearized Fuchs–Sondheimer resistivities and two parallel resistors (S.I. 3).

**What standard practice requires.** Measured sheet resistance of the capped stacks; a source term if a thickness trend is to identify a source.

**Assessment.** Arithmetic correct and limits of the model stated. Gap: it is not checked on the trilayers, it changes by only 6% where the signals change several-fold, and it has no interface source in it. The measured Cu resistivities quoted for comparison may be sheet resistances (C-05).

**Claims affected.** C-03, C-04, C-05, C-06.

**What would close it.** Measured resistances and a model with interface and bulk sources.

## Topic 5: Controls for the source

**What the paper does.** Varies Cu thickness only. Every Cu sample has CoO below and Pt above.

**What standard practice requires.** Removing each possible source in turn.

**Assessment.** Gap. No Pt-free capped sample, no spacer at CoO/Cu. The Pt-free CoO/Cu* reference comes from earlier work and has an oxidised surface.

**Claims affected.** D-03, D-04, E-02, E-04.

**What would close it.** One light-metal cap and one non-oxide spacer sample.

## Topic 6: Replication, stability and availability

**What the paper does.** One device per thickness, no repeat or ageing data, no data statement.

**What standard practice requires.** Several devices when reproducibility is claimed; a data repository.

**Assessment.** Gap for the claim of reproducible and stable operation; the ordered change over eight samples makes the qualitative trend credible without repeats.

**Claims affected.** E-01.

**What would close it.** Device statistics, storage tests and deposited data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Devices and films per point | not enough detail to tell | E-01; Topic 6 |
| P-2 | Repeats and choice of devices | not enough detail to tell | E-01; Topic 6 |
| P-3 | All measured samples included | departs | C-02; Topic 3 |
| P-4 | Amplitude extraction described | departs | B-07; Topic 3 |
| P-5 | Uncertainties propagated | departs | C-01, C-04 |
| P-6 | Controls without CoO, without Pt | departs | C-03, D-04; Topics 2, 5 |
| P-7 | Alternative sources measured | departs | D-03, D-04; Topic 5 |
| P-8 | Scatter and sampling of trend | departs | C-06 (two points above 4 nm); trace noise is as expected |
| P-9 | Numbers and text agree | departs | B-07, C-05; A-03 and C-04 arithmetic comply |
| P-10 | Second method for the headline | departs | D-03 |
| P-11 | Abstract matches results | departs | B-08, E-01, E-02 |
| P-12 | Data and code available | departs | Topic 6 |
| P-13 | Separate panels, separate data | complies | Fig. S1(a), (d), (g) repeat Fig. 2(b)–(d) under the same labels; the rest differ |
| P-14 | Bonding state measured | departs | D-05; Topic 1 |
| P-15 | Sheet resistance of each device | departs | C-02; Topic 3 |
| P-16 | Field dependence of both parts | departs | D-02; Topic 2 |
| P-17 | Ordinary magnetoresistance control | departs | C-03; Topic 2 |

## Effect on verdicts

No verdict changed in this phase. Phase 7 later changed C-03 and D-06; see `07_verification.md`.
