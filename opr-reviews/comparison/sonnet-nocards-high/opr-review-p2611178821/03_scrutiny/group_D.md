# Phase 3: Scrutiny, group D: The insulating state: Hall, logarithm, zero-bias anomaly, quantization (Figs. 2, 3)

### D-01: Near-zero Hall resistance

**Check.** In the Fig. 2b inset Rxy is a flat red line near zero on a 0-7 kOhm axis from -1.5 to 1.5 T, while Rxx rises to about 7 kOhm. The scale does not show how close to zero Rxy is (a few hundred Ohm would be invisible), and symmetrization and misalignment correction are not described. As an observation at that resolution the claim stands.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-02: Hall signal as evidence for localized bosons

**Claim (verbatim).** "which further supports the scenario of localized bosons" (Sec. II.B, p. 5)

**Internal evidence.** The Hall signal is shown at one temperature (60 mK) and one filling. The paper gives no expected Hall resistance for a normal state at nu = 2.5 and does not discuss why a localized-pair insulator would give zero rather than a small signal.

**Literature.** None cited for this statement.

**Alternatives.** ATTG has a flat band and a coexisting Dirac cone (the paper says so, Sec. II.A); electron-hole compensation of the two reservoirs would give a small Hall signal without pairs. Hall signals in strongly localized fermionic insulators are also small and noisy. A symmetrization artefact is another ordinary route. The paper tests none of these.

**Standard practice.** A claim that Hall vanishing indicates bosons would compare with the normal-state Hall coefficient at the same nu and show the temperature and field dependence (P-8, P-12).

**Strongest reading.** The Hall resistance is small at the resolution of the inset; it is consistent with, but not specific to, localized bosons.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b inset (one temperature, no normal-state comparison)
- **Would settle it:** The normal-state Hall coefficient at nu = 2.5 and the Hall resistance of the insulator versus temperature and field, on an expanded scale.

### D-03: Logarithmic temperature dependence

**Claim (verbatim).** "the resistivity at zero bias follows a logarithmic decay with temperature, i.e., ρxx ∝ -lnT [inset of Fig. 2(a)], unlike the thermally activated behavior [65]" (Sec. II.B, p. 5; Fig. 2a inset, Fig. 3e)

**Internal evidence.** In Fig. 2a (inset) and Fig. 3e the 1 T resistance rises roughly linearly in ln T between about 0.3 K and 3 K (one decade; ratio about 1.0 at 4 K to about 1.65 at 0.3 K in units of Rc), then bends over below about 0.2 K and flattens (about 1.72 Rc at 60 mK). The slope and its uncertainty are not given. The logarithm is thus an adequate description over one decade, not a precise law.

**Literature.** [65] (Palstra et al., thermally activated dissipation in a cuprate; record matches, not opened) is cited for the contrast. [C-002] (opened) finds logarithmic conductivity in granular metals and exponential suppression for weak coupling; [C-001] (opened) finds a -log T dynamic resistance in twisted trilayer graphene at 450 mT.

**Alternatives.** Not applicable to the observation (the interpretation is judged in D-04, D-05, D-10).

**Standard practice.** A logarithmic law is shown over a stated range with a fit and a comparison with alternatives such as power laws or activation over the same window (P-9, P-11, P-21). Only the figure is given.

**Strongest reading.** The zero-bias resistance of the 1 T state rises approximately as -ln T between 0.3 and 3 K and saturates below 0.2 K.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a inset; paper: Fig. 3e

### D-04: Weak localization excluded

**Claim (verbatim).** "the persistence of logarithmic dependence at B⊥ = 1 T therefore rules out WL as the origin of the insulating state" (Sec. II.B, p. 5)

**Internal evidence.** The argument is that weak localization is suppressed by magnetic field, so a logarithm at 1 T is not weak localization. That excludes the orbital weak-localization correction; the paper does not address other logarithmic fermionic corrections.

**Literature.** [66] (Lee and Ramakrishnan; record matches, not opened) is the standard review for weak localization. [C-002] (opened) notes that 'additional corrections discovered by Altshuler and Aronov ... are also logarithmically divergent in 2D' and finds logarithmic conductivity of granular normal metals 'independent of ... presence of a magnetic field'. [C-001] (opened) attributes a -log T term at 450 mT in twisted trilayer graphene to quantum interference and Anderson localization.

