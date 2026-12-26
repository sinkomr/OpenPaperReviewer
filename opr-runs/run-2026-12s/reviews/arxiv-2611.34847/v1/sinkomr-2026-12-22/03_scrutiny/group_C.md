# Group C: Transparency of the cap

### C-01: cap indistinguishable from substrate

**Claim (verbatim).** "A Te-on-GaAs witness shows the cap to be optically indistinguishable from bare substrate" (Abstract; Sec. V; VIII)

**Internal evidence.** Sec. VII gives |sigma_c delta| a median of 1.2 mS, 2.4 times the floor, and says it is dominated by the imaginary part. The 'consistent with zero' test in Sec. V uses only Re Gs (-0.43 +/- 0.48 mS). |T| alone is blind to phase at first order. Fig. 4 shows |T| rising to 1.11.

**Literature.** Te bound charge gives only about 0.03 mS at 1 THz for 25 nm and an assumed index of 5 (reviewer's estimate), so the 1.2 mS is probably not the cap; the substrate thickness difference predicts 0.95 mS (B-03).

**Alternatives.** The signal may be a substrate mismatch and not the cap; then the witness has not measured the cap at all.

**Standard practice.** P-4, P-9, P-13.

**Strongest reading.** Re part of the witness admittance is near zero at the 0.5 mS level and |T| is within about 11 % of 1.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. VII (median 1.2 mS), Sec. IV (floor), Fig. 4
- **Would settle it:** Thickness-matched or thickness-corrected witness measurements on two or more pieces.
- **Summary:** The paper's own witness admittance (median 1.2 mS) exceeds its 0.5 mS floor.

### C-02: witness transmission 1.00 ± 0.04

**Claim (verbatim).** "transmitting 1.00 ± 0.04 of the substrate amplitude between 0.2 and 1.5 THz" (Abstract; Sec. V; Fig. 4 caption)

**Internal evidence.** Read from the vector curve: minimum 0.958, maximum 1.107 at 1.34 THz, mean 1.033, standard deviation 0.039, fraction outside 0.96-1.04 = 0.42. The curve rises steadily with frequency. The caption says "over the whole band".

**Literature.** Not applicable.

**Alternatives.** 1.00 +/- 0.04 may be meant loosely as mean and spread; the mean is 1.03.

**Standard practice.** P-9, P-10.

**Strongest reading.** |T| = 1.03 +/- 0.04 (mean, standard deviation), range 0.96-1.11.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Would settle it:** State mean, range and the origin of |T| > 1.
- **Summary:** Fig. 4 has mean 1.033 and reaches 1.11; 42 % of the band is outside 1.00 +/- 0.04.

### C-03: bound on the neglect error

**Claim (verbatim).** "which limits the error from neglecting it to 3.6 % for the 90 nm film, although the same estimate reaches 48 % at 25 nm" (Abstract; Sec. V, Eq. (15); VIII)

**Internal evidence.** Eq. (15) puts the 0.5 mS floor, not the measured |sigma_c delta| (1.2 mS), into Eq. (13). With 1.2 mS the same arithmetic gives about 9 %, 20 % and above 100 %. For A639, Fig. 8(b) shows the Re deviation above 3.6 % over about half the band, up to 9.3 %, and the Eq. (13) bound reaching 18 %. Sec. VII reports a median of 4.8 %.

**Literature.** Not applicable.

**Alternatives.** 3.6 % is a floor-based estimate of the Re part only; it is not a limit.

**Standard practice.** P-8, P-10.

**Strongest reading.** Ignoring the cap shifts Re Gs of the 90 nm film by a median near 5 %, up to about 9 %, and the complex value by up to about 18 %.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (13), Sec. VII, Fig. 8(b)
- **Would settle it:** Quote the bound from the measured complex sigma_c delta, per frequency.
- **Summary:** The paper's own Fig. 8 shows errors above 3.6 %: median 4.8 %, maximum about 9 % (complex about 18 %).

### C-04: cap negligible at 60 and 90 nm

**Claim (verbatim).** "so the cap may be neglected at the two larger thicknesses but not at the smallest" (Sec. V)

**Internal evidence.** With the measured witness admittance, |Gw|/|Gs| has a median near 10 % at 90 nm and 22 % at 60 nm (0.5-1.2 THz). Re-only shifts are 4.8 % and 6.9 %.

**Literature.** Not applicable.

**Alternatives.** Eq. (15) and the descriptors concern Re Gs only, where the median shifts (4.8 %, 6.9 %) support neglect as an approximation. If the witness signal is substrate mismatch (B-03), the true cap bias could be far smaller; that has to be shown.

**Standard practice.** P-2.

**Strongest reading.** The Re part at 60 and 90 nm changes by a few percent; the complex value by about 10-20 %.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6 (gray, curves), Eq. (15), Sec. VII
- **Would settle it:** Same as C-03.
- **Summary:** At 60 nm the complex bias is about 20 %.

### C-05: Hoefer shunt

**Check.** Ref. 12 (opened, arXiv:1506.06598) gives about 200 Ohm for 6 nm, far above bulk Te, and attributes it to Te layers near the Bi2Te3 interface [C-001]. 1/800 - 1/1000 = 0.25 mS as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cited paper reports this.

### C-06: witness replaces handbook values

**Claim (verbatim).** "Measuring σ̃c δ on a witness grown in the same run replaces the handbook values with a measurement" (Sec. V)

**Internal evidence.** The paper argues that Te on Bi2Te3 is not bulk-like, citing a shunt at that interface, and then measures Te on GaAs. Sec. IV says the references come from the same wafer; it does not say the witness cap was grown in the same run.

**Literature.** Ref. 12 speculates that strain or polarizability exerted by the adjacent Bi2Te3 causes the excess conduction [C-001], which a GaAs surface does not supply.

**Alternatives.** Sec. V gives the interface term as about 0.25 mS (dc), below the floor: about 2 % and 4 % of the 90 and 60 nm conductances. The witness still does not measure it, and at 25 nm it is about a quarter of the signal.

**Standard practice.** P-15.

**Strongest reading.** The witness measures the optical response of Te deposited on GaAs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. V; C-001
- **Would settle it:** Compare capped and freshly decapped pieces of one film, or vary cap thickness on Bi2Te3.
- **Summary:** A Te-on-GaAs witness cannot reproduce the Te/Bi2Te3 interface conduction the paper itself invokes.

### C-07: reference switch

**Check.** Reconstructing the bare-referenced curves (no cap term) from Figs. 4 and 6 and refitting gives changes in A, nu0, Gamma of at most 7 % and in the median of -12, -18 and -1 %. This tests two inversions that both omit the cap term, not the size of the cap bias (B-09).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Reproduced: descriptors within 7 %, median within 18 %.

## Group C summary

- Verdicts: 2 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03
- Registry changes made in this phase: none
