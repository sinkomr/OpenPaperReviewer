# Phase 3: Group C: Model and parameters

### C-01: SOC gives banana-shaped BFS

**Check.** Matches the clean-limit result of Ref. [2], which finds that an in-plane field reconstructs part of the Fermi surface into a banana-shaped surface of zero-energy quasiparticles [C-006].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Established clean-limit result.

### C-02: Curvature changes sign at onset

**Claim (verbatim).** "It can be shown that this leads to a sudden change of curvature at q = 0 from plus to minus D2D" (p.5)

**Internal evidence.** Checked for the clean 2D Doppler case at T = 0: the quasiparticle term adds curvature −(2 − a²) in units of the gapped value, with a² = 1 − (Δ0/EqD)². At onset (a = 0) the total is 1 − 2 = −1, that is +D2D to −D2D.

**Literature.** Ref. [29] also finds a negative 2DEG superfluid density in the clean or weakly disordered case [C-002].

**Alternatives.** With disorder the jump is smoothed (Ref. [29]).

**Standard practice.** Model statement; holds within its assumptions.

**Strongest reading.** Holds in the clean, T = 0 model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SI VII; C-002
- **Summary:** Reproduced for the Doppler case.

### C-03: Finite momentum needed for gapless phase

**Claim (verbatim).** "Crucially, the stabilization of the gapless phase requires the presence of finite-momentum pairing." (Summary, p.7)

**Internal evidence.** Within the clean two-layer model, the negative 2DEG curvature moves the free-energy minimum to q ≠ 0, set by the much stiffer Al.

**Literature.** Ref. [29] obtains a gapless regime with positive superfluid density in a disordered 2DEG with a uniform order parameter, widening with disorder [C-002].

**Alternatives.** Disorder is another route to stable gaplessness, and the paper itself invokes disorder.

**Standard practice.** The statement should be tied to the clean model (P-10).

**Strongest reading.** In the clean model, the minimum sits at finite q once quasiparticles appear.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; paper: SI VII
- **Would settle it:** Repeat the minimisation with disorder included.
- **Summary:** General only for the clean model; disorder can also give stable gaplessness.

### C-04: Combined model gives two drops

**Check.** Recomputed critical fields for g = 11.5, ηD = 0.166, Δ0 = 0.08 meV: VD = 1.66 and VZ = 0.33 meV/T give 0.040 and 0.061 T, matching the two drops in Fig. 3(k).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Critical fields reproduce.

### C-05: Complete microscopic analysis

**Claim (verbatim).** "We support these observations with a complete microscopic theoretical analysis, calculating the stiffness tensor within a pure Zeeman/SOC scenario, a pure orbital Fulde-Ferrell scenario, and a combined model." (p.2)

**Internal evidence.** The three calculations are done. They are clean-limit, with broadening represented by an effective temperature and the anisotropy size by fitted factors. The paper notes that this is a "clean-limit" framework and adds disorder only as a phenomenological γ. Fig. S7 shows the response at 60 mT is nearly unchanged from about 20 to 300 mK, so thermal broadening at Teff of 176–200 mK does not obviously describe what smooths the onset.

**Literature.** With the mobility of Ref. [37] for an Al-covered InAs 2DEG, µ = 1.57×10⁴ cm²/Vs, and m = 0.0403 me: τ = µm/e = 0.36 ps and ħ/τ = 1.8 meV, about 23 times Δ0 = 0.08 meV [C-003]. Ref. [29] finds that scattering of this order or weaker already changes the superfluid density strongly [C-002].

**Alternatives.** The mobility under Al in this wafer is not given and may differ; even ten times higher mobility leaves ħ/τ above 2Δ0.

**Standard practice.** Disorder is normally part of a quantitative superfluid-density model for such hybrids (P-10).

**Strongest reading.** Clean-limit calculations of three scenarios; not a complete description of a disordered interface.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-002; C-003; paper: SI VI, VII
- **Would settle it:** Measure the 2DEG scattering rate for this wafer and recompute the stiffness with disorder.
- **Summary:** Clean-limit model although estimated disorder broadening far exceeds Δ0.

### C-06: Parameters from literature

**Claim (verbatim).** "we extract the material parameters from literature based on independent cyclotron resonance measurements on similar heterostructures [16, 23, 37]." (p.6)

**Internal evidence.** m = 0.0403 me and n = 8.5×10¹¹ cm⁻² give µ = 50.6 meV and vF = 6.65×10⁵ m/s (recomputed). Δ0 = 0.08 meV is attributed to an unnamed separate experiment.

**Literature.** Ref. [37] reports these m and n (n with ±1.5×10¹¹) from cyclotron resonance [C-003]. Ref. [23] uses α = 15 meV nm as a value taken from earlier work, not from cyclotron resonance [C-005]. Ref. [16] was opened and no cyclotron-resonance value or spin-orbit strength was found in it [C-004]. Refs. [16] and [23] give induced gaps of about 130–140 µeV in their InAs/Al material [C-004, C-005].

**Alternatives.** The present wafer may have a smaller induced gap; no measurement is cited.

**Standard practice.** The source and uncertainty of Δ0 are needed, since g = 2Δ0/(µB Bc) and ηD scale with it (P-2).

**Strongest reading.** m and n come from Ref. [37]; λ and Δ0 are assumed values.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003; C-004; C-005; paper: p.6
- **Would settle it:** Cite the source of Δ0 and measure it on this wafer.
- **Summary:** Only m and n are cyclotron results; Δ0 is unsourced.

### C-07: Al stiffness independent of field

**Claim (verbatim).** "We assume that the stiffness of the Al layer varies only on T and not on B, within the range of in-plane magnetic fields considered." (SI VIII)

**Internal evidence.** The control shifts by about 0.6 ‰ at 0.2 T with 8–10 nm Al. Orbital depairing of a thin film grows roughly as thickness squared, so a 5 nm film would shift less, small against the 10 ‰ perpendicular signal. It could be a modest part of the 1.7 ‰ parallel signal.

**Literature.** No outside source opened.

**Alternatives.** Al depairing contributing to the parallel curves.

**Standard practice.** Stated assumption.

**Strongest reading.** A good approximation for the perpendicular response; a caveat for the parallel one.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S4
- **Summary:** Control data suggest the Al field dependence is small.

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05, C-06
- Registry changes made in this phase: none