**Alternatives.** Altshuler-Aronov interaction corrections, Coulomb effects in a granular normal metal, and Anderson localization all give logarithmic terms that survive the fields used here. The paper tests none.

**Standard practice.** Excluding a fermionic origin of a logarithmic insulator requires addressing the interaction corrections and the magnetoresistance at fixed temperature (P-26).

**Strongest reading.** Ordinary orbital weak localization is excluded as the origin of the logarithm at 1 T; other fermionic logarithmic corrections are not.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; C-002; C-001
- **Would settle it:** The temperature dependence at fixed field compared with the Altshuler-Aronov prediction (slope against sheet resistance), and magnetoresistance at fixed T above 1 T.

### D-05: Phase-fluctuation logarithm via [67]

**Claim (verbatim).** "phase fluctuations can logarithmically renormalize the inter-puddle tunneling conductance [67], which appears as an approximately logarithmic increase of resistance over a finite temperature window" (Sec. II.B, p. 5)

**Internal evidence.** No calculation or fit of the data is shown here; the statement rests on [67].

**Literature.** [C-002] (full text opened; Phys. Rev. B 67, 174205) treats 'a granular normal metal'; its 'phase variable' is the phase of the Coulomb-interaction functional (the electron-charge conjugate variable), not a superconducting order-parameter phase. It finds a conductivity that is logarithmic in temperature at large intergrain conductance, 'independent of dimensionality and presence of a magnetic field', and exponentially small at small conductance. So [67] supports a logarithmic tunnelling correction from Coulomb interaction between normal electrons. It does not concern Cooper-pair puddles, and the mechanism needs no pairing.

**Alternatives.** The same Coulomb mechanism in normal puddles, which is the fermionic reading (D-04).

**Standard practice.** A citation is applied within the conditions of the cited work (rule 3); here the regime is a normal granular metal.

**Strongest reading.** A logarithmic renormalization of inter-grain tunnelling by Coulomb effects is established in [67] for normal granular metals; its application to localized Cooper pairs is not.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** A calculation showing that the Cooper-pair version gives the observed slope and its field dependence, or a measurement separating pair from electron tunnelling.

### D-06: Logarithm up to 6 K and the T* match

**Check.** In Fig. 3e the 1 T data follow the dashed logarithm only between about 0.3 and 2-3 K; between 3 and 6 K they flatten onto the common 4 kOhm level, with a shallow minimum near 4-6 K (inset). The 6 K temperature is where the curves of all branches merge into the normal-state value, which is also how T* arises at zero field, so the match follows from both being the temperature at which the resistance returns to the normal plateau. 'Same origin' is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e and inset
- **Would settle it:** Independent criteria for T* and T-delta with uncertainties.

### D-07: Saturation near 6.8 kOhm

**Check.** Fig. 3e gives (dV/dI)/Rc of about 1.72 at 60 mK, 1.65 at 0.2-0.3 K, i.e. 6.8 and 6.6 kOhm for Rc = 3.98 kOhm. The 1 T curve in the Fig. 2a inset flattens below about 0.3 K. Recomputed: 6.8/6.453 = 1.054. A change of about 4% over a factor of 5 in temperature is saturation at the resolution shown; whether this is an electronic or a thermalization plateau is not tested (see D-12).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-08: Nearly quantized bosonic insulator

**Claim (verbatim).** "the observed bosonic insulator shows a nearly quantized resistivity of RQ that saturates at low temperatures and high magnetic fields" (Abstract; Sec. II.A, II.C)

**Internal evidence.** The value 6.8 kOhm is 5.4% above h/4e^2 (recomputed), measured at one filling (nu = 2.5, a local maximum of rho_xx(nu) in Fig. 1f; other fillings give 5-9 kOhm at 2-4 T) and one displacement field. It is not shown for several D or nu, nor for another device in the main text. No uncertainty is given on the sheet-resistance scale. The same resistance level is reached at 1 T (zero bias) and at 2 and 4 T (Fig. 1f), so saturation in field holds at this nu.

