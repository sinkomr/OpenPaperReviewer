# Group A: Superconducting phase, resistance peak and temperature scales (Fig. 1)

Figures re-read at 100 and 300 dpi (Figs. 1a-f, p. 15). Checklist items are cited as P-n (`01_checklist_and_references.md`). All claims here are judged on the paper's own data unless a citation id is given.

### A-01: Zero resistance between nu = 2 and 3, peak at 2.5

**Check.** Fig. 1a shows rho_xx reaching zero (at the resolution of the plot) for 2 < nu < 3 at 60 mK and a broad peak near nu = 2.5 of about 4 kOhm for T > 2 K. The statement is a plain reading of the figure.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-02: Tc agrees with the BKT temperature

**Check.** Tc is about 1.2 K (text), defined as 20% of the normal-state resistance with an error bar from the 10%-30% range (Fig. 1c caption); T_BKT = 1.05 K from V~I^3 (Fig. 1e, inset log-log with a brown dashed guide). The two differ by 14% (1.2/1.05), within the spread the paper's own 10%-30% criteria allow. The V~I^3 jump is the standard signature [52], [53], and the I-V family in Fig. 1e (60 mK to 6.5 K) is shown. The extraction of Tc and the fit are in the missing Note 1, and the inset is too small at the supplied resolution to read the exponent below about 20%. No Halperin-Nelson analysis is shown. The abstract's "~1 K" and the text's "~1.2 K" for Tc are the same scale within the stated definition (P-16). The statement is a standard analysis applied conventionally; the unseen details do not change what it says.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-03: Highest Tc at half filling

**Check.** Fig. 1d shows a dome of Tc(nu) (pink dots) peaking near nu about 2.5 at D = -0.6 V/nm, and Fig. 1c right shows Tc(D) at nu = 2.5 with its maximum near the D used. Tc has the 10%-30% error bars of P-3. "Half filling of the flatband" is the paper's labelling of nu = 2.5; the correspondence to the band filling is the usual one for ATTG in the cited work [48]-[51] and is not tested here.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-04: Density-wave state and its correlation with superconductivity

**Claim (verbatim).** "it develops into a density wave state featured as a resistance peak at high temperatures, suggesting an intimate correlation between superconductivity and density wave." (Sec. I, p. 3)

**Internal evidence.** The only observation is a broad resistance peak at nu = 2.5 for T > 2 K (Fig. 1a, 1b), seen also at D = 0 and in a separate device (Note 2, not available). No measurement of a density wave is presented (no Hall-density reset analysis, no thermopower, no scanning probe, no nonlinear sliding response). Sec. II.A itself hedges: the peak "can be attributed to symmetry breaking at half filling ... or equivalently to a metallic density wave". The abstract uses "density-wave-like".

**Literature.** [54] (theory of density waves in twisted bilayer graphene) and [55] (STM charge order in magic-angle twisted bilayer graphene) are cited. They concern other systems and do not show a density wave in ATTG. I did not open them.

**Alternatives.** A resistance peak at half filling of a flat band is expected from loss of carriers when a correlated state, a flavour-polarised state or a Fermi-surface reconstruction (Hall density reset) appears at integer filling. Nothing in the paper separates these from a density wave. Coincidence of the peak filling with the Tc dome is stated, not tested.

**Standard practice.** A density wave is established by a direct probe or at least a characteristic transport signature (P-8, P-13). Neither is present; the claim is carried by analogy.

**Strongest reading.** At nu = 2.5 the normal-state resistance has a peak whose position coincides with the maximum of Tc.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II.A p. 4 and Fig. 1a, 1b (resistance peak only)
- **Would settle it:** Hall density and Hall coefficient versus nu at 4-8 K (to show or exclude a reset at nu = 2.5) together with a probe of broken translation symmetry.

### A-05: Two temperature scales in rho_xx(T)

