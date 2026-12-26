# Phase 3: Group C: Magnetic-field-driven transition, scaling and the insulating state

### C-01: Crossing point at Bc = 0.345 T, Rc = 3980 Ohm

**Check.** Fig. 2b (viewed at 250 dpi) shows a clean, nearly temperature-independent crossing of the 0.3-1.9 K isotherms at about 4 kOhm, so a crossing near 4 kOhm is shown for both field signs. The arrows mark the crossing at about |B| = 0.37-0.38 T, not 0.345 T; the quoted Bc is about 8% lower than the figure, so the number may come from a different definition (for example the scaling fit). No uncertainty on Bc or Rc is given (P-3), and the drift of the crossing with temperature, which Mahapatra et al. [C-002] find to be large in a related device, is not quantified here. The crossing is shown; the value of Bc as quoted is not consistent with the figure marker.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b vs Sec. II.B text
- **Would settle it:** State how Bc was determined and its uncertainty, and reconcile 0.345 T with the Fig. 2b marker.

### C-02: Rc about 0.62 RQ, 'of the order of' RQ

**Check.** Recomputed: RQ = h/4e^2 = 6453 Ohm; 3980/6453 = 0.617, so '0.62 RQ' is right. 'Of the order of' is true as a statement that Rc is within a factor of two of RQ. It is a weak statement: Sacepe et al. [C-003] report critical resistances from 1 to 30 kOhm across materials. Whether the value is evidence of a bosonic transition is the separate claim C-03.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-03: 'Universal' critical resistivity

**Claim (verbatim).** "with a universal critical resistivity of Rc ≈ 0.62RQ" (Abstract; Sec. II.B, p. 5)

**Internal evidence.** The main text shows one crossing in one device. 'Universal' is hedged away by the paper itself: the introduction says the critical resistance 'need not be exactly universal, since normal channels, dissipation, and inhomogeneity may contribute in parallel', and Sec. II.B says its 'precise value is not expected to be strictly universal in the presence of parallel conduction channels'. The abstract drops those qualifications. Further, Rc = 3980 Ohm equals the field-independent resistance that the device shows at 2-6 K (Fig. 2a curves for all fields merge near 4 kOhm) and the large-bias dV/dI (Fig. 3a, 3e, ~3.9-4.0 kOhm): the crossing point sits at the resistance of the high-temperature or high-bias state. A crossing at the normal-state resistance is the weak-disorder expectation, not a bosonic one. The doping-driven SIT is said to give the same Rc but zνB = 1.5, i.e. a different exponent (SM Note 4, not supplied).

**Literature.** Steiner et al. [C-001] (full text): only on the strong-disorder branch 'the resistance at the critical point approaches RQ'; in the weak-disorder limit 'the critical resistance decreases with respect to RQ until it is indistinguishable from the normal-state resistance of the sample'. Sacepe et al. [C-003] (full text): critical resistances 'range from 1 to 30 kOhm' and the diversity 'points towards the need to consider carefully other ingredients than just long-wave length phase fluctuations'. Mahapatra et al. [C-002], on twisted trilayer graphene, find Rc 'much less than RQ' and a temperature-dependent crossing.

**Alternatives.** Rc is the sample's normal-state or parallel-channel resistance (flat band plus Dirac band). The paper's own caveat about 'normal channels' admits this but does not test it, for example by comparing Rc with the normal-state resistance at a series of fillings or devices.

**Standard practice.** P-15, P-51, P-52: universality is claimed from several independent devices and a quantified spread. P-54: compare with the normal-state resistance and with other materials.

**Strongest reading.** In one device a field-driven crossing occurs at Rc = 0.62 RQ. That Rc is universal is not shown.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. I (hedge), Sec. II.B (hedge), Fig. 2a, 2b, 3a, 3e; C-001; C-003
- **Would settle it:** Rc and the normal-state resistance for several devices and fillings, with the spread stated; the SM Notes 3-4 data in full.

### C-04: Collapse into two branches

**Check.** Fig. 2c shows the nine isotherms 0.30-1.10 K falling onto two branches over about two decades of the scaling variable, with visible spread on the insulating branch above |B-Bc|/T^(1/zv) ~ 0.1. The collapse is shown, with no quantitative measure of its quality. The window 0.3-1.1 K ends just below Tc ~ 1.2 K and spans a factor of 3.7 in T. That a collapse exists is adequately shown; what exponent it fixes is C-05.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-05: zv_B = 2.3 from finite-temperature scaling

