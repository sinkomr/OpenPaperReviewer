# Review of "Modulation of quantum geometry and its coupling to pseudo-electric field by dynamic strain"

| | |
|---|---|
| Paper | arXiv:2512.24681v1 (published later as doi:10.1038/s41467-026-70893-3; the published text was not reviewed) |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

The supplement used here is the published version's, and only its pages 1-27 of 42 could be recovered. The measurement-details section and the additional data were not seen, so findings about missing controls could change if those pages contain them.

## 1. Summary

The paper drives a strain cell at ω_m while passing current at ω_c through dual-gated twisted double bilayer graphene (TDBG) and Bernal bilayer graphene (BLG), and reports Hall voltages at ω_m, ω_m±ω_c and ω_m±2ω_c. The signals and their dependences on drive voltage, frequency and current are clearly shown. Their assignment to a dynamically modulated Berry curvature dipole and to a strain pseudo-electric field is not established. The main reasons: the signals grow in proportion to ω_m, which the paper's quasi-static dipole model does not give when worked through, and nothing seen tests for electrical coupling from the piezo drive.

**In plain language.** The researchers shook tiny graphene devices by stretching them periodically and saw small voltages at the expected combination frequencies. They read these as a new quantum effect. The voltages are real, but an electrical leak from the signal that drives the stretching could produce much of the same pattern, and the checks that would tell the two apart are not in the material reviewed. The predicted size of one of the proposed effects also appears far too small to explain what was measured.

## 2. What the paper establishes

- Voltages at combination frequencies appear in both devices when the piezo is driven (B-01), linear in drive voltage (B-04, E-05, D-02) and in ω_m (B-05, E-06, with non-zero intercepts in BLG).
- The sidebands at ω_m±2ω_c scale as I² (B-07, E-07), and their ratio to the current-dependent part at ω_m is -1/2 (B-08).
- A voltage at ω_m remains with no applied current (C-01).
- Near neutrality the ω_m+2ω_c signal reverses with D (B-02, E-02), while the BLG ω_m+ω_c signal does not (E-03).
- The DC actuator changes the device resistance (A-02).
- The valley-symmetry argument for a current from a pseudo-field crossed with Berry curvature is correct as a model (C-04), and the gauge-field expression is the standard one (D-05). The prior work on pseudo-field coupling is described correctly (C-05).

Showing every data point of the line cuts, two material systems, and several independent scaling tests are sound practice.

## 3. Main problems

### 3.1 Critical

#### I-1: The evidence does not isolate strain-driven modulation of quantum geometry (B-10)

*Established* (paper data): signals are linear in V_piezo and ω_m (Figs. 3c-f), finite at zero current (Fig. 3h), the current-dependent part has the -1/2 ratio, and near neutrality the signals reverse with D.

*First.* Quasi-static modulation of the dipole does not grow with ω_m (I-3), yet the signals are proportional to it.

*Second, electrical mixing is not tested.* Suppose the drive couples a current I_p ∝ ω_m V_piezo into the device, and V = R1 I + R3 I³ (a resistance that changes with current, for example by heating near a gap). With I = I_p sin ω_m t + I0 sin ω_c t, to first order in I_p:

- V(ω_m) has amplitude I_p (R1 + 3 R3 I0²/2): finite at I0 = 0;
- V(ω_m±2ω_c) has amplitude 3 R3 I0² I_p/4 with the opposite sign: ratio -1/2 to the current-dependent part at ω_m;
- both are linear in V_piezo and ω_m, and the current-dependent part is linear in I0².

A quadratic term R2 I² gives ω_m±ω_c voltages linear in I0. The change of |V(ω_m)| from 15.3 to 13.3 µV needs a 13 % fall of the cycle-averaged differential resistance at 40 nA.

*What counts against this.* Near neutrality the zero-current and sideband voltages reverse with D, which a transverse voltage set by resistance need not do. At ν = ±4 they do not reverse. For the current-dependent sidebands, pickup on a gate line could restore the D dependence by modulating the static second-harmonic coefficient; for the zero-current voltage near neutrality no simple electrical route was found.

