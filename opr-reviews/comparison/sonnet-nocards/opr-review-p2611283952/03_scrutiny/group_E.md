# Phase 3: Scrutiny, group E: Mechanism, theory and significance

### E-01: Eq

**Check.** SM Sec. III obtains the cross-correlation to first order in g as the product of the two bare susceptibilities times the FDT factor (Eqs. 21-28), which is a generic textbook result [56] and is stated for a scalar coupling with momentum- and frequency-independent g. The statement as written is what the derivation gives. The prefactor and operator-ordering convention are noted by the authors as convention-dependent (SM lines 155-160).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SM Sec. III, Eqs. 21-28

### E-02: Eq

**Check.** Eq. 4 is a cross-correlation between a spin field and a structural coordinate; XPCS here measures the speckle autocorrelation of the magnetic Bragg intensity, which is not that cross-correlation. The paper does not insert model susceptibilities, does not compute tau_F or gamma, and does not compare anything with Fig. 4. 'Rigorous foundation for interpreting' the XPCS data is therefore not delivered.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 4; SM Sec. III; Fig. 4
- **Would settle it:** Model susceptibilities that give tau_F and gamma, compared with Fig. 4.

### E-03: The statement that coupling sets gamma > 1 is asserted; the SM derivat

**Check.** No derivation is given. Eq. 4 and the SM concern a two-time cross-correlation to first order in g, not the shape of an autocorrelation function. The claim that two independent subsystems must give a single exponential, and that g > 0 gives gamma > 1, is not obtained from the model; uncoupled spin systems with a distribution of rates or with constrained dynamics give other shapes, and [56] (Kubo) is a general reference for the fluctuation-dissipation theorem that was not opened here. Not shown.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. V.1 p. 9; SM Sec. III
- **Would settle it:** A calculation of the autocorrelation shape for the coupled and uncoupled models.

### E-04: Sources give gamma about 1

**Check.** Cipelletti et al. report mu about 1.5 with tau proportional to 1/q for restructuring colloidal gels, explained by a model of local rearrangements [C-007]; Bandyopadhyay et al. report beta about 1.5 in an aging clay [C-014]. These support the 1.5 value for those systems. The paper's own exponents (mean 1.8, up to 2.4, and 1.7-2.1 for (3 2 -4)) are not 1.5, and [63] could not be found in the record (Q-13), so the claim that the model 'forces' the Sr2IrO4 data to a particular signature is not established.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-007; C-014
- **Would settle it:** A model prediction of gamma for this system, compared with the fitted exponents.

### E-05: No measurement or calculation links structural degrees of freedom to t

**Claim (verbatim).** "These findings suggest the role of spin-orbit coupling and local structural distortions as the possible mechanism orchestrating such heterogeneous magnetic dynamics." (Abstract)

**Internal evidence.** The static results (C group) show that structural quantities change near TN, as in many magnetoelastic systems; the dynamic results (D group) are magnetic. The structural data are powder-averaged Bragg refinements of the average structure, and the cited total-scattering paper [38] argues for local distortions beyond the average I41/acd model [C-004], which the paper does not analyse. No measurement connects a structural quantity to a dynamical time. The phrase 'spin-orbit coupling' is not tested by any measurement here (no comparison material or varied coupling).

**Literature.** Spin-lattice locking of the static moments is established [C-005]. No source in the paper shows that it governs XPCS-timescale dynamics.

**Alternatives.** Pure magnetic mechanisms (domain-wall pinning by defects or by the sample's inhomogeneity, interlayer-coupling variations, as the authors also say in Sec. V), instrumental instability (D-01), and sample-batch-specific disorder.

**Standard practice.** A mechanistic proposal is usually supported by a measurement that varies the proposed cause (for example a sample with different structural distortion) or by a model that reproduces the measured times (P-8, P-12).

**Strongest reading.** The paper suggests (hedged with 'suggest' and 'possible') that SOC and local structural distortions could matter. It provides no measurement or calculation that discriminates this from other mechanisms.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.B-C; Sec. V; Abstract
- **Would settle it:** XPCS on a structural reflection, XPCS on a second sample (for example with different octahedral rotation, such as a doped or strained crystal), or a calculation giving tau and gamma from the proposed coupling.

### E-06: Only magnetic reflections were measured in time; no dynamic lattice qu

**Claim (verbatim).** "We demonstrate through static and time-resolved measurements that local octahedral distortions are structurally locked to the canting of pseudospins, dynamically imprinting critical magnetic fluctuations onto the lattice framework." (Sec. VI, p. 9)

**Internal evidence.** The only time-resolved measurement is XPCS on magnetic Bragg reflections. No lattice or octahedral quantity is measured as a function of time or with time resolution. 'Local' octahedral distortions are inferred from powder Rietveld of the average structure. The 'locking' to the canting is not measured here either; it is taken from the literature (C-05). The phrase 'dynamically imprinting critical magnetic fluctuations onto the lattice' has no counterpart in the data.

**Literature.** [38] is cited for 'a highly collective, coupled response'; its abstract reports local lattice distortions and enhanced band gap in the paramagnetic and weakly ferromagnetic phases from total X-ray scattering and DFT [C-004]; no dynamics are mentioned there.

**Alternatives.** The static coupling plus separate, uncoupled dynamics.

**Standard practice.** Evidence for dynamic imprinting needs a time-resolved structural probe (XPCS on a charge reflection, or inelastic scattering) at the same conditions (P-13).

**Strongest reading.** Static locking of rotation to canting is known (C-05) and the refinement shows a rotation-like anomaly near TN (C-02 with caveats). 'Dynamically imprinting' is not demonstrated.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. VI; Fig. 4 (magnetic reflections only); C-004; C-005
- **Would settle it:** Time-resolved structural measurements (XPCS on a structural Bragg peak) across TN.

### E-07: No two-time or heterogeneity analysis separates discrete from continuo

**Check.** XPCS gives time correlations at a single Q; it does not distinguish discrete rearrangements from continuous motion without a higher-order analysis (for example two-time correlation maps, intensity-fluctuation or dynamic-heterogeneity measures). Two-time maps are not shown, so 'discrete rearrangements' versus 'continuous motion' is not tested. The 'coupled pseudospin-octahedral network' part is addressed in D-08.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. VI p. 10; Fig. 4
- **Would settle it:** Two-time correlation maps and a dynamic-heterogeneity analysis.

### E-08: Novelty is plausible from one search but cannot be established from a 

**Check.** One arXiv title-and-abstract search for Sr2IrO4 together with photon correlation spectroscopy returned only this paper, which is consistent with the novelty claim, but a single search of one database cannot establish that nothing relevant exists, and the clause is broad ('manifestation within equilibrium thermodynamics ... dynamics of mesoscopic domain boundaries').

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. I p. 2
- **Would settle it:** A systematic literature search of XPCS studies in iridates.

### E-09: A general significance statement too vague to test

**Check.** The statement is general. XPCS and diffraction are established techniques for such problems [C-008, C-015]; the paper's contribution is not an enabling method, and the insight offered is limited by the issues in groups C and D. Too vague to test; what would make it testable is a specific transferable result.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. VI
- **Would settle it:** A specific, testable statement of what the approach enables.

## Group E summary

- Verdicts: 1 Supported, 1 Partially Supported, 6 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