**Claim (verbatim).** "finite-temperature scaling of zνB ≈ 2.3" (Abstract; Sec. II.B, p. 5; Fig. 2c)

**Internal evidence.** The exponent is quoted with no uncertainty, no statement of how Bc was fixed (fitted or taken from the crossing), no range of the scaling variable and no sensitivity to the 0.3-1.1 K window. The collapse in Fig. 2c is plausible by eye, but a product zv fitted over a factor of 3.7 in temperature, ending close to Tc ~ 1.2 K, is poorly constrained without those numbers. Bc = 0.345 T is quoted to three figures while the arrows in Fig. 2b sit visibly nearer 0.37 T, which shows how much the crossing is a read-off.

**Literature.** Steiner et al. [C-001] quote the same value with its error, 'zv = 2.3 +/- 0.2', and show that fixed 4/3 and 7/3 give visibly different collapses; the present paper gives none of this. Sacepe et al. [C-003]: published exponents 'range of values, ranging from zv = 0.6 to 2.4' and the 'often very limited range of temperature or field usable in the scaling analysis' has 'undermined the confidence in arguments based on the data scaling analysis'. Mahapatra et al. [C-002] find the fitted exponent 'is not constant' with temperature in perpendicular field in a related device.

**Alternatives.** A fit with a free exponent and a free Bc will often collapse data over a narrow window for a range of exponents; the quoted number is one point in that range.

**Standard practice.** P-28: for a scaling collapse, the fitted range, how the critical point was fixed, correction terms and the exponent's sensitivity to these choices are expected. P-3: a value with its uncertainty.

**Strongest reading.** The 0.3-1.1 K isotherms collapse with zv close to 2.3; the uncertainty on zv and its stability against window and Bc are not given.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, 2c; Sec. II.B; C-001; C-003
- **Would settle it:** The exponent with its fit uncertainty, and a table of zv against the temperature window and against Bc.

### C-06: zv = 2.3 read as quantum percolation of a Cooper-pair network

**Claim (verbatim).** "zνB ≃ 2.3 reflects a quantum-percolative collapse of the phase-coherent Cooper-pair transport network, where strong phase quantum fluctuations lead to localized bosons without global phase coherence [68,69]." (Sec. II.B, pp. 5-6; Sec. II.D)

**Internal evidence.** The only evidence is the exponent value. The paper does not compare the collapse against fixed values (4/3, 7/3), does not show that the transition is the strong-disorder, high-Rc one for which quantum percolation was argued, and gives no independent evidence of a pair network. Its own doping-driven SIT yields 1.5 (SM Note 4), which the paper reads as 'a distinct microscopic mechanism', so exponent values are being used as labels for mechanisms without a test.

**Literature.** [69] Lee, Wang and Kivelson [C-005, abstract]: quantum percolation was derived for quantum Hall plateau transitions, with 'nu = 2.4 +/- 0.2' and 'z = 1'. [68] Steiner et al. [C-001] use it for strongly disordered InOx films with Rc ~ RQ and note the lower-disorder samples have zv ~ 1.3. The present device has Rc = 0.62 RQ, intermediate between those branches. Sacepe et al. [C-003] caution that exponents alone have not given 'fruitful insight into the QBS physics'.

**Alternatives.** Other values near 2.3 could be fitted for non-bosonic transitions (for example the Anderson-localisation or Griffiths scenarios in a related twisted-trilayer device, Mahapatra et al. [C-002]); an exponent near 7/3 is also the quantum-Hall value, which has nothing to do with Cooper pairs.

**Standard practice.** P-55: the exponent is compared with known classes and with the spread in the field.

**Strongest reading.** zv near 7/3 is numerically the quantum-percolation value. That the transition is quantum percolation of a pair network is not shown by it.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: Sec. II.B, Sec. II.D; C-001; C-003; C-005
- **Would settle it:** An independent probe of the pair network (for example h/2e oscillations in a patterned geometry), and a comparison of fixed-exponent collapses with uncertainties.

### C-07: Bosonic superconductor-insulator transition in both field directions

