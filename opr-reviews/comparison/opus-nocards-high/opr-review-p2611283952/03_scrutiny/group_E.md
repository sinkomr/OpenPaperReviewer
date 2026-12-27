# Phase 3: Group E: Interpretation and theory of the dynamics

Passages, figures, tables and SM items were re-read before writing each block. Single agent; date 2026-12-15.

### E-01: Compressed exponents and cooperative relaxation

**Check.** Shpyrko et al. relate β > 1 to "jamming" and "elastically coupled dynamics" [C-005]; Cipelletti et al. find μ ≈ 1.5 in restructuring gels [C-009]; Chen et al. relate γ = 1.5 in an AFM to "stress release in a stressed network" [C-010].

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-005; C-009; C-010

### E-02: γ > 1 signifies collective dynamics

**Claim (verbatim).** "The observation of exponents γ > 1 indicates that the measured magnetic fluctuations cannot be described by independent, localized diffusive processes, but instead signify correlated collective dynamics [47, 49]." (Sec. IV.C.1, p. 8)

**Internal evidence.** γ > 1 in all fits (D-05). A compressed lineshape does exclude a single diffusive or simple-exponential process. Whether it "signifies" collective dynamics is the standard reading but not the only one.

**Literature.** Chen et al. interpret γ = 1.5 in AFM domains as jamming [C-010]; the Kukreja et al. abstract [C-015] does not address the lineshape, so its use here could not be checked.

**Alternatives.** Ballistic or drift-like motion of the illuminated region (sample or beam drift, thermal contraction of the mount) gives γ near 2 without collective physics; the static (3 2 4̄) speckle at 170–190 K (D-06) and the static majority at 200 K (D-07) argue against a global drift at those temperatures, but no control is shown at 100 K for (1 2 0).

**Standard practice.** A static reference at each temperature (P-29) and the alternatives tested (P-8).

**Strongest reading.** The fluctuations are not single-exponential diffusive relaxation; their compressed form is consistent with the collective dynamics reported in similar systems.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(j); SM Fig. 9; C-010
- **Would settle it:** A simultaneous static-speckle reference (for example a charge reflection) at 100 K to exclude drift.

### E-03: Eq. (4): coupling generates cross-correlations

**Check.** SM Sec. III derives χ_Su = g χ_SS χ_uu + O(g²) and inserts it into the fluctuation–dissipation theorem; the steps are standard first-order perturbation theory and the FDT form is the one in Kubo [56] (record checked). It is a generic statement and is not compared with any measured quantity.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. (4); SM Sec. III

### E-04: Rigorous foundation for interpreting XPCS

**Claim (verbatim).** "This formalism provides a rigorous theoretical foundation for interpreting the dynamics resolved via steady-state XPCS measurements" (Sec. V.1, p. 9)

**Internal evidence.** Eq. (4) gives the spin–lattice cross-correlation spectrum C_Su(q, ω). XPCS measures the intensity autocorrelation of a magnetic Bragg reflection, which the paper relates to |F(Q, τ)|², a spin–spin correlation of domain configurations on 1–10³ s. The paper does not connect C_Su to |F|², does not estimate g or the response functions, and derives no prediction for τ, γ or their temperature dependence.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** A theoretical framework supports interpretation when it yields a testable prediction compared with the data (P-11).

**Strongest reading.** Eq. (4) shows in general that spin–lattice coupling produces cross-correlations.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. V.1; Eq. (4); SM Sec. III
- **Would settle it:** A derivation connecting Eq. (4) to the measured |F(Q, τ)|², with a predicted lineshape or temperature dependence compared with Fig. 4.

### E-05: Uncoupled limit forces γ = 1

**Claim (verbatim).** "In the uncoupled limit (g = 0), the subsystems fluctuate independently via classical thermodynamics, mathematically restricting the decay profile to the classical Brownian/Debye limit (γ = 1) [56]" (Sec. V.1, p. 9)

**Internal evidence.** Eq. (4) concerns cross-correlations at first order in g; at g = 0 it says the cross-correlation vanishes, not that each subsystem's own autocorrelation is exponential. The paper's next clause states that "independent parallel relaxation pathways yield a stretched-exponential line shape (γ < 1) [58]", that is, uncoupled processes need not give γ = 1, which contradicts the restriction.

**Literature.** Kubo's FDT [56] (record checked) does not prescribe a lineshape.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** At g = 0 the spin–lattice cross-correlation vanishes.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. V.1, p. 9
- **Would settle it:** A derivation of the autocorrelation lineshape at g = 0 for the model considered.

### E-06: Cipelletti–Bouchaud: γ ≈ 1.5 for stressed networks

**Check.** Cipelletti et al. report f(q, τ) ∼ exp[−(τ/τf)^μ] with μ ≈ 1.5 in restructuring gels [C-009], and Shpyrko et al. call 1.5 "a universal value" for jammed systems [C-005]. Two entries of the citation group are defective ([62] not found as cited; [63] carries the identifier of [49]). The paper's own ⟨γ⟩ ≈ 1.8 is above 1.5, which it does not comment on.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-009; C-005

### E-07: Consistency with time-resolved RIXS

