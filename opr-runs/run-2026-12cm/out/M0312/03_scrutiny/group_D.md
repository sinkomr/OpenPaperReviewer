# Group D: kinetic local field and Knight field

Refit. I digitized Fig. 5 (22 % circles: 52 points by template matching; 11 % crosses: 57–81 detected points depending on threshold) and fitted BN = C·(u/(u² + K²))·(u² + 14²)^½, u = Bz + Be. 22 %: free fit Be = 22 G, K = 49.5 G (2σ about 44–56 G), rms 115 G; paper values Be = 21, K = 43 give rms 121 G; restricted to |Bz| ≤ 130 G, K = 38.5 G. Mean residuals with the paper values: −120 G (−200 to −130 G), +81, +4, +89, −136 G (30 to 100 G), +50 G. Restricted to |Bz| ≤ 80 G, K = 29.5 G (25.5–33.5): K depends strongly on the range, so the model misfits. 11 %: the crosses overlap near the centre and the result depends on how they are read: template detection gives Be = 10–12.5 G, K = 42–46 G; crosses read by eye give Be ≈ 7.5 G (3–12), K ≈ 50 G (42–58).

### D-01: fit of Fig. 5 to Eq. (5)

**Claim (verbatim).** "The experimental dependences 𝐵𝐵𝑁𝑁 (𝐵𝐵𝑧𝑧 ) were fitted to Eq. (5), with the Knight field B𝑒𝑒 and the kinetic local field B𝐾𝐾𝐾𝐾 = �𝜉𝜉𝐵𝐵𝐿𝐿 as fitting parameters." (p. 7)

**Internal evidence.** As printed, Eq. (5) has no factor Bx, so its right side has units of bN per field, and it omits the Be² of Eq. (1). The overall factor (leakage, amplitude) needed to match the data is not listed among the parameters. The curves of Fig. 5 follow the data's overall shape but not its detail: at 22 % the drawn curve is about 150 G below the data at Bz = 0 and 100–200 G above them near 40–80 G, against error bars of about 25–40 G in Fig. 4.

**Literature.** The corresponding Eq. (5) of [C-002] contains Bx and Be², fixes Be from the zero of BN, and uses a separate leakage factor for each sign of the cooling field.

**Alternatives.** Sign-dependent cooling efficiency (seen in [C-002]), or a distribution of Be and BKL over the dot and ensemble.

**Standard practice.** Correct formula, all free parameters, residuals (P-5, P-7).

**Strongest reading.** A fit of this family reproduces the S-shaped dependence to about 10 %.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5, Eq. (5); C-002
- **Would settle it:** The fitted function, all parameters and a residual plot.
- **Summary:** Eq. (5) is misprinted or incomplete and the 22 % fit leaves systematic residuals.

### D-02: BKL = 43 G, independent of polarization

**Claim (verbatim).** "The fits showed that the kinetic local field is independent of the degree of PL polarization and is approximately B𝐾𝐾𝐾𝐾 ~43 G." (p. 7)

**Internal evidence.** The refit (above) gives about 30–56 G at 22 % depending on range, and 42–60 G at 11 % depending on how the crosses are read. The two overlap. No uncertainty is quoted.

**Literature.** Method of [C-002], where BKL = 1.0 ± 0.4 G in CdTe is quoted with its uncertainty.

**Alternatives.** Misfit from sign-dependent leakage would shift K.

**Standard practice.** Uncertainty and fit-range test (P-2, P-5).

**Strongest reading.** The cooling curves have a characteristic field of some tens of gauss (about 30–60 G), with no resolved dependence on polarization.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Would settle it:** A fit with residual-free model and quoted uncertainty for each polarization.
- **Summary:** Tens of gauss stands; refits give about 30–60 G depending on fit range and point reading, and no uncertainty is given.

### D-03: Knight field 21 and 11 G

**Claim (verbatim).** "The Knight field was B𝑒𝑒 ≈ 21 𝐺𝐺 and B𝑒𝑒 ≈ 11 𝐺𝐺 for 𝜌𝜌 =22% and 𝜌𝜌 = 11 %, respectively." (p. 7)

**Internal evidence.** The data cross zero near Bz = −23 G (22 %) and −11 to −14 G (11 %), so the offsets are real and roughly halve with polarization, as a Knight field should. But 21 G exceeds the 14 G width that should contain it, by Eq. (1) and by Eq. (6) (C-02). The Appendix estimate for a⊥ = 18 nm is 3–5 G (D-04); the paper notes that a⊥ ≈ 8 nm would give 20 G, which would explain the size but not the conflict with BL.

**Literature.** [C-002] reads Be from the zero of BN(Bz).

**Alternatives.** A stray longitudinal field could add to the offset, but would not halve with polarization. No residual-field or helicity-reversal check is reported.

**Standard practice.** Reverse the helicity and check that the offset reverses (P-11).

**Strongest reading.** The BN(Bz) curves are offset by about 20 G and 10 G, roughly in proportion to polarization.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 7, Appendix, Fig. 4
- **Would settle it:** BN(Bz) for both pump helicities.
- **Summary:** The offsets are seen, but their size is at odds with the paper's own dot-size estimate and local field.

### D-04: Knight-field estimate

**Check.** The Table A2 means follow from Table A1 (84.9 × 0.11 × 2^−3/2 = 3.3 G; 120 gives 4.7 G), and Be ∝ 1/a⊥² gives 18 × (4.35/20)^½ = 8.4 nm (P-7). The paper does not show that a⊥ ≈ 8 nm fits its dots; it uses 18 nm elsewhere.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The arithmetic as stated holds.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03
- Registry changes made in this phase: none