**Claim (verbatim).** "We observe compelling evidence of a bosonic superconducting quantum phase transition, driven by both out-of-plane and in-plane magnetic fields" (Abstract; Sec. II.B, p. 5 ('To sum up...'); Sec. II.C)

**Internal evidence.** What is shown: a field-driven change of sign of drho/dT with a crossing point (C-01), a scaling collapse (C-04), a logarithmic insulator with a zero-bias peak and small Hall resistance (C-10, C-08, D-02). What 'bosonic' needs in addition is evidence that Cooper pairs persist in the insulator. None is shown: no Little-Parks-type h/2e periodicity, no Nernst or tunnelling signature, no magnetoresistance peak followed by a drop, no activated transport with a pairing scale. The observations offered are non-discriminating (C-09, C-12, D-03). The in-plane claim leans on SM Note 7 (not supplied) and on Fig. 3b, which shows the insulating zero-bias peak only up to ~5.5 kOhm at 7 T, below the ~6.7 kOhm seen at 1 T perpendicular.

**Literature.** Mahapatra et al. [C-002] observe a magnetic-field-tuned SIT in the same material family, assign the high-field state to 2D Anderson localisation, state it 'is fundamentally different from the Bose insulators', and find 'Rc << RQ' and different behaviour in perpendicular versus in-plane field. Sacepe et al. [C-003] say that preformed Cooper pairs are 'obviously difficult to identify based on transport measurements'. Fisher et al. [C-006] predict a finite, non-zero universal Hall resistivity at the dirty-boson transition (abstract), which the paper does not compare with.

**Alternatives.** (i) Fermionic localisation with interaction corrections (Altshuler-Aronov) and a dynamical-Coulomb-blockade zero-bias anomaly (see C-12, D-03); (ii) a disorder-driven Griffiths or Anderson transition as in the related device [C-002]; (iii) simple fermionic pair breaking with parallel normal conduction. The paper's tests (Hall, ln T, zero-bias peak) do not separate these.

**Standard practice.** P-6, P-7: a bosonic-insulator claim normally includes a measurement that distinguishes pair-bearing from pair-less insulating states. P-53 asks for it.

**Strongest reading.** A magnetic-field-tuned superconductor-insulator transition with a crossing point and a scaling collapse is shown in one device. Its bosonic character is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3; Secs. II.B, II.C; C-002; C-003
- **Would settle it:** A pair-sensitive measurement in the insulating state (for example h/2e flux periodicity, shot-noise charge, Nernst, or tunnelling spectroscopy) in the same device.

### C-08: Near-zero Hall resistance

**Check.** The inset of Fig. 2b shows Rxy flat near zero over -1.5 to 1.5 T while Rxx rises to ~7 kOhm. The scale (0-8 kOhm) allows an Rxy of a few hundred ohms to look like zero; for scale, a Hall resistance of order B/(ne) with n ~ 1e12 cm^-2 would be ~0.6 kOhm at 1 T (estimate, my own order of magnitude, not from the paper). How the Hall signal was symmetrised and the raw transverse voltage are not shown (P-33). As an observation at the resolution of the inset, Rxy is small.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-09: Zero Hall resistance read as support for localized bosons

**Claim (verbatim).** "which further supports the scenario of localized bosons" (Sec. II.B, p. 5 (following the Hall statement))

**Internal evidence.** A vanishing Hall resistance is stated to support localised bosons, with no model of what Rxy should be in a localised-pair insulator against a fermionic one. In hopping or interaction-dominated insulators the Hall response is generally small and not simply B/ne, so a small Rxy is not specific.

**Literature.** Fisher et al. [C-006, abstract only]: 'Right at the transition, both the longitudinal and Hall resistivities are predicted to be finite, nonzero, and have universal values' for the dirty-boson transition the paper invokes ([62]). This prediction is for a transition with vortex condensation; the abstract does not say what happens with particle-hole symmetry, so I treat it as a tension with the near-zero Hall signal, not a refutation.

**Alternatives.** Near compensation of electron-like and hole-like conduction at v = 2.5 (flat plus Dirac band); a Hall signal suppressed by an interaction-dominated insulator; or a measurement below resolution on a large resistance scale.

**Standard practice.** P-34, P-56: compare with the theoretically expected Hall behaviour and show Rxy against v and B.

