# Phase 3: Group D, Current-phase relation extraction

### D-01: Two-harmonic truncation

**Check.** No 1/3 steps are evident in the maps. The statement that higher harmonics change the fit by less than about 10 % is judged separately (D-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, S2
- **Summary:** A reasonable truncation given the observed steps.

### D-02: Fast-driving formula used at Omega about 0.8

**Claim (verbatim).** "we use the high-frequency expression for the time-averaged dc supercurrent" (Supplementary Sec. 3.1, p. 31)

**Internal evidence.** The fit uses I_c(alpha) with harmonics weighted by J0(k 2eR_n I_ac/(hbar omega)) on the 9.2 GHz maps. The paper's own simulation assigns these maps Omega = f/f_J = 0.8 with f_J = 12 GHz. I compared the expression with direct RSJ integration at Omega = 0.8 (zero phases, I_c normalisation 1 µA, which reproduces Fig. 4d,f). At drive 0.3 they agree within 1 point of eta; at 0.7 the RSJ result is 0.91/0.60 µA (eta 21 %) and the expression 0.80/0.58 (16 %); at 1.0 it is 0.71/0.54 (+14 %) against 0.50/0.54 (-3 %). At Omega = 3 the two agree much better. P0 is not given. The drive at the 6 dBm fit cut-off is about 0.75 (from the I_sw suppression in Fig. S9) to 0.9 (from the reversal position), where eta differs by about 6 to 12 points; the sign difference lies just above the window.

**Literature.** The method's source states it applies for drive frequency much larger than the inverse Josephson time [C-006]; [C-002] likewise derives it as the fast-driving limit.

**Alternatives.** If the true I_cR_n were far smaller, so that Omega is much larger than 1, the expression would be valid, but then the Omega values used for Fig. 4 would not apply. The two cannot both hold.

**Standard practice.** Show the validity condition with measured I_c and R_n, or fit with the full time-dependent equation (P-12).

**Strongest reading.** The fit is close at weak drive and degrades toward the upper edge of the window, where most of the drive dependence that constrains the fit lies.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI Sec. 3.1 and p. 10 (Omega = 0.8); C-006; C-002
- **Would settle it:** Refit with direct RSJ integration, or state I_cR_n and show hf is much larger than 2eI_cR_n.
- **Summary:** The expression needs hf much larger than 2eI_cR; at the paper's own Omega of about 0.8 it errs by up to about 12 points of eta inside the fit window.

### D-03: Table 1 CPR does not reproduce the data

**Claim (verbatim).** "The fits yield coefficients 𝑎11 = 1.043 μA and 𝑎12 = −0.435 μA for JJ1" (Sec. 2.2, p. 9; Table 1, p. 32)

**Internal evidence.** The claim quoted is the start of the statement of the fitted set, which includes the phases of Table 1. I evaluated I(phi) = sum a sin(m phi + gamma) for both junctions with the Table 1 values (phi2 = phi + 2 pi Phi/Phi0) and took the maximum and minimum over phi. Result: eta ranges from -9.1 % to +32.4 % over all flux; at the best-fit flux for Phi = 0 it is +7 %, at 0.5 Phi0 +15 %. The data give ±20 % antisymmetric and zero at both (Fig. 1f). A flux offset cannot help, because the range over all flux is fixed; reversing the flux sign gives the same range. JJ1 alone would be a diode of 9.8 %. With the second-harmonic phase of JJ1 near zero (or all phases read as degrees) the range is ±20 % and matches. The amplitudes may therefore be right and a phase entry or its unit wrong. The low-power values in Fig. 4 (±18 %) also do not correspond to Table 1 as printed.

**Literature.** Not applicable: arithmetic on the paper's own table.

**Alternatives.** The fits drawn in Figs. S9 and S10 follow the data, and Table 2 as printed gives -18 to +19 %, close to the data, so a transcription or unit error in Table 1 is likely. A different phase convention could remove the disagreement; none is stated that does so.

**Standard practice.** Tables of fitted parameters should carry units and uncertainties and reproduce the data (P-2, P-6, P-13).

**Strongest reading.** The first-harmonic amplitudes are consistent with the measured critical currents; the parameter set as printed is not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1; paper: Eqs. (1)-(2) of SI Sec. 3; paper: Fig. 1f
- **Would settle it:** State the units and the values actually used for Figs. 4 and S9, and overlay the resulting static interference pattern on Fig. 1e.
- **Summary:** As printed, the Table 1 parameters give eta from -9 to +32 % and 7 % at zero flux, not the measured ±20 % and zero.

### D-04: Independent agreement of two extractions

**Claim (verbatim).** "It is evident that the agreement between the two sets of coefficients independently extracted by the two procedures is excellent, showing that our extracted CPRs for the two JJs in SQUID-1 are reliable." (Sec. 2.2, p. 9; Tables 1-2)

**Internal evidence.** SI Sec. 3.2 says the dc fit 'is highly sensitive to the initial parameter values because different CPRs can produce mathematically equivalent switching-current characteristics' and uses Table 1 as initial values. The fits are therefore not independent. They also differ: JJ1 second-harmonic phase 0.509 against 0.017, JJ2 second-harmonic phase 0.447 against 0.274, JJ1 second harmonic -0.435 against -0.504 µA (16 %). The text gives the JJ2 second harmonic of the dc fit as -0.064 µA; Table 2 gives -0.046. The gauge-invariant combination gamma_2 - 2 gamma_1 of JJ1 is 0.509 in Table 1 and 0.017 in Table 2.

**Literature.** The method's authors warn that phases of small components are poorly determined from fits [C-006].

**Alternatives.** Similar amplitudes may follow simply from the shared starting point.

**Standard practice.** Independent initialisation, several starts and parameter uncertainties (P-13).

**Strongest reading.** The dc pattern is compatible with first-harmonic amplitudes near those of Table 1; it does not validate the phases or provide an independent check.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI Sec. 3.2, p. 33; paper: Tables 1-2; C-006
- **Would settle it:** Fit the dc pattern from random starts and report the spread of solutions.
- **Summary:** The second fit was started from the first and is stated to be degenerate, and the two tables differ strongly in phases.

### D-05: Robustness of the fit

**Claim (verbatim).** "Only small variations (≲ 10%) are found when varying the fitting range and/or including higher harmonics in the fitting procedure." (Supplementary Sec. 3.1, p. 31)

**Internal evidence.** Stated only; no alternative parameter sets are shown.

**Literature.** Not applicable.

**Alternatives.** Stability of amplitudes need not imply stability of phases.

**Standard practice.** Show the alternative fits (P-13).

**Strongest reading.** The authors report stability that the reader cannot check.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Sec. 3.1
- **Would settle it:** A table of parameters for other fit ranges and with a third harmonic.
- **Summary:** No figure or table of the alternative fits is given, and it is not said which parameters vary by 10 %.

### D-06: Large second-harmonic ratio

**Claim (verbatim).** "which is relatively large compared with values reported for other SQUIDs exhibiting the SDE [15–17, 20]." (Sec. 3, p. 11)

**Internal evidence.** 0.435/1.043 = 0.42 (Table 1); Table 2 gives 0.50. No uncertainty.

**Literature.** [16] reports a second harmonic of about 0.4 of the first in planar junctions [C-007]; [20] uses a much smaller value (0.04) for InSb [C-005]; [17] has a ratio that depends strongly on gate tuning [C-008]; [15] does not report one that I found [C-009].

**Alternatives.** Not applicable.

**Standard practice.** Compare like with like, with uncertainties (P-2).

**Strongest reading.** The ratio is comparable to the largest cited value and larger than others.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-007; paper: Tables 1-2
- **Would settle it:** A table of the ratios taken from each cited work.
- **Summary:** One of the cited works reports a ratio of about 0.4, the same as 0.42.

### D-07: Role of the second harmonic

**Check.** With first harmonics only, my recomputation gives eta = 0 at every flux; adding the Table 1 second-harmonic amplitudes with zero phases gives up to 20.3 % [C-001]. This holds without the disputed phases.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1 amplitudes; C-001
- **Summary:** Without the second harmonic the model gives no diode effect; with it about 20 %.

### D-08: Neglect of loop inductance

**Claim (verbatim).** "The effect of inductance is neglected due to its relatively small value (see Supplementary Section 4) and the fact that the data can be well fitted without considering it." (Sec. 4.3, p. 13)

**Internal evidence.** L = 301 pH. 2 pi L I / Phi0 = 0.91 for I = 1 µA; beta_L = 2 L I_c/Phi0 = 0.13 with the smaller arm (0.45 µA) and 0.30 with the larger (1.04 µA). The phase error depends on how L divides between arms, which is not estimated. A good fit with free phase offsets does not show that inductance is negligible, since the offsets can absorb it. R_box = 1.9 ohm and the gap used have no stated source.

**Literature.** Screening can distort the diode flux dependence and polarity [C-004].

**Alternatives.** Inductive screening may be part of the fitted nonzero phases.

**Standard practice.** Quote beta_L and include it in one fit as a test (P-16).

**Strongest reading.** Interference of second harmonics suffices to give the observed size (D-07); the effect of L on the fitted phases is untested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Sec. 4; C-004
- **Would settle it:** Fit with arm inductances as parameters.
- **Summary:** With about 300 pH and microampere currents the screening is not obviously negligible; no estimate of it is given.

### D-09: Labels of Fig. S9a,b

**Claim (verbatim).** "Black lines: Switching current 𝐼sw as a function of irradiation power 𝑃 measured at Φ ∼ 0, 0.5 Φ0, Φ− and Φ+, respectively." (Fig. S9 caption, p. 32)

**Internal evidence.** Fig. S9a ('Phi 0') starts near +0.97/-0.9 µA and S9b ('0.5 Phi0') near ±1.65 µA. Fig. S2 and Fig. 1e give about 1.7 µA at zero flux and 1.0 µA at half flux.

**Literature.** Not applicable.

**Alternatives.** None.

**Standard practice.** Labels matching the data (P-7). It should also be checked that the fit assigned the right flux to each data set.

**Strongest reading.** The data are there; the two labels are exchanged.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. S9a,b; paper: Fig. S2a,b
- **Would settle it:** Correct the labels and confirm the flux values used in the fit.
- **Summary:** Panels a and b are swapped: the panel labelled zero flux has the half-flux critical current.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-03
- Registry changes made in this phase: none
