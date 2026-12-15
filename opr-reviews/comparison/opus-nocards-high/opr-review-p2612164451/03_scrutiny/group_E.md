# Group E: Hall effect and multi-carrier analysis

Re-read: Sec. III.B pp. 8-10, Eqs. (3)-(4), Fig. 6 (rendered at 200 dpi), Fig. S9, Fig. 3(c), Fig. 4(a), Table S1.

### E-01: Linear negative Hall at 100-300 K

**Check.** Fig. 6(b) and Fig. S9(a): straight lines through the origin with negative slope at 100, 200, 300 K for the 11.4 nm film. As stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-02: n ~2e21 cm^-3, temperature-independent

**Check.** Recomputed from Fig. 6(b), n = B/(e t Rxy): 9 T, 11.4 nm, 2.05 Ohm at 300 K gives 2.4e21 cm^-3; 2.5 Ohm at 100 K gives 2.0e21 cm^-3, matching Fig. S9(c) (1.9-2.4e21). The 32.5 nm film has 0.7e21 cm^-3 (Fig. S9(c)), not mentioned in the text; the statement holds for the 11.4 nm film. No uncertainties (P-3).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-03: n consistent with STA/STO literature and with 1.55e22 cm^-3

**Claim (verbatim).** "This experimental value is consistent with previously reported values for STA/STO heterostructures and is in reasonable agreement with the theoretical limit of ntheory ≈ 1.55 × 1022 cm−3" (p. 8)

**Internal evidence.** 1/(4.007 A)^3 = 1.55e22 cm^-3, correct. 2e21 is 13 % of it, a factor of 7.8 below. The paper does not note that 10.7 % Ta4+ (Fig. 2(c)) times 1.55e22 gives 1.7e21 cm^-3, which would be a real consistency.

**Literature.** [28] does not report a measured STA carrier density on STO; it assumes ~1.7e22 cm^-3 (one electron per cell) [C-002]. [29] concerns STA/KTO, not STA/STO (abstract, no density) [C-007]. STA on LSAT: 5e21-1e22 cm^-3 [C-001].

**Strongest reading.** n is that of a metal but 8 times below one electron per cell; the cited sources do not report this value for STA/STO.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III.B p. 8; C-002; C-007
- **Would settle it:** a reference reporting n for STA/STO, or the Ta4+ argument made explicitly.

### E-04: At 100-300 K conduction is dominated by the STA layer

**Claim (verbatim).** "Based on these high-temperature transport characteristics, we deduce that conduction is overwhelmingly dominated by the intrinsic bulk STA layer, with parallel conduction channels such as the STA/STO interfacial 2DEG and the oxygen-deficient STO substrate playing a negligible role in this high temperature regime."

**Internal evidence.** Linear Hall shows only that one carrier type dominates the Hall response. Fig. S9(b) gives single-band mobilities of ~25 (300 K), ~100 (200 K), ~220-310 (150 K) and 740-1060 cm2/Vs (100 K). With n = 2e21 cm^-3, kF = 3.9e9 m^-1 and the mean free path l = hbar kF mu/e is 6 nm at 300 K but 190-270 nm at 100 K, 17-24 times the film thickness. A film-confined channel cannot have such a mean free path unless both surfaces scatter specularly (P-15).

**Literature.** STA on insulating substrates: mobility 0.1-0.5 cm2/Vs, rho nearly temperature-independent [C-001]; rho ~1e-4 Ohm cm and RRR ~1 on GdScO3 [C-002]. Reduced STO reaches mobilities "up to 22 000 cm2 V−1 s−1 at 4.2 K" [C-008]. These point to the STO side carrying an increasing share of the current as temperature falls, well above 20 K.

**Alternatives.** Parallel conduction in reduced STO with electron-like Hall slope also gives a linear negative Rxy if it dominates; linearity does not separate the channels.

