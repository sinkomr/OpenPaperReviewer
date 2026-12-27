# Group D: Signatures of the insulating state

### D-01: Hall resistance near zero

**Check.** Fig. 2(b) inset (60 mK, ±1.5 T): Rxy stays at zero on a kΩ axis while Rxx rises to ~7 kΩ. The resolution of the inset is of order 0.1-0.2 kΩ and antisymmetrization is not stated (P-35). As an observation on that scale it holds.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-02: Near-zero Hall supports localized bosons

**Claim (verbatim).** "which further supports the scenario of localized bosons" (p. 5)

**Internal evidence.** The paper gives no expected Hall value for a fermionic state. Recomputed: for θ = 1.30°, the moiré cell area is 101.8 nm², so ν = 2.5 corresponds to n ≈ 2.46×10¹² cm⁻²; an ordinary single-band Hall resistance at 1 T is B/(ne) ≈ 0.25 kΩ, about 4% of Rxx, hard to see on the inset's kΩ scale. Parallel Dirac-cone carriers in ATTG would reduce it further. Only if the carrier density were reset to 0.5 per cell (≈1.3 kΩ at 1 T) would a fermionic Hall signal be clearly visible.

**Literature.** Fisher [62] (C-002, abstract) predicts a finite, nonzero Hall resistivity at the field-tuned SIT; small Hall is not by itself a bosonic signature.

**Alternatives.** A compensated or high-density fermionic state (above). Nothing excludes it.

**Standard practice.** Antisymmetrized Rxy on a scale that resolves the fermionic expectation, compared with the normal state at the same field (P-35).

**Strongest reading.** Rxy is small compared with Rxx; this does not discriminate bosonic from fermionic transport.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b) inset; C-002
- **Would settle it:** antisymmetrized Rxy(B) at fine resolution compared with the normal-state Hall coefficient at T > 6 K

### D-03: lnT dependence, not activated

**Check.** Fig. 2(a) inset: for B ≥ 0.5 T ρxx rises roughly linearly in lnT from ~4-5 K down to ~0.3 K, by a factor ≤ 1.7 (≈4 → 6.8 kΩ at 1 T), and flattens below ~0.3 K. This is not activated. The observation holds over about 1.2 decades.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-04: Field persistence rules out weak localization

**Check.** WL is suppressed once the magnetic length is shorter than the phase-coherence length; at 1 T (ℓB ≈ 26 nm) that is near certain. The logic as written holds; the review of interaction corrections, which the argument does not address, is under D-05. [66] (C-006) reached at abstract level only, so the field suppression is taken as textbook physics.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-05: lnT from phase fluctuations of localized pairs

**Claim (verbatim).** "In contrast, phase fluctuations can logarithmically renormalize the inter-puddle tunneling conductance [67], which appears as an approximately logarithmic increase of resistance over a finite temperature window." (p. 5)

**Internal evidence.** No analysis distinguishes the proposed mechanism; the Conclusions present the lnT as "consistently explained by a localized-pair Bose-insulating transport regime".

**Literature.** The cited source [67] (C-005, full text) treats a granular normal metal and finds lnT "independent of dimensionality and presence of a magnetic field", equivalent at large g to Altshuler-Aronov diagrams. Altshuler-Aronov-Lee (C-008, abstract) gives lnT conductivity corrections in 2D from electron interactions alone. Lee-Ramakrishnan [66] (C-006) names interaction effects as the second source of such corrections. The cited source therefore describes a fermionic route.

**Alternatives.** Electron-electron interaction (Altshuler-Aronov) corrections in a disordered metal with kF·l ≈ 3 (from ρN ≈ 4 kΩ with four flavours); Coulomb effects between normal puddles. Magnitude check: at 1 T, Δσ ≈ 1.0×10⁻⁴ S over ~3.9 e-folds of T, ≈ 2.1 e²/(2π²ħ) per e-fold, within the range interaction corrections with several flavours can give; not excluded.

**Standard practice.** Test alternatives by measurement (P-9, P-40), e.g. compare the lnT slope with interaction theory, or show it vanishes where pairing is absent.

**Strongest reading.** The lnT upturn is consistent with phase/Coulomb fluctuations between puddles, but equally with fermionic mechanisms; it does not indicate localized pairs.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a) inset; C-005; C-008
- **Would settle it:** the lnT slope compared with the interaction-correction prediction, and its behaviour at fields well above the pair-breaking scale