**Claim (verbatim).** "This interpretation is consistent with previous time-resolved resonant inelastic X-ray scattering (RIXS) studies on Sr2 IrO4 , which revealed faster recovery timescales for (2D) in-plane correlations than (3D) long-range magnetic order [50]." (Sec. IV.C.1, p. 8)

**Internal evidence.** Not applicable beyond D-04.

**Literature.** Dean et al.: after photo-doping, "2D in-plane Néel correlations recover within a few picoseconds, whereas the three-dimensional (3D) long-range magnetic order restores on a fluence-dependent timescale of a few hundred picoseconds" [C-008]. The source reports what is attributed to it, but for non-equilibrium recovery on picosecond scales, not equilibrium fluctuations on 10–10³ s.

**Alternatives.** Not applicable.

**Standard practice.** A cited result should be applied within its regime.

**Strongest reading.** Faster dynamics of 2D than 3D correlations has been seen in a different, non-equilibrium regime.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-008
- **Would settle it:** Not needed beyond stating the regime difference.

### E-08: (3 2 4̄) shows one channel because of 3D correlation

**Claim (verbatim).** "Conversely, for the (3 2 4̄) reflection, the 3D correlation results in only one dynamical channel in the intermediate scattering function." (Sec. V.2, p. 9)

**Internal evidence.** The (3 2 4̄) ISFs were fitted with a single component by choice ("with a = 1", p. 8), at 200–220 K only; at 170–190 K they are static, and the reflection was not measured at 100 K where (1 2 0) shows two channels. Moreover, at 200–210 K most of the (3 2 4̄) correlation does not decay at all (D-07), so a second, static or very slow, component is present in the raw data.

**Literature.** None cited.

**Alternatives.** A different temperature regime; a second slow component removed by the normalization of g∞.

**Standard practice.** Compare reflections at the same temperatures, with the number of components chosen by fit statistics.

**Strongest reading.** Between 200 and 220 K, the decaying part of the (3 2 4̄) correlation is described by one compressed exponential.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.C.2, p. 8; SM Fig. 9(d–g)
- **Would settle it:** (3 2 4̄) XPCS at 100 K, with one- and two-component fits compared statistically.

### E-09: Slow jammed domain-wall rearrangements in the coupled network

**Claim (verbatim).** "The observed dynamics shows slow-jammed fluctuations possible originating from discrete domain-wall rearrangements within the coupled pseudospin-octahedral network, rather than the spatially homogeneous, continuous motion characteristic of independent fluctuations." (Sec. VI, p. 10)

**Internal evidence.** The magnetic speckle shows slow, compressed relaxation (D-01, D-05), which fits domain-wall rearrangements as in the cited literature. That the rearrangements occur "within the coupled pseudospin-octahedral network" is not tested: only magnetic reflections were measured by XPCS, no structural reflection's dynamics was measured, and no dynamical quantity is compared with a structural one.

**Literature.** Jammed AFM domain dynamics [C-005, C-010].

**Alternatives.** Purely magnetic domain-wall dynamics pinned by static defects, with no octahedral participation.

**Standard practice.** XPCS on a structural (charge) reflection under the same conditions, or a magnetic-field or strain test, would discriminate (P-8, P-10).

**Strongest reading.** The magnetic domain dynamics are slow and compressed, like jammed domain-wall motion seen in other antiferromagnets.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Sec. IV.C; C-010
- **Would settle it:** Simultaneous XPCS of a structural superlattice reflection (octahedral rotation) and a magnetic reflection at the same temperatures.

### E-10: SOC and local distortions as the mechanism

**Claim (verbatim).** "These findings suggest the role of spin-orbit coupling and local structural distortions as the possible mechanism orchestrating such heterogeneous magnetic dynamics." (Abstract; Sec. VI)

**Internal evidence.** No measurement links local structural distortions to the dynamics. The structural data are average-structure Rietveld results on a powder (A-05); no local-structure analysis is shown. The XPCS data concern magnetic reflections only; no dynamics are compared with a structural parameter, with strain, or across samples with different distortion. The theoretical framework makes no prediction for the data (E-04). The only link is co-occurrence: static magnetoelastic anomalies near TN (C-02, C-03) and heterogeneous magnetic dynamics at 100 and 200–220 K.

**Literature.** Zafar et al. report local distortions in Sr2IrO4 from total scattering with modelling [C-011], which this paper does not reproduce or connect to dynamics.

**Alternatives.** Static disorder or defects (the paper's own speculation, p. 4) or purely magnetic domain physics; neither is tested.

**Standard practice.** A mechanism claim, even hedged, needs a measurement whose outcome would differ without the mechanism (P-8); P-31.

**Strongest reading.** Static magnetoelastic coupling and heterogeneous, compressed magnetic dynamics are both present in Sr2IrO4; a causal link is a hypothesis.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Sec. II; Sec. IV.C; Sec. V; Fig. 3; Fig. 4; C-011
- **Would settle it:** A dynamics measurement that varies with the structural distortion, such as XPCS under uniaxial strain or on samples with different distortion, or XPCS of structural and magnetic reflections together.

## Group E summary

- Verdicts: 3 Supported, 3 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-09, E-10
- Registry changes made in this phase: none