**Check.** Fig. 1b (nu = 2.5) shows resistance rising with T above about 6 K, a plateau near 4 kOhm roughly between 2 and 6 K and a drop to zero below about 1.2 K; Fig. 1d plots T* (with large error bars, spanning about 2 to 6 K across nu) and Tc. The feature that defines T* is shallow: in the Fig. 3e inset the resistance minimum is about 3.95 kOhm against about 4.2 kOhm at 7 K, a few per cent. The paper does not state an operational definition of T* beyond "the onset temperature T* of the deviation from metallic behavior" (Fig. 1 caption). As a description of the curve the claim is accurate.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-06: T* is the pairing scale, Tc the condensation scale (pre-formed pairs)

**Claim (verbatim).** "The observation of two characteristic temperatures, T* and Tc, suggests a scenario of pairing and condensation at high and low temperatures, respectively, reminiscent of the pseudogap phase in unconventional high-Tc superconductors [59-61]." (Sec. II.A, p. 4; Abstract: "distinct temperature scales for the pairing (~6 K) and the condensation (~1 K)")

**Internal evidence.** The evidence is the resistance feature of A-05. The text says this separation "establishes the central phase-fluctuation premise of our study", which is stronger than "suggests". No measurement indicates local pairing at 2-6 K: no Nernst or diamagnetic signal, no tunnelling or point-contact gap, no fluctuation-conductivity (Aslamazov-Larkin) analysis, no superfluid-stiffness measurement. The resistance minimum at about 6 K lies in the same range as the resistance peak that the paper attributes to a density wave or symmetry breaking (A-04); the scale could belong to that order and not to pairing. T* is also nearly independent of field up to 1 T (Fig. 2a, Fig. 3e), which the paper reads as supporting a common origin (B-08); a field-independent scale is equally what a zero-field resistance feature of any origin would show.

