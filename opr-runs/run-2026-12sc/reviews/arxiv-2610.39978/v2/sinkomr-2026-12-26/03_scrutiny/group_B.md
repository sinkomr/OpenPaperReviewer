# Phase 3: Group B, transport anisotropy

### B-01: anisotropic response confined to the doped region

**Check.** Fig. 2a,b show ρ⊥ near zero outside the doped Mott region and of order 1 kΩ (colour saturated) inside; ED 7b and ED 8b show the same in two other devices. A faint signal of constant sign outside the saturated area is consistent with the contact misalignment the paper describes. This is an observation of a transverse voltage, not of its origin.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The maps show it in three devices.

### B-02: sign of ρ⊥ reverses between the two configurations

**Check.** ED 3a–c show opposite signs for the two configurations over the strong-signal region. What this sign reversal can discriminate is judged under B-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in ED 3.

### B-03: magnitude under rotation

**Claim (verbatim).** "moreover, the magnitude of 𝜌⊥ remains nearly unchanged under the rotation." (Methods, p. 9)

**Internal evidence.** ED 3c, at ν = 0.915, is the only quantitative comparison. Configuration a peaks at +6.0 kΩ (E ≈ 30 mV/nm) and configuration b at −10.6 kΩ (E ≈ 32 mV/nm), a ratio of 1.8. At E ≈ 50–60 mV/nm the values are about −0.7 and +0.35 kΩ, a ratio of 2 the other way (read ±0.2 kΩ). The two curves are not equal in size in either range.

**Literature.** No literature is needed; the comparison is between two curves in the paper.

**Alternatives.** The difference could come from different contacts, from nonlinearity (the 30 mV/nm peak lies in the region where dV/dI changes strongly at a few nA, ED 6a) or from non-uniform current flow. The paper tests none of these.

**Standard practice.** A quantitative statement of equality would give the ratio and its scatter (P-9, P-11).

**Strongest reading.** The two configurations give transverse signals of opposite sign and the same order of magnitude, differing by up to a factor of about two. The ED 3 caption says only "comparable magnitude", which the curves bear out; with that wording no conclusion changes. What the difference means for the inhomogeneity test is weighed under B-04.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: ED Fig. 3c
- **Would settle it:** A table or overlay of |ρ⊥| for both configurations taken at a current shown to be in the linear regime.
- **Summary:** ED 3c shows magnitudes differing by about a factor of two, not nearly unchanged.

### B-04: the 90° test as evidence against inhomogeneity

**Claim (verbatim).** "The result verifies equation (1) expected for a stripe phase, but is inconsistent with the origin from electronic inhomogeneities, in which no correlation between the sign and magnitude of 𝜌⊥ is expected under a 90-degree rotation." (Methods, p. 9)

**Internal evidence.** The paper argues that inhomogeneity would give no correlation between the two configurations. The insets of ED 3 show a: current end to end, voltage across the third contact pair; b: current across that pair, voltage from the second top contact to the right end.

**Literature.** By Büttiker reciprocity, exchanging the current and voltage pairs of a linear conductor leaves the four-terminal resistance unchanged at reversed field, whatever its internal structure [C-001, Eq. (10)]. So configuration b as drawn equals a measurement with current from the second top contact to the right end and voltage across the third pair. That differs from configuration a only in where the current enters the channel, so the two are nearly, not exactly, reciprocal. The relative sign follows from lead polarity and axis convention. Inhomogeneity-induced transverse resistance is documented [C-002].

**Alternatives.** A homogeneous stripe metal, misaligned probes and a disordered conductor whose current paths near the probes depend little on the injection contact would all give correlated values. The authors could answer that the two pairs are not exact partners, and the 1.8 ratio of B-03 shows that something differs. But a difference due to the injection point would itself mean non-uniform current flow. The 30 mV/nm peaks also lie in the non-ohmic regime (ED 6a), where reciprocity need not hold exactly.

**Standard practice.** A test that can separate a uniform tensor from current-path effects compares several independent contact pairs along the bar, or uses a square or sunflower geometry and fits the angular dependence (P-11, P-12). Fig. 2a,b compare two pairs and find that they differ in sign and size.

