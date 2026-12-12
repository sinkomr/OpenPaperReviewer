# Group C: Field dependence at 10 K

### C-01: Hysteresis with 0.4 T coercive field and 34% remanence

**Claim (verbatim).** "When the magnetic field lies within the kagome easy plane, the entire Eodd waveform changes sign with the field (Fig. 2a). Its amplitude traces a hysteresis loop with a coercive field of about 0.4 T and a zero-field remanence ratio of about 34% (Fig. 2c)" (p3L; Fig. 2a,c)

**Internal evidence.** Fig. 2a shows the whole Eodd(t) pattern reversing between positive and negative fields. Fig. 2c shows an open loop on the two sweep branches (solid and open symbols). Read from the plot: the branches cross zero near -0.3 T and +0.5 T, mean about 0.4 T; Eodd at 0 T is about ±1.5 a.u. against about 4.45 a.u. at 7 T, ratio about 0.34. Both numbers are recovered. No uncertainties are given (P-3), the "amplitude" delay is not stated (P-9), and the sweep rate is not stated (P-37). Eodd is built by pairing opposite sweep branches; at 0 T, with a loop, that pairing gives the antisymmetric remanent part, as intended.

**Literature.** Not needed for the measured values.

**Alternatives.** A remanent field of the magnet would shift the loop, not create it; a sweep-rate artefact would not reverse the whole waveform.

**Standard practice.** Both sweep branches are shown (P-37). Error bars and a second film would be normal but are optional for this claim.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a,c

### C-02: Switching by Zeeman coupling to the weak moment

**Check.** The hysteretic sign reversal with a sub-tesla coercive field matches the established switching of the Mn3X octupole through its small net moment (Ikhlas et al. [C-003] describe the tiny moment as "essential to switch" the order with a field). The 34% remanence implies a multidomain zero-field state, so "180° switching" describes the domain-averaged reversal.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; C-003

### C-03: High-field increase from pinned domains plus field-linear background

**Claim (verbatim).** "Above 2 T, after the main switching completes, Eodd continues to increase gradually with field, indicating progressive alignment of residual pinned domains together with a small field-linear background." (p3L; Fig. 2c)

**Internal evidence.** Fig. 2c shows Eodd rising from about 3.8 a.u. at 2 T to about 4.45 a.u. at 7 T. The two proposed components are not separated (no fit, no saturation check), and their relative weights are not given.

**Literature.** In bulk Mn3Sn the anomalous Nernst signal stays nearly constant above the coercive field [C-003]; a continued rise is therefore not generic. An ordinary photo-Nernst current in metal films at 10 K and 7 T can be large [C-007].

**Alternatives.** Ordinary (Lorentz) photo-Nernst emission from the film or the cap, demagnetization radiation of a field-induced moment, or field-induced in-plane canting; none is tested.

**Standard practice.** Attributing a transverse signal to particular sources needs the ordinary contribution estimated (P-34, P-45).

**Strongest reading.** Eodd keeps rising slowly above 2 T; its origin is not determined.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; C-007
- **Would settle it:** A nonmagnetic or cap-only reference film measured at 10 K up to 7 T, giving the size of the ordinary field-linear term.

### C-04: Hard-axis waveform, sign, delay and linearity

**Check.** Fig. 2b shows a distinct Eodd pattern with its dominant feature near 0.8 ps (dashed line) and opposite sign to the easy-plane t = 0 peak; Fig. 2d shows Eodd falling from about +2.3 to -2.3 a.u. across ±7 T, through the origin, with the two branches overlapping and no saturation. There is slight curvature at the highest fields, within "linearly" as a description.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-05: Hard-axis linear response from spin-canting Berry curvature

**Claim (verbatim).** "a hard-axis field continuously cants the three sublattice spins toward the c axis [6, 40]. The resulting umbrella-like spin texture acquires a nonzero scalar spin chirality, generating a Berry curvature proportional to the applied field near the Fermi level [40] and yielding the linear ANE emission without remanence." (p3L; Abstract)

**Internal evidence.** The observation (C-04) is a field-linear, non-hysteretic field-odd signal with a different waveform, opposite sign and a 0.8-ps delay. Nothing in the paper connects it specifically to scalar spin chirality: there is no magnitude estimate, no dc transport on the film, and the sign and delay are not derived from the model (the delay is only said to "suggest" slower dynamics, C-06). The flip test (Fig. 1f) is not shown for this configuration.