*Hypothesis*, not a demonstrated cause: neither the pickup size (15 µV from a 5 V amplitude at 177 Hz needs an effective C·R of about 3 ns, for instance 30 fF into 100 kΩ) nor the nonlinearity is known. **It is falsified** if the signals vanish when the drive voltage is applied with no strain reaching the sample and rise with strain when it does. Nonlinear Hall work uses frequency independence to exclude capacitive coupling [C-002]; here the signals are proportional to frequency.

#### I-2: The pseudo-electric field interpretation is far short in size and untested (C-02, D-03)

*Calculation.* Gauge potential A = (ħ/e)(β/2a)u, with a = 0.142 nm and β = 3 (generous; about 2 in [C-001]), is 7×10^-6 V s/m per unit strain. At 177 Hz and a strain amplitude of 10^-3, also generous, E = ωA = 8×10^-6 V/m: 8×10^-11 V across 10 µm. An anomalous Hall conductivity of 8e²/h with 100 kΩ resistance gives a factor of about 30, so about 2×10^-9 V against 5-15 µV measured.

| Strain amplitude | E (V/m) | E × 10 µm (V) | × 30 (V) |
|---|---|---|---|
| 10^-5 | 8×10^-8 | 8×10^-13 | 2×10^-11 |
| 10^-4 | 8×10^-7 | 8×10^-12 | 2×10^-10 |
| 10^-3 | 8×10^-6 | 8×10^-11 | 2×10^-9 |

Strain, width and the Hall factor are assumptions, since the paper gives none of them in the pages seen. Closing the gap needs them to be wrong by a combined factor above 10^3. The D reversal near neutrality agrees with the proposed coupling; at ν = ±4 the voltage keeps one sign through D = 0, which a Berry-curvature Hall response would not be expected to do.

For ω_m±ω_c, the pseudo-field is less than 10^-7 of the applied field (about 10² V/m), so a mixed second-order term is smaller than about 10^-10 V against about 1 µV. Modulated resistance gives sidebands of this kind [C-003]: pickup on a gate line would give dR/dn, even in D and changing sign across each resistance peak, which is the pattern of Fig. 4a, and would grow with ω_m (a hypothesis; falsified if the map does not follow measured dR_xy/dn). Strain-driven resistance change is about 0.1 µV at 98 nA from the slope in Fig. 2f (one point), but should not grow with ω_m.

### 3.2 Major

#### I-3: The ω_m proportionality is not derived, and the scaling tests do not identify the dipole (B-06, B-09, F-03)

Quasi-static modulation gives δΛ = (∂Λ/∂u)(∂u/∂V)V_m, with no ω_m. SI eqs. (22)-(29) write ΔV = (dV/dt)·t for a sinusoidal drive, so the "amplitude" δΛ_m contains ω_m t and grows with time. The correct expansion is u = (du/dV)·V_m sin ω_m t. The -1/2 ratio is a trigonometric identity. The claim that demodulation removes other nonlinear contributions is not shown. Resolution: a corrected derivation, and a measured delivered strain against ω_m.

#### I-4: "Completely from the pseudo-field" is asserted (C-03)

No measurement or calculation apportions the zero-current voltage.

#### I-5: The BLG ω_m+ω_c signal does not single out the pseudo-field (E-04)

The D-even, n-odd pattern is also what modulation of resistance gives (dR/dn changes sign across neutrality), and Extended Fig. 5a extrapolates to about 2 µV at ω_m = 0, which a field proportional to ω_m cannot produce.

## 4. Minor and cosmetic points

