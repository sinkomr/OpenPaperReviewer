# Phase 3: Group D, Weak-localization analysis

### D-01: Annealing drives strong WAL

**Claim (verbatim).** "Annealing drives a pronounced change in the electronic response, manifested by a strong weak anti-localization behavior in the normal state" (Abstract)

**Internal evidence.** At 8 K and 7 T the MC is -11.6e-3 (A150) and -7.7e-3 (N150). The negative MC is therefore present, and larger, before annealing. What grows on annealing is only the fitted ratio Bso/Bphi (D-06).

**For the authors.** "Strong" may mean the regime, Bso much larger than Bphi, whose ratio rises from about 21 to 82 (Sec. III B, Table II). That ratio comes from the fit judged in D-03 and D-06 and does not establish it; the signal itself is smaller after annealing. No narrower form of "annealing produces strong WAL" is left: the change shown is a reduction of a signal not identified as WAL.

**Literature.** none needed

**Alternatives.** A change in superconducting fluctuation strength with a change of Tc.

**Standard practice.** P-13.

**Strongest reading.** Annealing changes the size and field shape of the negative MC of 150 nm films.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,b
- **Would settle it:** Resistivity, Tc and MC of both 150 nm films, with fluctuation terms in the fit.
- **Summary:** The as-grown film shows the larger negative magnetoconductivity; annealing reduces it.

### D-02: Kawabata form fits the data