**Literature.** Li et al. [C-004] report, in bulk Mn3Sn with field along c, a field-linear Hall response five times larger than the ordinary one and a Nernst signal two orders of magnitude above the ordinary expectation, attributed to canting-induced Berry curvature, so the mechanism exists in a sister compound. They also note that a field-linear anomalous response is hard to separate from the ordinary one, which they did by comparing magnitudes with the measured carrier density. Raju et al. [C-005] likewise note for c-axis fields that ordinary and anomalous Hall components are both field linear. The authors' own [C-007] shows that standalone heavy-metal films, including W, emit a field-linear photo-Nernst THz signal at 10 K and 7 T comparable to spintronic emitters, with opposite polarity for W and Pt.

**Alternatives.** (i) Ordinary photo-Nernst current in the Mn3Ga film or in residual metallic W of the 1-nm cap: field linear, non-hysteretic, sign set by the carrier type; not excluded by any control (P-34, P-45). (ii) Demagnetization radiation of the field-induced moment along c: field linear with the same polarization; not excluded (B-11). (iii) Canting-induced ANE as proposed.

**Standard practice.** Separating an anomalous from an ordinary transverse response needs an independent estimate of the ordinary term (P-34, P-42); a cap-only or nonmagnetic control under the same conditions is the direct one.

**Strongest reading.** A hard-axis field produces a field-linear, non-hysteretic magnetic THz signal distinct from the easy-plane emission; canting-induced ANE is one consistent explanation among several that the paper does not test.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-12
- **Basis:** paper: Fig. 2b,d; C-004; C-007
- **Would settle it:** The same hard-axis measurement on a cap-only (MgO/W on MgO) film and the pump-flip test in the hard-axis configuration, plus dc Nernst/Hall data on the film with field along c.

### C-06: Delay suggests slower canting-current dynamics

**Claim (verbatim).** "The delayed dominant peak suggests slower transient dynamics of the canting-induced current." (p3L)

**Internal evidence.** Only the delay is shown. No time constant is extracted, and no model predicts a 0.8-ps delay; a waveform from a different source with a different spectrum would also shift its dominant peak.

**Literature.** None cited.

**Alternatives.** A different mechanism (C-05 alternatives) with a different temporal response; a superposition of two contributions of opposite sign.

**Standard practice.** A testable form would extract the current's rise and decay times by deconvolving the detector response and compare them with the easy-plane current.

**Strongest reading.** The hard-axis waveform differs in timing from the easy-plane one.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: Fig. 2b
- **Would settle it:** Extraction of the transient current j(t) in both configurations from the waveforms with the measured detector response.

### C-07: Eeven field independent, orientation dependent

**Check.** Fig. 2c shows Eeven flat at about 0.3 a.u. and Fig. 2d flat at about 1.8 a.u. over ±7 T. As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-08: Symmetry keeps Eeven at background; rotated film gives Eeven comparable to Eodd

**Check.** With c along y (easy-plane configuration), a mirror normal to c maps y to -y and forbids a field-even Ey from a nonmagnetic current, consistent with Eeven about 0.3 a.u. (Fig. 2c). After 90° rotation Eeven is about 1.8 a.u. against Eodd about 2.3 a.u. at 7 T (Fig. 2d), "comparable" as stated. Whether 0.3 a.u. equals the window background is not shown separately, but it is small.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-09: Origin of the crystal-locked signal

**Claim (verbatim).** "The crystal-locked signal likely arises from an off-diagonal Seebeck current [41] enabled by minority tilted grains, as indicated by the weak (022̄3) peak in Fig. 1b, or by low-temperature magnetoelastic distortion [42, 43]." (p3R)

**Internal evidence.** Two alternatives are offered, neither tested: no estimate of the tilted-grain fraction (P-30), no temperature dependence of Eeven, no structural data at 10 K. The statement is hedged ("likely").

**Literature.** [41] (transverse thermoelectric THz generation) and [42] were not opened; [C-008] reports low-temperature lattice distortion in bulk Mn3-xGa.

**Alternatives.** Optical rectification in a low-symmetry film (excluded only for the field-odd part), anisotropic absorption, or an in-plane thermal gradient from the beam profile.

**Standard practice.** A testable form would compare Eeven with the measured tilted-grain fraction across films, and follow Eeven through the distortion temperature.

**Strongest reading.** There is a crystal-locked, field-even signal of unknown origin.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b, Fig. 2d
- **Would settle it:** Eeven measured versus temperature and on films with different tilted-grain fractions.

## Group C summary

- Verdicts: 5 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01 (D-01, D-08), C-08 (D-04)
- Registry changes made in this phase: none
