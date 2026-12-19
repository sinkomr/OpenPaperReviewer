# Phase 3: Group D: Nonlinear transport, in-plane field and large-bias behaviour

### D-01: Critical current of ~85 nA

**Check.** The zero-dV/dI region and the sharp peak are as described. The peak position is not: in Fig. 3a and Fig. 3d (viewed at 220 dpi) the B = 0, 60 mK peaks sit at about +/-55-58 nA, and the axis of Fig. 1e spans +/-50 nA with the superconducting branch inside it. No panel shows a feature at ~85 nA. Ic might be defined elsewhere (SM, not supplied) by another criterion, but the text ties the value to the peak.

- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, 3d (peak at ~55 nA) vs Sec. II.C text (85 nA)
- **Would settle it:** State the criterion that gives Ic and correct the value or the figure.

### D-02: Zero-bias peak for B > Bc

**Check.** Figs. 3a, 3c and 4b show a narrow dV/dI peak at zero bias that grows with B above ~0.4 T (to ~6.7 kOhm against a ~4 kOhm background at 1 T) and washes out above a few kelvin. 'Strong suppression of low-energy tunneling' is a description in tunnelling language of a transport peak and is fair as a plain description; what it is caused by is D-03.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-03: ZBA attributed to a phase-disordered localized-pair state

**Claim (verbatim).** "Rather than a hard single-particle gap, this feature is naturally interpreted as a zero-bias anomaly (ZBA) produced by phase fluctuations in a phase-disordered localized-pair state [67]." (Sec. II.C, p. 6; Sec. II.D)

**Internal evidence.** The peak is real (D-02). Its attribution to 'phase fluctuations in a phase-disordered localized-pair state' has no measurement of pairs. The model of Sec. II.D (G_coh + G_inc) is fitted to the curves, but its details are in the Supplement and the claim that the high-field spectra are 'well fitted by the insulating channel G_inc alone' cannot be checked.

**Literature.** Efetov and Tschersich [C-004, full text] give the zero-bias anomaly for 'a granular normal metal', where the tunnelling density of states 'is anomalous in any dimension'. Feigel'man, Larkin and Skvortsov [C-008, full text] derive that 'the ZBA is determined by the fluctuations of the normal-metal phase K', i.e. Coulomb-phase fluctuations of the normal electrons. Sacepe et al. [C-003] note that suppression of the tunnelling density of states 'near the Fermi-energy due to the dynamical Coulomb blockade' is the standard alternative to a pairing-related pseudogap. The sources do support a Coulomb-phase zero-bias anomaly; they do not support its assignment to paired bosons.

**Alternatives.** Dynamical Coulomb blockade and Altshuler-Aronov suppression of the density of states in a fermionic insulator give the same zero-bias peak.

**Standard practice.** P-7, P-53: bosonic attribution of a ZBA needs an energy scale or field dependence that separates it from the Coulomb-blockade scale.

**Strongest reading.** The zero-bias peak is consistent with a Coulomb-phase zero-bias anomaly. It is not shown to be a paired-boson effect.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II.C-II.D, Fig. 3, Fig. 4; C-003; C-004; C-008
- **Would settle it:** Compare the zero-bias anomaly energy scale with the charging energy and the Coulomb-blockade scale at several fields and fillings.

### D-04: ZBA strongest at highest Tc

**Check.** The only evidence is in SM Note 5, which was not supplied. No measure of the anomaly strength versus D appears in the main text.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. II.C cites SM Note 5 [47]; supplement not supplied
- **Would settle it:** SM Note 5 with the zero-bias anomaly amplitude versus D alongside Tc(D) and Ic(D).

### D-05: Similar nonlinear behaviour in in-plane field

**Check.** Fig. 3b shows the superconducting double-peak structure collapsing with B_par and a zero-bias peak (~5.5 kOhm at 7 T) replacing the dip for B_par >= 5-6 T, as in Fig. 3a. The qualitative sequence is the same. Amplitudes differ (the insulating peak is smaller and the double-peak structure survives to higher normalised field), and the 'B_par > 4.6 T' threshold is not marked in the figure.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-06: Same Rc and zv for in-plane and perpendicular field

**Check.** The scaling data and fit for in-plane field are only in SM Note 7, which was not supplied. In the main text the in-plane crossing field, Bc_par, is not even given (only 'B_par > 4.6 T'). For context, Mahapatra et al. [C-002] find a sharp transition with no Griffiths features in in-plane field and strongly different behaviour from perpendicular field in a related device.

- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: Sec. II.C cites SM Note 7 [47]; supplement not supplied; C-002
- **Would settle it:** SM Note 7 with the in-plane isotherm crossing, the collapse and the exponent with uncertainty.

### D-07: Both field directions flow to the same phase-fluctuation regime

**Claim (verbatim).** "The identical scaling and nonlinear evolution indicate that both field directions flow to the same low-energy phase-fluctuation regime." (Sec. II.C, p. 7)

