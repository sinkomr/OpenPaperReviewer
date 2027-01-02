# Scrutiny, group C: Neutron diffraction and magnetic structure

### C-01: Propagation vector

**Claim (verbatim).** "our neutron diffraction experiments reveal that the bulk ground state adopts a q = (0, 0, 1/2 ) AFM structure" (Abstract, p. 1)

**Internal evidence.** Half-integer-l satellites present at 5 K and absent at 15 K, at several h, with a common temperature dependence.

**Literature.** Soh et al. [C-008], on other crystals, find q = (0, 0, 0.5 ± δ) with δ = 0.01 at 2 K and up to 0.04 near TN. The paper gives no fitted peak position or resolution, so a shift of that size is not excluded; at 4.4 K it is small.

**Alternatives.** λ/2 contamination or multiple scattering would not switch off at TN.

**Standard practice.** Quote the refined q with an uncertainty.

**Strongest reading.** The order at base temperature approximately doubles the c period.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c–e; C-008
- **Summary:** Satellites at half-integer l appear below TN and are absent at 15 K.


### C-02: The ↑↑↓↓ sequence

**Claim (verbatim).** "with an in-plane ↑↑↓↓ spin sequence." (Abstract, p. 1; Sec. III)

**Internal evidence.** The text says only that "the best agreement" selects the model. The methods say candidate magnetic space groups were generated down to the lowest symmetry and antiferromagnetic models tested in Jana2020 (Sec. IV.E), but no compared model, intensities, domain populations or fit statistics are shown.

**Calculation.** Let the two Eu layers in one chemical cell carry in-plane moments m0 and m1, reversed in the next cell. For Q = (h, k, l+½), F ∝ m0 + i(−1)^l m1 (times a common in-plane phase). Since m0 and m1 are real, |F⊥|² = |m0⊥|² + |m1⊥|², with no cross term: the two layers do not interfere. Averaging over three equally populated hexagonal domains, <|m⊥|²> = m²(1 − sin²α/2) for each layer, α the angle between Q and c, whatever the in-plane angle. So, with equal domain populations, every unpolarized intensity is 2m²(1 − sin²α/2) for ANY angle φ between m0 and m1: φ = 0 (↑↑↓↓), 180° (↑↓↓↑) or 90° (a helix). A numerical check over random Q, in-plane orientation and φ agrees to 10⁻¹⁵.

**Literature.** Soh et al. state the same degeneracy between a helix and period-doubled collinear order for EuCuAs [C-007]. With polarimetry on EuAgAs they report a helix with turn angle near 90° [C-008]; their crystals may differ, and that preprint shows no fit of a collinear period-4 model. Their EuCuAs work states that polarimetry also cannot separate the two when the domains are equally populated [C-007].

