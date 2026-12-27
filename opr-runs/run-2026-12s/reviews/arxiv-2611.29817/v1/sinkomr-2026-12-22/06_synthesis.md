# Review of "Mixed-State Magnetotransport Below Tc in Type-II Superconducting NbN Thin Films"

| | |
|---|---|
| Paper | arXiv:2611.29817v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports longitudinal and Hall resistance of two thin NbN films below Tc, with two Hall bars as a supplement, and converts them into a superconducting current, a carrier density and a mobility. The basic transport observations hold: a large anisotropy between field orientations, an electron-like nonlinear odd Hall signal, and a nonzero field-even transverse signal. The quantitative layer does not hold as printed. Several numbers do not follow from the paper's own figures (the Fig. 4 currents, the upper and lower characteristic fields, the quoted mobility), the derived mobility is simply R_xy/(R_xx·H) with the model cancelled out, and no bound is given that would separate the even signal from contact mixing. The most important single reason is that the figures and the text do not agree with one another.

**In plain language.** The researchers measured how very thin superconducting films resist electric current in a magnetic field. The raw trends look ordinary and believable. But several numbers in the text and derived plots do not match the measurement plots in the same paper, and a small sideways signal they highlight has not been separated from a common wiring effect.

## 2. What the paper establishes

- The out-of-plane field raises the resistance by orders of magnitude more than an in-plane field (B-02), and the in-plane current estimate accordingly stays near the drive current (C-05).
- Zero-resistance transition temperatures of about 8.6 and 8.8 K at the stated criterion, nearly independent of current (A-02, A-04). The growth recipe is given in useful detail (A-01).
- At 5 K the 50% point is not reached by 6 T (B-06). The Si Hall-bar crossover readings are consistent with its figure (F-02).
- The odd Hall signal is negative in slope and nonlinear (D-01, D-02); the trend of the current estimate with field follows from the resistance (C-04).
- A field-even transverse part is present, near zero at zero field, different between films and currents (D-06, D-09, D-11), and its origin is stated to be unidentified (E-03, D-10). Prior work on such signals is correctly pointed to (E-04).
- The Hall-bar mixing factor and its calibration range are stated.

## 3. Main problems

### 3.1 Critical

No claim is rated Critical: the headline statements survive in a narrower form.

### 3.2 Major

#### I-1: Fig. 4 currents do not follow from the resistance data (C-03)

Eq. (3) applied to Fig. 7 resistances with the stated 463 and 423 µΩ cm references gives, at 6 T and 7.5 K, I_S/I_D = 0.27 and 0.23 for Si (plotted 0.36 and 0.31) and 0.21 for sapphire at both currents (plotted 0.19 and 0.31). Sapphire resistance is the same at 1 and 2 mA in Fig. 7c, so the two current fractions should be equal. Fig. 6 reproduces with the Fig. 4 values, so it inherits the difference. Releasing the numerical traces and reference values would settle it.

#### I-2: Characteristic fields and the mixed-state window (B-05, B-07, B-08)

The 50% criterion corresponds to 579 Ω (Si) and 529 Ω (sapphire). Fig. 7 puts the 7.5 K crossings near 4.0 T (Si, 1 mA), 3.6 T (Si, 2 mA) and 3.6 T (sapphire), not 3.49 T and 2 to 3 T. The 5 K "onset" of 1.49 T has no visible feature: Fig. 3 shows the resistivity rising by three orders of magnitude between zero and 1.5 T, and R_xx there is about 6 Ω (6 mV at 1 mA). The lower edge of the window and the inference that the low-field even signal is not purely vortex related therefore do not follow. The paper does say these are transport-defined and not thermodynamic fields; that does not change what the data show.

#### I-3: The partition and the derived parameters (C-01, C-06, C-09, C-12, E-06)

I_S/I_D = 1 − ρ/ρref is a rescaled resistivity. Substituting Eqs. (3), (7), (8) into Eq. (10):

- n = H/(e·R_N), with R_N = R_odd·ρref/ρ
- µ = t/(ρref·n·e) = t·R_N/(ρref·H) = t·R_odd/(ρ·H) = R_odd/(R_xx·H) (at 5 K, H − H_on replaces H)

Units: Ω/(Ω·T) = m²/(V·s). The reference resistivity and the partition cancel. The "effective mobility" is the measured Hall angle per tesla. The density is the ordinary Hall density times ρ/ρref. At 5 K an offset of 2 T is subtracted by hand, and without it the density falls with field instead of levelling off. In the Bardeen–Stephen model (abstract read) the Hall angle is set by the core field, so a field-dependent tanθ/H needs no change in carriers. Presenting ρxx, ρxy and the Hall angle directly, and testing any partition against an independent observable, would resolve this.

#### I-4: Quoted mobility (C-10)