- B-03: the D antisymmetry holds near neutrality, not at ν = ±4; the ω_m map is mostly current-free, so it is not a dipole signature.
- D-04: for real fields the band-velocity term vanishes, but dipole terms still appear at ω_m±ω_c (eq. (1), SI Table 2), so the sentence needs limiting.
- E-01: SI section II gives a finite dipole in strained BLG, but ref. [50] concludes that the nonlinear Hall effect it measures in BLG is not from the dipole mechanism [C-005] (different devices, no controlled strain).
- A-01: densities imply a twist near 1.17° (SI S8 title says 1.16°), not 1.1°.
- A-03: AC strain at the sample is not measured in what was read.
- A-04: the static calculation strains one bilayer only; Ω_z changes by about 2.6 %.
- D-01: one lobe of the ω_m+ω_c sign pattern is weak or missing at D<0 near ν = 0.
- F-01: theory [C-006, C-007] had already explored real-time modulation of quantum geometry.
- F-02: refs. [24], [25] report nonlinear Hall effects in unstrained WTe2, not strain enhancement, and no MoTe2 data [C-008, C-009].
- F-04: "universality" rests on two graphene systems on one platform.
- F-05: the Chern-invariant outlook has no stated relation to test.
- Text cites Fig. "3c and 3e" where 3c,d are meant; Fig. 3d has an unexplained offset of about 1 µV at zero drive; Extended Fig. 1 appears to swap ω_m and ω_c values.
- Vaezi et al. predicted a current from time-dependent strain through the valley Hall response and is not cited [C-011].
- No error bars; current, ω_m or drive are not stated for several line cuts.

## 6. References

Supports: [26], [28], [30], [33], [48] for their use. Supports in part: [29], [43]. Does not support: [24], [25] (strain enhancement). Contradicts: [50] (dipole origin in BLG). All were read as arXiv versions; published versions were not opened. The other references were checked for their records only; none was not found. Ref. [3] has a published correction that no claim leans on.

## 7. Methods

Multi-frequency lock-in scalings are thorough, but there is no pickup test in the material seen. AC strain is not calibrated in it. Extrinsic nonlinear Hall terms and elastoresistance are not separated. The valley-symmetry argument is sound; eq. (3) is not, and one statement about real fields is too broad. Data are on request only.

## 8. What would settle the open questions

The smallest set for the Critical findings is items 1-3.

