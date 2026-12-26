# Group B: XRMS determination of the structure

### B-01: Null at (0, 0.3, 5.5)

**Claim (verbatim).** "No magnetic intensity is observed at Q = (0, 0.3, 5.5), indicating that the Tb moments do not have components along the b or the c directions." (Sec. III, Fig. 1b)

**Internal evidence.** Fig. 1b is a flat angle scan at one azimuth. Magnetic Bragg intensity requires Q = G ± k. For the single k = (0.3,0,0.5) used in the paper, (0,0.3,5.5) is not such a position, whatever the moment direction. It is one only for the symmetry-equivalent arm (0,0.3,0.5), which exists if a second magnetic domain is in the beam. No data show that this reflection has intensity at any azimuth.

**Literature.** The GdCuAs2 paper uses the same test but first reports seeing (0,δ,5.5) with [1,1,0] in the scattering plane and losing it on rotating to [0,1,0] [C-002]. That step is what makes the null informative, and this paper neither shows nor states it.

**Alternatives.** No second domain in the illuminated spot, or a domain too weak to see, gives the same flat scan.

**Standard practice.** Show the reflection present and then extinguished as the azimuth turns, or an azimuth scan of an existing reflection (P-8).

**Strongest reading.** If a second domain is present and its peak is visible at another azimuth, the null shows its moments are normal to its own propagation vector within the basal plane. As shown, nothing follows. The wording is also confusing: the excluded lab direction b and the concluded direction b belong to different domains.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1b, Sec. III; C-002
- **Would settle it:** An azimuth scan of (0,0.3,5.5) or of (0.3,0,5.5) with the reference direction stated.
- **Summary:** An absent reflection says nothing about moment direction unless it is shown to exist in another geometry.

### B-02: Moments along b

**Claim (verbatim).** "the Tb moments are oriented perpendicular to the propagation vector (e.g., along the b direction for the (0.3, 0, 0.5) propagation vector)" (Sec. III)

**Internal evidence.** The XRMS argument does not carry this (B-01), and the XRMS L dependence gives the same ratios for m ∥ a and m ∥ b (my calculation, 05_methods). The four neutron intensities do discriminate. Using |F|²(1−(Q̂·m̂)²)f²/sin2θ with a = 3.88 Å, c = 9.87 Å, z = 0.239 [C-001] and one free scale, the rms fractional misfit is about 0.17 for m ∥ b, 0.39 for c and 0.56 for a (++ stacking).

**Literature.** GdCuAs2 is reported with the same direction [C-002].

**Alternatives.** Tilts toward c or a are weakly bounded: in the same calculation the misfit stays near 0.16 for a c-tilt up to about 30° and an a-tilt up to about 15°. Symmetry helps: the representations containing b (B-05) contain only b, so a single-representation order with a b component has no a or c part.

**Standard practice.** A stated refinement with moment direction free and a figure of merit is missing (P-10).

**Strongest reading.** The moment is predominantly along b; the four intensities alone do not exclude a sizeable tilt toward c.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f; C-001
- **Summary:** The neutron intensities favour m along b over a or c.

### B-03: (++−−) stacking

**Claim (verbatim).** "we find that the data are well described by the (+ + −−) stacking sequence" (Sec. III, Fig. 1f)

**Internal evidence.** Fig. 1f: experiment 3.6, 0.67, 2.65 at L = 3.5, 4.5, 5.5; Γ4-labelled model 3.4, 1.05, 2.85; other model 0.85, 2.15, 3.45. My calculation with z = 0.24 gives 3.6, 0.9, 2.5 for ++. For +− with m along a or b it gives about 1.0, 2.2, 0.4, with the maximum at L = 4.5. The plotted alternative (0.85, 2.15, 3.45) is therefore not reproduced at L = 5.5; it may use a different basis (the listed Γ2 contains a and c, B-05), which the paper does not give. The preference for ++−− does not depend on this.

**Alternatives.** The +− arrangement is rejected. Absorption and footprint corrections are not described; they vary smoothly with L and cannot produce the weak middle peak.

**Standard practice.** Only three reflections, no uncertainties (P-2, P-10); enough to choose between two discrete models.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1e, 1f
- **Summary:** The L dependence matches ++−− and clearly rejects +−−+.

### B-04: Six representations

**Check.** For a site on the mirror normal to b and little group of order four, the six degrees of freedom of two sites split as 1+2+1+2. Matches [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The decomposition follows from the site symmetry.

### B-05: Γ2 and Γ4 with m ∥ b

**Claim (verbatim).** "This reduces the possible solutions to Γ2 and Γ4, both corresponding to m ∥ b, but differing in their stacking along the c axis." (Sec. III; repeated in summary as Γ4)

**Internal evidence.** q = (0.3,0,0.5). The Tb site (1/4,1/4,z) lies on the mirror y = 1/4, which is in the little group. Under it an axial vector keeps m_b and reverses m_a and m_c. So m_b on the two sites gives two one-dimensional spaces and (m_a, m_c) gives two two-dimensional ones. Characters: the mirror has trace −2 on the six-dimensional representation, so representations even under it occur (6−2)/4 = 1 time and odd ones (6+2)/4 = 2 times. The representations listed with multiplicity 2 (Γ2, Γ4) therefore contain a and c, not b. m ∥ b belongs to Γ1 and Γ3, whatever the labelling convention.

**Literature.** The GdCuAs2 paper prints a table with b under Γ2 and Γ4 [C-002]; that table puts a in the once-occurring representations, which fits a propagation vector along b, not along a.

**Alternatives.** A different setting with q ∥ b would swap the roles, but the paper fixes q along a. An orthorhombic Pmmn cell keeps the mirror.

**Standard practice.** Basis vectors should be listed (P-9); none are.

**Strongest reading.** The physical model (m ∥ b, ++−−) is what the calculated intensities reproduce; only the representation labels are wrong. Once relabelled, the conclusions on direction and stacking (Sec. III, Figs. 1f, 2f) stand as written, hence Minor. The summary's 'Γ4 representation' must be corrected: Γ4 basis vectors would put the moments in the ac plane.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III, decomposition and q; C-002
- **Would settle it:** Publish the basis vectors used and relabel the representation.
- **Summary:** With the paper's own decomposition, m along b must be in the representations that occur once.

### B-06: XRMS alone establishes the structure

**Claim (verbatim).** "This magnetic structure is unambiguously established by XRMS" (Sec. III summary)

**Internal evidence.** The stacking is established (B-03). The direction is not: the null is uninformative as shown (B-01), the azimuth of Figs. 1a and 1c-f is not stated, and no azimuth scan is shown although the text mentions azimuthal analyses. My calculation of Fig. 1f ratios gives nearly identical values for m ∥ a and m ∥ b. Moments along c fit worse at every azimuth.

**Alternatives.** m ∥ a fits the XRMS L dependence as well as m ∥ b.

**Standard practice.** Azimuth dependence or polarization analysis (P-8).

**Strongest reading.** XRMS shows the k vector and the ++−− stacking; the choice of b needs the neutron data.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-01
- **Basis:** paper: Figs. 1b, 1f
- **Would settle it:** Azimuth scan of (0.3,0,5.5).
- **Summary:** XRMS fixes the stacking, not the moment direction.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-03
- Registry changes made in this phase: none