The text gives "around 0.3 cm²/Vs at higher fields" and cites Fig. 6(c,f). Those panels, and Eq. (10) with the Fig. 6 densities, give about 0.5 to 1.1 cm²/Vs at 6 T, two to four times the normal-state values the text compares with (see C-11).

#### I-5: Current dependence of the even signal (D-03, D-04, D-05, E-02)

On sapphire the even signal is about 2.5 times larger at 2 mA. On Si at 7.5 K the 1 mA signal is the larger one over much of the range, and at 5 K the 1 mA trace is zero to plotting precision at every field of 1 T and above, which the paper does not explain. The statement that the current dependence lives in the even part holds only in relative terms: on Si, between the two currents, R_xx changes by up to about 75 Ω and odd R_xy by 0.015 Ω, far more than the even signal itself. On sapphire R_xx does not change while the even signal does, so fixed-factor mixing cannot explain that difference; it is the paper's best evidence. One pair of currents, one film per substrate and no repeat cannot support a dynamical vortex origin. Repeat sweeps with interleaved currents would settle it.

#### I-6: Mixing is not shown to be negligible (D-08)

No mixing factor is given for the Van der Pauw films. A factor between about 2e-6 and 6e-5 would already match the even signal, while the paper's own Hall bars have 4e-3 to 6e-3. Comparing with the total R_xy, which is mostly Hall signal, says nothing about the even part. On the Si Hall bar the corrected traces keep residuals several times the Hall signal (F-04, Minor, because the supplement states that the correction has unquantified systematic effects). Reciprocal-contact data and δ for each film would settle it.

## 4. Minor and cosmetic points

- 8 K is called the lowest measured temperature although 5.0 and 7.5 K data are shown (A-05).
- A 0.17 K Tc difference between single films is assigned to the substrate (A-03).
- Sapphire in-plane resistance at 5 K is noise, not a rise with field (B-01). The approach to the normal state holds at 7.5 K only (B-04). In-plane dissipation mechanisms are untested (B-03).
- The effect of the 15 K reference on derived values is not shown (C-02). The 7.5 K density reaches about half the normal value (C-08). The normal-state comparison fails (C-11).
- The vortex mechanism is a possibility that an inhomogeneity offset of under 1 mT could also reproduce (E-01). The earlier stray-field remark could not be checked (E-05). The literature gap is asserted (E-07).
- The low-field even signal argument against a purely vortex origin rests on the unsupported H_c1 value (D-07); the conclusion that the origin is unidentified stands without it.
- The Hall-bar mixing subtraction leaves large residuals on the Si bar, a limit the supplement partly states (F-04).
- Hall-bar Tc data are not shown (F-01). The glass bar switches to normal resistance at 0.3 T, unexplained (F-03).
- Films are called 4 nm with a 3.3 nm growth target (A-01). The supplement cites nonexistent Eqs. (11) and (13); there is no Figure 1; Fig. 5 has duplicated panel letters (methods, Topic 6).

## 6. References

Segal et al., Zhao et al., Sengupta et al. and Janeček and Vašek support the statements they are cited for; they also supply tests of the even signal that the paper does not apply. Bardeen and Stephen supports the normal-core picture only. The earlier partition paper by the same group was read as an abstract only, so its derivation was not examined. The 2022 normal-state paper could not be checked for the two statements attributed to it, and Meilikhov was not opened.

## 7. Methods

Growth, sample table, field range and the Hall-bar correction constants are clearly given, and the odd Hall part is consistent across films. Gaps: no contact-configuration or current-reversal information; figures that disagree; no onset threshold; a partition without an independent test; no repeat films or measured thickness; no data availability statement.

## 8. What would settle the open questions

