# Group E: Slow superlattice decay and its interpretation

### E-01: Decay over tens of ps does not follow the lattice shape

**Check.** Fig. 2a,b (XFEL): Δq rises 3-15 ps then partly recovers (-1.1e-3 → -0.73e-3 at 50 ps); the superlattice ΔI/I is flat at ≈ -0.07 to -0.08 between 1 and 10 ps, then falls to ≈ -0.16 at 50 ps. The shapes differ as stated. The two quantities were measured at the same stated fluence in the same experiment.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Superlattice keeps falling after the strain has peaked; shapes differ.

### E-02: Maximum suppression at ~1 ns, then slow recovery

**Check.** Fig. 2e and SI Fig. 5b (SR): ΔI/I ≈ -0.6 to -0.65 from ~0.5 to ~1 ns (noise ±0.05, scatter of the SR points ≈ 0.03-0.05), recovering to ≈ -0.25 at 100 ns. The "maximum" is a broad plateau between ~0.4 and 1 ns, consistent with "~1 ns" within the 100-ps IRF. XFEL ΔI/I at 50 ps is ≈ -0.16 and SR at 0.1-0.2 ns is ≈ -0.3: continuous.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Suppression builds over ~0.5 ns and recovers over tens of ns.

### E-03: Lattice and charge order evolve on different timescales, uncorrelated

**Claim (verbatim).** "Together, these observations show that the charge-order and lattice responses evolve on fundamentally different timescales that are not correlated with one another." (p. 15)

**Internal evidence.** Between 5 and 50 ps the two shapes differ (E-01). Beyond that the SR data show something else: Δq is at ≈ -1.3 to -1.15e-3 Å^-1 from ~0.2 to 1 ns, while ΔI/I reaches its maximum suppression (≈ -0.6) over 0.4-1 ns; both then recover over 10-100 ns (Δq by ≈ 75%, ΔI/I by ≈ 55-60% between 1 and 100 ns; Figs. 2d,e, SI Fig. 5b,c). The slow recoveries follow similar timescales and their maxima fall within a factor of ~5 of each other. "Not correlated" is not what the long-time curves show; no correlation analysis is made. The lattice distortion's own rise appears on two scales (15 ps in the XFEL data, ≲ 0.2 ns in the SR data; B-05).

**Literature.** None needed.

**Alternatives.** A common cause (heating) drives both the c-axis expansion and the melting of the superlattice (see E-04).

**Standard practice.** State the quantity used for correlation; plot both on one time axis, scaled.

**Strongest reading.** In the 5-50 ps window the superlattice decay does not follow the strain's shape. On the 0.2-100 ns window the two quantities are both large and recover together, so a lack of correlation is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a-e, SI Fig. 5b,c
- **Would settle it:** Δq and ΔI/I overlaid on one time axis, scaled to their maxima, over 10 ps-100 ns.
- **Summary:** Different shapes at 5-50 ps; maxima and recoveries from 0.2 ns to 100 ns are of similar scale.

### E-04: Charge-order melting continues independently of the lattice

**Claim (verbatim).** "Thus, charge-order melting continues independently on a longer intrinsic timescale, well beyond the point at which the lattice distortion has already reached its maximum." (p. 22; Abstract "continues to independently decay")

**Internal evidence.** The observation that ΔI/I keeps falling to ~1 ns (E-02) is shown. "Independently" and "intrinsic" are inferences from the timing alone (B-05, E-03). Two things speak against excluding a heating origin, and neither is addressed. (1) Energy density: the pump delivers 3.7 mJ cm^-2 to a film of ~100 nm (absorbed fraction and penetration depth not given). If 30-70% is absorbed, the energy density is ≈ 110-260 J cm^-3. From the paper's cell (a = 3.44 Å, c = 25.11 Å, three formula units of seven atoms, 8.2e22 atoms cm^-3), the Dulong-Petit heat capacity is ≈ 3.4 J cm^-3 K^-1, which gives ΔT ≈ 30-80 K (a lower bound, since the real room-temperature heat capacity of an oxide is smaller). (2) The static superlattice intensity (SI Fig. 2b) falls from ≈ 13.5 (units of 10^3) at 300 K to ≈ 4.7 at ≈ 355 ± 10 K, i.e. ΔI/I = -0.65 corresponds to a rise of ≈ 55 ± 10 K above room temperature, which is inside the estimated range. The c-axis strain of +0.05% would, for a typical oxide expansion coefficient of order 1e-5 K^-1 (my assumption, not from the paper), correspond to a similar ΔT. Ref. [25] reports that the static SHG changes only slightly between 300 and 400 K [C-002]: heating by ~55 K lowers the superlattice by 65% while the SHG hardly changes, the same pattern the paper reads as charge hopping (E-05). The ~1-ns timescale then reflects how fast absorbed energy reaches the lattice and the charge-order degree of freedom, i.e. a lattice (phonon-bath) process, not independence from it. A thermal reading must also explain why the suppression takes ~1 ns to develop; whether energy reaches the charge-order degree of freedom that slowly is not known from the paper (my judgement, no source opened). The paper measures neither the film temperature nor the fluence dependence of the 1-ns amplitude, nor the response from a lower base temperature (the static intensity is flat below ~140 K). The strain wave is a long-wavelength acoustic deformation, not the whole lattice; the paper's "lattice" conclusion (p. 23) extends from it to all lattice processes.

