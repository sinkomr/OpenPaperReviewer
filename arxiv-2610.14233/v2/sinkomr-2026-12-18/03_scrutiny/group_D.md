# Group D: Magnetoresistance and Kohler scaling

### D-01: Small positive MR that violates Kohler scaling

**Claim (verbatim).** "At T > 20 K, the MR is small and positive, and deviates from conventional Kohler scaling." (Abstract)

**Internal evidence.** Fig. 5(a, e, i): MR is positive, at most 0.35 % at 9 T (± 0.02) and falls with temperature (200 °C film: about 0.34 % at 20 K, 0.17 % at 250 K). Fig. 5(b, f, j): plotted against H/ρ0 the curves for 20 to 250 K do not fall on one curve; at fixed H/ρ0 the MR differs by up to a factor of about 2 between 20 and 250 K, while ρ0 itself changes by only 10 to 45 % (RRR 1.1 to 1.5), which shifts a curve along the axis by less than a factor 1.5. The violation is therefore not a matter of reading. Two cautions: the test has little leverage because ρ0(T) barely changes, and the 20 K curve may contain a WAL tail: at 10 K the WAL change of the 200 °C film is still 0.22 e²/h, which on its sheet conductance of about 100 e²/h (259 Ohm per square, Fig. 2a) is about 0.2 %, not small against the 0.34 % MR at 20 K. The abstract's "T > 20 K" excludes 20 K but Fig. 5 includes it.

**Literature.** Violations of Kohler's rule from temperature-dependent carrier density or several bands are well documented (Xu et al., C-005).

**Alternatives.** Temperature-dependent carrier density, more than one band or layer, a WAL tail at low T.

**Strongest reading.** The MR is small and positive and does not obey the plain Kohler scaling in these films. That is what is claimed.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** curves in Fig. 5(b, f, j) do not collapse by a factor of about 2, larger than the change of ρ0

### D-02: Approximate collapse with an empirical scaling factor

**Claim (verbatim).** "An approximate collapse of the MR curves between 50 and 250 K is obtained using an empirical temperature-dependent scaling factor" (Abstract)

**Internal evidence.** Fig. 5(d, h, l) and Table I. In each film n_T is fitted separately for each temperature (five free numbers per film) onto the 250 K curve, so a collapse over the upper part of the field range is expected whenever the curves have a common shape; the paper itself explains in the text that a common power law cannot fix both level and slope. At high field the 200 and 150 °C curves lie on one trace; the 100 °C panel (l) is visibly less tight; at low field (MR below 10^-3 %, near the noise floor on a log axis) all films scatter by more than an order of magnitude. The exponents of the guides differ by film (1.54, 2.36, 1.42), and the collapse is judged by eye with no goodness measure. The claim says "approximate" and "empirical", and that is what the figure shows.

**Literature.** Xu et al. (C-005) obtain n_T by the same kind of collapse and then interpret it physically; here the interpretation is explicitly withheld.

**Strongest reading.** With one free horizontal shift per temperature the MR curves from 50 to 250 K overlap approximately at fields above about 1 T; the shifts are listed in Table I.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** approximate, as stated, with one fitted shift per curve and noisy low-field tails

### D-03: The Hall density alone does not account for the scaling

**Claim (verbatim).** "indicating that changes in the Hall-derived carrier density alone cannot account for the observed scaling behavior" (Abstract)

**Internal evidence.** The normalised Hall density n(T)/n(250 K) (Fig. 2e) stays within about 1.0 to 1.1 for the 100 °C film (5.5 to 5.2 x 10^20) and 1.0 to 1.2 for the others, while the empirical n_T of Table I runs from 1 to 2.55 (100 °C), 0.45 to 1 (150 °C) and 0.6 to 1.5 (200 °C). Fig. 5(c, g, k) shows only modest improvement over Fig. 5(b, f, j). So the Hall density is not the factor; the paper states this clearly and says n_T is "empirical". The statement does not say what n_T is. Xu et al. (C-005) note that n_T contains the mobility's temperature dependence when the bands differ, which is the likely case in a stack with a 3 to 4 valley bulk and a second conducting layer (B-03).

**Strongest reading.** The Hall density's temperature dependence does not by itself collapse the MR; n_T includes other temperature dependences.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** n_Hall(T) varies by 10 to 20 %, n_T by a factor of 2 to 2.5

### D-04: The 20 K deviation as a crossover

**Check.** The paper's own wording is hedged ("may indicate") and adds that "the Kohler analysis alone does not allow the deviation at 20 K to be uniquely attributed to WAL". The 20 K curves are off the collapse in all three films (Fig. 5d, h, l). The statement as hedged is compatible with the figure and with the WAL tail noted in D-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** hedged hypothesis consistent with the 20 K data

### D-05: What the extended Kohler factor means (Xu et al.)

**Check.** Xu et al. (C-005, Sec. III.2): n_T "represents the temperature dependence of the carrier density in an anisotropic single-band system ... as well as in two-band and multi-band systems ... if the densities/mobilities from different bands have the same or similar temperature dependence. In other cases, the thermal factor n_T ... contains contributions from the temperature dependences of the carrier densities and mobilities of all bands." The paper's summary of the source is accurate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** confirmed in the opened full text

## Group D summary

- Verdicts: 5 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