1. Release raw R_xx and R_xy at +H and −H for every trace, with the code behind Figs. 4, 6 and Table II (smallest set for I-1, I-2, I-4).
2. Reciprocal configurations and current reversal, δ for each Van der Pauw film, repeat sweeps with interleaved currents at three or more currents (I-5, I-6).
3. Compare the even traces with ∂R_xx/∂H.
4. Report tanθ(H) and compare with a flux-flow model; show the sensitivity to H_on and ρref (I-3).
5. Measure thickness; repeat films; show Hall-bar R(T).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: Field-orientation anisotropy | established |
| B-08: Mixed-state window identified | established in part |
| C-01: Current partition as an estimate of currents | established in part |
| C-04: IS falls with field and temperature | established |
| C-12: Derived density and mobility | established in part |
| D-01: Electron-like Hall sign | established |
| D-05: Strong current dependence of the even signal | established in part |
| E-03: Origin not identified | established |
| E-06: Practical comparison framework | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Film preparation | 1 | Supported | none | High |
| A-02 | Zero-field Tc | 1 | Supported | none | High |
| A-03 | Substrate effect on Tc | 2 | Unsupported | Minor | High |
| A-04 | Current independence of the transition | 1 | Supported | none | High |
| A-05 | Lowest measured temperature | 1 | Contradicted | Minor | High |
| B-01 | Resistivity rises with field | 1 | Partially Supported | Minor | High |
| B-02 | Field-orientation anisotropy | 1 | Supported | none | High |
| B-03 | Origin of in-plane dissipation | 2 | Unsupported | Minor | High |
| B-04 | Approach to the normal state | 1 | Partially Supported | Minor | High |
| B-05 | Upper crossover fields at 7.5 K | 2 | Contradicted | Major | High |
| B-06 | No crossing at 5 K | 1 | Supported | none | High |
| B-07 | Lower characteristic field | 2 | Contradicted | Major | High |
| B-08 | Mixed-state window identified | 2 | Partially Supported | Major | High |
| C-01 | Current partition as an estimate of currents | 2 | Partially Supported | Major | Medium |
| C-02 | Choice of normal reference | 1 | Partially Supported | Minor | Medium |
| C-03 | Plotted superconducting current | 2 | Contradicted | Major | High |
| C-04 | IS falls with field and temperature | 1 | Supported | none | High |
| C-05 | In-plane IS stays at ID | 1 | Supported | none | High |
| C-06 | Isolating the normal-conducting Hall resistance | 2 | Unsupported | Major | Medium |
| C-07 | Density independent of current | 1 | Supported | none | Medium |
| C-08 | Density at 7.5 K approaches the normal value | 2 | Partially Supported | Minor | High |
| C-09 | Saturating density at 5 K | 2 | Unsupported | Major | High |
| C-10 | Mobility value | 2 | Contradicted | Major | High |
| C-11 | Comparison with normal-state mobility | 1 | Contradicted | Minor | High |
| C-12 | Derived density and mobility | 2 | Partially Supported | Major | High |
| D-01 | Electron-like Hall sign | 1 | Supported | none | Medium |
| D-02 | Nonlinear odd Hall response | 1 | Supported | none | High |
| D-03 | Current dependence confined to the even part | 2 | Partially Supported | Major | Medium |
| D-04 | Even signal larger at higher current on both films | 2 | Contradicted | Major | High |
| D-05 | Strong current dependence of the even signal | 2 | Partially Supported | Major | High |
| D-06 | No even signal at zero field | 1 | Supported | none | High |
| D-07 | Low-field signal not only vortex related | 2 | Unsupported | Minor | High |
| D-08 | Longitudinal mixing negligible | 2 | Unsupported | Major | High |
| D-09 | Even parity of the even part | 1 | Supported | none | High |
| D-10 | Behaviour near the upper crossover | 1 | Supported | none | High |
| D-11 | Even signal differs among samples | 1 | Supported | none | High |
| E-01 | Proposed vortex mechanism | 2 | Partially Supported | Minor | Medium |
| E-02 | Current dependence supports a dynamical contribution | 2 | Unsupported | Major | Medium |
| E-03 | Origin not identified | 1 | Supported | none | High |
| E-04 | Prior reports of even transverse voltages | 1 | Supported | none | Medium |
| E-05 | Earlier explanation of residual resistance | 1 | Cannot Evaluate | Minor | Low |
| E-06 | Practical comparison framework | 1 | Partially Supported | Major | Medium |
| E-07 | Gap in the literature | 1 | Unsupported | Minor | Low |
| F-01 | Hall-bar transition temperatures | 1 | Cannot Evaluate | Minor | High |
| F-02 | Hall-bar Si crossover fields | 1 | Supported | none | High |
| F-03 | Glass Hall-bar narrow transition | 2 | Partially Supported | Minor | Medium |
| F-04 | Hall-bar mixing correction | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Segal et al. 2011 | full_text | confirmed |
| C-002 | Sengupta et al. 2025 | abstract | confirmed |
| C-003 | Zhao et al. 2022 | abstract | confirmed |
| C-004 | Janeček and Vašek 2004 | abstract | confirmed |
| C-005 | Bardeen and Stephen 1965 | abstract | confirmed |
| C-006 | Kanduri et al. 2024 | abstract | confirmed |
| C-007 | Vegesna et al. 2022 | abstract | unverified |
| C-008 | Meilikhov 1993 | metadata | unverified |

## Appendix C: Limits of this review

- Values from figures were read from the embedded images; reading uncertainty is about ±5 Ω in Fig. 7 and ±0.01 in I_S/I_D. No raw data are available.
- The publisher texts of [28] and [38] were not reachable; only abstracts were read. [47] was not opened. Refs. 1 and 11 were not record-checked.
- The critical-field checklist item has no outside benchmark.
- No search for prior Hall measurements on NbN was made (E-07).