**Strongest reading.** The Hall resistance is small. Its smallness is compatible with, but does not support in a discriminating way, localised bosons.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.B, Fig. 2b inset; C-006
- **Would settle it:** Rxy versus filling and field on the insulating side, compared with the dirty-boson prediction and with a known fermionic insulator in the same stack.

### C-10: R ~ -ln T at zero bias

**Check.** The Fig. 2a inset (rho_xx versus log T for 0.1 T to 1 T) shows a nearly straight rise on a semi-log axis over roughly one decade, and Fig. 3e shows the 1 T zero-bias values following a dashed ln T line from ~6 K down to ~0.3 K before falling below it. The paper itself notes saturation at low T, so 'follows a logarithmic' holds over a limited window (about 0.3 to 3 K), with no fit range or slope stated. Ref. [65] is a cuprate flux-creep paper used only as a contrast to activation.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-11: WL excluded by 1 T

**Check.** Weak localisation's logarithm is suppressed by a perpendicular field of order the phase-breaking field, typically millitesla for a clean graphene device, so a logarithm that persists at 1 T is not conventional WL. The claim excludes WL only; it does not exclude interaction-induced logarithms (see C-12). Narrow claim, reasonable reading. Ref. [66] (Lee and Ramakrishnan, abstract opened: the review covers 'Anderson localization and the effects of interaction between electrons') is the standard source [C-007].

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-12: ln T attributed to phase fluctuations of paired puddles

**Claim (verbatim).** "phase fluctuations can logarithmically renormalize the inter-puddle tunneling conductance [67], which appears as an approximately logarithmic increase of resistance over a finite temperature window." (Sec. II.B, p. 5)

**Internal evidence.** The logarithm itself is observed (C-10). The paper's explanation is a tunnelling-conductance renormalisation from phase fluctuations, cited to Efetov and Tschersich [67].

**Literature.** Efetov and Tschersich [C-004, full text]: the paper treats 'a granular normal metal'; at large tunnelling conductance 'its temperature dependence is logarithmic independent of dimensionality and presence of a magnetic field', and 'the tunnelling density of states ... is anomalous in any dimension'. The phases in [67] are the Coulomb phases of electrons in normal grains, not the superconducting phase of Cooper pairs. So the source supports the statement as written but also supports the same logarithm and zero-bias anomaly with no pairing at all. Lee and Ramakrishnan [C-007, abstract] list interaction effects in disordered metals as a standard alternative to weak localisation, which this paper does not discuss.

