# Group A: Samples, structure and material

### A-01: Dilute Ge leaves the topology unchanged

**Claim (verbatim).** "The relevant band structure changes due to alloying are negligible for a low Ge composition, thereby maintaining the topological properties of pure α-Sn." (Sec. I, p. 2)

**Internal evidence.** Asserted. The paper measures composition and strain (Table I) but not the band structure of the alloy.

**Literature.** The abstract of [18] (C-013) reports a DFT study of Ge1−xSnx over the full range; it does not state what 2 % Ge does to α-Sn.

**Alternatives.** A 1.9 % alloy is expected on general grounds to stay band-inverted; that expectation is recollection, not a check made here.

**Standard practice.** Citing a calculation is normal practice for such a step.

**Strongest reading.** Plausible for a dilute alloy; not verified in this review.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-013
- **Would settle it:** Full text of [18], or a calculation at 2 % Ge.
- **Summary:** The cited source could not be read beyond its abstract, which does not settle the point.

### A-02: Films are coherently strained

**Check.** Table I gives film a = 6.482 Å against substrate 6.483 Å, and Fig. 5 shows film and substrate peaks at a common Qx. Representative maps are shown for S2 only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** RSMs and Table I show film in-plane parameters matching the substrate.

### A-03: Opposite strain signs in Sn and SnGe

**Check.** Recomputed from Table I: S1 ε∥ = (6.482 − 6.490)/6.490 = −0.0012 (stated −0.0010) and ε⊥ = +0.0009; S2 ε∥ = +0.0014, ε⊥ = −0.0014. Signs agree; no uncertainties are given. Vegard's law puts the 2 % Ge relaxed constant near 6.473 Å, as listed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The lattice parameters give opposite strain signs; small rounding differences only.

### A-04: Strain signs place the films in DSM and TI phases

**Claim (verbatim).** "α-Sn0.98 Ge0.02 that are in the Dirac semimetal and 3D topological insulator state, respectively." (Abstract, p. 1)

**Internal evidence.** Table I gives compressive in-plane strain for S1 and tensile for S2, S3. No spectroscopy or gap measurement is presented.

**Literature.** Huang and Liu [C-001] predict a Dirac semimetal for in-plane compression (tensile along [001]) and a TI for the opposite sign. ARPES on compressively strained α-Sn on InSb(111) reports bulk Dirac cones [C-002].

**Alternatives.** Quantum confinement changes the phase in very thin films; 149–206 nm is well above that regime. Doping moves the Fermi level, not the phase of the band structure.

**Standard practice.** Assigning the phase from strain and band theory is usual for transport papers (P-16). It says nothing about where the Fermi level lies, which matters for E-01 and E-03.

**Strongest reading.** The claim as written, as a statement about band structure. The strain is about 0.1 %, so the S1 splitting at Γ, 2|b|(ε⊥ − ε∥) with b = −2.3 eV [C-001], is about 9 meV.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table I; C-001; C-002
- **Summary:** Measured strain signs match the phases theory and ARPES assign to them; this is a ground-state band assignment, not a transport observation.

### A-05: CdTe substrate does not shunt

**Check.** Sec. II B reports that the CdTe substrates showed infinite resistivity at room temperature. This covers the substrate, not doping of the film from it (Appendix A notes that possibility).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The paper reports infinite resistance for the bare substrates at room temperature, and CdTe freezes out further on cooling.

### A-06: Transport is solely intrinsic

**Claim (verbatim).** "Because the films are monocrystalline with negligible levels of crystallographic defects, we expect the observed magnetotransport behavior to be attributed solely to the intrinsic α-Sn properties." (Sec. I, p. 2)

**Internal evidence.** XRD shows coherent films (A-02). No rocking-curve width, dislocation density or microscopy is given. Three things in the paper count against 'solely intrinsic': the SnGe films are n-type at about 3×10¹⁷ cm⁻³ (Table II) with the dopant unidentified; S1 cracked during cooldown and was measured through side probes (Sec. II C); no field-alignment check is reported.

**Literature.** Current jetting, contact geometry and small misalignment can produce or hide negative longitudinal MR [C-006].

**Alternatives.** Unintentional doping, surface or interface channels in parallel with the bulk, β-Sn formed during processing or cooling (checked only immediately after growth), and geometric effects. None is tested.

**Standard practice.** A claim of intrinsic behaviour normally rests on more than one sample per composition and on geometry checks (P-12, P-14).

**Reply open to the authors.** This is an expectation stated in the introduction ('we expect', p. 2), and the substrate is non-conducting (Sec. II B). The headline results rest on the signs in Fig. 3, and the geometry question is judged under B-01 and the inference from those signs under E-01 and E-03. This finding therefore calls for a caveat.

**Strongest reading.** The films are coherently strained, single-phase by XRD after growth, and on a non-conducting substrate, which removes several known confounds (A-05, A-07).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II C, Table I, Table II, App. A
- **Would settle it:** Standard Hall bars of α-Sn with Hall data, probe-pair and alignment checks, and post-cool-down XRD.
- **Summary:** XRD coherence does not exclude extrinsic doping, measurement geometry or alignment effects.

### A-07: No β-Sn seen after growth

**Check.** The claim is worded to its evidence. Only one fitted scan (S2, limited angle range, Fig. 4) is shown, so β-Sn reflections near 30–32° are not displayed; Appendix A itself notes that small or later-formed β-Sn can escape detection.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The statement is limited to what XRD saw after growth.

## Group A summary

- Verdicts: 5 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-04, A-05, A-06
- Registry changes made in this phase: none
