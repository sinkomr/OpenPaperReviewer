# Group E: Hall effect and the interfacial 2DEG

### E-01: Linear Hall response with negative slope at high temperature

**Check.** Fig. 6b and S9a show Rxy(B) at 100-300 K as straight lines with a negative slope up to 9 T (read by eye; no residual from linearity is given). The film is therefore electron-like at these temperatures.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6b, S9a
- **Summary:** Linear negative-slope Hall curves at 100-300 K, as stated.

### E-02: n ≈ 2×10^21 cm^-3, temperature independent

**Check.** Fig. S9c: the 11.4 nm film gives ≈ 2×10^21 cm^-3 and the 32.5 nm film ≈ 0.7×10^21 cm^-3 (read ±20%), a factor of about 3 between films, so a single value of 2×10^21 describes only one film. The 11.4 nm curve rises from ≈ 1.95 to ≈ 2.4×10^21 between 100 and 300 K (about 20%); the 32.5 nm curve is flat at 0.7-0.85×10^21. The text gives one number; no uncertainty on the film thickness or the Hall geometry is stated, and for a film in parallel with an oxygen-deficient substrate the single-band Hall number is an effective value (P-16).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S9c
- **Would settle it:** a table of n for every film.
- **Summary:** Flat in T for each film, but the two films differ by about 3.

### E-03: Agreement with ntheory ≈ 1.55×10^22 cm^-3

