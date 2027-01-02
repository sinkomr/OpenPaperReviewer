# Phase 3: Group A: Symmetry, samples and thermometry

### A-01: A surface or interface breaks the bulk glide and screw operations

**Check.** MacNeill et al. [C-003] state that screw and glide symmetries of Pmn21 WTe2 are broken at an interface, leaving the bc mirror. Ref. 36 (TaIrTe4) was not opened. The flakes are 7-33 nm thick (Table S1), so most of the volume is bulk-like; the allowed responses are then surface-enabled, which the paper does not discuss but which does not affect the symmetry statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003; paper: SI I.A
- **Summary:** A surface or interface breaks the bulk glide and screw operations; the cited bilayer work states this.

### A-02: With the listed glide and mirror, every in-plane rank-3 component vanishes, including the mixed-directional one

**Claim (verbatim).** "when the entire set of crystal symmetry operations of bulk WTe2 and TaIrTe4 are considered including the glide mirror symmetry ... the symmetry constraints permit only the NLMT response, while the NLS and NLN effects are forbidden." (SI I.A, p. 9)

**Internal evidence.** Derivation from the operations the SI itself lists. A polar rank-3 component S_ijk with i, j, k in {a, b} changes sign under the a-mirror if it has an odd number of a indices and under the b-glide if it has an odd number of b indices. Three indices split between a and b always leave one count odd, so all in-plane components vanish in the bulk point group mm2. S_aab has one b index and is odd under the glide. The conclusion for thin flakes (Eq. 2) is unaffected.

**Literature.** No outside source bears on the verdict beyond those under Basis.

**Alternatives.** No separate ordinary explanation applies to this statement.

**Standard practice.** See checklist P-14.

**Strongest reading.** Bulk Pmn21 forbids all in-plane second-order thermoelectric components; this makes the surface or interface symmetry breaking necessary for all three effects, including the mixed-directional one.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI I.A (operations listed there)
- **Would settle it:** Correct the sentence.
- **Summary:** With the listed glide and mirror, every in-plane rank-3 component vanishes, including the mixed-directional one.

### A-03: With one mirror normal to a, the allowed components are S_aab, S_baa and S_bbb

**Check.** Recomputed: under the a-mirror only components with an even number of a indices survive, giving S_aab, S_baa, S_bbb, as in Eq. 2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 1-4
- **Summary:** With one mirror normal to a, the allowed components are S_aab, S_baa and S_bbb.

### A-04: Eq. 5 gives S_baa = -2 S_aab, not -S_aab

**Claim (verbatim).** "to the components Sbaa and Saab , subject to the constraint Sbaa = −Saab ." (SI I.A, p. 10, Eqs. 5-7)

**Internal evidence.** Eq. 5 with D along a is E = alpha (c x (-grad T)) (D_a x), where x = -grad_a T, y = -grad_b T. Since c x a = b and c x b = -a: E_a = -alpha D_a x y and E_b = alpha D_a x^2. In the notation of Eq. 2, E_a = S_aab (2xy), so S_aab = -alpha D_a/2, and S_baa = alpha D_a. Hence S_baa = -2 S_aab. Check: E·(x, y) = 0 for this Hall-like form, which holds for the derived result and fails for the matrix in Eq. 7.

**Literature.** Sodemann and Fu [C-009] give the Berry-dipole response as a Hall-like transverse current, which requires the antisymmetric form.

**Alternatives.** No separate ordinary explanation applies to this statement.

**Standard practice.** See checklist P-14.

**Strongest reading.** The Berry-dipole term contributes to S_baa and S_aab only, with S_baa = -2 S_aab.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Eqs. 5-7; C-009
- **Would settle it:** Correct Eqs. 6-7 and compare the measured S_baa and S_aab against the corrected ratio.
- **Summary:** Eq. 5 gives S_baa = -2 S_aab, not -S_aab.

### A-05: No Berry-dipole contribution to NLS is right

**Claim (verbatim).** "The component Sbbb , namely the NLS effect cannot arise from BCD and thus can arise only from scattering mechanisms." (SI I.A, p. 10)

**Internal evidence.** The tensor form of Eq. 5 has no bbb element, so the first half follows. The second half does not: the theory the paper cites [C-005] lists a nonlinear Drude term, from band velocities, that contributes to the Seebeck channel as well as side-jump and skew scattering.

**Literature.** [C-005]: "the NSE is governed entirely by the ND, NSJ, and NSK contributions".

**Alternatives.** No separate ordinary explanation applies to this statement.

**Standard practice.** See checklist P-14, P-15.

**Strongest reading.** The Berry-curvature dipole cannot produce S_bbb; Drude, side-jump and skew-scattering terms can.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Eq. 5; C-005
- **Would settle it:** State the Drude term and include it in the analysis (see E-03).
- **Summary:** No Berry-dipole contribution to NLS is right; "only scattering" omits the nonlinear Drude term.

### A-06: One representative polar fit is shown and offsets are tabulated

**Check.** Fig. S1 shows the cos² fit for one device and Table S1 lists offsets of 3 degrees or less for all. The other devices' Raman data are not shown, which is an ordinary omission.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S1, Table S1
- **Summary:** One representative polar fit is shown and offsets are tabulated.

### A-07: SI XII.C reports that including the flake changes the in-plane gradient anisotropy by 39%

**Claim (verbatim).** "We do not include WTe2 or TaIrTe4 as separate elements in the model, as we note that its presence has a negligible effect on the temperature distribution in the xy-plane" (SI XII.A, p. 33)

**Internal evidence.** SI XII.C states that without the flake the a and b gradients in the NLMT geometry would be identical, and that with it the b gradient is about 39% smaller than the a gradient because the flake conducts heat better than silica (Table S2: 21 vs 0.67 W/mK at 100 K, a ratio of about 30). That is not negligible. The "less than 5%" that XII.C also quotes compares an anisotropic with an isotropic flake, not a flake with no flake. SI VI.E also finds the measured antisymmetrized 4ω signal about three times below the estimate built from the simulated ΔT and gradient (about -0.7 vs -2.1 at 10 K, Fig. S9) and attributes it to overestimated simulated values. S^(2) scales as 1/(gradient)², so a gradient error of a factor 1.5-1.7 is a factor 2-3 in the coefficient.

**Literature.** No outside source bears on the verdict beyond those under Basis.

**Alternatives.** The factor-three gap in Fig. S9 could also come from the dS/dT values used in the estimate; the paper does not separate the two.

**Standard practice.** A gradient measured in the sample (two resistance thermometers, as attempted once on Si/SiO2, Fig. S19d) or a simulation with flake and all contacts, with a stated uncertainty (P-11, P-16). The one experimental check is on Si/SiO2, not on the silica devices used for the coefficients.

**Strongest reading.** The simulated gradient is an order-of-magnitude estimate for the silica devices.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI XII.C, Fig. S20; paper: SI VI.E, Fig. S9
- **Would settle it:** Resistance thermometry at two positions on a fused-silica device, and a 3D simulation of each measured geometry including the flake.
- **Summary:** SI XII.C reports that including the flake changes the in-plane gradient anisotropy by 39%.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04, A-05, A-07
- Registry changes made in this phase: none
