# Group D: CPGE angular dependence

### D-01: Sinusoidal angular dependence of the CPGE current

**Claim (verbatim).** "The deduced CPGE current exhibits a clear sinusoidal angular dependence, with two distinct peaks and valleys, corresponding to the net spin polarization direction." (p. 4)

**Internal evidence.** Fig. 2e (top): I_CPGE(θ) follows a sinusoid with period 360°: one valley (≈ −175 pA fit, θ ≈ 90°) and one peak (≈ +175 pA, θ ≈ 270°), points within ≈ ±30 pA of the curve. The text says "two distinct peaks and valleys", which does not match one peak and one valley. Three inconsistencies (P-16, P-17, P-18):

1. Fig. 2d gives I_CPGE ≈ −115 ± 10 pA at θ = 90° and ≈ +85 ± 10 pA at θ = 270°; [I(45°) − I(135°)]/2 from the I_total panels (≈ −40 and ≈ 185 pA; ≈ +5 and ≈ −155 pA) reproduces the traces. Fig. 2e shows ≈ 175 pA at both angles: factors of ≈ 1.5 and ≈ 2 larger, with no stated normalisation.
2. The text says the devices were "rotated in 15° increments (from 0° to 180°)" while Fig. 2e spans 0-360° with ≈ 25 points. Points beyond 180° are either separate measurements or a sign-reversed copy, in which case I(θ+180°) = −I(θ) is a construction, not a result.
3. The extraction of I_CPGE (and I_linear, offset D) is not described; Fig. 2d shows a ≈ sin 2φ shape, but no fit function or uncertainty is given (P-24; [8] states its fit, C-001).

Error bars are not defined (P-3) and the number of devices is not stated.

**Strongest reading.** The helicity-dependent photocurrent along an in-plane direction varies with the direction like a vector component (cos(θ − θ0), θ0 ≈ 270° ± 10° from my reading), with an amplitude of ≈ 100-200 pA.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d,e, p. 3-4
- **Would settle it:** state how I_CPGE is extracted and normalised, which θ values were measured independently, and give a fit with its phase uncertainty.
- **Summary:** A sinusoidal dependence is shown, but the amplitude differs by ≈ 1.5-2× between Figs. 2d and 2e, the θ range conflicts with the text, and the extraction is undescribed.

### D-02: Linear-polarization photocurrent follows the in-plane P direction

**Claim (verbatim).** "The linear polarization contribution exhibits extrema at 0◦ and 180◦ , consistent with the in-plane projection direction of the ferroelectric polarization." (p. 4)

**Check.** Fig. 2e (bottom): I_linear goes from ≈ −165 pA at 0°/360° to ≈ +170 pA at 180° and is drawn as a triangle wave (piecewise straight lines), not a sinusoid; points scatter by up to ±100-150 pA around it, far outside their error bars (≈ ±10-20 pA) (P-23); the duplicated θ = 0° and 360° points (both ≈ −230 pA) are the same angle. A current along the in-plane P (a polar-lattice photovoltaic/shift-type response) would give a cos θ dependence. The data are compatible with that but not with the straight-line model drawn. The relevance for this review: a large, polarity-dependent, non-circular photocurrent along P is present on the same device, as expected for a polar ferroelectric (bulk photovoltaic effect), which is the non-magnetic background in which the CPGE sits (see D-03).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e (bottom)
- **Would settle it:** fit I_linear with the cos θ form (and the other allowed terms) and show the residuals and the error-bar definition.
- **Summary:** Extrema at 0° and 180° are consistent with a current along P, but the fit is a triangle wave and the scatter far exceeds the error bars.

### D-03: The CPGE peak direction matches the p-wave spin polarization, "confirming" p-wave magnetism

**Claim (verbatim).** "The measured peak positions (at 90◦ and 270◦ ) match exactly with the direction of p-wave spin polarization derived from the cycloidal spin order in BFO—specifically, the net spin polarization direction is aligned along [010], confirming the coexistence of ferroelectricity and p-wave magnetism at room temperature." (p. 4)

**Internal evidence.** Fig. 2e: peak and valley at θ ≈ 270° and 90° (reading ± 10°); no fit uncertainty on the phase, so "exactly" is not quantified. The [010] direction is the sum of the two domains' σ⊥ vectors (Fig. 2b; p. 3-4). Two points:

1. σ⊥ is the spin axis normal to the cycloid plane (P × q). The nonrelativistic splitting is odd along q, and the spin axis lives in spin space; the paper does not derive how the current direction follows. Ref. [8] (C-001) detects along the direction in which the texture is odd (Q). Applying that rule with the chirality sign (q1 = [110], q2 = [11̄0], opposite handedness) also gives a net current along [010] (heuristic).
2. The same direction and the same reversal under P → −P follow from the polar lattice with no magnetic order (derivation, mine). In the polar group C3v the pseudotensor relating current to s = i(E×E*) has one allowed form, j = β⊥ (P̂ × s). At normal incidence s ∥ [001]; for P = [1 1̄ 1] this gives (−1, −1, 0) ∝ −[110], for P = [111] it gives (1, −1, 0) ∝ [11̄0]; the equal-area sum is (0, −2, 0) ∝ −[010], perpendicular to the in-plane net polarization [100] and exactly where the data peak. It reverses when P reverses.

So direction, angular form and sign reversal are predicted with and without magnetic order, and the data cannot separate the two.

**Literature.** In NiI2 [8] (C-001) the helicity-dependent jump "vanishes at the transition temperature" and the CPGE along the polarization is ≈ 100× weaker: controls that separate magnetic from lattice response. For BFO on DSO(110), same film family and laser set-up, [28] (C-002) reports that the pristine cycloid "exhibits a finite but unidirectional positive signal regardless of field polarity—consistent with the gyrotropy from crystal symmetry or canted moments". The geometry differs (electrodes along y at 45° to P in [28]; film thickness not clearly the same: 40 nm is stated for its SIO/BFO sample and ~100 nm in an LPFM caption), so it is not a contradiction, but the cycloid-state CPGE has a non-p-wave contribution there. Phase 7 check (derivation, on a literal reading of [28]'s indices): the same polar-lattice form j = β⊥ (P̂ × s) with in-plane P̂ ∝ (1,1) and (1,−1) and y = [010] gives the same j_y for both states, i.e. no sign change, which matches the non-reversing cycloid signal in [28]; so [28] does not argue against the lattice alternative.

**Alternatives.** (a) Polar-lattice CPGE/photovoltaic response; (b) Schottky or interface response at the Pt contacts (no contact or spot-position variation, no CPGE map shown); (c) crystal gyrotropy or canted moments as in [28]. None is excluded: no temperature, wavelength or power dependence, no film without the cycloid, no non-magnetic polar control (P-25, P-26). At 405 nm (3.06 eV, above the gap) the excited states are not the top valence bands of Fig. 1e, and no calculation links them (P-33).

**Strongest reading.** The helicity-dependent photocurrent is a vector along [010] that reverses with polarization, as expected for p-wave magnetism and also for a polar lattice. It is consistent with the p-wave state and does not establish it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4, Fig. 2b,e; C-001; C-002
- **Would settle it:** CPGE versus temperature through the regime where the cycloid is destroyed, or on BFO with the cycloid suppressed, or on a non-magnetic polar control; plus a calculated CPGE tensor at 405 nm.
- **Summary:** The [010] direction and sign reversal with P also follow from a polar lattice without magnetic order; no control separates them and "match exactly" has no phase uncertainty.

### D-04: The CPGE tensor "sensitive to the parity-breaking magnetic order"

**Claim (verbatim).** "where βab is the CPGE tensor sensitive to the parity-breaking magnetic order" (p. 4)

**Check.** The relation J = iβ(E×E*) is general. In the nonrelativistic limit the optical coupling is to orbital motion, so how a spin-only symmetry C2⊥T (which acts, for a charge current, like T) makes β sensitive to the spin polarization is exactly what has to be shown; the paper asserts it without a derivation or a calculation of β and cites nothing. In [8] the same argument is made together with temperature and direction controls (C-001). I did not find in the paper any calculation connecting the DFT bands of Fig. 1 to a photocurrent (P-33).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-001
- **Would settle it:** a calculation of β(ω) for the DFT band structure with and without the cycloid, at the photon energy used.
- **Summary:** The sensitivity of β to the magnetic order is asserted without derivation, citation or calculation, and the polar lattice alone gives a nonzero β.

## Group D summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-04
- Registry changes made in this phase: none