**Strongest reading.** Near 300 K a single electron-like channel with mu ~25 cm2/Vs describes the data, plausibly mostly STA. By 100 K the extracted mobility already exceeds what an 11.4 nm film can carry.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S9(b,c); C-001; C-002; C-008
- **Would settle it:** Hall and rho(T) for STA on an insulating substrate grown identically, or for a bare STO substrate through the same growth.

### E-05: Non-linear Hall shows coexisting hole- and electron-like carriers

**Claim (verbatim).** "The emergence of this non-linear Hall response provides clear evidence for multi-channel conduction involving coexisting hole- and electron-like charge carriers." (p. 9)

**Internal evidence.** Fig. 6(a): at 2 K the low-field slope (about 0.3 Ohm/T) is smaller than the high-field slope (about 1.2 Ohm/T). In a Drude model with carriers of one sign the low-field Hall coefficient is never smaller in magnitude than the high-field one, so the shape requires a contribution of opposite sign. The inference to multi-channel transport with an opposite-sign contribution is sound within the Drude picture.

**Literature.** [28] saw the same shape in STA/STO and wrote that it "indicates one of the dominant carriers to be hole-like, which, despite no physical hole-like pockets, can be attributed to portions of the Fermi surface with negative curvature" [C-002]. The hole-like sign is therefore an effective band property, not evidence of holes.

**Alternatives.** Negative-curvature Fermi-surface sections of electron bands [C-002]; an anomalous Hall contribution from magnetic moments in reduced STO. Neither is tested (P-8).

**Strongest reading.** At low temperature at least two channels conduct, and one contributes a Hall term of opposite (hole-like) sign; whether it is carried by holes is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6(a); C-002
- **Would settle it:** angle- or gate-dependent Hall, or a mobility-spectrum analysis of sigma_xx and sigma_xy together.

### E-06: Fixed parameters of the three-carrier fit

**Claim (verbatim).** "nSTA and µSTA were fixed to the values extracted from our room-temperature Hall measurements ..., where conduction occurs predominantly through the bulk STA layer. Additionally, the low-temperature STO substrate mobility was fixed at µSTO ≈ 1000 cm2V−1s−1, consistent with established literature values for oxygen-deficient STO [28, 62]."

**Internal evidence.** The fit is at 2-20 K, but mu_STA is fixed at its room-temperature value (~25 cm2/Vs). The paper's own Fig. S9(b) shows the single-band mobility rising 30-40 times by 100 K, and the RRR of 1600-3900 (Fig. 3(d)) shows the total conductance rising about 3000 times by 2 K. Holding one channel at its 300 K mobility while the stack's conductance rises that much assigns all of the rise to the other channels by construction (P-27). The fitted outputs are then determined by what was fixed, and no test of the fixed values (P-11) is shown.

**Literature.** For mu_STO, [28] took "the order of 1,000 cm2V-1s-1" from its own resistivity analysis [C-002]; [62]'s abstract gives no mobility [C-014]; reduced STO reaches up to 22,000 cm2/Vs at 4.2 K, with strong carrier-density dependence [C-008]. [28] also fixed mu_STA at ~1 cm2/Vs from an insulating-substrate control [C-002], a value 25 times smaller than used here.

**Alternatives.** Not applicable: this is a method claim.

**Strongest reading.** The fixed values are choices that the paper's own Fig. S9(b) and Fig. 3(d) contradict at the fit temperatures; mu_STO ~1000 has partial precedent in [28].

- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. S9(b); Fig. 3(d); Sec. III.B p. 10; C-008; C-002
- **Would settle it:** a fit of rho_xx(B) and rho_xy(B) together with all six parameters free (or a mobility spectrum), with the sensitivity to the fixed values shown.

### E-07: Eq. 3 reproduces R_xy

**Check.** Fig. 6(a): the fitted curves overlie R_xy at all seven temperatures. With three free parameters on a smooth S-shaped curve this is expected (P-22); the statement is accurate as a description of R_xy. Whether the same parameters reproduce rho_xx is judged in E-09.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-08: n_STO ~1e16 cm^-3

