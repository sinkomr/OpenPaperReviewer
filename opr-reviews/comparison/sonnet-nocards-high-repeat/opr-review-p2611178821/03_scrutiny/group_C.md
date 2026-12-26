# Group C: Nonlinear transport (Fig. 3)

Fig. 3 (p. 17) re-read at 100 dpi and cropped at 300 dpi (panels a-d). Dissipated power below is computed as I^2 R from the plotted values, to put the bias in perspective; the paper gives no device area, thermometry or electron temperature.

### C-01: Critical current Ic ~ 85 nA at B = 0

**Check.** In Figs. 3a and 3d (B = 0, 60 mK) the sharp dV/dI peaks sit at about +/-58 nA, and the 0 T curve in Fig. 3b is the same; none lies at 85 nA. The figure and the text value differ by about 47% (85/58 = 1.47). The qualitative description (zero dV/dI at small current, a peak, then a nearly constant dV/dI of about 4 kOhm) is accurate. The definition of Ic that gives 85 nA is not stated (P-16). No conclusion uses this number.

- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, 3d against Sec. II.C p. 6

### C-02: The zero-bias peak is a zero-bias anomaly produced by phase fluctuations

**Claim (verbatim).** "Rather than a hard single-particle gap, this feature is naturally interpreted as a zero-bias anomaly (ZBA) produced by phase fluctuations in a phase-disordered localized-pair state [67]." (Sec. II.C, p. 6)

**Internal evidence.** The feature is a peak of dV/dI at zero dc current for B > Bc, about 6.7 kOhm at 1 T and 60 mK, falling to the plateau of about 4 kOhm by roughly +/-100 nA; it broadens and decreases on warming (Fig. 3a, 3c). It is a transport signature, not a tunnelling spectrum. In an insulator whose resistance rises as ln T (B-05), any increase of the electron temperature with current lowers dV/dI: dissipation of I^2 R is about 4.5 pW at 30 nA (R about 5 kOhm) and about 160 pW at 200 nA (R about 4 kOhm), at a bath temperature of 60 mK, so a zero-bias peak with the shape of the R(T) curve is expected from heating without any anomaly. The paper gives no test for this (no electron-temperature estimate, no sweep-direction dependence, no comparison of dV/dI(I) with R(T) through an effective temperature).

**Literature.** [67] (C-002, read in full) treats a granular normal metal with Coulomb interaction; its zero-bias anomaly is in the tunnelling density of states measured by a tunnel probe, for electrons. It does not treat Cooper-pair puddles or predict a transport dV/dI shape. The model in Fig. 4 is judged under D-05.

**Alternatives.** Electron heating; current-induced breakdown; an Altshuler-Aronov Coulomb anomaly of ordinary electrons [C-002].

**Standard practice.** P-25: heating estimated or excluded by thermometry, rf filtering shown (as in C-001). Not done here.

**Strongest reading.** For B > Bc the resistance has a zero-bias maximum whose width grows with T; its origin (phase fluctuation anomaly or heating) is not established.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, 3c, Sec. II.C p. 6 (no heating test); C-002; C-001
- **Would settle it:** dV/dI versus current at several bath temperatures with an independent electron thermometer, checked against R(T_e).

### C-03: Zero-bias resistivity of the insulator saturates at about 6.8 kOhm, close to RQ ("nearly quantized")

**Claim (verbatim).** "under high magnetic fields and low temperatures, the zero-bias resistivity of the insulator is saturated at around 6.8 kΩ, close to the quantum resistance for bosons RQ = h/4e2." (Sec. II.C, p. 6; Abstract: "a nearly quantized resistivity of RQ that saturates at low temperatures and high magnetic fields")

**Internal evidence.** Fig. 3e (green, Idc = 0, B = 1 T) rises as ln T from 1.0 Rc (6 K) to about 1.7 Rc (0.06 K) = 6.8 kOhm; only the last two points (0.06-0.2 K) fall below the ln T dashed line, so the saturation in temperature is seen over about half a decade and rests on SM Note 6. In field, Fig. 2b inset shows R_xx at about 7 kOhm for |B| above about 1 T (60 mK). Fig. 2a shows curves at 0.6-1 T that still differ at the lowest T (about 5.5 to 7 kOhm), so the value depends on field below 1 T. The ratio is 6.8/6.453 = 1.05 with no uncertainty. The value is reached at one filling (A-13). "Quantized" would require the same value across independent samples or fillings; "saturates" would require a plateau in T.

**Literature.** For a bosonic insulator the theory predicts a universal value only at the critical point [C-005, abstract], not in the insulating state; Sacépé et al. emphasise the spread of resistance values [C-008].

**Alternatives.** The saturation is the flattening of a ln T curve at the lowest temperatures, which also occurs from electron-temperature saturation (limited thermalisation at 60 mK) or residual rf heating; the paper's measurement of the electron temperature is not given (P-5, P-25).

**Standard practice.** A "nearly quantized" resistivity needs a plateau with stated tolerance against a control parameter, and the independence of the electron temperature (P-3, P-15).

**Strongest reading.** At nu = 2.5 and 1 T the zero-bias resistance reaches about 6.5-7 kOhm at 60 mK, within about 5% of RQ, with signs of flattening below 0.2 K.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e, Fig. 2a, 2b inset
- **Would settle it:** zero-bias resistance versus T down to the lowest electron temperature (with thermometry) for several B and fillings and devices, with uncertainties.

### C-04: ZBA strongest near the displacement field with highest Tc, Ic and shortest xi

**Check.** Only in SM Note 5, not supplied. The main text gives no ZBA-versus-D data.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Would settle it:** SM Note 5.

### C-05: Similar nonlinear behaviour for in-plane field

