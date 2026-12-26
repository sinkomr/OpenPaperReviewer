# Phase 5: Methods deep-dive

## Topic 1: Strain generation and calibration

**What the paper does.** Piezo cell after Hicks et al.; ε from a gap capacitor; crystal of 1.00 mm across a 1.00 mm gap, ends glued; coil over the crystal (pp. 2, 6; Fig. 6).

**What standard practice requires.** An estimate of how much of the apparatus strain reaches the sample; Ref. [35] used a finite-element model and found a factor 0.9 for its geometry [C-002].

**Assessment.** Gap. The capacitor measures the cell. No transfer estimate, uncertainty or homogeneity test is given, and the glued overlap is not explained. The NQR frequencies, which would be an internal gauge, do not move. The ac-χ onset shift and the Sb(1) narrowing show that the crystal does respond.

**Claims affected.** A-01, A-02, A-03, C-04, C-05, D-07, F-02.

**What would close it.** Mounting dimensions, a finite-element transfer factor, a strain-free repeat, and a second crystal.

## Topic 2: ac susceptibility and the definition of Tc

**What the paper does.** Onset Tc from the tank-circuit frequency (Fig. 1); no trace at +0.90%.

**What standard practice requires.** A stated criterion, and onset and bulk (midpoint or zero) values when the transition broadens (unverified judgement).

**Assessment.** Gap. Traces are raw and overlaid, which is good practice and allows the check here: from 0 to +0.68% the onset moves 0.47 K, the midpoint 0.11 K. The zero-strain onset (3.0 K) is above the ∼2.5 K quoted for CsV3Sb5 on p. 1, and the midpoint is 2.28 K; the difference is not discussed.

**Claims affected.** B-02, F-03, F-10.

**What would close it.** Criterion, midpoint values, the +0.90% trace.

## Topic 3: Relaxation data and the two-component model

**What the paper does.** 1/T1 from single-exponential-family recovery fits; model of p. 7.

**What standard practice requires.** Recovery curves or a statement on T1 distribution below Tc; a heating test (Ref. [19] states one [C-001]); nodes argued from low-temperature behaviour [C-001]; fit uncertainties and alternatives.

**Assessment.** Gap in the analysis; the point density near Tc at +0.90% is good.

Reviewer's re-analysis (calculation; assumptions flagged):

- Data: 13 points of 1/T1T at +0.90%, 1.6–3.6 K, and their error bars, read from the vector paths of Fig. 2b; rate R = T × (1/T1T).
- Model: R(T) = 0.712 × 2 ∫0^∞ [N² + M²] f(1−f) dE (E and T in kelvin). N = w N1 + (1−w) N2 and M = w M1 + (1−w) M2, each component the BCS DOS (angle-averaged for anisotropic gaps) box-broadened by ±bΔ.
- Assumed because unstated: Δ(T) = Δ0 tanh(1.74 √(Tc/T − 1)); Tc1 = 3.6 K, Tc2 = 3.0 K; broadening proportional to Δ(T) in the baseline, constant in one variant; rates added without the cross term in another.
- Minimisation: Nelder–Mead from several starts; no formal confidence intervals.

| Model (13 points) | χ² baseline | χ² constant broadening | χ² separate sum |
|---|---|---|---|
| s + line-nodal | 11.4 | 8.3 | 13.0 |
| s + s (no nodes) | 12.0 | 8.6 | 14.4 |
| s + nodeless anisotropic | 12.5 | 9.0 | 14.6 |

Baseline best values: s + nodal w = 0.49, 2Δ1/kBTc1 = 6.0, 2Δ2/kBTc2 = 2.5; s + s w = 0.43, 5.7, 2.3. A single gap with one Tc = 3.6 K gives χ² = 59 (nodal), 79 (s), 73 (anisotropic). The curve printed in Fig. 4 gives χ² = 33. The paper's parameters in the reviewer's model give 34; other treatments of the unstated broadening give from 18 to over 40. A separate optimisation at fixed 2Δd/kBTc1 gives χ² = 10.9 at 6, 13.8 at 7.95, 18.3 at 4.28, so 7.95 itself is not excluded. In the baseline the nodeless-anisotropic fit has a minimum gap of 25% of the maximum, and both nodeless fits have a peak of about 4% near 3.55 K, where there is no data point and the bars cannot exclude it.

Reading: a second temperature scale is favoured; nodes are not. The result would change if the true error bars were much smaller than plotted: the normal-state points scatter by 0.005 against bars of 0.03–0.055.

![Data and fits at +0.90% strain](figures/refit_090.png)

**Claims affected.** D-06, D-07, D-08, D-09, E-02, E-03.

**What would close it.** Data below 1 K at strain; released recovery curves and fit code.

## Topic 4: NQR spectra as a probe of charge order and PDW

**What the paper does.** Spectra at 3.8 K at four strains, and above and below Tc at +0.90% (Figs. 2a, 7, 8).

**What standard practice requires.** For a statement about T_CDW, a measurement through the transition (unverified judgement); Ref. [35] tracks it directly [C-002].

**Assessment.** Sound for what is measured (frequencies to about 0.01 MHz); gap for conclusions about T_CDW.

**Claims affected.** C-04, C-05, C-06.

**What would close it.** Temperature dependence through T_CDW in the main text.

## Topic 5: Replication, uncertainty and availability

**What the paper does.** One crystal; error bars on T1 and widths only; no data statement; the supplement is cited by a placeholder URL.

**What standard practice requires.** Number of samples and repeats, uncertainties on derived values, data access (unverified judgement).

**Assessment.** Gap.

**Claims affected.** D-07, E-02, B-07, C-02.

**What would close it.** A second crystal, parameter uncertainties, deposited data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 5 |
| P-2 | Analysis repeatable | departs | Topic 3 |
| P-3 | Values consistent across paper | departs | B-02, F-02 |
| P-4 | Figures show what is said | departs | D-06, F-04 |
| P-5 | Derived numbers reproducible | not enough detail to tell | E-02 |
| P-6 | Control where effect absent | departs | E-03 |
| P-7 | Alternatives excluded by measurement | departs | D-07, D-08 |
| P-8 | Evidence for tier-3 claims | departs | D-08, F-01 |
| P-9 | Independent methods | departs | D-07; Tc onset agrees between ac-χ and T1 |
| P-10 | Conclusions match results | departs | C-05, C-06 |
| P-11 | Fit described and robust | departs | Topic 3 |
| P-12 | Number of crystals and repeats | departs | Topic 5 |
| P-13 | Scatter against error bars | departs | D-06, Topic 3 |
| P-14 | Uncertainties propagated | departs | E-02, Topic 5 |
| P-15 | Strain calibrated in the sample | departs | Topic 1 |
| P-16 | Strain homogeneity shown | departs | Topic 1 |
| P-17 | Low-temperature nodal signature | departs | D-08 |
| P-18 | Fit uniqueness | departs | Topic 3 |
| P-19 | Recovery curves and heating | not enough detail to tell | Topic 3 |

## Effect on verdicts

No verdict changed in this phase. Phase 7 changed some (07_verification).
