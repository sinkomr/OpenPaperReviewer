# Group D: Calculations and phonon angular momentum

### D-01: DFT frequency

**Check.** Calculated 269 cm⁻¹ against 266 measured (Table I); independent calculations give 267 and 274.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table I
- **Summary:** The calculated A2g frequency is within 3 cm⁻¹ of the peak.

### D-02: Elliptical motion of the 266 cm-1 mode

**Claim (verbatim).** "To further demonstrate that the observed A2 mode has circular or elliptical motions of vibration, we show the real and imaginary components of the atomic vibration patterns" (p.8)

**Internal evidence.** The paper says the noncollinearity of real and imaginary parts is "very small" and hard to see (p.8-9). No number is given per atom. Fig. 3 draws visible O PAM arrows, stated to be amplified 5000-fold relative to Fig. 6 of [64] (a single chiral E mode, PAM ±0.86 ħ), which implies values near the 10⁻⁴ ħ the text states, not the value in [64]'s table. p.8-9 does say the noncollinearity is very small, but p.11 goes on to give it as 10⁻⁴ ħ.

**Literature.** [64], the framework the paper says it uses, at matching frequencies (33.310 meV = 268.7 cm⁻¹), states that O Lx for this mode is 9×10⁻⁹ ħ and Cr Lz is zero by symmetry [C-001]. That is an ellipticity about four orders of magnitude below the other Cr2O3 modes.

**Alternatives.** A new calculation with different values; none is reported in the paper.

**Standard practice.** Tabulate per-atom PAM and the numerical noise floor (P-14). Nothing measured here probes atomic trajectories.

**Strongest reading.** Symmetry allows a slight O ellipticity; the cited calculation gives a value that is zero for practical purposes. The measurement does not test it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.8-9, Fig. 3; C-001
- **Would settle it:** A table of per-atom PAM for the 269 cm⁻¹ mode with convergence estimate.
- **Summary:** The calculated ellipticity is nominally nonzero but negligible, and unmeasured.

### D-03: Cr and O both have nonzero PAM

**Claim (verbatim).** "The atom-resolved PAM for both Cr and O are nonzero" (p.9-10)

**Internal evidence.** Each Cr (12c) sits on a threefold axis. In a non-degenerate mode that is invariant under C3 (A1 or A2), its complex displacement must obey u = C3 u, so u is parallel to c. Then L ∝ Im(u* × u) = 0, whatever the phase of u_z. Fig. 3b shows Cr moving along c, and Fig. 3e,f draws no PAM arrow on any Cr.

**Literature.** [64] Table IV gives Cr Lz = 0, "precisely zero by symmetry", for all A-irrep modes [C-001]. The form (0,0,±Lz) listed in the paper is what symmetry allows for a general set of modes (the E pairs); it vanishes for A modes.

**Alternatives.** None: this follows from symmetry.

**Standard practice.** Check of site symmetry (P-14).

**Strongest reading.** Only O atoms can carry PAM in this mode. Fig. 3e,f (p.9) already draws none on Cr and O atoms keep a nonzero PAM, so removing Cr from the sentence leaves the conclusions standing.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.9 (Wyckoff 12c), Fig. 3b,e,f; C-001
- **Would settle it:** Settled by symmetry; the text needs correction.
- **Summary:** Site symmetry forces zero Cr angular momentum in any A-type mode.

### D-04: PAM of the A2 phonon is of order 1e-4 ħ

**Claim (verbatim).** "the atom-resolved PAM for the A2 phonon is nonzero and is on the order of 10−4 ℏ, similar to the atom-resolved PAM obtained by summing over the doubly degenerate E-mode pairs in Cr2 O3 ." (p.11)

**Internal evidence.** No number or table supports it. The Fig. 3 caption's 5000-fold amplification is relative to Fig. 6 of [64], a single chiral E mode with PAM ±0.86 ħ [C-001], so the drawn O arrows are compatible with the stated order. The figure and text agree with each other and disagree with [64]'s table.

**Literature.** [64]: E-mode values are of order 10⁻⁵ to 10⁻⁴ ħ, but the 33.310 meV A2g-derived mode has O Lx = 9×10⁻⁹ ħ [C-001]. Ratio 10⁻⁴ / 9×10⁻⁹ ≈ 1×10⁴. The 57 meV (460 cm⁻¹) A2g mode has 0.517×10⁻⁴ ħ, which is of the claimed order, but it is not the mode observed.

**Alternatives.** The quoted order may belong to another A2 mode; the present calculation may differ from the one tabulated in [64] (only arXiv v2 was read), but the paper reports no values that would show it.

**Standard practice.** State the values (P-2, P-14).

**Strongest reading.** Other modes in Cr2O3, including another A2g mode, have PAM near 10⁻⁴ ħ; the 266 cm⁻¹ mode does not in the cited calculation.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.11, Fig. 3 caption; C-001
- **Would settle it:** Per-atom PAM for the 269 cm⁻¹ mode from the present calculation.
- **Summary:** The cited calculation gives about 1e-8 ħ for this mode, four orders below the stated value.

### D-05: Total PAM vanishes

**Check.** PT symmetry maps L to −L for a non-degenerate mode; [64] states the same [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** Follows from inversion-time-reversal symmetry.

### D-06: Better agreement than earlier DFT

**Check.** Mean absolute deviation from the 18 K values over the listed modes: this work 37/11 = 3.4 cm⁻¹; [62] 148/11 = 13.5 cm⁻¹; [63] 147/10 = 14.7 cm⁻¹ (no A1u value). Modes used: every Table I row with a measured value, taking 449 for the 450 cm⁻¹ Eu row.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table I
- **Summary:** The tabulated deviations are about four times smaller than earlier calculations.

### D-07: Agreement presented alongside the spin-lattice framework

**Claim (verbatim).** "First, the phonon mode frequencies are calculated in a framework of treating both lattice and spins on equal footing as ‘slow’ degrees of freedom in the current study [64]." (p.10)

**Internal evidence.** The sentence introduces the improved agreement, and the abstract stresses the framework for frequencies.

**Literature.** In [64] the framework changes the phonon energies from the static (bare) values by at most about 1.7 µeV (0.014 cm⁻¹), and by about 10⁻⁴ µeV for A modes [C-001]. It cannot produce differences of 10 cm⁻¹ from [62] and [63].

**Alternatives.** Functional, U and J, relaxation and the 2% strain account for the differences; not examined.

**Standard practice.** State the size of each effect (P-15). The strain is not propagated into the comparison.

**Strongest reading.** The calculation used that framework; the better frequencies come from its static part.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.10, p.13; C-001
- **Would settle it:** Frequencies with and without the Berry-curvature terms, and with and without strain.
- **Summary:** The framework shifts frequencies by about 0.01 cm⁻¹, so it does not explain the better agreement.

## Group D summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
