# Phase 3: Group D, Scaling analysis

### D-01: Power-law fits

**Check.** Fig. 5a: points below 100 K follow the lines. rho_xx spans only about 28-40 uOhm cm, so this describes the data and does not test a law.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III, Fig. 5a, Table I
- **Summary:** The low-temperature points follow the fitted lines, over a short range.

### D-02: Both mechanisms from alpha

**Check.** alpha restates the two-term fit (2 b rho^2/(a rho0 + b rho^2) gives about 1.4 and 1.65 for 20 and 70 nm). Temperature dependence of M or phonon scattering also changes alpha.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III
- **Would settle it:** The separation tests under D-09.
- **Summary:** An exponent from a temperature sweep of one film is suggestive, not a separation of mechanisms.

### D-03: Side jump negligible

**Claim (verbatim).** "the estimated extrinsic side-jump contribution is on the order of 10 Ω−1 cm−1 for MnPt3 films, which is negligible compared with the measured AHC" (Sec. III)

**Internal evidence.** e^2/h = 3.87e-5 S; divided by a = 3.9e-8 cm this is 993 S/cm; times 0.01 gives 10 S/cm. The arithmetic is right; the ratio is not derived for MnPt3.

**Literature.** The formula is as in Onoda et al. (C-003), which calls the side jump of order (e^2/h)(eSO/EF). The paper cites [52-55] for the ratio; their titles concern other compounds (not opened).

**Alternatives.** Pt is a heavy 5d element with spin-orbit energy of several tenths of an eV (reviewer recall, unverified). A ratio of 0.05-0.1 would give 50-100 S/cm.

**Standard practice.** A first-principles side-jump estimate, or a statement of which fitted term carries it (P-10).

**Defence (Phase 7).** The paper's Eq. 2 (p. 5) has the two-term form in which Tian et al. (C-002, Eq. 2A) place the side jump from impurities in the rho_xx0 term, not in the rho_xx^2 slope. So a larger side jump from impurities would be part of the fitted extrinsic value, not of b1, and the intrinsic trend and dominance would not change. A phonon-induced side jump is covered by the assumption tested under D-09.

**Strongest reading.** The size of the side jump is not established for MnPt3; the a1 term is skew scattering plus impurity side jump.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, Eq. 2, p. 5; C-002; C-003
- **Would settle it:** A side-jump calculation for MnPt3, or eSO/EF from its band structure.
- **Summary:** The ratio of 0.01 is not justified for MnPt3, though impurity side jump would fall in the extrinsic fit term, leaving the slope unchanged.

### D-04: Why the fit stops at 60 K

**Check.** Fig. 4a: rho_A increases monotonically from 10 to about 150 K in every film. What happens above 60 K in Fig. 5b is a gradual fall below the straight line.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Would settle it:** Say that the data depart from linearity above 60 K.
- **Summary:** rho_A keeps rising from 60 to about 150 K; it only leaves the fitted line.

### D-05: Cause of the departure

**Check.** Ms(T) was not supplied. The 0.1 T M(T) of Fig. 2 falls by about 10 % between 60 and 150 K, so a change of magnetization is possible; it is not at saturation field.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III
- **Would settle it:** Fig. S14 and the fit redone with rho_A/M.
- **Summary:** Ms(T) is in the missing Fig. S14.

### D-07: Intrinsic AHC rises with thickness

**Claim (verbatim).** "The intrinsic AHC increases as the film thickness increases" (Abstract; Sec. III, Table I, Fig. 5f)

**Internal evidence.** b1 = 180, 251, 288, 333 S/cm (d1 agrees because Eq. 3 is the same fit rewritten, not a second test). The measured total at 10 K also rises, 268 to 419 S/cm, while rho_xx0 stays 28.5-30 uOhm cm, so something other than residual scattering changes. The quoted errors of 4-8 S/cm are fit errors only.

**Literature.** Tian et al. established the form with thickness-tuned Fe films of constant magnetization (C-002).

**Alternatives.** Phonon-induced side jump or skew scattering, thickness-dependent Pt-cap shunting, composition (A-02) or magnetization could enter b1.

**Standard practice.** See D-09.

**Strongest reading.** The anomalous Hall conductivity at 10 K and its low-temperature fit slope increase with thickness. The trend is robust to offsets common to all films; the absolute intrinsic values are not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Abstract; Sec. III, Table I, Fig. 5f
- **Would settle it:** Scaling with rho_xx0 varied independently (disorder series) at fixed thickness and strain.
- **Summary:** The total conductivity and the fitted slope rise, but the slope is not shown to equal the intrinsic Berry-curvature conductivity.