**Literature.** Ref. [25] (static SHG and superlattice behaviour) [C-002]; ref. [8] shows electron-driven polarization change faster than strain also in a conventional ferroelectric [C-003].

**Alternatives.** Thermal melting after electron-phonon and spin-lattice thermalization; an electronic relaxation (charge hopping) on ~1 ns; slow loss of inter-layer correlation by thermal fluctuations; none is excluded.

**Standard practice.** Estimate the temperature rise, compare with the static curve, and test fluence scaling and base-temperature dependence (P-23, P-7).

**Strongest reading.** The superlattice intensity continues to fall for ~1 ns after the c-axis strain wave has crossed the film, in a way that does not follow the strain's shape (E-01). Whether that is independent of lattice heating is not shown, and an order-of-magnitude estimate from the paper's own numbers says heating of ~55 K could account for the whole suppression.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-05
- **Basis:** paper: Fig. 2e, SI Fig. 2b, SI Fig. 6, p. 12; C-002
- **Would settle it:** the 1-ns ΔI/I against absorbed fluence, and the same measurement from a 100-140 K base temperature (where the static intensity is flat), plus a measured pump absorptance and a heat-flow model.
- **Summary:** The slow decay is real; a ~55 K temperature rise would produce it, and the paper tests neither.

### E-05: The slow decay is inter-layer randomization, consistent with charge hopping

**Claim (verbatim).** "This continued decay must therefore involve a degree of freedom to which in-plane SHG is insensitive: the progressive randomization, from one W layer to the next, of which sheet is Fe3+-rich, consistent with polaron-like charge hopping between the two sheets of each W layer." (p. 21; Abstract "suggesting charge hopping...")

**Internal evidence.** The step "must therefore" rests on the SHG plateau from ~1 to 50 ps (Fig. 2c) against a superlattice that falls from -0.07 to -0.16 (Fig. 2b). SHG was not measured after 50 ps, where most of the superlattice suppression occurs (-0.16 at 50 ps vs -0.6 at 1 ns), so "SHG insensitive" is unobserved over the range where the claim applies. The paper itself says that the superlattice intensity "alone cannot distinguish a disordered arrangement from a genuinely homogeneous Fe2.5+ state" (p. 22) and leaves the test to later work. Ref. [25] shows that in equilibrium, loss of c-axis correlation does lower the SHG (SHG "similar to" the c-axis correlation length Γ) [C-002]; for the equilibrium analogue the paper cites (E-06) this is the opposite of an SHG-insensitive process, so the premise of the argument (that SHG is insensitive to inter-layer decorrelation) conflicts with the source it relies on (C-04). The word "suggesting" in the abstract is hedged; "must therefore" in the text is not.

**Literature.** Ref. [25] as above [C-002].

**Alternatives.** Heating (E-04); loss of the displacement part of the structure factor (u-dependent) with no change of valence order; changes of SHG offset by compensating effects; short-range disorder; a homogeneous Fe2.5+ state; polaron formation.

**Standard practice.** Diffuse scattering or resonant diffraction to follow the lost intensity (suggested by the paper), and SHG over the full ns window.

**Strongest reading.** From ~10 to 50 ps the superlattice falls while in-plane SHG stays flat, so the later loss involves something SHG does not follow within 50 ps. Inter-layer randomization by charge hopping is one hypothesis among several and the cited static work argues against the SHG-insensitivity it needs.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-04, E-04
- **Basis:** paper: Fig. 2b,c, p. 21-22; C-002
- **Would settle it:** time-resolved SHG out to 1 ns on the same film, and femtosecond diffuse X-ray scattering or Fe K-edge resonant diffraction.
- **Summary:** SHG is not measured where the decay happens, and the cited static work ties SHG to inter-layer correlation.

### E-06: Equilibrium analogue of c-axis decorrelation

**Check.** Ref. [25] (full text): above ~400 K the superlattice profiles become rod-like along c while in-plane order persists and the SHG falls, explained as cancellation between randomly oriented W-layers [C-002]. The paper's statement matches. The analogue is an equilibrium thermal state, so it supports the thermal alternative as much as the hopping reading (E-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The static neutron result is as described.

## Group E summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate (E-01 S, E-02 S, E-03 P, E-04 P, E-05 P, E-06 S)
- Claims that other groups depend on: E-04, E-05 (F-04, F-05)
- Registry changes made in this phase: none
