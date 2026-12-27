# Group E: Single-particle models

### E-01: Required dephasing coupling exceeds bandwidth

**Claim (verbatim).** "the couplings demanded here reach ℏα = 4.4–8.5 eV and greatly exceed the bandwidth." (SI 17.3)

**Internal evidence.** α is the coefficient in Eq. S37, 1/T2 = 1/T2,0 + αN(t). Its stated values do exceed the band width in Fig. S28 (about 1.2 eV per band; 2.4 eV span of the interband gap). The paper's golden-rule step, ℏα ∼ |V|²/W, treats α as a coupling per carrier, which is a standard order-of-magnitude reading. Two qualifications. (i) The rate acting on the carriers is much smaller: from the final T2/T in Fig. S30 (about 0.18, 0.11, 0.08, 0.045; read by this review), ℏ/T2 is about 0.14, 0.23, 0.32 and 0.58 eV. The added part is about half of ℏα times the plotted n, a factor this review could not reconcile. (ii) The 0.7 and 2.2 eV runs at higher fields do not exceed the span; "demanded" refers to the two weaker-field runs, no shift is extracted from them, and only the 4.4 eV run is said to reproduce a gate.

**Literature.** None needed.

**Alternatives.** Keeping the 2π of the golden rule lowers the implied |V| from about U to roughly 1 eV.

**Standard practice.** P-14.

**Strongest reading.** To match the carrier density at weaker fields, the model needs a per-carrier coefficient larger than the band width.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. S37, SI 17.3, Figs. S28, S30
- **Would settle it:** State ℏ/T2(t) for the four runs, the normalization of N, and the shifts each run gives.
- **Summary:** The coefficient is large as stated, but the resulting rates are 0.3–0.6 eV in the two runs concerned.

### E-02: Weakly interacting Bloch description is incompatible

**Claim (verbatim).** "Our analysis further indicates that this behavior is incompatible with a weakly interacting Bloch electron description, pointing to the role of strong electron–electron correlations" (p.5)

**Internal evidence.** With constant T2 = T/4 the SBE comb stays integer (Fig. S29). The further step rests on the dephasing needed for a gate (SI 17.3). Its coefficient is large (E-01), but the gating run (Fig. S30c) has a total ℏ/T2 of only about 0.32 eV (read from the plotted T2/T; about 0.6 eV from ℏα times n), one to two times t_h = 0.3 eV. SI 17.3 itself takes t_h as the rough limit for single-particle dephasing, and estimates the weak-coupling rate coefficient as t_h²/W. So the gap to weak coupling is a factor of a few, set by order-of-magnitude estimates. The SBE also omits the carriers' effect on the drive field (B-01), a single-particle route to blueshift that was not modelled. SI 17.3 nevertheless concludes "intrinsically and irreducibly a many-body phenomenon".

**Alternatives.** Moderate excitation-induced dephasing; free-carrier phase modulation.

**Standard practice.** A claim of incompatibility needs the alternatives of that class modelled.

**Strongest reading.** A two-band model with constant dephasing and no propagation does not give the shift, and the momentum-independent dephasing tried needs a coupling well above the weak-coupling estimate to give a gate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI 17.3, Figs. S29, S30
- **Would settle it:** Add the drive's self-consistent propagation to the SBE, and compare the required ℏ/T2(t) with a calculated scattering rate.
- **Summary:** The constant-dephasing null stands; incompatibility with any weakly interacting description is not shown.

### E-03: SBE reproduces both shifts and the crossover

**Claim (verbatim).** "Complementary semiconductor Bloch equations simulations qualitatively reproduce both spectral shifts and their transition when rapid excitation-induced dephasing and carrier-dependent gap narrowing are imposed phenomenologically" (p.6)

**Internal evidence.** Figs. S31–S33 show this with imposed terms (β = 0.6 eV, αT = 200), at 10000, 6500 and 4000 nm, not at the experimental 7550–5625 nm. The main text does not say the wavelengths differ.

**Strongest reading.** A two-band model with two chosen terms gives a qualitative red-to-blue crossover with increasing wavelength, at other wavelengths.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI 17.5, Fig. S33
- **Would settle it:** The same runs at 7550, 6885, 6200 and 5625 nm.
- **Summary:** Qualitative only, with chosen parameters and different wavelengths from the experiment.

## Group E summary

- Verdicts: 0 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