**Literature.** The cuprate analogy rests on the Nernst and diamagnetism measurements of Wang, Li and Ong (the paper's [60]), which I opened: they identify vortex-like excitations above Tc by a large Nernst signal and torque magnetometry [C-009]. Such measurements are not done here. [59] (pseudogap survey) and [61] (FeSe) were not opened.

**Alternatives.** (i) The onset of a correlated or symmetry-broken resistive state at nu = 2.5 (the paper's own account of the peak). (ii) Electron-electron interaction or Coulomb-blockade corrections in an inhomogeneous conductor, which give weak insulating or log-like temperature dependence without pairing [C-002]. (iii) Crossover between the Fermi-liquid-like metal and a strongly scattering regime near the Ioffe-Regel limit; the 4 kOhm plateau is of order h/e^2 divided by 6. Nothing in the paper excludes any of these.

**Standard practice.** For pre-formed pairs a second, independent probe of the pairing amplitude is the norm (P-13, P-27). The claim is Tier 3 (it would change how this system is understood) and needs evidence able to exclude (i) to (iii) (P-12).

**Strongest reading.** The resistance at nu = 2.5 has a shallow feature near 6 K, much above Tc = 1.2 K, with a plateau or weakly insulating behaviour between them.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Sec. II.A p. 4, Fig. 1b, 1d, Fig. 3e inset (resistance feature only, no pairing probe); C-009
- **Would settle it:** a Nernst or diamagnetic (torque or SQUID-on-tip) measurement between 1 and 8 K at nu = 2.5, or a tunnelling spectrum showing a gap that closes near T*.

### A-07: Bosonic pairing sets in at about 6 K in a quantum critical fluctuation regime

**Claim (verbatim).** "Bosonic electron pairing sets in at a critical temperature of ~6 K, at which the transport is in the quantum critical fluctuation regime (with a critical resistivity close to RQ) where Cooper pairing competes against the density wave" (Sec. II.C, p. 7)

**Internal evidence.** Restates A-06 with two additions: that transport at T > T* is "quantum critical", and that the "critical resistivity" is "close to RQ". The 4 kOhm there is the 0.62 RQ plateau (B-03), not RQ; a resistivity equal to the plateau resistance of the normal state at nu = 2.5 (the high-temperature value in Fig. 1a and Fig. 2a) does not by itself indicate criticality. The "competition between Cooper pairing and density wave" is not measured (A-04).

**Literature.** As in A-06.

**Alternatives.** As in A-06 and B-03.

**Standard practice.** As A-06 (P-12, P-27).

**Strongest reading.** Between about 2 and 6 K the resistance of the nu = 2.5 state is nearly temperature independent at about 4 kOhm.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-06
- **Basis:** paper: Sec. II.C p. 7; Fig. 1b, Fig. 2a (flat 4 kOhm plateau); C-009
- **Would settle it:** the measurement named under A-06.

### A-08: Fermi-liquid behaviour in the underdoped metal

**Check.** Fig. 1b shows rho_xx(T) at nu = 1.62 following the dashed aT^2 + b line over a range of T above T* and then dropping near 0.35 K. The fitted range and parameter values are not given, but the line is visible over a clear interval.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-09: Displacement field enhances superconductivity

**Check.** Fig. 1c right shows Tc(D) at nu = 2.5 varying with D, with the largest values near D = -0.6 V/nm, with error bars from the 10%-30% criteria. The band-hybridization explanation is taken from [48]-[51], which I did not open; the claim as written ("leads to enhanced superconductivity at finite D") is an observation supported by Fig. 1c.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-10: Resistance peaks at D = 0 and in a separate device

**Check.** The only evidence is Supplemental Material Note 2, which was not supplied. Fig. 1c left, as far as it extends to D near 0, shows a resistive band at nu about 2-3 but cannot stand in for the claim.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Would settle it:** SM Note 2.

### A-11: Overdoped superconductor-to-insulator transition

**Check.** Fig. 1a (60 mK trace) rises steeply for nu > 3 and Fig. 1c shows a high-resistance (red) region at nu above 3.5; Fig. 1f (B = 0) climbs to over 10 kOhm at nu = 4. Resistance rising on cooling is shown in Fig. 1d (colour map at low T). The statement is descriptive.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-12: Saturated sheet resistance of 6.8 kOhm at nu = 2.5

**Check.** Fig. 1f shows rho_xx(nu) at 2 T and 4 T with a peak of about 6.7-6.8 kOhm at nu = 2.5 and the h/4e^2 dashed line at about 6.45 kOhm; Fig. 2b inset shows R_xx levelling at about 7 kOhm for |B| above about 1 T at 60 mK. The value is therefore an observation at one filling and one temperature. "Saturated" refers to field (curves for 2 T and 4 T coincide at the peak); saturation with temperature is in the missing Note 6. 6.8/6.453 = 1.05 (RQ = h/4e^2 = 6453 Ohm).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-13: 6.8 kOhm "consistent with transport dominated by quantum fluctuations of paired bosons"

**Claim (verbatim).** "Strikingly, the saturated ρxx is close to RQ = h/4e2, consistent with transport dominated by quantum fluctuations of paired bosons." (Sec. II.A, p. 4)

**Internal evidence.** The measured peak is 1.05 RQ at one filling (a maximum of rho_xx(nu), not a plateau in a control parameter: in Fig. 1f the value falls to about 4-5 kOhm at nu = 3 and rises again beyond nu = 3.5), with no uncertainty and no stated tolerance for "close". The claim of consistency with a bosonic scenario is not tested against any other prediction: the statement would be equally "consistent" with any scenario in which the resistance at the peak lies within 5-10% of 6.45 kOhm. The number alone does not identify the carriers.

**Literature.** The theoretical expectation of a universal bosonic resistance is for the critical point of the SIT, not for a saturating insulating value [C-005, abstract only]. The review by Sacépé et al. reports critical resistances ranging from 1 to 30 kOhm among materials, scattered around h/4e^2 for strongly disordered systems [C-008].

**Alternatives.** Coincidence; a normal-state resistance maximum of a correlated state at nu = 2.5 (A-04).

**Standard practice.** A claim of quantisation needs the value to stay at RQ over a range of a control parameter (filling, temperature, field, device) with an uncertainty (P-3, P-15). It is shown at one filling.

**Strongest reading.** The peak resistance at nu = 2.5 and 60 mK in a field is about 5% above RQ.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f (peak, not plateau; no uncertainty); C-008
- **Would settle it:** the zero-bias saturation value versus temperature, filling and B in several devices with uncertainties.

## Group A summary

- Verdicts: 8 Supported, 0 Partially Supported, 4 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-05, A-06, A-12
- Registry changes made in this phase: none