**Claim (verbatim).** "The fitting yields an estimated substrate carrier concentration of nSTO ≈ 1016 cm−3, which matches with values reported for oxygen-deficient STO in prior literature (1016 − 1020 cm−3) [28, 63, 64]."

**Internal evidence.** Eq. (4) is written with per-channel densities but gives no thickness for the substrate channel; whether 1e16 is per cm^3 or per cm^2, and over what depth, is not stated (P-9). No uncertainty, no parameter table (P-3). The fitted density depends on the fixed mu_STO and mu_STA (E-06).

**Literature.** [28]'s own fit gave n_STO "in the range of 10^16 cm-3" [C-002]; doped STO crystals span 1e15 to mid-1e20 cm^-3 [C-008]. The value is within the literature range, so the match says little.

**Strongest reading.** A fit output whose units and depth are undefined and which depends on fixed inputs.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (4), Sec. III.B p. 10; C-002
- **Would settle it:** the full parameter table with units, the assumed substrate depth and uncertainties.

### E-09: Hole-like interfacial 2DEG with mobility ~3000 cm2/Vs

**Claim (verbatim).** "uncovering the presence of a high-mobility hole-like interfacial two-dimensional gas (2DEG) with an exceptionally high carrier mobility of ∼ 3000 cm2 V−1 s−1, conducting in parallel with the electron-like STA bulk and oxygen-deficient STO substrate." (Abstract)

**Internal evidence.** Two checks with the paper's own numbers for the 11.4 nm film at 2 K (Fig. 6(a), Fig. 4(a), Table S1, Fig. 3(c)):

1. *In-field Hall angle.* rho_xx(0) = 3.53e-8 Ohm cm, so R_sheet(0) = 0.031 Ohm; with MR = 1220 %, R_sheet(9 T) = 0.41 Ohm. R_xy(9 T) = 7.5 Ohm. So |rho_xy/rho_xx| = 18 at 9 T. In any Drude multi-carrier model |sigma_xy/sigma_xx| cannot exceed the largest mu_i B. That needs mu of at least 18/9 T = 2.0e4 cm2/Vs. The fitted channels have at most 3000 cm2/Vs (mu B = 2.7 at 9 T).
2. *Zero-field conductance.* The fitted channels give e n mu = 0.016 S (2DEG: 0.32e14 cm^-2 x 3050) plus 0.009 S (STA: 2e21 cm^-3 x 11.4 nm x 25). The STO channel adds 1.6 S if n_STO = 1e16 is per cm^2, or ~0.08 S if it is per cm^3 over a 0.5 mm substrate (the thickness is an assumption; it is not stated). The total is at most ~1.6 S, against 1/0.031 = 32 S measured, 20 to 300 times short.

The fitted parameter set therefore cannot describe the measured rho_xx; it fits R_xy only (E-07). A channel with mobility of order 2e4 cm2/Vs is required, consistent with reduced STO [C-008] and with [28]'s estimate of 5,000-10,000 cm2/Vs from the MR [C-002]. Neither a 2D nor an interfacial character is tested: no thickness scaling of n_2DEG, no gating, no angle dependence, no control without the interface (P-6, P-13, P-28). Fig. 6(d) shows n_2DEG changing 3-5 times between 2 and 20 K (E-10), unusual for a degenerate 2D gas.

**Literature.** [28] assigned the hole-like band to the 2DEG by elimination, "despite no physical hole-like pockets", and warned that "the multicarrier analysis only gives a semi-qualitative understanding ... and the estimated error in the stated numbers is likely large" [C-002]. Its DFT predicts electron transfer into STO Ti states [C-002], an electron, not hole, accumulation.

