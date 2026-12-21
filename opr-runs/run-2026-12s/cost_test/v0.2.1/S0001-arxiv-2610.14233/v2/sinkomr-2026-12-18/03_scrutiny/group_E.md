# Group E: High-temperature magnetoresistance and Kohler scaling

Figures re-read at 300 dpi (Fig. 5, p. 13) and Table I (p. 14). Values read off Fig. 5 carry +-0.02 % on MR.

Quantities recomputed for this group (all inputs are the paper's printed values; assumption: single-band Drude, so mu_H = R_H/rho_xx):
- Classical orbital MR at 9 T, (mu B)^2: 100 C film (mu = 31 cm2/Vs = 3.1e-3 m2/Vs): (3.1e-3 x 9)^2 = 7.8e-4 = 0.078 %; 150 C (1.7e-3 m2/Vs): 0.023 %; 200 C (1.65e-3 m2/Vs): 0.022 %. Observed MR at 9 T at 50-250 K: 0.17-0.27 %, a factor 3-10 larger, so a single-band Drude picture does not account for the MR size either.
- Leverage of the Kohler abscissa: rho_0(T) varies by RRR - 1 = 10-40 % over 2-300 K (p. 6), so H/rho_0 shifts by at most 10-40 % between curves, while the MR at fixed field differs by up to a factor 1.8 between temperatures (Fig. 5a: 0.34 % at 20 K, 0.19 % at 250 K). A power law MR = A H^m with a shared exponent m makes any temperature collapse onto the 250 K curve by a pure horizontal shift n_T = (rho_0(250 K)/rho_0(T)) (A_250/A_T)^(1/m) (the paper's own expression, p. 12), so the existence of a collapse tests only whether the exponents agree.

### E-01: MR small and positive above 20 K

**Check.** Fig. 5a, e, i show MR rising monotonically with field to 0.17-0.36 % at 9 T for 20-250 K, positive at all fields; the low-field part of the 100-250 K curves lies at or below 0.02 % and is noise-limited (visible scatter in Fig. 5b, f, j). Small and positive describes the data.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 5a, e, i show positive MR of 0.17-0.36 % at 9 T, 20-250 K.

### E-02: conventional Kohler scaling fails

**Check.** Fig. 5b, f, j: the 20 K and 50 K curves lie above the 100-250 K curves in all three films, in the 100 C film the 200 and 250 K curves lie above the 100-150 K curves at low field. The violation is visible. Its leverage is weak, because rho_0 varies by only 10-40 % (see above), so the abscissa barely moves; the failure shows that the MR amplitude is not set by rho_0 alone, which is expected for a material whose MR is mostly not classical orbital MR (recomputed above). The 100-250 K curves of the 150 C film already overlap at high field in Fig. 5f. The claim as written ("does not collapse the data at all temperatures") holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 5b, f, j show curves for different T not collapsing against H/rho_0.

### E-03: Hall-derived carrier density cannot account for the scaling

**Check.** The paper states n_Hall(T)/n_Hall(250 K) "remains close to unity" and that Fig. 5c, g, k show "only a modest improvement". Fig. 2e agrees: n_H changes by about 10 % (100 C film, 5.5 to 5 x10^20 cm-3) to 20 % (200 C film, 3.0 to 2.5 x10^20 cm-3). A change of at most 20 % in the abscissa cannot remove a factor of 1.8 in MR, so the narrower statement the paper makes holds. The interpretation is limited to the single-band n_H = 1/(e R_H); with a multi-band system R_H is not a density, and n_T in the extended Kohler rule absorbs mobility ratios too (the paper says so, p. 12; [69]). The conclusion is a modest one ("alone is insufficient").

**Literature.** [69] (C-016) defines n_T for this purpose; see 04_references/ref_69.md.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** n_Hall(T) varies at most 10-20 %, too little to rescale MR that varies by a factor 1.8.

### E-04: approximate collapse 50-250 K with an empirical factor

**Claim (verbatim).** "An approximate collapse of the MR curves between 50 and 250 K is obtained using an empirical temperature-dependent scaling factor" (Abstract; Figs. 5d, h, l; Table I)

**Internal evidence.** Fig. 5d (200 C): the 50-250 K curves cross near H/(n_T rho_0) ~ 3x10^-3 T/(uOhm cm); the 100 and 150 K curves are steeper than the 200 and 250 K curves (slopes differ visibly on the log-log plot), and below the crossing the 200/250 K curves sit on a plateau of about 0.02-0.03 % (noise floor). Fig. 5h (150 C): the 50-250 K curves lie close together over about one decade above 3x10^-3 and the 20 K curve is off; this is the best collapse. Fig. 5l (100 C): the 50-150 K curves have a steeper slope than the 200-250 K curves and cross; the collapse is poorer. The collapse is therefore fair at high field and for the 150 C film, and approximate elsewhere. Table I lists one factor per temperature without uncertainties, and the paper gives no residual or other criterion for "collapse".

**Literature.** [69] (C-016): see ref_69.

**Alternatives.** (i) A shift of the abscissa makes power-law curves of equal exponent coincide by construction (recomputed above), so a collapse of 5 temperatures with 5 free factors is a weak test; the informative part is that exponents agree within the noise. (ii) The paper's own statement (p. 12) that "nT only rescales the field axis and cannot account for different slopes" applies equally to the empirical collapse: the slope differences remain in Fig. 5d, l. (iii) The extended Kohler rule's n_T is not the carrier density when mobilities of several bands vary; so n_T values (0.45-2.55) have no stated physical meaning here.

**Standard practice.** An extended-Kohler analysis shows the collapse, a quantitative measure (residual, spread of MR at fixed scaled field) and the scaling factor against an independent quantity with its uncertainty; the paper shows the comparison with n_Hall only in Fig. S4d-f (not available).

**Strongest reading.** MR curves of 50-250 K can be brought approximately onto a single curve at high field by one free horizontal factor per temperature, best for the 150 C film; the factors differ from the Hall-derived factors, which differ from unity by less than 20 %. This is what the claim says, and its hedged words ("approximate", "empirical") carry the caveats; the limits found above (collapse nearly guaranteed by construction, no residual, n_T without physical meaning when mobilities vary, [69] Supports in part) are noted for the reader and bear on interpretation, not on this observation.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5d, h, l, Table I; C-016
- **Summary:** An approximate collapse is shown (fair for 150 C, poorer for 100 and 200 C); it is largely built in by the free per-temperature shift, which the claim's wording ("approximate", "empirical") already concedes.

### E-05: 20 K deviation suggests a crossover to the quantum-interference regime

**Check.** Fig. 5d, h, l: the 20 K curve is above the others in all films. The paper says in the same passage that "the Kohler analysis alone does not allow the deviation at 20 K to be uniquely attributed to WAL" (p. 14), and the conclusion words it as "suggests". A WAL contribution at 20 K is plausible in size: the magnetoconductance at 10 K is -0.23 e2/h at 2 T (Fig. 3a) against a sheet conductance of about 100 e2/h (recomputed: rho = 1.3x10^-3 Ohm cm at 50 nm gives R_s = 260 Ohm, G = 3.8x10^-3 S = 100 e2/h), i.e. 0.2 %, comparable to the MR amplitude. The statement is hedged and the limitation is stated by the paper.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The 20 K curve deviates in all films and a WAL-sized term (about 0.2 %) is plausible; the paper hedges.

### E-06: the 150 C film has the most consistent scaling

**Check.** Table I, 150 C column: 0.45, 0.95, 1, 1, 1, 1 for 20-250 K, against 0.6, 0.9, 1.4, 1.5, 0.95, 1 (200 C) and 1.25, 2.05, 2.55, 2.1, 1.12, 1 (100 C). The statement is read correctly. Note n_T = 1 means ordinary Kohler scaling, so the 150 C film collapses without any rescaling at 100-250 K, as Fig. 5f also shows.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Table I: n_T = 0.95-1.0 for 50-250 K in the 150 C film.

### E-07: the 100 C film shows the largest variation; 200 C deviates at 100-150 K

**Check.** Table I: 100 C range 1-2.55; 200 C range 0.6-1.5, with 1.4 and 1.5 at 100 and 150 K. Matches.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Table I values agree with the statement.

### E-08: shared-exponent attempt fails because n_T only rescales the field axis

**Claim (verbatim).** "This approach also fails to collapse the curves because nT only rescales the field axis and cannot account for different slopes of the MR curves."

**Internal evidence.** Evidence is in Fig. S4a-c, not available. The reasoning is internally sound (a horizontal shift cannot change a slope on a log-log plot), and it also applies to the empirical collapse of Fig. 5d, h, l (see E-04).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** Fig. S4a-c.
- **Summary:** The supporting figure is in the missing supplement; the reasoning also limits Fig. 5d, h, l.

## Group E summary

- Verdicts: 7 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-04 (F-02 does not depend on it directly)
- Registry changes made in this phase: none