**Check.** Evaluating Eqs. (3), (4) and (7) with Table II reproduces the plotted points with rms residuals of 0.26e-3 (A150), 0.10e-3 (N150) and 0.21e-3 (Nb). This is agreement of the functional form, not a test of the physics (D-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b; Table II; C-007
- **Summary:** The Table II parameters in Eqs. (3)-(7) reproduce the plotted data closely.

### D-03: Negative MC is weak anti-localization

**Claim (verbatim).** "the MC of both NbRe films is negative, consistent with the strong-SOC regime (Bso ≫ Bϕ ), where the WAL contribution dominates the quantum-interference correction." (Sec. III B, p. 5)

**Internal evidence.** 3D theory fixes the normalized amplitude: A_K = rho x e^2/(2 pi^2 hbar) x sqrt(e/hbar) = rho[ohm m] x 481 S m^-1 T^-1/2 [C-007]. Table II needs rho = 3.43e-2/481 = 7.1e-5 ohm m = 7100 microohm cm (A150) and 3300 microohm cm (N150). The related preprint measures 143 (as-grown) and 330 microohm cm (annealed) on 20 nm films [C-001]; bulk values are about 100-250 [C-004, C-005]. With the preprint values the excess is about 50x and 10x. Also, rho roughly doubles on annealing there while A_K halves here, opposite to the scaling. No resistivity of the 150 nm films is given.

**For the authors.** The sentence says the sign is "consistent with" strong spin-orbit scattering, and the fit reproduces the curves (D-02). Fluctuations give the same sign, and the sentence also states that WAL dominates. Eq. (3) calls A_K a fitting prefactor; in 3D it is not free, and the anisotropy factor that can multiply it [C-007] is one for an isotropic film.

**Literature.** Above Tc the anomalous Maki-Thompson process is itself a quantum-interference term, singular near Tc [C-006].

**Alternatives.** Superconducting fluctuations (MT, AL, DOS) near Tc; nothing excludes them. Tc of A150 and N150 is not given. The strong drop between 8 and 9 K (inset) fits this. Classical orbital MR is not considered either.

**Standard practice.** Compare the amplitude with theory (P-12) and treat fluctuations (P-13).

**Strongest reading.** Both films have a negative MC of about 1e-2 at 7 T whose origin is not established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Table II; C-007; C-001; C-006
- **Would settle it:** Measure resistivity, fix A_K at its theoretical value, and include Maki-Thompson and other fluctuation terms; or show the MC well above Tc, for example at 20-30 K.
- **Summary:** The fitted amplitude is about 10-50 times what 3D weak localization allows, and superconducting fluctuations are not modelled.

### D-04: Extracted lengths

**Claim (verbatim).** "a significant shortening of the spin–orbit scattering length Lso upon annealing." (Sec. IV, p. 6)

**Internal evidence.** Table II: Lso 7.12 to 4.73 nm. Refitting the plotted points with Bso held fixed anywhere from 5 to 100 T changes the N150 rms only from 0.101 to 0.106e-3 (best 0.094), with A_K and Bphi adjusting; for A150, 3-100 T gives 0.26-0.37e-3. Bso = 7.36 T lies at the edge of the 7 T range.

**Literature.** none needed

**Alternatives.** Parameter covariance with A_K.

**Standard practice.** Uncertainties and covariance (P-2, P-14).

**Strongest reading.** Within this fit model, N150 allows Bso of 5 T to well above 7 T.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: Table II; C-007
- **Would settle it:** Constrained fit with the theoretical amplitude and fluctuation terms, with parameter covariances.
- **Summary:** Lso comes from a fit whose amplitude is unphysical, and Bso is weakly constrained.

### D-05: Three-dimensional regime

**Claim (verbatim).** "the phase-coherence length remains substantially smaller than the film thickness (Lϕ ∼ 20–40 nm ≪ d = 150 nm), confirming that the quantum-interference correction is governed by 3D diffusive transport" (Sec. III B, p. 5)

**Internal evidence.** 24-43 nm against 150 nm satisfies the criterion arithmetically; the lengths come from the fit of D-04.

**Literature.** none needed

**Alternatives.** none

**Standard practice.** none

**Strongest reading.** A 150 nm film with strong disorder is likely three-dimensional.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: Table II
- **Would settle it:** Lphi from a constrained fit.
- **Summary:** 3D is the expected regime for such films, but Lphi from this fit cannot confirm it.

### D-06: Spin-orbit ratio rises

**Claim (verbatim).** "At T = 8 K, this ratio increases from approximately 20 in the as-grown film to nearly 80 in the annealed film" (Sec. III B, p. 6; Abstract)

**Internal evidence.** 3.25/0.155 = 21; 7.36/0.090 = 82. The arithmetic is right. Part of the rise is from Bphi falling. Fits with Bso fixed from 5 to 100 T are almost as good for N150 (D-04), and A_K is 10-50 times the 3D value (D-03). No uncertainties are given.

**For the authors.** For N150, Bso of 5 T or more still gives a ratio of at least about 40, above the 21 of A150. A150 is not tightly bounded either: Bso = 5 T raises its rms only from 0.26e-3 to 0.29e-3 and gives a ratio of about 50, so the ordering is not secure, and both fits have the amplitude problem.

**Literature.** The universal amplitude is standard 3D WL [C-007].

**Alternatives.** Fluctuation contributions absorbed into A_K, Bphi and Bso.

**Standard practice.** Constrained fit with uncertainties.

**Strongest reading.** The two films differ in the field shape of their MC.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-03, D-04
- **Basis:** paper: Table II, Fig. 3b; C-007
- **Would settle it:** As D-03, plus measurements to higher field.
- **Summary:** The ratio comes from unconstrained-amplitude fits that do not identify weak localization; N150 Bso is weakly determined.

### D-07: Temperature dependence

**Check.** At 7 T the inset values are about -4.5e-3 (A150) and -5.0e-3 (N150) at 9 K, against -11.6e-3 and -7.7e-3 at 8 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b inset
- **Summary:** The inset shows the two films nearly coinciding at 9 K.

### D-08: Nb reference

**Claim (verbatim).** "The Nb reference film is well described by Eq. (7), and the positive conductivity correction observed over the entire field range is consistent with weak spin–orbit scattering and WL-dominated transport" (Sec. III B, p. 5)

**Internal evidence.** A_K = 1.56e-2 requires 3200 microohm cm, far above any metallic Nb film. The film is at 10 K, close to the Nb transition, which the paper does not give.

**Literature.** Fluctuation terms are singular near Tc [C-006].

**Alternatives.** Superconducting fluctuations.

**Standard practice.** P-12, P-13.

**Strongest reading.** Eq. (7) describes the shape of the Nb data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table II; C-007
- **Would settle it:** Nb resistivity and a fit including fluctuations.
- **Summary:** The sign is opposite to NbRe, but the amplitude is far too large for weak localization alone.

### D-09: No direct triplet evidence

**Check.** A normal-state magnetoconductivity cannot show the symmetry of the pairing state.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III B
- **Summary:** A correct and welcome caveat.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, D-06
- Registry changes made in this phase: none