**Internal evidence.** The paper says B_perp acts through orbital frustration and vortices and B_par 'primarily couples through Zeeman energy', yet 'the identical scaling and nonlinear evolution' show a common regime. Similarity of curves does not show a common mechanism; Zeeman depairing is the standard fermionic route to destroying pairing. The 4.6 T onset is about twice the weak-coupling Pauli estimate for Tc ~ 1.2 K (~2.2 T, E-06), so in-plane suppression is not obviously Zeeman either.

**Literature.** Mahapatra et al. [C-002] find in a related twisted-trilayer device 'contrasting nature of the QPT under out-of-plane and in-plane magnetic fields' and 'fundamentally different phase-fluctuation mechanisms', and a sharp in-plane transition with Delta Rc ~ 0 against a broadened perpendicular one.

**Alternatives.** Different mechanisms (vortex dynamics for B_perp; Zeeman or interlayer-tunnelling effects for B_par) can give qualitatively similar crossing and scaling.

**Standard practice.** P-57: compare with prior results for the same material family; P-8: mechanism identity needs a test beyond curve similarity.

**Strongest reading.** Both directions produce a qualitatively similar transition in this device. A shared low-energy regime is not demonstrated.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-06
- **Basis:** paper: Sec. II.C; C-002
- **Would settle it:** In-plane and perpendicular scaling on the same contacts with exponent uncertainties, and a field-tilt series.

### D-08: Large-bias dV/dI saturates at 0.62 RQ up to ~6 K

**Check.** Fig. 3c and 3d show curves for |Idc| above ~100 nA collapsing to ~3.9-4.0 kOhm for all T and for B = 0 and 1 T; Fig. 3e shows the 200 nA points at (dV/dI)/Rc ~ 1.0 up to ~5 K and a slight rise above. As an observation of equality of the two branches at large bias, shown. Note that 3.9-4.0 kOhm is also the zero-bias resistance at 2-6 K (D-09).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-09: Convergence at large bias read as shared paired degrees of freedom

**Claim (verbatim).** "The convergence of the superconducting and insulating branches at large bias indicates that the two sides share the same paired microscopic degrees of freedom." (Sec. II.C, p. 7)

**Internal evidence.** The convergence value (~3.9-4.0 kOhm) is identical to the zero-bias resistance of the device at T = 2-6 K at every field (Fig. 2a, 3e) and to the high-field, high-T limit of rho_xx(B) in Fig. 2b (curves at 1.9 K are nearly flat near 4 kOhm). A bias large enough to take the device well beyond Ic (200 nA against a peak at ~55 nA) would also raise the electron temperature. The paper does not measure the electron temperature at 200 nA, does not test whether dV/dI at 200 nA changes with bath temperature in the way an electron-temperature picture predicts (it should merge with the zero-bias curve at the same effective temperature), and states no heating power or cooling model. Equal resistance at large bias is what a common normal state would give.

**Literature.** No outside source needed.

**Alternatives.** Joule heating to an effective electron temperature of a few kelvin, or breakdown of superconductivity into the normal state of both branches; either gives equal resistance without 'shared paired degrees of freedom'.

**Standard practice.** P-36, P-48: electron temperature under bias should be established, for example from a calibrated thermometer or from the T-dependence of an independent feature.

**Strongest reading.** Both branches reach the same ~4 kOhm at large bias and above ~2-6 K. A shared pair degree of freedom is not shown.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, 2b, 3a, 3e
- **Would settle it:** Electron temperature versus bias (for example from the temperature dependence of the Ic peak or of a known thermometer feature) showing the 200 nA state is not simply a heated normal state.

### D-10: Same critical quantum fluctuation regime reached dynamically

**Claim (verbatim).** "Both the superconductor and the bosonic insulator could be driven into the same critical quantum fluctuation regime dynamically under a large bias." (Abstract; Sec. II.C, p. 7)

**Internal evidence.** What is shown is that the two branches reach the same differential resistance at large bias (D-08). Calling that 'the critical quantum fluctuation regime' equates a value of dV/dI (equal to Rc = 0.62 RQ) with the quantum-critical regime of Fig. 1d (the 'QF' region) with no demonstration that the state is critical (no scaling in bias, no power-law in T or I).

**Literature.** No outside source needed beyond D-09.

**Alternatives.** A hot-electron or normal state of the same resistance (D-09).

**Standard practice.** P-8, P-36, P-48: critical behaviour in a bias-driven state needs a current-scaling or temperature-scaling collapse and a heating estimate.

**Strongest reading.** Both branches converge at large bias to the same differential resistance, ~Rc. That this is a quantum-critical regime is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-09
- **Basis:** paper: Fig. 3e; Sec. II.C
- **Would settle it:** A bias-scaling analysis of dV/dI near Idc ~ Ic and an estimate of electron temperature under bias.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: D-03, D-05, D-06, D-07, D-09
- Registry changes made in this phase: none