**Strongest reading.** ED 3 shows the sign relation that near-reciprocal measurements are expected to show in linear transport. It does little to test whether the transverse signal comes from a uniform anisotropy.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 3 insets and Methods; C-001
- **Would settle it:** Angle-resolved transport (square or circular contact geometry), or agreement of ρ⊥/ρ∥ between several contact pairs.
- **Summary:** The two configurations are nearly reciprocal, so correlated values are expected from many inhomogeneous conductors too; "no correlation expected" does not hold.

### B-05: two-terminal anisotropy only on line cut 1

**Check.** ED 4c shows peaks of about 85 and 52 kΩ for the two paths at ν = 0.937, while ED 4e,f overlap at ν = 0.175 and 0.2. The subtraction assumes gate-independent contact resistance, which the caption states. Above about 42 mV/nm the order of the two paths reverses.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The curves in ED 4 show the stated difference.

### B-06: two-terminal control against inhomogeneity

**Claim (verbatim).** "The result further verifies the emergence of stripe phases in a doped Mott insulator rather than electronic inhomogeneities." (Methods)

**Internal evidence.** ED 4 compares ν = 0.937 with ν = 0.175 and 0.2, where ρ∥ depends strongly on E yet the two paths agree, up to 600 kΩ. That is a useful control against a gross geometric asymmetry of the device.

**Literature.** Transverse resistance from non-uniform current paths has been reported in films near a transition, with sign and size varying with temperature [C-002]; it does not have to appear wherever resistance depends strongly on a parameter.

**Alternatives.** Disorder matters most near a phase boundary or in a state with domains, and its length scale and strength can differ between ν ≈ 0.2 and ν ≈ 0.94. The control does not sample the latter. Anisotropy from pinned domains of another order (for example antiferromagnetic, C-07) would also pass it.

**Standard practice.** The caption states that local resistance variations would create anisotropy for all line cuts; this is asserted, not shown (P-4, P-12). The paper also points to the joint temperature dependence of ρ∥, ρ⊥/ρ∥ and ρ_H, which a static geometric artefact would not easily give.

**Strongest reading.** The anisotropy is not a fixed property of the device geometry. The joint temperature dependence argues that it reflects an electronic change. Uniform stripes are not thereby established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 4 and Methods; C-002
- **Would settle it:** Several independent contact pairs or a second geometry measured through T_S at the same gate point.
- **Summary:** The control excludes a geometric asymmetry, not electronic inhomogeneity specific to the doped Mott region.

### B-07: thermal cycling

**Claim (verbatim).** "The results are insensitive to thermal cycling." (p. 4)

**Internal evidence.** No data from a second cooldown are shown anywhere in the paper.

**Literature.** No citation is offered.

**Alternatives.** Not applicable: nothing is shown to interpret.

**Standard practice.** Showing one repeated map or trace would be normal.

**Strongest reading.** The authors report reproducibility on cycling without showing it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4; no figure
- **Would settle it:** Overlay of ρ⊥ maps from two cooldowns.
- **Summary:** Asserted with no data.

### B-08: strain sets the stripe direction

**Claim (verbatim).** "The local stripe direction is likely oriented by the local unintentional strain in the device channel50" (p. 4)

**Internal evidence.** The support offered is the unshown thermal-cycling result and the spatial variation seen between electrode pairs. No strain is measured.

**Literature.** Ref. 50 is a theory of nematicity under strain in twisted bilayer graphene; it shows that strain couples strongly to rotational order in a moiré lattice [C-009].

**Alternatives.** Charge disorder, contact-induced potential or twist-angle variation could equally fix a local direction.

**Standard practice.** A strain map or deliberately applied strain would be needed to show it.

**Strongest reading.** Strain is a plausible pinning field. The paper words it as likely.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-07
- **Basis:** paper: p. 4; C-009
- **Would settle it:** Response of ρ⊥ to applied strain.
- **Summary:** Plausible but no measurement in the paper bears on it.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