**Alternatives.** (1) A high-mobility electron channel in oxygen-reduced STO (mobility ~1e4 cm2/Vs) plus a Fermi-surface-curvature or anomalous Hall term producing the hole-like sign. (2) A 3D substrate layer rather than a 2D interface gas [C-011, C-012]. Nothing in the paper rules them out.

**Standard practice.** Fit sigma_xx(B) and sigma_xy(B) together, report parameter uncertainties and correlations, and include an insulating-substrate control (P-27, P-28). The tier-3 sign assignment needs evidence beyond a constrained fit (P-12).

**Strongest reading.** At 2-20 K the stack contains a high-mobility channel (of order 1e4 cm2/Vs or more) and a contribution of hole-like Hall sign. The specific hole-like interfacial 2D gas with mu ~3000 cm2/Vs is inconsistent with the paper's own rho_xx data.

- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a); Fig. 4(a); Table S1; Fig. 3(c); C-002; C-008
- **Would settle it:** a joint fit of rho_xx(B) and rho_xy(B) on the same sample with all parameters reported, plus the same growth on an insulating substrate.

### E-10: n_2DEG nearly temperature-independent

**Claim (verbatim).** "In the 2–20 K range, n2DEG remains nearly temperature-independent, showing only a slight decrease with cooling as expected for a metallic channel."

**Internal evidence.** Fig. 6(d): 11.4 nm, 0.32 (2 K) -> 1.02 (12 K) -> 0.58 (15 K) -> 0.96 (20 K) x1e14 cm^-2, a factor of 3.2 and non-monotonic; 32.5 nm, 0.26 -> 0.22 -> 1.14, a factor of 5.2.

**Strongest reading.** n_2DEG falls on cooling by a factor of 3-5 between 20 and 2 K, non-monotonically.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6(d)
- **Would settle it:** a corrected description with fit uncertainties.

### E-11: Mobility "consistent with" STA and 5d oxide reports [29, 65]

**Claim (verbatim).** "This high mobility is consistent with previous reports on epitaxial STA thin films and is comparable to values observed in other 5d TMOs [29, 65]."

**Literature.** [29]: "The highest mobility of 430 cm2 V−1 s−1 is observed" (STA/KTO) [C-007]; [65]: bulk CaIrO3 Dirac semimetal with "high mobility exceeding 60,000 cm2V-1s-1" [C-013]; STA on LSAT 0.1-0.5 cm2/Vs [C-001]. Only [28] (not cited here) reports "several thousand" for an STA/STO 2DEG channel [C-002].

**Strongest reading.** ~3000 cm2/Vs resembles [28]'s STA/STO multi-carrier fits; it is 7 times above [29] and far from both STA films and bulk CaIrO3.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-007; C-013; C-001; C-002
- **Would settle it:** correct comparators.

### E-12: Mobility an order of magnitude above LAO/STO

**Claim (verbatim).** "Furthermore, similar to isostructural SrNbO3, this interfacial mobility is an order of magnitude higher than that of conventional oxide 2DEGs such as the LaAlO3/SrTiO3 (LAO/STO) heterointerface [14, 30, 31]."

**Literature.** [31], the LAO/STO paper cited, reports the electron-doped interface "conducting, with extremely high carrier mobility exceeding 10,000 cm2 V-1 s-1" [C-005], above 3000. Later work traced such values in low-pO2 samples to substrate oxygen vacancies [C-011, C-012], which is the same alternative raised in E-09. [30] (STA on LSAT) contains no LAO/STO mobility.

**Alternatives.** If the comparison is with oxygen-annealed LAO/STO, typical low-temperature mobilities are lower, but the paper does not say so and cites [31]. No such source was opened in this run.

**Strongest reading.** The cited benchmark reports a higher mobility than this work.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-005; C-011
- **Would settle it:** a named LAO/STO benchmark with the same sample type, temperature and analysis.

## Group E summary

- Verdicts: 3 Supported, 3 Partially Supported, 2 Unsupported, 4 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-09 (F-03)
- Registry changes made in this phase: none