**Alternatives.** A 90° helix (also what the paper's own Heisenberg model gives for J2 = 0) and the other collinear sequence; nothing in the paper excludes either. A collinear in-plane order with unequal domains would give different intensities, and the reported preference for the a axis (C-04) could in principle reflect that; no domain analysis or helix comparison is reported, so this cannot be judged.

**Standard practice.** A measurement with unequal domain populations, prepared for example by cooling in an in-plane field, as in [C-007] (P-19).

**Strongest reading.** In-plane moments with a period of about 2c (C-01, C-03). Which period-4 order it is, the data shown do not say.

The severity is Critical because the sequence itself does not stand in a narrower form: the narrower statement drops the sequence.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. II; C-007, C-008
- **Would settle it:** Neutron or resonant X-ray diffraction on a sample with unequal or single domains (for example cooled in an in-plane field or under uniaxial strain), with the domain populations fitted; polarization analysis helps but does not by itself separate equal domains.
- **Summary:** With equal hexagonal domains, unpolarized intensities at q = (0,0,1/2) do not depend on the angle between the two Eu layers.


### C-03: Moments not along c

**Claim (verbatim).** "The observation of strong magnetic intensity at these positions therefore rules out moments aligned along the c-axis." (Sec. II, p. 4)

**Check.** Magnetic neutron scattering sees only M⊥Q; peaks at (0, 0, l+½) require an in-plane component. This excludes moments purely along c, not a small c component.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2d
- **Summary:** Moments along Q give no magnetic intensity, so (0,0,l+1/2) peaks require in-plane components.


### C-04: Moment along a

**Claim (verbatim).** "The best agreement with the observed intensities is obtained for a model in which the Eu moments align along the crystallographic a-axis." (Sec. II, p. 4)

**Internal evidence.** No refinement table, R factor or comparison with other in-plane directions.

**Calculation.** The three-domain average in C-02 removes all dependence on the in-plane azimuth: a ∥ [100] and ∥ [120] give the same intensities. A preference can arise only from unequal domains, where azimuth and populations are correlated, or from noise and absorption-model error (Eu absorbs strongly).

**Literature.** The equal-domain degeneracy is as in [C-007].

**Alternatives.** Any in-plane direction.

**Strongest reading.** Moments lie in or near the ab plane.

**Severity.** Minor: the conclusion (Sec. III) states only an "in-plane" arrangement and names no axis, so dropping the axis leaves it as written.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II; C-007
- **Would settle it:** A single-domain or unequal-domain measurement with the domain populations fitted.
- **Summary:** With equal hexagonal domains the in-plane direction cannot be seen in unpolarized intensities.


### C-05: Ordered moment

**Claim (verbatim).** "The refined ordered moment is consistent with the expected value for Eu2+ ." (Sec. II, p. 4)

**Internal evidence.** No value, uncertainty or refinement table appears in the text or supplement.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II
- **Would settle it:** Give the moment with its uncertainty, refinement statistics and the absorption model.
- **Summary:** The refined moment is not reported anywhere in the paper.


### C-06: Continuous onset

**Claim (verbatim).** "The temperature evolution of the magnetic scattering (Fig. 2(d, e)) shows a continuous onset of intensity below TN ≈ 12 K." (Sec. II, p. 4)

**Check.** Fig. 2e shows four reflections rising continuously below 11.8(3) K, scatter consistent with error bars.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2e
- **Summary:** Four reflections rise continuously below 11.8 K with scatter in keeping with their error bars.


### C-07: Critical exponent

**Claim (verbatim).** "A power-law fit yields a critical exponent β ≈ 0.35, consistent with a second-order phase transition in a three-dimensional magnetic system." (Sec. II, p. 4)

**Internal evidence.** The data start at 5 K, that is reduced temperature 1 − T/TN up to 0.58; the fit window and its effect on β are not given, and few points lie close to TN. β(1) quotes a 0.01 uncertainty that does not include this.

**Literature.** Power laws with universal exponents are asymptotic, close to TN [C-012].

**Strongest reading.** An effective exponent of about 0.35 over 5–12 K; the continuity of the transition is supported by C-06.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e; C-012
- **Would settle it:** Fit with denser points near TN over a stated narrow reduced-temperature window and show the window dependence.
- **Summary:** The exponent is an effective one fitted far outside the critical region.


### C-08: Single magnetic phase

**Claim (verbatim).** "The identical temperature evolution across multiple reflections confirms that they originate from a single magnetic phase and establishes the bulk nature of the transition." (Sec. II, p. 4)

**Internal evidence.** Fig. 2a: χ[120] falls from 2.14 at 12 K to 1.72 at 10 K, jumps back to about 2.05–2.18 by 9 K and splits between ZFC and FC. This is a second magnetic change, which the text never mentions.

**Literature.** Soh et al. report a second transition near 8 K [C-008]; Kowalczyk et al. report further anomalies and several field-induced transitions [C-009].

**Alternatives.** A change in the angle between layers, or of domain or canting state, would leave the intensities of Fig. 2e nearly unchanged (C-02), so the neutron data cannot exclude it. An impurity phase is another possibility.

**Strongest reading.** A bulk transition at about 12 K with one propagation vector within resolution. It does not establish that nothing else happens below it.

**Severity.** Minor: the authors can reply that the four reflections evolve smoothly through 10 K (Fig. 2e; Sec. II, p. 4). That keeps the conclusions of Sec. III (q, in-plane moments, onset) as written; what is missing is a caveat about the 10 K feature. The sequence itself is counted under C-02.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; paper: Fig. 2e; C-008, C-009
- **Would settle it:** Neutron or resonant X-ray data around 10 K on an unequal-domain sample, specific heat on the same crystal, and an explanation of the χ[120] anomaly.
- **Summary:** Bulk order is shown, but a second anomaly near 10 K in the paper's own susceptibility is not addressed.


## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-02, C-04
- Registry changes made in this phase: none
