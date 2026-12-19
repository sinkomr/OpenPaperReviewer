# Group D: Mechanism (photoelastic and Raman argument)

### D-01: Index change is proportional to εxx + εyy

**Check.** Recomputed: Δλ+ + Δλ− = ΔB11 + ΔB22 (the square-root term cancels in the sum), so Δn+ + Δn− = −(n0³/2)(ΔB11 + ΔB22); with Eqs. (10)–(11), ΔB11 + ΔB22 = (p11 + p12)(εxx + εyy), giving Eq. (12), Δn_eff = −(n0³/4)(p11 + p12)(εxx + εyy). The algebra is correct given its assumptions: unpolarized light averaging the two principal indices, εzz = 0, first order. A shear term enters ΔB12, which drops out of the average at first order. The model gives the sum only for unpolarized light with no polarization selection; the objective and condenser are not stated to be polarization-free.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The derivation of Eq. (12) is algebraically correct under the stated assumptions.

### D-02: εzz ≈ 0 for a straight edge dislocation along c

**Check.** Plane strain for an infinite straight edge dislocation gives εzz = 0 (standard continuum elasticity; Ref. 36 is a textbook, not opened). Ref. 37's abstract (C-009) does not address it. Near the surface, relaxation matters within about the distance to the surface; with a 43 µm integration depth the effect is small, and the paper states the neglect.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A standard plane-strain result; the cited article's abstract does not address it.

### D-03: Raman rule in the Kokubo papers

**Claim (verbatim).** "Specifically, rotating the direction from the minimum of the low-wavenumber shift to the maximum of the high-wavenumber shift of the Raman E2H peak by 90° counterclockwise gives the corresponding Burgers-vector direction." (p. 8)

**Internal evidence.** Citation only.

**Literature.** The abstracts of Refs. 32, 34, 35 (C-004, C-005, C-006) report pairs of higher and lower wavenumber regions around GaN dislocations, tied to compressive and tensile strain, from which the edge component of b is specified. None gives the sense of rotation or the viewing side; Ref. 33's record (C-003) has a title only. The paper's sources are not reachable in full.

**Alternatives.** Not applicable: the question is what the sources say.

**Standard practice.** Cite the figure or equation of the source that gives the rotation sense.

**Strongest reading.** The existence of a dipole whose orientation specifies b is supported; the rotation sense could not be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-005, C-006
- **Would settle it:** the full text of Refs. 33 and 35 (the figure that shows the shift map with its b arrow).
- **Summary:** Abstracts support a Raman dipole that specifies b; the counterclockwise rule could not be checked.

### D-04: Agreement suggests a common strain component

**Claim (verbatim).** "This agreement suggests that phase-contrast microscopy and Raman spectroscopy may reflect a common strain component around the dislocation." (pp. 8–9)

**Internal evidence.** The agreement is of the rule (dipole axis normal to b, and a rotation sense). Any scalar field odd across the slip plane of an edge dislocation has this symmetry. For an isotropic edge dislocation with b along x, σxx ∝ sin θ (2 + cos 2θ)/r and σyy ∝ sin θ cos 2θ/r are both odd about the slip plane, as is the trace ∝ sin θ/r, so εxx alone is a dipole with its boundary along b. Orientation and polarity cannot pick out the sum; only the lobe shape could, and it is not compared.

**Sign check (conditional calculation).** The Ref. 34 abstract (C-005) says the higher and lower wavenumber regions "corresponded to the compressive and tensile strains" (in that order). With b from minimum to maximum in both techniques, a common polarity needs dark on the tensile side. Eq. (12) with p11 + p12 = +0.039 (Supplement; C-007 values unverified) gives Δn > 0 under compression, and in a positive-phase-contrast objective a higher index is normally dark (general knowledge, not opened): the opposite polarity. This reverses if p11 + p12 is negative, if absorption contributes, if the Raman rule is read from the other side, or through the defocused 3-D imaging response. The paper says the sign cannot be evaluated.

**Alternatives.** Absorption (named by the paper, p. 10); εxx or εyy alone.

**Strongest reading.** The two dipoles share the symmetry a dilatation-like field gives; the polarity comparison that would test the common component has not been made.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 8–10; C-005, C-007
- **Would settle it:** the polarity of a dislocation of known b compared with its Raman map, and the sign of p11 + p12.
- **Summary:** Same dipole symmetry; this does not discriminate εxx + εyy from εxx or εyy, and the polarity comparison is not made.

