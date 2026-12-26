# Scrutiny, group E: mechanisms and models

### E-01: Consistency with grain-boundary sliding

**Claim (verbatim).** "The experimental data are generally consistent with the grain-boundary sliding deformation mechanism." (Abstract; Sec. 5.3)

**Internal evidence.** The argument is that pores aid rearrangement and that literature reports about 70 % sliding in creep. The paper itself states that climb-accommodated sliding gives n = 2 and the diffusion activation energy, and cannot explain its n = 3 or low Q. Cited sliding and mechanism sources: [32] C-008, [33] C-007, [34] C-009 (records only), [15] C-010 (record only). No sliding law predicting theta^3 is given.

**Literature.** The about-70 % figures [32] [C-008], [33] [C-007] come from dense alumina and were not opened beyond record (Could not access).

**Alternatives.** Dislocation creep, interface-controlled diffusion [C-003], grain growth along the path (D-03); none is tested.

**Standard practice.** A mechanism assignment normally needs stress, grain-size and temperature exponents that match one law, or direct observation of sliding (P-5).

**Strongest reading.** Grain-boundary sliding is not excluded and may contribute, with other accommodation processes not yet identified.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 5.3
- **Would settle it:** Grain-size exponent from two powder sizes, and marker or EBSD evidence of sliding in hot-pressed samples.
- **Summary:** No test separates sliding from the alternatives, and the climb-controlled form the paper discusses predicts n = 2, not 3.

### E-02: Porosity cubed attributed to sliding

**Claim (verbatim).** "Such a strong correlation can be related to the grain-boundary sliding (GBS) mechanism." (Sec. 6, bullet 3; Sec. 5.3)

**Internal evidence.** The statement is qualitative: stress relaxation around pores "could facilitate the sliding".

**Literature.** No source is given for a porosity exponent of 3 from sliding. [8] [C-011] was not opened beyond its record.

**Alternatives.** Grain growth along the path (D-03); porosity-dependent stress intensification, which also acts in diffusion-controlled densification.

**Standard practice.** A quantitative prediction to compare with the exponent (P-5).

**Strongest reading.** A possible, untested connection.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: Sec. 5.3; Fig. 6
- **Would settle it:** A derivation of the porosity function for sliding-controlled densification, or a test at fixed porosity that isolates sliding.
- **Summary:** No model or test shows that sliding gives the cube; grain evolution is an untested alternative.

### E-03: n = 3 from combined accommodation

**Claim (verbatim).** "Such a high value can be explained by combination of different mechanisms of GBS accommodation including slip controlled by dislocation climb and dislocation slip." (Sec. 6, bullet 4)

**Internal evidence.** Climb-accommodated sliding gives 2 and slip 3-5 according to the paper; a mixture could give 3, but no fraction, law or test is given.

**Literature.** [30] and [31] were read as abstracts only [C-003], [C-004]; neither abstract states the 3-5 range or the 60 MPa value.

**Alternatives.** A threshold stress, or grain-size differences between the 47 and 80 MPa states, would also raise an apparent exponent from two loads.

**Standard practice.** Rate-jump tests at several stresses (P-14).

**Strongest reading.** A combination is one possible explanation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 5.3
- **Would settle it:** Rate measurements at four or more stresses to find the exponent and any threshold.
- **Summary:** Offered without any combined rate law; the ranges rest on sources not opened.

### E-04: Glide said to be athermal

**Claim (verbatim).** "Dislocation glide is not a thermally-activated process while Fig. 14 shows a considerable temperature dependence observed in the present work." (Sec. 5.3)

**Internal evidence.** No support is given; Sec. 5.6 itself assumes that the critical resolved shear stress falls with temperature.

**Literature.** Castillo-Rodriguez et al. model CRSS for basal and prism slip from 200 to 1800 C by nucleation and motion of kink pairs in a Peierls potential, which is thermally activated [C-001].

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** At most, that glide could depend more weakly on temperature than diffusion in some regime; that is not shown.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** Cite the temperature dependence of CRSS in alumina and use it.
- **Summary:** Basal and prism slip in sapphire are kink-pair controlled and strongly temperature dependent.

### E-05: Low Q from non-thermal glide

**Claim (verbatim).** "The value of 230 kJ/mol is well below the diffusion activation energy and can be due to participation of non-thermally activated processes as dislocation glide." (Sec. 6, bullet 5; Sec. 5.3)

**Internal evidence.** 230 kJ/mol is below the 450-500 kJ/mol the paper quotes for boundary diffusion. Sec. 5.3 offers two non-thermal processes, particle fracture and dislocation glide. Fracture is cited from hot pressing at 900-1100 C and porosity 0.25-0.4 [C-010, record only] and is not observed in this work. The conclusion names glide.

**Literature.** Glide in alumina is thermally activated [C-001].

**Alternatives.** Temperature reading error, grain structure differing between 1300 and 1350 C, or interface-controlled processes; none is tested.

**Standard practice.** An activation volume or a direct observation of dislocations would be needed (P-5).

**Strongest reading.** The measured low-interval slope is about 230 +/- 60 kJ/mol; its cause is not identified.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-04
- **Basis:** C-001; paper: Sec. 5.3
- **Would settle it:** Repeat runs at 1300 and 1350 C with calibrated temperature, and TEM for dislocation activity.
- **Summary:** Glide is thermally activated, and the other route the paper mentions, particle fracture, is not observed here; the low value is unexplained.

### E-06: Plasticity and the stress exponent

**Claim (verbatim).** "Plastic flow in the domains of stress concentration around pores can explain the increased stress exponent" (Abstract; Sec. 5.6; Sec. 6)

