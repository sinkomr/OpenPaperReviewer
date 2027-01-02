# Group B: Exchange interactions

### B-01: Fitted J values

**Claim (verbatim).** "the exchange parameters, J1 = 6.0, J2 = 0.6 and J3 = 10 meV are obtained by fitting the experimental INS spectra to the Heisenberg Hamiltonian" (p. 2)

**Internal evidence.** No uncertainties. SM S2B says varying J1 and J3 does not affect the Q = 0.6 Å⁻¹ cut that fixes J2. In SM Fig. S6 the model departs visibly from the data: a sharp onset near 1.6 meV against a smooth rise (panel a), and a peak near 2.1 meV against a broad maximum (panel c); an "unknown" feature is unexplained. The flat band near 55 meV gives some constraint on the large couplings.

**Literature.** [17] calculated ≈10.6 meV between double chains and ≈5.3 meV within them [C-002], close to J3 and J1.

**Alternatives.** Phonon or spurious intensity in the powder average could bias the fit; not quantified.

**Standard practice.** Fit ranges, uncertainties and correlations (P-2, P-14).

**Strongest reading.** A dominant ferromagnetic J3 of order 10 meV with smaller J1, J2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM S2B, Figs. S5, S6; C-002
- **Would settle it:** a least-squares fit with uncertainties, ideally on single crystals.
- **Summary:** Hierarchy plausible and matches earlier theory; values lack uncertainties and the fit to cuts is rough.

### B-02: MIT and exchange

**Check.** The 5 and 130 K spectra look alike (Fig. 2c,d), and J1 = 6, J3 = 10 meV are quoted for both. J2 goes from 0.6 to 0.4 meV (a third), and SM S2B notes that the cutoff fixing J2 differs between the temperatures. "Little effect" holds for the large couplings; no uncertainties say how little.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e,f; SM S2B
- **Would settle it:** uncertainties on each J at both temperatures.
- **Summary:** Large couplings unchanged as far as shown; the small J2 differs by a third.

### B-03: DFT ordering of J

**Check.** SM Fig. S10a gives about 14 meV at 2.9 Å and 45 meV at 3.4 Å, so the ordering agrees with experiment and with [17] [C-002]. Magnitudes are 2 to 5 times the fitted ones, and the main text states only the ordering. S10b shows J falling to about 1 meV at U = 4 eV, the value used for the insulator, against a measured J3 of 10 meV; the paper does not discuss this. The claim as written holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The stated ordering agrees between calculation, experiment and earlier work.

### B-04: Superexchange rather than double exchange

**Claim (verbatim).** "This quadratic scaling indicates that the average interactions in K2 Cr8 O16 arise from a superexchange mechanism [25, 26], rather than double exchange [17, 18, 27–29]" (p. 3)

**Internal evidence.** J is computed by the magnetic force theorem from the same tight-binding hoppings. That expression is second order in the intersite Green function, so J ∝ t² at leading order in weak hopping whether the system is metallic or insulating; this is a property of the method. The text calls it a "t2 /U dependence", but the metal is computed at U = 0 (Fig. S10c), where a 1/U law cannot be meant. S10b shows J falling with U but no test of 1/U. Points scatter about the parabolas, including negative J. No double-exchange observable (dependence on bandwidth or filling) is compared.

**Literature.** [17] assigns double exchange [C-002], as does [37] [C-007].

**Alternatives.** Double exchange in a half-metal with partly filled dyz, dzx states remains open. SM S3C adds near-90° bonds, equal Cr valence and unchanged J across the MIT; none measures a mechanism, and [29] finds double exchange surviving a Peierls gap [C-006].

**Standard practice.** A test that separates mechanisms, such as J against filling or U (P-3).

**Strongest reading.** Computed couplings scale roughly as t².

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3; SM Fig. S10, S3C; C-002
- **Would settle it:** J computed against band filling, and a fit of J against U at fixed t.
- **Summary:** The t² scaling follows from the way J was computed and does not separate the two mechanisms.

### B-05: Chimney building blocks

**Check.** J3 > J1 in the fit and in DFT, and [17] reached the same conclusion from structure and calculation [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Agrees with the fit, the calculation and earlier work.

### B-06: The Peierls proposal attributed to a 1D-chain picture

**Claim (verbatim).** "This questions the previous conclusions that K2 Cr8 O16 experiences Peierls instability at MIT, a notion predicated on K2 Cr8 O16 being 1D [17]" (p. 3)

**Internal evidence.** The sentence uses the chimney picture against [17], which it also cites for the chimneys. SM S3C argues that a chimney is not strictly 1D. SM Fig. S7 nevertheless shows flat sheets nested along c.

**Literature.** [17] is built on the chimney picture: "the 1D building blocks are not the usually considered double chains, but rather the four corner-sharing chains", and the Peierls instability it proposes is "in this four-chain column" [C-002]. It also calculates the stronger inter-double-chain coupling.

**Alternatives.** None.

**Standard practice.** State the model being tested as its source states it (P-5).

**Strongest reading.** [17] does treat the compound as quasi-1D, so the attribution is right; its 1D unit is already the chimney, so finding chimneys does not count against it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; paper: p. 3, SM S3C, Fig. S7
- **Would settle it:** test nesting and dimerisation of the four-chain column along c, which is what [17] proposes.
- **Summary:** The cited Peierls proposal already uses the four-chain column, so finding that column does not argue against it.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05
- Registry changes made in this phase: none
