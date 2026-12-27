# Phase 5: Methods deep-dive

## Topic 1: phase measurement with an asymmetric interferometer

**What the paper does.** Two nanowires joined by ex situ Al contacts form a loop of about 4.5 μm² (δH⊥ = 460 μT, p. 2). With the reference junction opened so that I_SW^R > I_SW^T, I_SW(H⊥) is fitted with a sinusoid whose phase is φ0 (p. 2; Fig. 2a,b). The phase excursion δφ0 = φ0(−40 mT) − φ0(40 mT) removes a common offset (p. 3). The geometry has a nonmagnetic reference arm in the same loop, which is a sound design for a relative phase: the shift can only come from the target arm or from flux.

**What standard practice requires.** A published design for gate-controlled φ0 in an interferometer takes the phase from the zero-supercurrent crossing against a pinched-off baseline and includes controls: a field parallel to the current gives no gate-dependent shift and an angle dependence is measured; it notes that microtesla control of the perpendicular field matters [C-002]. A pattern phase from a sinusoidal fit equals φ0 only for a rigidly shifted current-phase relation; polarity, threshold and residuals should be stated [C-006, C-007].

**Assessment.** Gap. The design is appropriate and the fit follows the data in Fig. 2a,b; what is missing is a nonmagnetic-target control over the same H∥ range, the switching-current polarity and threshold, residuals, and error bars on Fig. 2c. The gate dependence (a factor of four, which no gate-independent artefact produces) and the hysteresis tracking EuS coercivity compensate in part.

**Claims affected.** B-01, B-03, B-04, B-05, C-01.

**What would close it.** The same protocol with the reference junction as the probed junction (target depleted), data for both current polarities, and the thresholds and residuals of the fits.

## Topic 2: field alignment, cross-talk and flux artefacts

**What the paper does.** The H⊥ axis is "corrected for geometric cross-talk arising from an approximately 1° out-of-plane misalignment" (SM p. 1); the main text says the cross-coupling is handled "as detailed in the Supplemental Material", which gives two sentences (p. 3; SM p. 1).

**What standard practice requires.** The calibration, its uncertainty and its propagation into the result should be shown, since the correction is large: 1° gives 0.0175 × 80 mT = 1.4 mT ≈ 3.0 periods ≈ 19 rad ≈ 6.1π over the ±40 mT window, three times the reported 2π. An angle error of 0.07° gives about ±0.4π, which is about what the flat plateaus of Fig. 2c bound (B-03). A tilt-induced CPR drift is also reported in the authors' earlier interferometer work [C-003], and [21] stresses microtesla control [C-002]. Flux from the EuS stray field is small by [35] (negligible stray field for the wire; from [35]'s numbers, zero for a symmetric loop, about 0.01–0.02 Φ0 for an unbalanced one and an absolute ceiling of 0.06–0.08 Φ0 per pole for a loop of this area, a reviewer's estimate that the Phase 4 sub-agent and I both made) [C-008]; flux trapped in the Al leads or magnet remanence after ±200 mT cycles, with 3.5 mT perpendicular at 1°, is not discussed. The remanent pattern shift of 0.2 periods (Fig. 5b) to 0.4 periods (Fig. 2c) corresponds to about 90–180 μT of equivalent perpendicular field (B-04). The paper's own Fig. 2c and Fig. 3a differ by 0.3–0.5π in δφ0 at the same gate settings (C-01), about the size of this uncertainty.

**Assessment.** Gap, mitigated. The correction's accuracy sets the absolute size of δφ0 (about ±0.4π) but not the gate dependence (a constant offset) or the existence of hysteresis.

**Claims affected.** B-01, B-02, B-03, B-04, B-10, C-01.

**What would close it.** The calibration procedure and angle with uncertainty, uncorrected maps, a nonmagnetic-target run, and an estimate of the flux trapped in the leads after a ±200 mT cycle.

## Topic 3: gate-dependence protocol

**What the paper does.** The target junction gate is adjusted to hold I_SW^R/I_SW^T approximately constant while V_BG or V_PG is swept (p. 3); at V_BG below −7 V the compensation fails. δφ0 is plotted against the swept gate (Fig. 3).

**What standard practice requires.** The ratio and the compensating gate voltage shown for every point, since the compensating gate changes the junction itself, and a statement of whether the magnetic state was reset (polarised) before each point.

**Assessment.** Gap. Neither the ratio nor V_TG appears, so the plotted dependence is along an unreported path in three gate voltages. The measured trend is large and not an artefact of a constant offset.

**Claims affected.** C-01, C-02, C-03, C-04.

**What would close it.** A table of I_SW^R, I_SW^T, V_TG at each point, and a scan with V_TG fixed over the range where the ratio stays acceptable.