**Check.** The ratio 1.55×10^22 / 2×10^21 = 7.8, and 1.55×10^22 / 0.7×10^21 = 22. The measured Hall densities are 8 to 22 times lower than the full-d1 value, which is not "reasonable agreement" by any common standard. A consistent reading exists: the XPS Ta4+ fraction of 10.7% (Fig. 2) multiplied by 1.55×10^22 gives ≈ 1.7×10^21 cm^-3, close to the 11.4 nm film; that is a different comparison and is not the one the paper makes. The 32.5 nm film is a factor of 2.4 below even that. [28] (full text) gives about 1.7×10^22 cm^-3 for one electron per unit cell (1/(4.007 Å)^3 = 1.55×10^22 cm^-3, the paper's value); [29] was read as an abstract only [C-001, C-007].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Fig. S9c, Fig. 2; arithmetic above
- **Summary:** Measured n is 8-22 times below ntheory; matches only if scaled by the Ta4+ fraction.

### E-04: Room-temperature mobility ≈ 25 cm²/Vs, rising on cooling

**Check.** Fig. S9b: μ ≈ 20 (11.4 nm) and ≈ 35 (32.5 nm) cm²/Vs at 300 K, so ≈ 25 is a fair average, rising monotonically to ≈ 730 and ≈ 1060 cm²/Vs at 100 K (read ±10%). The range shown is 100-300 K only. The rise by a factor of 20-30 over 200 K is large and matters for E-07.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S9b
- **Summary:** About 25 cm²/Vs at 300 K, rising on cooling to 100 K.

### E-05: Conduction dominated by the STA layer at 100-300 K

**Check.** A linear negative Hall slope with n ≈ (0.7-2.4)×10^21 cm^-3 (Fig. S9c) and ρ of order 10^-4 Ω cm (Fig. 3a) fits a degenerate metallic film that carries most of the current while the STO substrate is insulating, as it is at these temperatures. The film's sheet density (2×10^21 cm^-3 × 11.4 nm ≈ 2×10^15 cm^-2) is about 20 times the fitted 2DEG density (≤ 1.1×10^14 cm^-2, Fig. 6d). The paper gives no 2DEG mobility above 20 K. Recomputed for the 11.4 nm film at 300 K: the film carries t/ρ = 11.4 nm / 1.05×10^-4 Ω cm ≈ 1.1×10^-2 S per square; an interface channel with n = 10^14 cm^-2 would carry 1.6×10^-4 S (about 1.5%) at μ = 10 cm²/Vs, the typical room-temperature value for STO-based electron systems [C-001], but 4.8×10^-3 S (about 30%) if μ were 300 cm²/Vs. The conclusion that the film dominates is therefore an inference from the linear Hall response and from the low mobilities expected at 300 K, reasonable and not tested; the single-band mobility of Fig. S9b is computed from the same ρ and n and is not independent evidence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, Fig. S9; C-001
- **Summary:** A metallic film dominates the Hall response at 100-300 K, as an inference from linearity.

### E-06: Nonlinear Hall as evidence for hole- and electron-like carriers

**Claim (verbatim).** "provides clear evidence for multi-channel conduction involving coexisting hole- and electron-like charge carriers" (p. 9; Fig. 6a; Abstract)

**Internal evidence.** In Fig. 6a (11.4 nm, 2-20 K) Rxy(B) is nonlinear with the same negative sign at all fields: for the 2 K curve the slope grows from about 0.6 Ω/T below 2 T to about 1.05 Ω/T above 5 T (read from the figure, ±10%). A single-band Hall response is linear, so more than one carrier type is indicated. In the Drude multi-carrier model, carriers of one sign cannot give a slope that grows with field (the low-field Hall coefficient is never smaller in magnitude than the high-field one, by the Cauchy-Schwarz inequality; a numerical scan of three same-sign carriers confirmed it), so this curvature requires contributions of opposite sign. That part is established, and [28] draws the same inference from the same curvature [C-001]. Not established: [28] adds that such a hole-like response, "despite no physical hole-like pockets, can be attributed to portions of the Fermi surface with negative curvature" [C-001], so the nonlinearity alone does not show separate parallel channels; no joint fit with Rxx(B) and no gate series is shown; and in the fit the 2DEG sign is imposed (s2DEG = +1, Eq. 3-4) and its parameters depend on the fixed film values (E-07).

**Literature.** [28] reports the same assignment from the same curvature ("low field slope smaller than the high-field slope" indicates "one of the dominant carriers to be hole-like"), with a fit it calls semi-qualitative and the "estimated error in the stated numbers is likely large" [C-001].

**Strongest reading.** Carrier contributions of both signs are indicated by the curvature in a multi-carrier picture; separate parallel channels are not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a, Eqs. 3-4; C-001
- **Would settle it:** a gated or depth-resolved Hall series, or Hall and MR fitted jointly with free film parameters.
- **Summary:** The curvature indicates carriers of both signs; separate parallel channels and the fitted values are not shown.

### E-07: Fixing parameters ensures a unique, physically meaningful fit

**Claim (verbatim).** "to ensure a unique and physically meaningful convergence" (p. 10; Eqs. 3-4)

**Internal evidence.** Of the six parameters, nSTA and μSTA are fixed at their 300 K values (μSTA ≈ 25 cm²/Vs) and μSTO ≈ 1000 cm²/Vs (p. 10). (1) The paper itself says the film mobility "increases monotonically upon cooling" (p. 8), and Fig. S9b shows it at 730-1060 cm²/Vs by 100 K (E-04), so the 300 K value is not a 2-20 K value by the paper's own account. (2) The three fitted channels cannot carry the measured current, whichever channel does carry it (B-04). For the 11.4 nm film: the film at 25 cm²/Vs, 2×10^21 cm^-3 and 11.4 nm gives ≈ 1×10^-2 S per square; the fitted 2DEG (n2DEG ≈ 0.3×10^14 cm^-2, μ ≈ 3050 cm²/Vs) ≈ 1.5×10^-2 S; the substrate channel (10^16 cm^-3, 1000 cm²/Vs) ≈ 8×10^-2 S even if the whole 0.5 mm substrate conducted (E-09). The sum is at most about 0.1 S per square, against 32-38 S measured at 2 K (ρ0 = 3.53×10^-8 Ω cm in Table S1 over 11.4 nm gives 32 S; Fig. 3c, ≈ 3×10^-8 Ω cm, gives 38 S): a factor of 300 or more. So the channels as fitted are not the ones that carry the current, and the Hall fit and the resistivity describe different conductors. The paper does not say how the volume densities nSTA and nSTO and the sheet density n2DEG are combined in Eq. 4, so the sums depend on that assumption. Fixing parameters reduces the free parameters but does not make the solution unique or physical, and no parameter errors, starting-value tests or goodness of fit are given (P-2, P-3, P-29, P-30).

**Literature.** [28] makes the same kind of estimate and calls its errors large [C-001]; [62] concerns STO and was checked by metadata only.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 8, Fig. S9b; paper: Eqs. 3-4, Fig. 6c, 6d; paper: Fig. 3c, Table S1
- **Would settle it:** a fit with μSTA and nSTA free, or a joint fit with Rxx(B).
- **Summary:** The 300 K film mobility is held at 2-20 K against the paper's own statement that it rises on cooling.

### E-08: Eq. 3 reproduces the Hall data with high accuracy

**Check.** The curves in Fig. 6a lie on the data. With about six parameters and a smooth nonlinear curve this does not discriminate the model; the same curve can be matched by other parameter sets, and given the conflict in E-07 the parameter set is not constrained. The statement about the curves is correct as read.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a
- **Summary:** The curves coincide with the data; this is weak evidence for the model.

### E-09: nSTO ≈ 10^16 cm^-3 matches oxygen-deficient STO

**Check.** A bulk density of 10^16 cm^-3 is typical of lightly oxygen-deficient STO and is quoted in [28] [C-001]; the cited [63], [64] were not read. The value is a fitted parameter of weak sensitivity: the substrate channel with μ ≈ 1000 cm²/Vs and 10^16 cm^-3 over the full 0.5 mm substrate thickness carries at most ≈ 8×10^-2 S per square (10^16 cm^-3 × e × 1000 cm²/Vs × 0.05 cm), far below the 32-38 S measured at 2 K (E-07).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 10; C-001
- **Summary:** The value is in the expected range for oxygen-deficient STO.

### E-10: n2DEG nearly temperature independent

**Check.** Fig. 6d: for the 11.4 nm film n2DEG rises from ≈ 0.3×10^14 cm^-2 at 2 K to ≈ 1.0×10^14 cm^-2 near 12 K; for the 32.5 nm film from ≈ 0.25×10^14 to ≈ 1.14×10^14 cm^-2 (read ±15%). That is a factor of 3-4.5 change, not a "slight decrease". The text says "slight decrease with cooling", which describes the direction but not the size; a factor of 3-4 is not nearly constant.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** E-07
- **Basis:** paper: Fig. 6d
- **Summary:** n2DEG changes by a factor of 3-4.5 between 2 and 12 K.

### E-11: "Exceptionally high" mobility ∼ 3000 cm²/Vs

**Claim (verbatim).** "an exceptionally high carrier mobility of ∼ 3000 cm2 V−1 s−1" (p. 10; Fig. 6c; Abstract)

**Internal evidence.** μ2DEG ≈ 2900-3050 cm²/Vs at 2 K (Fig. 6c) is the output of a six-parameter fit with the film parameters fixed (E-07) and the carrier sign assumed (E-12). It is not measured by a Hall or gated experiment on the interface, and it is not given an uncertainty. A 2DEG with n ≈ 0.3×10^14 cm^-2 and μ ≈ 3000 cm²/Vs has a sheet conductance of ≈ 1.4×10^-2 S per square, about 4×10^-4 of the measured 32-38 S per square at 2 K (E-07). The fitted 2DEG is a minor channel in the model, and its parameters depend on the film and substrate parameters that were fixed (E-07); a film mobility different from 25 cm²/Vs would be expected to change the fitted 2DEG values (not tested here). The temperature dependence of n2DEG (E-10) shows the output is not stable.

**Literature.** [28] finds a 2DEG of about 10^13 cm^-2 with μ ≈ 3700 cm²/Vs and MR up to ≈ 40,000% [C-001]; so a similar mobility is reported there, from a similar fit. "Exceptionally" is relative to [28] and to LAO/STO (E-13).

**Strongest reading.** A fitted mobility of order 10^3 cm²/Vs for the minor channel, conditional on E-07.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-07
- **Basis:** paper: Fig. 6c, 6d, Eq. 3-4; C-001
- **Would settle it:** a Hall and MR joint fit with free film parameters, or a gated measurement.
- **Summary:** A fit output that depends on fixed film parameters and an assumed sign.

### E-12: An emergent hole-like 2DEG at the interface

**Claim (verbatim).** "an emergent hole-like 2DEG at the STA/STO interface" (Conclusions; Abstract)

**Internal evidence.** Three assumptions enter the fit: a second channel, its positive sign (s2DEG = +1, imposed) and its location at the interface. The curvature of Fig. 6a does point to a contribution of opposite sign (E-06), so the sign is not arbitrary, and hole-like Hall slopes are commonly reported for high-mobility STO 2DEGs [C-001]; but a negative-curvature region of the film's own Fermi surface would give the same curvature [C-001]. Nothing in the data places the carriers at the interface rather than in the oxygen-deficient STO surface layer or in the STA film, and the fitted n2DEG ≈ 0.3-1×10^14 cm^-2 varies strongly with T (E-10). No thickness dependence beyond two films, no gate and no depth probe is given.

**Literature.** [28] makes the same assignment from the same type of fit [C-001].

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-06, E-07
- **Basis:** paper: Eq. 3-4, Fig. 6a-d; C-001
- **Would settle it:** a gated or depth-resolved Hall series, or a film on an insulating substrate with the same protocol.
- **Summary:** An opposite-sign carrier is indicated; its separation as a 2DEG at the interface is assumed.

### E-13: Mobility an order of magnitude above oxide 2DEGs

**Check.** The paper compares 3000 cm²/Vs with [14, 30, 31]; the figure used is a LAO/STO value of order 10^2-10^3 cm²/Vs. [28] states that STO 2DEGs can exceed 10^5 cm²/Vs at low temperature, and gated STO-based 2DEGs of that kind are well known; [29] reports STA/KTO at 430 cm²/Vs; [43] reports SrNbO3 MR up to 150,000% (C-006, abstract only). A comparison with "conventional oxide 2DEGs" that leaves out the high-mobility cases is selective, and the paper's own value is a fit output (E-11). The claim therefore fails as a general comparison. I could not verify the LAO/STO value from [31] (abstract unavailable).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-11
- **Basis:** paper: Fig. 6c, p. 10; C-001; C-006; C-007
- **Would settle it:** a table of mobilities of the oxide 2DEGs used for comparison.
- **Summary:** Ignores STO 2DEGs above 10^5 cm²/Vs; the 3000 value is a fit output.

### E-14: Consistent with other STA films and 5d oxides [29, 65]

**Check.** [29] (STA/KTO) reports a highest mobility of 430 cm²/Vs (abstract only; C-007). A mobility of ≈ 3000 cm²/Vs is about 7 times that, not comparable. The [65] reference was not opened. "Consistent with previous reports on epitaxial STA thin films" matches film mobilities of order 10^1-10^2 cm²/Vs, which are the 300 K values (Fig. S9b), not the 2 K fit result.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Blocked by:** E-11
- **Basis:** paper: p. 10; C-007
- **Summary:** The cited STA/KTO maximum is about 7 times lower than the claimed value.

## Group E summary

- Verdicts: 5 Supported, 6 Partially Supported, 1 Unsupported, 2 Contradicted
- Claims that other groups depend on: E-11 (F-05), E-12 (D-13)
- Registry changes made in this phase: none