**Internal evidence.** Eq. (C10) puts the isostatic onset at p = (4 n tau_c/3)(1 - theta^(1/n)): with tau_c = 60 MPa, n = 2, theta = 0.1 it is 109 MPa; n = 3 gives 129 MPa. The uniaxial onset from Eq. (5.20) is 133 and 164 MPa. At 47 MPa no plastic zone exists for any n >= 1 and theta <= 0.5. Solved here for theta = 0.05-0.2, Eq. (5.20) gives a two-point exponent between 47 and 80 MPa equal to n for n = 1.5-3 (and about 1 for n = 1, where a thin zone can form at 80 MPa). With tau_c = 20 MPa and n = 1.5-2 it gives about 1.8-3.3, depending on porosity. The paper does not evaluate its model at its own conditions.

**Literature.** The 60 MPa value is taken from [31], not confirmed here.

**Alternatives.** A nonlinear dense-material law with n = 3 gives the exponent with no plasticity.

**Standard practice.** Evaluate the model at the measured stresses and porosities (P-15).

**Strongest reading.** The model permits an apparent exponent above n if the CRSS at 1300-1400 C, or the local stress at non-spherical pores (Sec. 5.4), is far more favourable than the spherical-cell value with 60 MPa; neither is shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. (5.18), (5.20), (C10); Sec. 5.3
- **Would settle it:** Solve Eq. (5.20) at 47 and 80 MPa with an independently measured CRSS and compare with Fig. 13.
- **Summary:** The model can raise n only if a sizeable plastic zone forms; with the quoted 60 MPa it does not raise n for n = 1.5-3 at the experimental loads.

### E-07: Plasticity and the low activation energy

**Claim (verbatim).** "The influence of the second term increases with pressure exponent at pure shear n and can explain the experimentally observed low values of apparent activation energy." (Sec. 5.6, after Eq. (5.23); Abstract; Sec. 6)

**Internal evidence.** The rate (5.16) is omega_c times phi. Eq. (5.23) differentiates omega_c only, but phi depends on tau_c through (5.18) or (5.20). Differentiating either gives d ln(rate)/d ln(tau_c) = n - n_app, with n_app the apparent exponent of Eq. (5.22), and n_app = n + ln(phi/theta)/D, where D = 1 - phi^(1/n) (isostatic) or D = 1 - phi^(1/n) + phi^(1/n)(1-theta)^(5/(3n))/n (uniaxial). Both D are positive and phi >= theta, so n_app >= n. Hence Q = Q_shear + (n - n_app) R T^2 d ln(tau_c)/dT >= Q_shear when tau_c falls with temperature (small modulus term aside). Without a plastic zone Q = Q_shear (E-06).

**Literature.** Not needed: the result follows from the paper's equations.

**Alternatives.** A tau_c that rises with temperature would reverse the sign; the paper assumes it falls.

**Standard practice.** Differentiate the full rate (P-15).

**Strongest reading.** None for this model: it does not give a reduced activation energy under the paper's own assumption.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eqs. (5.16)-(5.20), (5.23), (C10)
- **Would settle it:** Recompute Q from d ln(omega_c phi)/dT at the experimental conditions.
- **Summary:** Eq. (5.23) omits phi(T); with it, plastic flow cannot lower Q in this model when CRSS falls with temperature.

### E-08: Shear stress at a pore

**Claim (verbatim).** "At isotropic compression with the pressure of 80 MPa, stress concentration around a spherical pore may result the shear stress as high as 60 MPa according to the above estimate." (Sec. 5.4)

**Internal evidence.** 3p/4 recomputes, and the claim is stated for isotropic compression at 80 MPa and an elastic medium. Its use for the experiments needs care: Eq. (2.27) gives p = 73 MPa at 80 MPa axial and theta = 0.1 (3p/4 = 55 MPa; Sec. 5.4 adds a concentrated pure-shear part) and 43 MPa at 47 MPa axial (32 MPa); power-law relaxation (B3)-(B6) lowers the pore-surface value, to about 34 MPa for n = 3. These bear on E-06.

**Literature.** The elastic solution is textbook.

**Alternatives.** Triple-junction pores concentrate more, as Sec. 5.4 notes.

**Standard practice.** Not applicable to the estimate itself.

**Strongest reading.** As written: an elastic estimate at 80 MPa isotropic pressure.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 5.4; Eqs. (2.27), (C2), (B5)

- **Summary:** The elastic estimate 3p/4 = 60 MPa is right as stated; it does not carry over to the 47 MPa runs or to a relaxed stress state (E-06).

### E-09: Upper Q and lattice diffusion

**Check.** The excess is about 100 kJ/mol or more, about 1.5 to 2 times the +/-64 propagated here (C-07). The source of the range [34] was not opened [C-009].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 5.3
- **Would settle it:** Tighter Q from more temperatures.
- **Summary:** 894-931 kJ/mol lies above the 600-800 kJ/mol range the paper quotes.

### E-10: Macroscopic shear stress

**Check.** (3/4)(80)(0.0932/1.0932) = 5.1 MPa. It uses the linear (n = 1) stress ratio.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (5.4)
- **Summary:** Eq. (5.4) gives 5.1 MPa.

### E-11: Several competing processes

**Check.** Rising apparent Q does suggest parallel processes, but with three temperatures and one run each, microstructural differences between runs are an equal alternative.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 5.2
- **Would settle it:** More temperatures, with grain size tracked.
- **Summary:** A possible reading; temperature error and microstructure change are not excluded.

## Group E summary

- Verdicts: 2 Supported, 6 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