## Topic 4: uncertainty, statistics and replication

**What the paper does.** Fig. 3 has error bars combining the fit uncertainty and the detection threshold; Fig. 2c, Fig. S2 and Fig. 5a have none, Fig. 5b has; two devices are reported, with the second one's gate dependence given as two points per scan with guide lines (Fig. S2b,c). The gap has a fit uncertainty (±3 μeV), and η has ±2% with no stated derivation.

**What standard practice requires.** Uncertainties on each plotted phase and the way they are obtained, repeated sweeps on one device, and a count of devices adequate to a claim of reproducibility. A claim resting on two devices that disagree in sign for one gate (V_PG) is a claim about each device.

**Assessment.** Gap. The key quantity δφ0 has error bars in one figure only and no repeats; replication is partial (hysteresis reproduced, gate trends not for V_PG).

**Claims affected.** B-03, C-02, C-04, C-05, C-06, D-01.

**What would close it.** Error bars on Figs. 2c and S2, repeat sweeps at several cooldowns, and complete gate scans on a third device.

## Topic 5: diode measurement

**What the paper does.** Repeated dc I–V sweeps of the target junction at zero field with the reference junction depleted; offsets corrected "following the procedure described in Ref. [44]"; mean switching currents give η = (−21 ± 2)% (End Matter Appendix B; Fig. 6).

**What standard practice requires.** The offset values and how they were obtained for this device, and a bound on the reference junction's supercurrent (P-28, P-29). [44]'s own series-resistor control gives an apparent η of −7%, and its offset (175 pA) would shift η by about 3 points at these currents [C-005].

**Assessment.** Sound in design, with a gap in disclosure. The histograms are clearly separated and the effect is larger than the documented artefacts; the offsets and the reference-arm bound are not stated, and [47]'s conditions for an interferometric diode are not excluded by a number [C-007].

**Claims affected.** D-01, D-02, D-03.

**What would close it.** The offset values and the reference-junction switching current at the diode settings.

## Topic 6: electrostatic simulation and effective model

**What the paper does.** A Schrödinger–Poisson (Thomas–Fermi) plus BdG calculation of a scaled-down cross-section, Rashba α from the local field in InAs only (SM Eq. S3), α as an LDOS-weighted average over the leads (Fig. 4, Fig. S5); an effective two-mode model of a junction with Matsubara free energy for φ0 (End Matter Appendix C; SM p. 5).

**What standard practice requires.** The method is that of [30, 37], which I read for [37]: it computes gap, exchange and topological quantities against gate and does not validate α against a measurement [C-009]. Standard practice for attributing an effect to one parameter is to show it controls the effect in the model that produces it, and that other parameters cannot account for the trend. Here: (i) the electrostatic model has exchange along x only and does not compute φ0 (SM Eq. S1); (ii) the effective model needs By ≠ 0 [C-001] and reaches |φ0| of 0.12π at α = 25 meV nm and 10⁻³–10⁻² π at the α of Fig. 4, against about π per state measured; (iii) the exchange-field trend is opposite to the measured one (SM p. 4); (iv) the simulated gate voltages (−1.5 to 0 V; −1 to 0 V) do not overlap the measured ones and the geometry is scaled (Table I). The authors state (iii) and (iv) as limits and call the results qualitative.

**Assessment.** Sound as a qualitative electrostatic calculation, with transparent parameter tables and the code cited on Zenodo; gap as evidence for the specific attribution to α. The model results are described and stand as results (E-01, E-02, E-05, E-06, E-08); the attribution is E-03, E-04, E-07.

**Claims affected.** C-04, C-06, E-01 to E-10.

**What would close it.** φ0 computed on the gated cross-section with a measured exchange direction; the calculation on both devices; the trends of h_ex, Δ and α together with the mismatch μS − μN.

## Topic 7: sample characterisation

**What the paper does.** Growth and fabrication are described in detail (SM p. 1); SEMs show the etched junction (Fig. S1); the gap is obtained from MAR peaks n = 2–5 (Δ = 110 ± 3 μeV, Fig. S3) and a separate tunnelling device (peaks near ±120 μV, Fig. S4). EuS magnetisation of these devices is not characterised; the shell orientation is inferred from micrographs (SM p. 2).

**What standard practice requires.** An image or spectroscopic evidence that the 2 nm EuS survives the etch in the junction; a nonmagnetic comparison of the same Al thickness for attributing a gap reduction to exchange (P-6, P-34; the benchmark of Octavio et al., whose abstract was opened in Phase 7 [C-014]).

**Assessment.** Gap, minor. The MAR analysis is routine and cross-checked to about 10% by the tunnelling device; the EuS survival and the gap attribution rest on process description and a different wire.

**Claims affected.** A-01, A-02, A-04, A-05.