### D-06: lnT persists to T∆ ≈ 6 K, same origin as T*

**Claim (verbatim).** "Moreover, the logarithmic dependence can persist up to T = T∆ ~ 6 K, above which metallic behavior is observed, which matches well with T* ~6 K under zero magnetic fields, indicative of the same origin." (p. 5)

**Internal evidence.** In Fig. 2(a) the field curves separate from the zero-field curve below ~3-4 K and all have the same shallow minimum near 5-6 K. The two temperatures coincide because they are features of one normal-state R(T) curve that the field does not change above ~3 K; this is a coincidence of scales, not evidence of a common pairing origin.

**Literature.** none needed.

**Alternatives.** Both scales are set by the minimum of ρN(T) (see B-04).

**Standard practice.** n/a.

**Strongest reading.** The insulating upturn and the zero-field minimum occur in the same temperature range; a common origin is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** paper: Fig. 2(a), Fig. 1(b)
- **Would settle it:** a probe of pairing above and below 6 K (see B-04)

### D-07: Zero-bias peak above Bc

**Check.** Fig. 3(a), 3(c) and 4(b) show a narrow zero-bias peak in dV/dI for B⊥ ≳ 0.4 T at 60 mK, growing with field and fading with temperature; the dip-to-peak change lies between 0.32 and 0.4 T. Observation holds.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-08: Zero-bias anomaly from phase fluctuations of localized pairs

**Claim (verbatim).** "Rather than a hard single-particle gap, this feature is naturally interpreted as a zero-bias anomaly (ZBA) produced by phase fluctuations in a phase-disordered localized-pair state [67]." (p. 6)

**Internal evidence.** dV/dI is measured in a four-probe dc-biased geometry, so the zero-bias peak is a peak in the sample's resistance, not a tunnelling spectrum. In a sample whose R rises on cooling, Joule self-heating alone gives a zero-bias peak in dV/dI whose height equals R(T_bath) and whose decay with current mirrors R(T). The peak height at 60 mK (~6.8-7.0 kΩ, Fig. 3c, 3e) equals the zero-bias R, and its width (tens of nA, i.e. tens of pW) is in the range where the electron temperature of a micrometre device at 60 mK rises substantially. No electron-temperature estimate or comparison of dV/dI(I) with R(T) is given (P-36, P-43).

**Literature.** [67] (C-005) gives a ZBA in the tunnelling density of states of granular normal metals, not localized pairs; C-008 gives a 2D interaction ZBA for fermions.

**Alternatives.** Self-heating; fermionic Coulomb/interaction anomaly. Neither excluded.

**Standard practice.** Map dV/dI(I) onto R(T_e) or measure at fixed power to separate heating from an intrinsic nonlinearity (T-TRANSPORT 6).

**Strongest reading.** A zero-bias resistance peak exists above Bc; its origin is not identified.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c), 3(e); C-005
- **Would settle it:** a heating analysis comparing dV/dI(Idc) with R(T) via an electron-temperature model, or a direct electron-thermometry measurement under bias

### D-09: ZBA strongest at the D with highest Tc

**Claim (verbatim).** "Notably, the zero-bias anomaly is strongest near the displacement field with the highest Tc and Ic and the shortest coherence length ξ (Supplemental Material Note 5 [47])." (p. 6)

**Internal evidence.** Only in SM Note 5, not supplied.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6 (SM Note 5 not supplied)
- **Would settle it:** SM Note 5

### D-10: Zero-bias resistivity saturates at ~6.8 kΩ

**Check.** Fig. 3(e) (green): (dV/dI)/Rc ≈ 1.75 at 60 mK, i.e. ≈7.0 kΩ, deviating below the lnT line at the lowest points; Fig. 2(a) inset: the 1 T curve flattens near 6.6-6.8 kΩ below ~0.3 K. The saturation near 6.8 kΩ at 1 T is shown; SM Note 6 (not supplied) is not needed for the observation.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-11: "Nearly quantized resistivity of RQ"

**Claim (verbatim).** "Strikingly, the observed bosonic insulator shows a nearly quantized resistivity of 𝑅𝑄 that saturates at low temperatures and high magnetic fields" (Abstract)

