# Methods deep-dive

## Topic 1: Power-dependent loss

**What the paper does.** DCM fits of S21 at several drive powers; δiLP is the lowest-power point, ⟨n⟩ ≈ 5 to 25 (Sec. III.A, Fig. 3).

**What standard practice requires.** A power sweep reaching the low-power plateau, or a fit of the TLS model with a separate power-independent term [C-001].

**Assessment.** Sound: 16 resonators, 95% fit intervals shown, the missing plateau stated. Gap: no TLS fit, so TLS and residual loss are not separated; two hBN resonators keep higher loss at high power.

**Claims affected.** B-03, B-04, C-06, F-02.

**What would close it.** Per-resonator fits of FδTLS, nc, β and residual loss.

## Topic 2: Temperature sweep

**What the paper does.** Fits Eq. (1) below 300 mK; Tc fixed at 8.9 K, α at 0.1.

**What standard practice requires.** Eq. (1) fit over a window free of quasiparticle shifts [C-001], with residuals.

**Assessment.** Sound: the restriction of the window is stated and a re-fit of the plotted points reproduces the two shown values. Gap: the cause of the downturn near 1 K is unidentified, the device-film Tc was not measured, the hBN fit has structured residuals, three resonators are missing from Fig. 4c.

**Claims affected.** C-01, C-02.

**What would close it.** Tc of both films; residuals; exclusion rule.

## Topic 3: Chips, controls and replication

**What the paper does.** One hBN and one bare-sapphire chip from one Nb deposition, same mask, same copper bar.

**What standard practice requires.** A control that differs only in the layer under test, and more than one chip if the layer is to be credited (judgement).

**Assessment.** Sound: co-sputtering and co-cooling. Gap: one chip each; the pre-growth and growth thermal history of the hBN wafer has no stated counterpart; frequencies show the chips are not equivalent (Table I against [C-003]).

**Claims affected.** A-05, C-04, F-03.

**What would close it.** Replicate pairs, an annealed control, Tc and line-width metrology.

## Topic 4: Participation-ratio estimate

**What the paper does.** AWS Palace eigenmode solution on resonator R5; three interfaces, assumed thicknesses and loss tangents.

**What standard practice requires.** Stated geometry and thicknesses, uncertainty, and ideally several geometries [C-002][C-003].

**Assessment.** The arithmetic is consistent and the degeneracy is acknowledged. Gap: participations differ from those of the mask publication, which states no thickness or permittivity; SA thickness, trench depth and mesh convergence are not given; no uncertainty.

**Claims affected.** D-01, D-02, F-02.

**What would close it.** Publish the model and reconcile with Ref. [45].

## Topic 5: Noise and stability

**What the paper does.** 60 s on-resonance PSDs (USRP), few-hour timestreams (QICK), white plus TLS model [C-004].

**What standard practice requires.** Matched internal power, per-device values with spread, at least three powers for a scaling law [C-004].

**Assessment.** Sound: frequency and dissipation quadratures compared, amplifier template from data, poor Lorentzian fit disclosed. Gap: representative pair is R3 of each chip; a quoted ratio disagrees with Fig. 11; means have no data; Qi correlation not shown; different input chain for the control timestreams, which also sits uneasily with "measured simultaneously".

**Claims affected.** E-02 to E-08, F-04.

**What would close it.** Table of per-resonator noise, matched ⟨n⟩, description of both readout chains.

## Topic 6: Film characterization and data availability

**What the paper does.** Reports film properties in words; tests sputter damage on exfoliated flakes; no data statement.

**What standard practice requires.** Data on the tested film and interface; a data statement (C-AVAILABILITY).

**Assessment.** Gap.

**Claims affected.** A-02, A-03, F-02.

**What would close it.** Publish the film data and the S21 sweeps.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data statement | departs | Topic 6 |
| P-2 | repeatable analysis, code | not enough detail to tell | Topics 4, 6 |
| P-3 | uncertainties on headline values | departs: spreads given for loss, none for δMS or noise means | D-01, E-04 |
| P-4 | propagation into derived values | departs | Topic 4 |
| P-5 | calibration of ⟨n⟩ and temperature | not enough detail to tell (77 dB is an estimate) | B-03 |
| P-6 | control differs only in hBN | departs | Topic 3 |
| P-7 | alternatives tested | departs | B-06, C-01 |
| P-8 | fit ranges and robustness | complies in part | Topic 2 |
| P-9 | evidence in proportion | departs for conclusions | F-02 to F-05 |
| P-10 | consistent samples and values | departs: noise ratio; resonator subsets | E-03, Topic 2 |
| P-11 | numbers recomputable | complies except E-03 | B-01, C-03, E-03 |
| P-12 | independent sample count | departs: one chip each | Topic 3 |
| P-13 | exclusions and selections disclosed | departs | Topics 2, 5 |
| P-14 | scatter against noise | departs for hBN temperature fit | C-02 |
| P-15 | low-⟨n⟩ or TLS fit | departs | Topic 1 |
| P-16 | TLS and residual separated | departs | B-04 |
| P-17 | participation inputs and design | departs | Topic 4 |
| P-18 | degeneracy stated or broken | complies (stated, not broken) | D-01, D-02 |
| P-19 | noise separation and scaling | complies in part | E-01, E-02 |
| P-20 | film characterized as measured | departs | Topic 6 |

## Effect on verdicts

No verdict changed in Phase 5.