1. Drive the piezo leads at the same voltage with no strain reaching the device (cell mechanically decoupled or an identical unstrained device), and measure all frequencies, X and Y.
2. Measure static differential resistance against I, the static second-harmonic voltage, and their derivatives with gate voltage and DC strain, over (n, D); predict each demodulated amplitude with no free parameter and compare.
3. Calibrate the AC strain at 1.5 K and compare the computed pseudo-field voltage with the data.
4. Sweep ω_m over more than a decade, down to a few Hz, and test proportionality or intercept.
5. Show static V(2ω_c) with conductivity scaling, and V(I) - V(0) maps at ω_m.
6. Swap source-drain and voltage probes to test the symmetry expected of a Hall response.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: mixed-frequency Hall signals appear | established |
| B-10: dynamic modulation of Berry curvature and moments | not established |
| C-01: finite voltage at ω_m without current | established |
| C-02: pseudo-field couples to Berry curvature | not established |
| D-03: ω_m±ω_c from pseudo-field and band velocity | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | TDBG twist angle | 1 | Partially Supported | Minor | High |
| A-02 | DC strain changes Rxx | 1 | Supported |  | Medium |
| A-03 | AC strain applied | 2 | Partially Supported | Minor | Medium |
| A-04 | Calculated strain sensitivity | 2 | Partially Supported | Minor | Medium |
| B-01 | Mixed-frequency signals observed | 1 | Supported |  | High |
| B-02 | Sideband antisymmetry in D | 1 | Supported |  | Medium |
| B-03 | ω_m map read as BCD sign change | 2 | Partially Supported | Minor | High |
| B-04 | Linear in strain drive | 1 | Supported |  | High |
| B-05 | Linear in ω_m | 2 | Supported |  | High |
| B-06 | ω_m scaling as evidence for BCD modulation | 3 | Contradicted | Major | Medium |
| B-07 | Quadratic in current | 1 | Supported |  | High |
| B-08 | -1/2 overlay | 1 | Supported |  | High |
| B-09 | Overlay confirms BCD origin | 3 | Unsupported | Major | High |
| B-10 | Dynamic modulation of Berry curvature and moments | 3 | Unsupported | Critical | Medium |
| C-01 | Finite V(ω_m) at zero current | 2 | Supported |  | High |
| C-02 | Evidence for pseudo-field coupling to Berry curvature | 3 | Unsupported | Critical | Medium |
| C-03 | Offset entirely pseudo-field | 3 | Unsupported | Major | Medium |
| C-04 | Anomalous velocity from pseudo-field | 2 | Supported |  | High |
| C-05 | Distinct from pseudo-field coupling in prior work | 1 | Supported |  | High |
| D-01 | Sign pattern of ω_m+ω_c | 2 | Partially Supported | Minor | Medium |
| D-02 | ω_m+ω_c linear in drive and current | 1 | Supported |  | Medium |
| D-03 | Band-velocity and pseudo-field origin | 3 | Unsupported | Critical | Medium |
| D-04 | Vanishing under a real field | 2 | Partially Supported | Minor | Medium |
| D-05 | Pseudo-field expression | 1 | Supported |  | Medium |
| E-01 | BLG BCD from strain | 2 | Partially Supported | Minor | Medium |
| E-02 | BLG sideband odd in D | 1 | Supported |  | High |
| E-03 | BLG ω_m+ωc even in D | 1 | Supported |  | High |
| E-04 | Band velocity corroborates pseudo-field | 3 | Unsupported | Major | Medium |
| E-05 | BLG linear in drive | 1 | Supported |  | High |
| E-06 | BLG frequency dependence | 2 | Supported |  | Medium |
| E-07 | BLG quadratic in current | 1 | Supported |  | Medium |
| F-01 | Novelty | 2 | Partially Supported | Minor | Medium |
| F-02 | Strain enhances BCD in WTe2, MoTe2 | 1 | Unsupported | Minor | High |
| F-03 | Disentangling contributions | 3 | Unsupported | Major | Medium |
| F-04 | Universality across systems | 2 | Partially Supported | Minor | Medium |
| F-05 | Probe of Chern invariant | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Vozmediano et al., gauge fields in graphene, arXiv:1003.5179 | full_text | confirmed |
| C-002 | Duan et al., second-order nonlinear Hall effect in TBG, arXiv:2201.09274 | full_text | confirmed |
| C-003 | Hristov et al., AC elastoresistivity, arXiv:1803.01909 | full_text | confirmed |
| C-004 | Du et al., disorder-induced nonlinear Hall effect, arXiv:1812.08377 | full_text | confirmed |
| C-005 | Chichinadze et al., arXiv:2411.11156 | full_text | confirmed |
| C-006 | Bhuvaneswari et al., arXiv:2403.05872 | full_text | confirmed |
| C-007 | Chen et al., arXiv:2303.09973 | full_text | confirmed |
| C-008 | Ma et al., arXiv:1809.09279 | full_text | confirmed |
| C-009 | Kang et al., arXiv:1809.08744 | full_text | confirmed |
| C-010 | Zhao et al., arXiv:2112.11888 | full_text | confirmed |
| C-011 | Vaezi et al., arXiv:1105.5232 | full_text | confirmed |
| C-012 | Sinha et al., arXiv:2204.02848 | full_text | confirmed |
| C-013 | Layek et al., arXiv:2502.19365 | full_text | confirmed |
| C-014 | Pereira et al., arXiv:0811.4396 | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary Information: the published version's, not one posted with v1; pages 1-27 of 42 recovered from a truncated download of the Europe PMC archive (the publisher's file host is not allowed by this session's network). Sections X-XV and Figs. S5-S15 were not seen; they may hold strain calibration, pickup controls, static second-harmonic data and additional devices.
- The publisher's peer-review file was not opened.
- Cited and benchmark sources were read as arXiv versions, mostly by searching for the relevant passages, not cover to cover. Benchmarks in the core checklist cards were not opened.
- Values read from plots carry the reading uncertainties given in the extraction.
- No raw data. Strain amplitude, channel width and resistance at the line-cut points are assumed in the estimates.