**Internal evidence.** 6.8 kΩ = 1.05 RQ (recomputed). But the low-T saturation value depends on field: in Fig. 2(a) the curves flatten near ≈4.7 kΩ (0.4 T), ≈5.4 kΩ (0.5 T) and ≈6.6-6.8 kΩ (1 T), and in Fig. 1(f) at 2-4 T near 6.8 kΩ. A quantized value would not depend on field; here it approaches ~RQ only at the highest fields. The flattening below ~0.3 K also occurs below Bc (0.2 T and 0.3 T curves stop at ≈1.7 and ≈3.4 kΩ instead of reaching zero), which points to a common low-temperature cutoff (anomalous metal, or electron temperature not following the bath) rather than a property of the insulator; electron temperature and filtering are not reported (P-43, P-44). The geometric factor converting R to sheet resistance, and its uncertainty, are not given (P-34); a 5% deviation is within typical geometric uncertainty, so "quantized" cannot be tested at this precision.

**Literature.** [64] (C-007) reports intrinsic low-T saturation in TTG and reads it as an anomalous metal.

**Alternatives.** Field-dependent saturation set by a low-T cutoff; coincidence of a sheet resistance of order the Ioffe-Regel scale with h/4e².

**Standard practice.** A quantization claim needs several devices/geometries and the uncertainty of the geometric factor (P-10, P-22).

**Strongest reading.** At ν = 2.5 and B⊥ ≥ 1 T the resistance saturates near 6.8 kΩ (1.05 RQ) below ~0.3 K in this device; quantization is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(f), Fig. 2(a), Fig. 3(e); C-007
- **Would settle it:** saturation values across fields, fillings and devices with the geometric-factor uncertainty, plus an electron-temperature check below 0.3 K

### D-12: Compelling evidence of a bosonic SIT driven by both field directions

**Claim (verbatim).** "We observe compelling evidence of a bosonic superconducting quantum phase transition, driven by both out-of-plane and in-plane magnetic fields" (Abstract)

**Internal evidence.** Established: a B⊥-tuned transition from zero resistance to a weakly insulating state with a T-independent crossing at 0.345 T over 0.3-1.9 K (C-01) and an approximate collapse (C-03). The "bosonic" character rests on: Rc of order RQ (C-02: Rc equals ρN, not universal); zνB ≈ 2.3 (C-04: mechanism not identified); near-zero Hall (D-02: does not discriminate); lnT (D-05: fermionic routes not excluded); zero-bias peak (D-08: heating not excluded); high-bias convergence (E-05: normal state at high bias); saturation near RQ (D-11). No measurement couples directly to the pair amplitude in the insulating state (P-24): no tunnelling gap, no h/2e periodicity, no Little-Parks or shot-noise charge. All evidence is from dc transport in one device (P-11); replication is in SM Note 3, not supplied (C-05). The in-plane-field transition is shown only through nonlinear dV/dI (E-01); its scaling is in SM Note 7, not supplied (E-02). The insulator is weak (≤1.7× rise in ρ over 1.2 decades), which [68] (C-003) associates with fermion-influenced transitions, and in a closely related TTG device [64] (C-007) a similar weak insulator was attributed to Anderson localization of electrons. The paper does not say which of its measurements distinguishes its insulator from that one.

**Literature.** As above: C-002, C-003, C-005, C-007, C-008.

**Alternatives.** Superconductor to weakly localized (fermionic) insulator, with superconducting fluctuations in puddles; anomalous metal below 0.3 K. Not excluded.

**Standard practice.** A bosonic insulator is usually established by a direct pair signature (pair-charge periodicity, activated transport with a pair gap, a strong MR peak followed by negative MR as pairs break), in more than one device (P-7, P-10, P-48).

**Strongest reading.** A perpendicular field drives this ATTG device from a 2D superconductor to a weakly insulating state through a temperature-independent crossing at Rc ≈ ρN ≈ 0.62RQ with approximate scaling between 0.3 and 1.1 K; an in-plane field also produces an insulating zero-bias peak. The bosonic character is plausible but not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2-4; C-003; C-007
- **Would settle it:** a measurement that couples to pair charge in the insulating state (e.g. h/2e magnetoresistance oscillations in a patterned array or shot-noise charge 2e), together with SM Notes 3 and 7

## Group D summary

- Verdicts: 5 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-12 (F-04, F-05), D-08 (F-03)
- Registry changes made in this phase: none
