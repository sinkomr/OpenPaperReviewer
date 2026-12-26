# Group D: muSR

### D-01: No oscillation

**Claim (verbatim).** "a coherent oscillation, a typical characteristic of magnetic materials with a long-range order [76–78], is absent in the ZF-µSR of BMTO" (Sec. III.D, p. 6; Fig. 4(a))

**Internal evidence.** Fig. 4(a), 0.3 K to 8 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(a)
- **Summary:** No oscillation is visible at any temperature shown.

### D-02: Field not too large

**Check.** Dipole estimate (mu0/4pi) mu/r^3 with mu = 1 muB, r = 2.5 A gives 0.06 T; 5 muB gives 0.3 T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Moments of order 1-5 muB at Angstrom distances give fields of order 0.1 T or a few times that, within the range of the method.

### D-03: Onset and upturn of rates

**Claim (verbatim).** "both λf and λs start to increase below T ≈ 8 K and exhibit a sharp upturn at TN ≈ 3 K" (Sec. III.D, p. 6; Fig. 4(b,c))

**Internal evidence.** lambda_f: 4.8 (3.3 K), 7 (2.9 K), 18 (2 K), 45 (1.5 K). The T_N arrow is at 3.3 K.

**Strongest reading.** Rates rise below 8 K, steeply between 3 and 1.5 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b,c)
- **Would settle it:** Rates with a denser grid around T_N.
- **Summary:** The rise below 8 K is shown; lambda_f passes smoothly through 3 K and steepens below it.

### D-04: Low-temperature plateau

**Check.** Fig. 4(b).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** lambda_f is about 40-50 us^-1 from 0.3 to 1.5 K.

### D-05: Ratio of rates

**Claim (verbatim).** "In particular, below TN, λf is almost two orders of magnitude larger than λs" (Sec. III.D, p. 6)

**Internal evidence.** 7/0.42 = 17; 18/0.43 = 42; 48/0.63 = 76.

**Strongest reading.** The ratio is 10-100 below T_N.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(b,c)
- **Would settle it:** Reword to T below 1.5 K.
- **Summary:** Fig. 4(b,c) gives ratios of about 17 at 2.9 K and 40 at 2 K; about 60-95 below about 1.5 K.

### D-06: Persistent spin fluctuations

**Claim (verbatim).** "in the magnetically ordered state of BMTO, the zero-field µSR spectra reveal persistent spin fluctuations that are significantly larger than those of most frustrated magnets with different magnetic lattices" (Abstract; Sec. III.D)

**Internal evidence.** At 0.3 K, A_f is about three times A_s (stated), against 2:1 for a fully static powder; lambda_s is only 0.6 us^-1. A static Lorentzian spread with a = 48 us^-1 is a half width a/gamma_mu = 48/851.6 T = 56 mT, the size expected for about 1 muB moments (D-02). The wTF result quoted gives a 66 percent static volume (temperature not stated). In favour of the paper: 66 percent would give a static fast fraction of only 2/3 x 0.66 = 0.44 against A_f about 0.75, and no Kubo-Toyabe dip is seen; a distribution of widths can remove the dip, and no static fit was tried.

**Literature.** Static field spreads and fluctuations are told apart by their different response to a longitudinal field [C-005].

**Alternatives.** (i) Static, broadly distributed fields from site disorder and short-range order, with a slowly relaxing 1/3-type tail: not excluded. (ii) Fast fluctuations with no static field: the reading in the paper; disfavoured by the tail-like slow component and the static fraction.

**Standard practice.** P-13: ZF plus LF at base temperature, and a fit with a static relaxation function.

**Strongest reading.** Some spin dynamics persists to 0.3 K (lambda_s about 0.6 us^-1, comparable with the other entries of Table III), alongside a large internal-field spread of unresolved nature.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-005
- **Would settle it:** LF decoupling scan at 0.3 K (fields of 0.05 to 1 T). Full recovery of the asymmetry near 0.3-0.6 T would show static fields; persistence of the fast decay would support fluctuations.
- **Summary:** The large rate is lambda_f, which in a disordered ordered magnet is naturally a static field spread; no low-temperature decoupling test separates the two.

### D-07: Largest rate

**Claim (verbatim).** "In BMTO, λf reaches about 48 µs−1 at base temperature (0.3 K), which is the largest value among the known frustrated systems" (Sec. III.D, p. 6; Table III)

**Internal evidence.** Table III mixes S = 1/2 and S = 5/2 compounds; for a given geometry the field felt by the muon scales with the moment.

**Alternatives.** lambda_f may be a static width (D-06), not comparable with dynamic rates.

**Standard practice.** P-9.

**Strongest reading.** 48 us^-1 exceeds the other nine values listed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table III
- **Would settle it:** A systematic comparison of like quantities, or restriction to the listed compounds.
- **Summary:** A ten-entry list is not a survey, and it compares rates of different origin and different spin sizes.

### D-08: LF robustness

**Claim (verbatim).** "the µSR spectrum in a 0.8 T longitudinal field is almost identical to that collected in a zero-field condition, implying that muon spins cannot be decoupled… Therefore, in BMTO spin fluctuations are relatively robust against the external field" (Sec. III.D, pp. 6-7; Fig. 4(a) inset)

**Internal evidence.** The inset is labelled T = 8 K, where lambda_f is about 1 us^-1.

**Literature.** [C-005].

**Alternatives.** At base temperature the fields may be static.

**Standard practice.** P-13.

**Strongest reading.** At 8 K the relaxation is dynamic.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(a)
- **Would settle it:** LF spectra below T_N.
- **Summary:** The LF data were taken at 8 K, above T_N, so they show fast paramagnetic fluctuations and say nothing about the ordered state.

### D-09: Static volume fraction

**Claim (verbatim).** "according to the weak-transverse-field µSR measurements, the estimated static magnetic volume fraction of BMTO is close to 66%" (Sec. III.D, p. 7)

**Internal evidence.** Given as support for persistent fluctuations, although a static fraction is evidence of static moments.

**Standard practice.** P-6.

**Strongest reading.** As stated.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III.D
- **Would settle it:** Fig. S10 with the temperature dependence.
- **Summary:** The data are in Fig. S10; temperature and analysis are not stated.

### D-10: Frustration ratio comparison

**Claim (verbatim).** "In BMTO, f = 5.3 is larger than that of other frustrated magnets with a long-range order (see Table III)." (Sec. III.D, p. 6; Table III)

**Internal evidence.** 15.9/3 = 5.3 (6.4 with T_N = 2.5 K).

**Literature.** Ref. [12] reports T_N about 15 K and f about 8 for Na2IrO3 [C-002]; ref. [87] confirms order at 15.3 K by zero-field muSR oscillations [C-003]. The arXiv version of ref. [90] gives theta = 7.4 K and ferromagnetic order at 6.3 K, so 7.4/6.3 = 1.2 [C-004].

**Alternatives.** The published version of ref. [90] may differ; the Na2IrO3 point does not depend on it.

**Standard practice.** P-10.

**Strongest reading.** f = 5.3 is moderate.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002; C-003; C-004
- **Would settle it:** Correct Table III.
- **Summary:** Na2IrO3, listed with f infinite, orders at 15 K with f about 8; Ba2La2NiW2O12, listed with f 4.1, is a ferromagnet with theta/Tc about 1.2.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-06
- Registry changes made in this phase: none
