# Group C: Thermoelectric model

### C-01: Thickness term of Eq. 5

**Claim (verbatim).** "The first term in Eq. 5 accounts for the inhomogeneous pump profile, while the second term represents the contribution from the film thickness gradient." (p.4, Eq. 5)

**Checks.** Differentiating Eq. 1 reproduces Eq. 5, and the two terms are the profile and thickness parts of the local gradient, as stated. A caveat: the paper does not say how the local current maps to the detected field, or describe the collection optics. For the on-axis far field, which follows the area integral of the sheet current J·d, uniform σ and S give a net term −∫(T − T_i)∇d dA, so a thickness gradient still radiates. With optics that image the sample onto the detector, the local current matters. Either way the gradient mechanism survives. Checklist: P-15.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eqs. 1-5
- **Summary:** The decomposition of the local gradient is correct; the map from local current to detected field is not given.

### C-02: Beam asymmetry without a gradient

**Claim (verbatim).** "If no thickness gradient is present, the generation of a nonzero thermoelectric current is anticipated if the pump beam is incident near the edges of the sample, as demonstrated in [31] or when intensity profile does not show polar symmetry." (p.4)

**Checks.** The edge case is plausible ([31] not opened). For an interior beam, local currents J = −σS∇T exist for any non-uniform profile. For uniform σ, S and d, their area integral vanishes, ∫∇T dA = T_i∮n dl = 0, symmetric or not, so there is no net dipole and no on-axis far field. Whether an imaging detection path would still register local current depends on optics the paper does not describe. The statement holds for local current, not for net current. Checklist: P-6.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.4, J = −σS∇T with uniform σ, S
- **Would settle it:** A scan of beam shape on a uniform film.
- **Summary:** Local currents arise for any non-uniform beam, but on a uniform film their integral over an interior beam vanishes.

### C-03: Scaling explains low efficiency

**Claim (verbatim).** "the first term is proportional to (α· d), whereas the second term scales as (α · d)2 . This behavior accounts for the low efficiency of second-harmonic generation observed in the experiment." (p.4)

**Checks.** At fixed d, expanding Eq. 5 for small αd gives first term ≈ α ∂I and second ≈ −(α²/2) I ∂d, which confirms the powers for the local gradient (the sheet-integrated net term of C-01 is instead first order in α∇d). No predicted efficiency is compared with a measured one in the main text. Checklist: P-4.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.4
- **Would settle it:** A numerical predicted efficiency next to the measured one.
- **Summary:** The powers of α follow from Eq. 5; that they account for the measured efficiency is not quantified.

### C-04: Conversion efficiency

**Claim (verbatim).** "The energy conversion efficiency is estimated to be of the order of 10−11–10−9" (p.4)

**Checks.** No input of the estimate appears in the main text. Checklist: P-3.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.4
- **Would settle it:** Supplementary Note 5.
- **Summary:** The estimate is only in an absent supplementary note.

### C-05: Exponent gives specific heat

**Claim (verbatim).** "A fit to the experimental data yields a value of n = 1.3 ± 0.6. This implies that the specific heat is nearly linear in temperature" (p.5)

**Checks.** Eq. 6b maps k to n only with constant S, σ and relaxation time. For a degenerate metal the Mott formula gives S ∝ T; then S∇T ∝ ∇(T²), which for C ∝ T is linear in absorbed energy and gives linear, not sublinear, SHG. Using the pump parameters in the deposit's specific-heat script, I estimate an electron temperature without cooling of at most about 1100 K (k_BT ≈ 0.8 of the 120 meV Fermi energy), so the film is between the degenerate and classical limits and neither assumption is safe. The exponent may still be right, but it has not been shown to measure the specific heat. Checklist: P-4, P-15.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 6b and Fig. 2d
- **Would settle it:** A temperature-dependent transport model, or an independent measure of the electron temperature.
- **Summary:** n = k − 1 holds only if S, σ and the relaxation are independent of temperature, which is not shown.

### C-06: Sub-cycle thermalization

**Claim (verbatim).** "In Cd3As2, internal electronic thermalization occurs within ∼ 10 fs [15], so the electron gas establishes a local quasi-equilibrium temperature on a sub-cycle timescale." (p.5)

**Checks.** [C-002] gives τ = 10 fs as the phenomenological relaxation time of its Boltzmann analysis and states that it does not presume that the electron subsystem thermalizes quasi-instantaneously. A short thermalization time is plausible but this citation does not give it. Checklist: P-15.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** A source that measures the electron-electron thermalization time.
- **Summary:** Ref. [15] uses 10 fs as a fitted intraband relaxation time and says it does not assume quasi-instantaneous thermalization.

### C-07: Cooling time

**Check.** [C-007] states optical-phonon cooling of about 2 to 5 ps. [50] was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cited pump-probe work gives 2-5 ps.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
