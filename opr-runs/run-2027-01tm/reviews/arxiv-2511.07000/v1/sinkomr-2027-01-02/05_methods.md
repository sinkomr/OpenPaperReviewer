# Phase 5: Methods deep-dive

## Topic 1: Two-coil mutual inductance and its analysis

**What the paper does.** Measures pickup V′, V″ with a masked coil pair at 200 mA, 1–40 kHz, subtracts an empty background, reads V′ as σ(ν) (p. 3, SI II) and fits power laws and cusps.

**What standard practice requires.** A coil-response model or calibration linking the complex voltage to sheet conductance; for weak screening V ∝ ν²σ in bulk [C-002].

**Assessment.** The background subtraction and the Cu mask are sound design, and a temperature- and frequency-dependent signal is reproducibly seen in two crystals. Gap: no inversion to σ; V′ ∝ σ is wrong by a frequency factor.

**Claims affected.** A-03, D-03, D-08.

**What would close it.** Calibrate on a known film; fit complex M(ν) to σ1 + iσ2.

## Topic 2: Equivalent-circuit analysis

**What the paper does.** Overlays V″(V′) on simulated Z″(Z′) with separate axes, chooses circuits by temperature and frequency branch (SI X).

**What standard practice requires.** Fit measured complex impedance, report parameter uncertainties and show each element is needed; as done with electrodes in [C-010].

**Assessment.** Gap. No transfer function; R values incompatible with DC resistance; L has no leverage; n > 1; Table II misses the overlays at 2 and 5 K; voltages differ from Fig. 3.

**Claims affected.** D-04, D-05, D-06, E-04, E-05, E-07.

**What would close it.** Replace the analogy by the coil-response fit of Topic 1.

## Topic 3: Transport (ρ, I-V) and self-heating

**What the paper does.** DC ρ(T) at 1 mA, I-V to ±5 mA, diode-law fit and Arrhenius plot.

**What standard practice requires.** Geometry stated, ohmic regime or symmetric models for nonlinearity, thermal tests [C-011].

**Assessment.** ρ(T) shape and the I-V nonlinearity are shown and current power is small (4 µW). Gaps: ρ units (about 10⁴ against [C-001]), unlabelled above-Tg I-V inset, diode law on antisymmetric data, geometry unstated.

**Claims affected.** A-02, B-03, B-06, B-07, B-08.

**What would close it.** Four-probe geometry, R(T) from I-V slopes, pulsed I-V.

## Topic 4: Specific heat decomposition

**What the paper does.** Fits γT + β3T³ + AT³ln(T/TMFL) + BT⁻², at 0–9 T, and reads residuals by temperature range.

**What standard practice requires.** Low-temperature fit range for the log term [C-008]; lattice reference including the Sm Einstein mode [C-009].

**Assessment.** The multi-field data are a useful set. Gaps: parameters cannot reproduce the curve above about 40 K; B units inconsistent; residual panel mislabelled; no lattice reference.

**Claims affected.** B-10, C-01, C-02, C-03, C-05.

**What would close it.** Publish C(T) data; subtract LaB6; refit with stated ranges.

## Topic 5: Temperature scales and fits

**What the paper does.** Takes T*, Tg from extrema, Tks from a Hamann fit, Tc from a divergence fit.

**What standard practice requires.** Parameter correlations and alternative forms, since a reported uncertainty must reflect them (JCGM 100, card C-UNCERTAINTY).

**Assessment.** T* and Tg are directly visible. Teff and Tc are not determined by the data.

**Claims affected.** B-04, B-05, D-09.

**What would close it.** χ² profiles and non-divergent alternatives.

## Topic 6: Samples, replication, availability

**What the paper does.** Two Al-flux crystals with IRR 3.2×10³ and 4×10⁴; XRD and WDS; no data or code statement.

**What standard practice requires.** Same quantities on each crystal when disorder is invoked; data available.

**Assessment.** Characterization of sII is sound and key features recur in sI. Gap: the two-fluid quantities, Lν0 and C(T) are shown for one crystal only (sII); disorder is never varied on purpose; data not deposited.

**Claims affected.** B-02, E-04, E-08.

**What would close it.** A disorder series and a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis availability | departs | Topic 6 |
| P-2 | Uncertainties of headline quantities | departs | B-04, B-08, D-09 |
| P-3 | Calibration and geometry | departs | Topics 1, 3 |
| P-4 | Reference or null measurement | departs | Topics 1, 4 |
| P-5 | Alternatives tested by measurement | departs | E-01 to E-04 |
| P-6 | Fitting steps and robustness | departs | Topic 5 |
| P-7 | Evidence for tier-3 claims | departs | E-claims |
| P-8 | Conclusions match results | departs | E-08, D-09 |
| P-9 | Values within physical limits | departs | B-03, C-03, D-04, E-06 |
| P-10 | Same samples, values, units | departs | B-02, B-03, B-06 |
| P-11 | Derived numbers recomputable | departs | C-01, B-07, D-06 |
| P-12 | Figures show what text says | departs | C-02, D-06, D-07 |
| P-13 | Sample count and replication | departs | Topic 6 |
| P-14 | Analysis choices disclosed | not enough detail to tell | Topic 2 |
| P-15 | Scatter against noise | departs | SI Fig. 6(a), Topic 7 |
| P-16 | TCMI relation to conductivity | departs | A-03 |
| P-17 | Circuit identifiability | departs | D-04, E-05 |
| P-18 | C(T) term validity | departs | C-01, C-02 |
| P-19 | Self-heating excluded | not enough detail to tell | A-02 |

## Topic 7: Noise panel

**What the paper does.** SI Fig. 6(a) plots "Noise (µV)" against current at 5 K and says there is no significant change.

**What standard practice requires.** A noise definition (rms, bandwidth); a noise amplitude cannot be negative.

**Assessment.** Gap: the plotted values fall from about 11 µV to about 0, some below zero, so the panel does not show constant fluctuations. It is a supporting argument for A-02 only.

**Claims affected.** A-02.

**What would close it.** Define the quantity and plot rms noise.

## Effect on verdicts

No verdict changed.