**Alternatives.** Altshuler-Aronov interaction corrections and granular-metal Coulomb effects give a logarithm that persists in field with no pairs; a Kondo-type or flavour-fluctuation logarithm is another. The paper offers no test (for example the dependence of the logarithm's slope on field or on sheet resistance, which differs between the explanations).

**Standard practice.** P-7, P-53: a bosonic reading of a logarithm needs a feature that the fermionic reading does not give.

**Strongest reading.** The resistance rises logarithmically, consistent with a Coulomb-renormalised tunnelling picture. The same picture, as published in [67], does not need Cooper pairs.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II.B; C-004; C-007
- **Would settle it:** The slope of the logarithm versus sheet resistance and field, compared between the paired-boson and normal-granular models; or a direct pair-sensitive probe.

### C-13: T_Delta ~ 6 K matches T* ~ 6 K

**Claim (verbatim).** "the logarithmic dependence can persist up to T = T∆ ~ 6 K, above which metallic behavior is observed, which matches well with T* ~6 K under zero magnetic fields, indicative of the same origin." (Sec. II.B, p. 5; Fig. 2a, 3e inset)

**Internal evidence.** Both scales are read off by eye at 'about 6 K' with no criterion for either. In Fig. 2a the curves for all fields merge to a common ~4 kOhm value from about 3 K upward, so the upper limit of the logarithm is where magnetoresistance vanishes. That two eye-estimates coincide is a weak basis for 'the same origin', and the text's 'logarithmic dependence ... up to 6 K' is wider than the ~0.3-3 K window one sees in Fig. 3e (C-10).

**Literature.** No external source is needed.

**Alternatives.** Both scales may simply mark where a smooth crossover to a field-independent metallic state occurs, which does not require a shared pairing origin.

**Standard practice.** P-19: quantities compared across contexts should be defined by the same stated criterion.

**Strongest reading.** Features in the zero-field and in-field data both end near 6 K. A shared origin is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, 3e
- **Would settle it:** A stated numerical criterion for T* and T_Delta applied to several fields, with uncertainties.

### C-14: Reproduction on other contacts and a 1.26 deg sample

**Check.** All the evidence is in SM Note 3, which was not supplied, so neither the data nor the exponent values with errors can be checked. Note also that contact pairs on one device share the same flake and are not independent samples (P-52); a single separate sample is a replication of two, not a demonstration of universality.

- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: Sec. II.B cites SM Note 3 [47]; supplement not supplied
- **Would settle it:** SM Note 3 with the contact-pair and second-sample scaling and exponent uncertainties.

### C-15: Doping-driven SIT: zv = 1.5, Rc = 0.62 RQ

**Check.** The data are in SM Note 4, not supplied. Both numbers are quoted without uncertainty. For context, zv ~ 1.5 matches the classical-percolation-like exponent Mahapatra et al. [C-002] report at another filling in a twisted trilayer device ('nu_B z ~ 1.5 agrees well with classical percolation').

- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: Sec. II.B cites SM Note 4 [47]; supplement not supplied; C-002
- **Would settle it:** SM Note 4 with the doping-driven scaling collapse and uncertainties.

### C-16: Different exponent, same Rc, read as universality

**Check.** If the exponent product differs between two tuning parameters, the transitions are in different universality classes by the paper's own logic, so a shared Rc is evidence that Rc is not a universality-class marker (it is set by something else, such as the normal-state resistance, see C-03). The sentence takes the opposite view without a test. Judged on the numbers given in the text; the underlying data are in SM Note 4.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.B p. 6
- **Would settle it:** Normal-state resistance at both critical points compared with Rc.

### C-17: Zero-bias resistance saturates near 6.8 kOhm

**Check.** Fig. 2b inset shows Rxx essentially flat at ~7 kOhm for |B| above ~0.7 T at 60 mK, and Fig. 3a shows the 1 T zero-bias peak at ~6.7 kOhm. In temperature (Fig. 3e) the ln T trend flattens below ~0.3 K, a few points only. In-plane field gives a smaller peak (~5.5 kOhm at 7 T, Fig. 3b), so 'high field' saturation is direction-dependent. The value is quoted without an uncertainty; the observation of leveling is adequate for this device.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-18: 'Nearly quantized resistivity of RQ'

**Claim (verbatim).** "the observed bosonic insulator shows a nearly quantized resistivity of RQ that saturates at low temperatures and high magnetic fields" (Abstract; Sec. II.A, II.C)

**Internal evidence.** The saturated value is 6.8 kOhm = 1.05 RQ at one filling in one device (C-17), and the critical value is 0.62 RQ (C-03), so the paper has two different resistances near RQ. In the other field geometry the insulating zero-bias peak reaches only ~5.5 kOhm at 7 T (0.85 RQ, Fig. 3b). 'Quantized' implies the value is pinned independent of parameters; the paper gives no filling, device or disorder dependence. The 6.8 kOhm coincides with the resistance maximum of Fig. 1a/1f (B-07).

**Literature.** Sacepe et al. [C-003]: the critical or insulating-side resistances found across materials 'range from 1 to 30 kOhm'. Steiner et al. [C-001]: Rc approaches RQ for strong disorder and is lower for weak disorder, so values near RQ track disorder.

**Alternatives.** The level is the height of the correlated-metal resistance maximum once superconductivity is suppressed; or a Coulomb-interaction-limited plateau of a fermionic insulator.

**Standard practice.** P-11, P-54: a quantisation claim is shown over parameter ranges or devices, with a statement of the spread.

**Strongest reading.** In this device at v = 2.5 the zero-bias resistance of the field-induced insulator levels off near 6.7-7 kOhm (about 1.05 RQ) at low T and high perpendicular field. 'Quantized' and 'bosonic' are not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-07
- **Basis:** paper: Fig. 1f, 3a, 3b, 3e; recomputation 6800/6453 = 1.05; C-001; C-003
- **Would settle it:** The saturated resistance at several fillings and on a second device, with the field-direction dependence, and a pair-sensitive probe of the insulator.

## Group C summary

- Verdicts: 6 Supported, 6 Partially Supported, 4 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-03, C-05, C-07, C-09, C-12, C-18
- Registry changes made in this phase: none