### D-05: Phase contrast primarily reflects εxx + εyy

**Claim (verbatim).** "Analysis based on the photoelastic effect further suggests that the phase contrast primarily reflects the sum of the two in-plane normal strain components, εxx + εyy, around the dislocation." (Abstract)

**Internal evidence.** Eq. (12) holds for unpolarized phase-only contrast (D-01). The data supporting it are the dipole symmetry (D-04) only; no contrast profile or magnitude is compared with a calculated one, although the Supplement computes a smoothed index map. The calculation uses a 2-D lateral Gaussian PSF with σ = 0.17 µm (170 nm). The observed minimum-to-maximum separation in Fig. 2(b), type i, is 1.3 ± 0.3 µm, about eight times σ, and the images are defocused with a 43 µm depth range, so the model is not the imaging process. The raw contrast is not reported, so the estimated phase (D-06) cannot be compared with it.

**Literature.** Ref. 24 (C-002) attributed detection to in-plane shear stress, from the invisibility of TSDs; the paper does not say why it now favours εxx + εyy. Both are consistent with TSD invisibility, because a screw dislocation has no in-plane dilatation and no in-plane shear.

**Alternatives.** Absorption (stated by the paper as open), εxx or εyy alone, dependence on polarization of the objective, other contributions such as decorating point defects.

**Standard practice.** P-27: compare sign, magnitude and profile.

**Strongest reading.** The photoelastic dilatation term is a candidate that has the observed symmetry and a weak-phase magnitude (D-06); "primarily" is not established. The paper hedges the claim ("suggests") and lists the absorption and sign limits.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 9–10, Supp. p. 17; C-002, C-005
- **Would settle it:** the measured polarity, unadjusted contrast and profile compared with the model profile including defocus, for a dislocation of known b and polarization-resolved images.
- **Summary:** A dilatation term has the observed symmetry; "primarily" and the choice of the sum are not tested, as the paper partly says.

### D-06: Strain-induced phase modulation is much smaller than 1 rad

**Claim (verbatim).** "an order-of-magnitude estimate using reported theoretical photoelastic coefficients indicates that the resulting strain-induced phase modulation is much smaller than 1 rad under the present optical conditions" (p. 10)

**Internal evidence.** Supplement (p. 17): |Δn_eff|max ≈ 1.1 × 10⁻⁵, φmax = 2π/λ · Δn l ≈ 7.6 × 10⁻³ rad with l = 43 µm, λ = 405 nm. Recomputed: φ = (2π/0.405 µm)(1.1 × 10⁻⁵)(43 µm) = 7.3 × 10⁻³ rad (7.6 × 10⁻³ rad for Δn = 1.14 × 10⁻⁵), so the φ quoted follows from the Δn. An independent estimate (Phase 7, numerical): the trace strain of an isotropic edge dislocation (ν = 0.2) is (b/2π)(1 − 2ν)/(1 − ν) · sin θ/r = 2.2 × 10⁻⁴ at r = 0.17 µm. Convolving sin θ/r with the paper's Gaussian PSF (σ = 0.17 µm) lowers its maximum by a factor of 2.2, so |Δn|max = (n0³/4)(0.039)(trace strain) = 1.4–1.7 × 10⁻⁵ for n0 = 2.4–2.6 (n0 is not stated), against 1.1 × 10⁻⁵, and φ = 0.9–1.2 × 10⁻² rad against 7.6 × 10⁻³ rad: the same order, within a factor of 1.6. The modelled lobe separation after the PSF is 0.54 µm; Fig. 2(b) type i shows about 1.2–1.3 µm. φ stays below 1 rad unless p11 + p12 is about 100 times larger.

**Literature.** The values come from a calculation (C-007 abstract); not verified numerically. The 43 µm is the projection depth of Ref. 24 (C-002), used here as a phase-integration length. The estimate does not need that to be exact.

**Alternatives.** None of consequence for the sentence as written.

**Standard practice.** P-15, P-27.

**Strongest reading.** The estimate shows a weak-phase regime and is robust to errors in p; it is not compared with the measured contrast.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Recomputed within 4%; an independent isotropic estimate agrees within a factor of 1.6; robust to a hundredfold error in p.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-04, D-05
- Registry changes made in this phase: none