**What would close it.** A cross-section TEM/EDS of an etched junction and a nonmagnetic 20 nm Al junction from the same batch.

## Topic 8: availability of data and code

**What the paper does.** No data or code availability statement; the simulation package is cited as Zenodo software in the SM (doi 10.5281/zenodo.3974288); the phase-extraction and cross-talk correction code is not mentioned.

**Assessment.** Gap, minor: the raw interference maps behind Fig. 2c and Fig. 3 and the analysis scripts are not offered, which matters because the central quantity depends on a correction that cannot be reproduced from the text.

**Claims affected.** B-01, B-03, C-01.

**What would close it.** A repository with the raw maps, the correction parameters and the fit code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability statement | departs | Topic 8 |
| P-2 | Code or repeatable description | departs | Topic 8; B-01; E-01 |
| P-3 | Uncertainty on headline quantities | departs | Topic 4; B-03; C-02 |
| P-4 | Uncertainty carried through | departs | Topic 2; B-10 |
| P-5 | Field-axis calibration | departs | Topic 2; B-01 |
| P-6 | Control where effect should vanish | departs | Topic 1; A-05; B-05 |
| P-7 | Alternatives tested by measurement | departs | Topic 6; C-04; E-04 |
| P-8 | Processing steps described | departs | Topic 1; B-01 |
| P-9 | Raw maps shown | complies | Fig. 2a,b and Fig. 3 insets show maps; the unprocessed H⊥ axis is not shown (B-01) |
| P-10 | Robustness to processing choices | not enough detail to tell | Topic 2; B-03 (plateau flatness is a partial check) |
| P-11 | Evidence for tier-3-like attribution | departs | E-04; Topic 6 |
| P-12 | Independent lines of evidence | complies | hysteresis, EuS coercivity, gate dependence and device 2 for B-05; departs for E-04 |
| P-13 | Conclusions match results | departs | E-03; F-02; B-09 |
| P-14 | Values beyond established limits | complies | δφ0 up to about 2.3π is large against [21] (0.2–0.25π) and [19] (above π/2) [C-002, C-012] but within different systems and is the paper's own result; gap and η are ordinary (A-04, D-01) |
| P-15 | Same value everywhere | departs | δφ0 at V_BG = 10 V, V_PG = 5 V is "≈ 2π" in the text, about 2.15π in Fig. 3a and about 2.4–2.6π from the markers of Fig. 2c; the zero-field branch separation is about 0.8π in Fig. 2c and about 0.4π in Fig. 5b; Fig. 1 uses V_PG = −5 V and Fig. 2 uses 5 V, as captioned |
| P-16 | Recomputable numbers | complies | η −21% recomputed (D-01); loop area 4.5 μm² (B-01); Δ from MAR orders (A-04) |
| P-17 | Figures show what text says | departs | Fig. 3b y-axis truncated (C-02); Fig. S2 two-point scans with guide lines (C-05) |
| P-18 | Separate data for separate panels | complies | Fig. 2a/b, device 1/2 and Fig. 3 insets show different data; no repeated trace found |
| P-19 | Number of devices and sweeps | departs | Topic 4; C-05 |
| P-20 | Effect sizes with uncertainty | not enough detail to tell | C-02 (V_PG trend); Fig. S2 |
| P-21 | Analysis choices disclosed | departs | Topic 3; C-01; C-03 |
| P-22 | Scatter consistent with stated noise | not enough detail to tell | Fig. 2c has no error bars; Fig. 6b histograms look consistent with sweep-to-sweep noise (D-01) |
| P-23 | Nonmagnetic control of the phase | departs | Topic 1; B-05 |
| P-24 | Cross-talk with uncertainty | departs | Topic 2; B-01; B-03 |
| P-25 | Pattern phase equals φ0 under nonsinusoidal CPR | departs | Topic 1; B-01 |
| P-26 | Asymmetry condition quantified | departs | Topic 3; C-03 |
| P-27 | Stray flux estimated | departs | Topic 2; B-04; B-11 |
| P-28 | Diode offsets and statistics | complies | Fig. 6 repeated sweeps with histograms; offset values not given (Topic 5) |
| P-29 | Diode from the target alone | departs | Topic 5; D-02 |
| P-30 | Diode–φ0 link shown by measurement | departs | D-03; D-04 (by citation only) |
| P-31 | Simulation validated, scales mapped | departs | Topic 6; E-01; C-06 |
| P-32 | Simulated quantity is the mechanism's quantity | departs | Topic 6; E-04; E-06 |
| P-33 | Competing parameters ruled out | departs | Topic 6; E-03; E-04 |
| P-34 | MAR assignment and independent gap | complies | A-04 (two techniques agree to about 10%) |

## Effect on verdicts

No verdict changed.