**Check.** Fig. 3b (60 mK) shows B-parallel from 0 to 7 T: peaks at about +/-55 nA fall and move inward with field (about 9 kOhm at 2 T, about 6 kOhm at 3 T, a dip at 4 T) and a zero-bias maximum of about 4.4 to 5.5 kOhm at 5-7 T, qualitatively the same sequence as in Fig. 3a. The threshold "4.6 T" is not visible in the figure (no R(T) at fixed B-parallel in the main text), so the description of the state as insulating at B-parallel above 4.6 T relies on other data.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-06: Identical Rc and zνB for in-plane and out-of-plane fields (SM Note 7)

**Claim (verbatim).** "FTS analysis reveals the identical quantum phase transition for both in-plane and out-of-plane magnetic fields, evidenced by the same critical resistance Rc and the same critical exponent zνB = 2.3" (Sec. II.C, p. 7; Abstract "driven by both out-of-plane and in-plane magnetic fields")

**Internal evidence.** The scaling analysis, the isotherms and the in-plane crossing point are all in SM Note 7, not supplied. The main text contains no in-plane isotherms, crossing or collapse. Fig. 3b is a single temperature.

**Literature.** For a related trilayer device, in-plane fields give "a sharp QCP" while out-of-plane fields give a broadened transition with a Griffiths phase [C-001]; a different outcome from this paper's, in a different sample.

**Alternatives.** If the in-plane transition reflects Zeeman pair breaking (the paper's stated route) a scaling collapse with a similar exponent does not distinguish the two cases from a fermionic transition.

**Standard practice.** P-6, P-20: present the in-plane isotherms and the collapse with uncertainties.

**Strongest reading.** None can be stated: the key data are not in the supplied material.

- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Would settle it:** SM Note 7 (isotherms, crossing and collapse for B-parallel, with uncertainties).

### C-07: Both field directions flow to the same phase-fluctuation regime

**Claim (verbatim).** "The identical scaling and nonlinear evolution indicate that both field directions flow to the same low-energy phase-fluctuation regime." (Sec. II.C, p. 7)

**Internal evidence.** Depends on C-06 (unseen). The text itself says B-parallel "primarily couples through Zeeman energy", which suppresses singlet pairing by spin splitting (an amplitude, fermionic route), while B-perpendicular introduces orbital frustration and vortices. A common exponent and a similar nonlinear sequence show similar phenomenology, not a common mechanism; and an in-plane field reaching about 4.6 T far exceeds the weak-coupling Pauli estimate for Tc of about 1.2 K (about 1.86 T per K, so about 2.2 T), which the paper does not discuss (a related trilayer study remarks on a strong Pauli-limit violation in such devices [C-001]).

**Alternatives.** Zeeman pair breaking followed by localisation; two different mechanisms producing similar-looking curves.

**Strongest reading.** Nothing beyond C-05 can be stated.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-06
- **Basis:** paper: Sec. II.C p. 7 (text on Zeeman coupling); Fig. 3b
- **Would settle it:** C-06's data, plus a test of the spin dependence (tilted-field or Zeeman-vs-orbital dependence of Bc).

### C-08: Large-bias dV/dI saturates at 0.62 RQ up to about 6 K

**Check.** In Figs. 3a-3d all curves, at B = 0, 1 T and all in-plane fields, tend to 3.9-4.0 kOhm for |Idc| above about 100 nA, and Fig. 3e shows (dV/dI)/Rc equal to 1.0 within the symbol size from 0.06 to about 6 K for both branches at 200 nA, with the inset (linear scale) at 3.9-4.0 kOhm and a rise above T*. The claim as an observation is correct. 0.62 RQ = 4001 Ohm. Note that this is the same value as the zero-field plateau resistance and as Rc (B-03).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-09: Convergence at large bias shows the two sides share the same paired degrees of freedom

**Claim (verbatim).** "The convergence of the superconducting and insulating branches at large bias indicates that the two sides share the same paired microscopic degrees of freedom." (Sec. II.C, p. 7; Abstract: "Both the superconductor and the bosonic insulator could be driven into the same critical quantum fluctuation regime dynamically under a large bias.")

**Internal evidence.** The convergence is of dV/dI to one number, 3.9-4.0 kOhm, which is the plateau resistance of the normal state at this filling for T from about 2 to 6 K (Fig. 1b, 2a) and equals Rc (B-03). Both branches, at every field and temperature below 6 K, reach this value above about 100 nA. It tells that a bias well above Ic (or one that heats the electrons above about 6 K) drives the device to its normal-state resistance, which would happen for any superconductor-insulator pair. Dissipation at 200 nA is about 160 pW (I^2 R with R = 4 kOhm), and no electron temperature is given. No quantity in this section measures pairing. "Critical quantum fluctuation regime" is applied to the value 0.62 RQ, but this value is the normal-state resistance.

**Literature.** C-001 reports a different current-driven effect in the same family (insulator to superconductor-like transport in the same bias range) and deals with rf radiation as a possible artefact. No source is cited here for the idea of a dynamic regime.

**Alternatives.** Electron heating above T*; breakdown of superconductivity by pair breaking or vortex-flow instability; conduction in a bias-opened normal channel. None is excluded.

**Standard practice.** P-25, P-13: independent thermometry or a spectroscopic probe of the pairing amplitude under bias.

**Strongest reading.** At large dc bias both the superconducting and the insulating states have the same differential resistance as the normal state, about 4 kOhm.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a-e, Fig. 1b and 2a (the plateau equals the "dynamic" value); no heating control; C-001
- **Would settle it:** electron-temperature measurement under bias (for example noise thermometry) and a comparison of dV/dI(I) with R(T) at the same effective temperature.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-02, C-06, C-08, C-09
- Registry changes made in this phase: none