**Literature.** [C-003] (opened) reports a critical resistance near RQ for strongly disordered films, a different quantity from the saturation value of the insulator. A resistance quantum in the insulator, if present, would be expected to hold over a range of conditions; no cited source predicts a quantized insulator resistance of h/4e^2.

**Alternatives.** A coincidence of the resistance at a local maximum with 6.45 kOhm; a resistance set by contacts or the Dirac-band parallel channel; a thermalization plateau. None is excluded.

**Standard practice.** 'Quantized' requires the value to hold, within stated uncertainty, over a range of parameters (P-3, P-12, P-17). Only one is shown in the main text.

**Strongest reading.** The 1 T zero-bias resistance saturates near 6.8 kOhm (1.05 RQ) at nu = 2.5 below about 0.3 K and does not change between 1 and 4 T; quantization and the bosonic origin are not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: Fig. 1f (other fillings 5-9 kOhm); paper: Fig. 3e; C-003
- **Would settle it:** The saturation resistance at several D and nu, with the geometry-factor uncertainty, and a second device.

### D-09: Zero-bias peak

**Check.** Fig. 3a and 3c show a central dV/dI peak (about 5.8 kOhm at 0.6 T, 6.8 kOhm at 1 T at 60 mK) over a background of 4 kOhm, of width about 20-30 nA, that decays with temperature and is gone by about 6 K in Fig. 3c. The feature is present and reproducible across traces.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-10: Zero-bias anomaly from phase fluctuations

**Claim (verbatim).** "this feature is naturally interpreted as a zero-bias anomaly (ZBA) produced by phase fluctuations in a phase-disordered localized-pair state [67]" (Sec. II.C, p. 6; Sec. II.D p. 9)

**Internal evidence.** The zero-bias peak is shown (D-09), together with its decay with temperature and bias. No scaling of dV/dI with eV/kT, no extraction of an energy scale, and no fit with parameters is shown in the main text. The model comparison (Fig. 4c) is qualitative (F-04).

**Literature.** [C-002] treats the tunnelling density of states anomaly caused by Coulomb interaction between normal electrons in granular metals. [C-001] (opened) reports the same kind of zero-bias central peak in a twisted trilayer device and explains it as bias-induced dephasing that suppresses a quantum-interference (Anderson) insulator, where the bias energy exceeds kT.

**Alternatives.** Suppression by bias or temperature of fermionic quantum-interference or Coulomb corrections, which gives a zero-bias peak with a width set by kT/e and a logarithmic temperature dependence, and returns the normal resistance at large bias, as seen here (E-01).

**Standard practice.** Distinguishing mechanisms for a zero-bias anomaly normally uses scaling with eV/kT and the dependence on sample resistance (P-27). Not shown.

**Strongest reading.** The zero-bias peak is consistent with a Coulomb-type zero-bias anomaly; whether the carriers are pairs is not determined.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, 3c, no scaling analysis; C-001; C-002
- **Would settle it:** dV/dI against eV/kT at several temperatures and fields, with the extracted energy scale compared with the Coulomb and Andreev models.

### D-11: Zero-bias anomaly across D

**Check.** The evidence is in Supplemental Material Note 5, which was not supplied.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. II.C cites Supplemental Material Note 5, not supplied
- **Would settle it:** Supplemental Material Note 5.

### D-12: Low-temperature saturation as a quantum-critical regime

**Check.** The plateau itself is partly visible in Figs. 2a and 3e (D-07). Its reading as a quantum-critical localized-pair regime is not tested: low-temperature saturation of a resistance is also what a finite electron temperature gives, and [C-001] (opened) records that such saturation in 2D superconductors has been attributed to 'ineffective radiation filtering', which that work excludes by test. No electron-temperature or filtering check is described in the paper.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: no thermometry or filtering test described; C-001
- **Would settle it:** An electron-temperature calibration and a filtering test at the lowest temperatures.

## Group D summary

- Verdicts: 4 Supported, 4 Partially Supported, 3 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-03, D-08, D-09, D-10
- Registry changes made in this phase: none
