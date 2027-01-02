# Phase 3: Group E (Interpretation, framing and availability)

### E-01: Distinguishable Kondo and Weyl-like contributions

**Claim (verbatim).** "Here we show that the kagome metal Yby Co3 Ge3 – x Snx retains distinguishable Kondo and Weyl-like magnetoresistance contributions below the onset of Kondo coherence." (Abstract)

**Internal evidence.** Established: negative longitudinal MR at 0.44 K that one j = 1/2 curve cannot describe. Not established: that the excess is a separate channel (a second Kondo scale fits as well, C-02) or that it involves Weyl fermions (E-02).

**Literature.** The accepted evidence for the anomaly includes dependence on the angle between B and I [C-001, C-002].

**Alternatives.** Distribution or second scale of Kondo temperatures; suppression of spin-fluctuation scattering; anisotropy between the c and ab field directions.

**Standard practice.** Angle rotation, a non-4f control and free exponent (P-4, P-11, P-13) are absent.

**Strongest reading.** The longitudinal MR of Yb0.48 and Yb0.37 has a high-field part not captured by a single-scale Kondo form, persisting to 0.44 K.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Fig. 3; C-001; C-002
- **Would settle it:** ρ(B, θ) with θ between B and I, on these crystals and on the Y analogue.
- **Summary:** A fit residual beyond one Kondo curve is shown; nothing measured identifies it as Weyl transport.

### E-02: Consistent with a chiral anomaly

**Claim (verbatim).** "longitudinal-field measurements resolve an additional negative contribution down to 0.44 K and unsaturated up to 32 T, consistent with a chiral anomaly." (Abstract; §3.4; §4)

**Internal evidence.** "Consistent with" rests on the sign and on a B² form (C-02). The only other configuration is B ⊥ c with I ∥ c, which changes the field–crystal direction together with the field–current angle, so it cannot isolate E·B. The channel in Yb0.37 weakens about five-fold in coefficient ((338/149)² = 5.1) between 0.44 and 2.7 K, the range where its resistance maximum sits; a conventional anomaly from Co-derived carriers away from the 4f states would not be expected to depend so strongly on temperature there.

**Literature.** Semiclassical theory gives a B² positive magnetoconductance with strong angular anisotropy [C-001]; the YbPtBi study that the paper cites showed cos²θ dependence [C-002]. Field-created Weyl nodes can give non-quadratic forms, up to B^5/2 [C-004], so the exponent alone does not exclude them.

**Alternatives.** Listed in E-01.

**Order of magnitude.** The compound is centrosymmetric and paramagnetic, so Weyl nodes must be field-made. g µB B at 32 T with g ≈ 2 is 3.7 meV, against the stated ~50 meV gap (D-04). A large exchange splitting could change this; none is estimated.

**Strongest reading.** The sign does not contradict an anomaly contribution.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, §3.5; C-001; C-002; C-004
- **Would settle it:** Angle rotation with the excess following cos²θ.
- **Summary:** No angle dependence, no non-4f control, no Weyl node located, and the extra term is not shown to be quadratic at base temperature.

### E-03: Predominantly distinct electronic origins

**Claim (verbatim).** "Together, these findings support predominantly distinct electronic contributions despite hybridization." (Abstract; §4)

**Internal evidence.** The decomposition assumes two channels in parallel and then reads separability as evidence of distinct origin. The extra term changes with Yb filling and temperature along with the Kondo state. Fig. 4f draws a Co Weyl node that no calculation or spectrum in the paper locates; Fig. 4c Dirac points lie near −1.2 eV.

**Alternatives.** Both parts from the same hybridized carriers scattering from Yb moments.

**Strongest reading.** Calculations show that Co-derived dispersive bands and Yb 4f states coexist (subject to D-05).

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: §3.4, Fig. 3, Fig. 4f
- **Would settle it:** An anomaly signature shown to be independent of the Yb sublattice (for example present in the Y analogue).
- **Summary:** Fitting two terms does not show two electron populations, and no Weyl node is found in any calculation or spectrum.

### E-04: Survives coherence, unlike YbPtBi

**Claim (verbatim).** "Unlike the chiral-anomaly signal in YbPtBi17 , this additional response remains accessible far below the coherence onset, indicating the Kondo lattice is not inhibiting the Weyl transport signature." (§2, p. 3)

**Internal evidence.** The excess persists to 0.44 K (C-01), but its identity is open (E-02).

**Literature.** YbPtBi: anomaly established by angle dependence at 25–170 K and negligible at low T [C-002]; the description of that work is accurate.

**Alternatives.** As in E-01.

**Strongest reading.** Some excess negative MR persists below the coherence maximum.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Fig. 3; C-002
- **Would settle it:** As E-02.
- **Summary:** The comparison presumes the response is a Weyl signature, which is not established.

### E-05: Route to combined functionality

**Claim (verbatim).** "Their simultaneous accessibility without external Fermi-level tuning suggests a route towards combining correlated and topological conduction functionality within a single material." (Abstract)

**Internal evidence.** Worded as "suggests", but it has no support beyond E-01 and E-03.

**Strongest reading.** Yb kagome metals are a candidate platform to study.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: Abstract, §4
- **Would settle it:** As E-02.
- **Summary:** The implication needs a topological conduction channel, which has not been demonstrated.

### E-06: Description of cited Ce3Bi4Pd3 work

**Check.** The source says the chiral anomaly cannot be resolved in the Kondo-coherent regime and reports the spontaneous Hall effect there [C-008].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-008
- **Summary:** The source states both points.

### E-07: Data and code openly available

**Claim (verbatim).** "The data supporting the findings of this study are openly available in 4TU.ResearchData at https://doi.org/10.4121/8807a9d6-8e8d-4484-8e0d-6cd972e61e0e" (Data availability, p. 12)

**Check.** `https://doi.org/api/handles/10.4121/8807a9d6-8e8d-4484-8e0d-6cd972e61e0e` returned responseCode 100 (handle not found) and doi.org HTTP 404; the code DOI (10.4121/4ca95cec-f0b2-41e5-81af-3f6b462cd3de) behaved the same. A registered DOI queried in the same way resolved. A reserved, not yet published deposit would look like this.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Data availability
- **Would settle it:** Publishing the deposits.
- **Summary:** Neither the data DOI nor the code DOI was registered on 2027-01-02.

## Group E summary

- Verdicts: 1 Supported, 0 Partially Supported, 5 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