### D-08: Extrinsic AHC thickness-independent

**Claim (verbatim).** "the extrinsic AHC is thickness-independent" (Abstract; Sec. III, Fig. 5f)

**Internal evidence.** a1/rho_xx0 = 88.5, 98.8, 83.7, 86.1 S/cm; the fit errors on a1 give about +/-4 to 8. The 30 nm value sits about 2 sigma high; there is no monotonic trend.

**Literature.** As D-07.

**Alternatives.** The split depends on the model (D-09).

**Standard practice.** Error bars on Fig. 5f (P-2).

**Strongest reading.** As written, read as a statement about the fitted skew-scattering term.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Abstract; Sec. III, Fig. 5f
- **Summary:** Within the two-term model a1/rho_xx0 is 84-99 S/cm with no trend.

### D-09: Intrinsic mechanism dominates

**Claim (verbatim).** "The scaling analysis suggests that the intrinsic Berry-curvature mechanism dominates the observed AHE, while the extrinsic contributions are much smaller." (Abstract; Sec. III-IV, Fig. 5, Table I)

**Internal evidence.** The fits use 10-60 K, where rho^2 grows by only 23-30 % (e.g. 897 to 1170 (uOhm cm)^2 for 20 nm); the intercept is extrapolated more than three spans away. Fixed coefficients require constant magnetization and no phonon skew term. Reviewer sensitivity test on 20 nm: if rho_A is depressed by 1-2 % by magnetization loss at 60 K, b1 goes from 180 to 191-202 S/cm; a phonon term as large as the impurity skew term would move b1 by about 40 S/cm (sign unknown). The flat "intrinsic" points of Fig. 5d, e are the fit residual (D-10). The 50 nm panels are inconsistent (C-04).

**Literature.** Tian et al. needed a phonon term in general and found it small in Fe, with M nearly constant (C-002). Onoda et al. place intrinsic dominance at resistivities above about 1-10 uOhm cm (C-003), which these films satisfy. Markou et al. calculate, for bulk MnPt3, about 1200 S/cm at EF (read from their Fig. 2c, C-001), 3.6 to 7 times the fitted values; the paper does not discuss this.

**Alternatives.** Phonon-induced terms; disorder or off-stoichiometry explaining the gap to theory. Side jump from impurities falls in the a1 term (C-002, D-03).

**Standard practice.** Independent variation of rho_xx0, Ms-normalized fits, phonon term (P-8).

**Strongest reading.** The slope term, intrinsic if phonons add nothing to it, is probably the larger part, roughly half to 80 % on the sensitivity above.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Table I; C-002; C-001
- **Would settle it:** A disorder series with M(T)-corrected TYJ fits including the phonon term.
- **Summary:** A dominant fitted slope term is likely, but the split rests on a narrow fit range and untested assumptions.

### D-10: Intrinsic term temperature-independent

**Check.** The extrinsic part is calculated from c1 and rho_xx0 and the intrinsic part is the measured total minus it. With a good linear fit the remainder is constant by construction. Fig. 5d, e display fit quality only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III, Fig. 5d, e
- **Would settle it:** Say these are fit decompositions.
- **Summary:** The extrinsic trend is computed from the model, so the flat intrinsic part is not an independent check.

### D-11: Conductivity form

**Check.** From Eq. 2, sigma = rho_A/rho^2 = a1 sigma_xx^2/sigma_xx0 + b1. Eq. 3 writes minus both terms, which gives a negative conductivity with c1, d1 > 0. The values and plots are positive.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Eq. 2, Eq. 3, Table I
- **Would settle it:** Correct the signs or state the convention.
- **Summary:** Eq. 3 has both signs reversed for the positive c1 and d1 of Table I.

### D-12: Intrinsic fraction

**Check.** 180/268.5 = 67 %, 333/419 = 79.5 %. The fraction carries the assumptions of D-09 and no uncertainty.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III
- **Would settle it:** Quote as model-dependent with a range.
- **Summary:** The arithmetic gives 67-80 % within the model; the model uncertainty is much larger than quoted.

### D-13: Phase diagram support

**Check.** Not supplied. sigma_xx of about 3.3e4 S/cm lies in the range where intrinsic behaviour is commonly expected (C-003), which locates the films but does not split the signal.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III
- **Would settle it:** Fig. S16.
- **Summary:** Fig. S16 was not supplied.

## Group D summary

- Verdicts: 2 Supported, 6 Partially Supported, 1 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: D-03, D-09
- Registry changes made in this phase: the intrinsic and extrinsic statements were split into D-07 and D-08; no claim D-06 exists
