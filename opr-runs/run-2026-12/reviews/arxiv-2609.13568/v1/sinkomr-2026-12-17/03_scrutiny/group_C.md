# Group C: Normal-state transport and hopping

Citation ids: C-011 Beloborodov et al., Granular electronic systems (arXiv:cond-mat/0603522v1, full text read in part); C-014 Lee and Ramakrishnan 1985 (record only, unverified judgement); C-003 Chen et al. preprint (full text).

Numbers below that are not printed in the paper were computed here from values read off the figures: Fig. 5 (about 5 to 48 K, ln R from about 6.345 to 6.485, +-0.005) and Fig. 7 (T0 +-30 %, R_s +-10 %).

### C-01: Weak metallic dependence at 150 to 250 K

**Check.** No figure shows R(T) between 150 and 250 K in a form that supports the statement: Fig. 1 stops at 5 K and is normalised at 90 K, and Fig. 6 shows ln R against T^-1/4 for three films with the highest temperature at about 250 K. In Fig. 6 (middle panel) ln R has a minimum near 75 K and rises on both sides; the top and bottom panels show no clear weak dependence either. The "monotonic, metallic-like conduction model" is never named or fitted, and no value of a resistance ratio is given.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p4 text; Fig. 6
- **Would settle it:** R(T) for the films from 300 K to base with the high-temperature model fitted.
- **Summary:** the high-temperature metallic regime is asserted and not fitted or shown.

### C-02: Low-temperature transport is 3D Mott VRH

**Claim (verbatim).** "In the insulating regime, low-temperature transport is well described by 3D Mott variable-range hopping (VRH)" (Abstract 5; p4 "Below ∼50 K ... well described by three–dimensional Mott VRH")

**Internal evidence.** Fig. 5 plots one 200 nm film, with the caption "15-50 K" while the axes span about 5 to 48 K. Over this range ln R changes from about 6.345 to 6.485, a 15 % change in R. The Mott line has a slope of about 0.48 K^(1/4), that is T0^(1/4) = 0.48 and T0 of about 0.05 K. Fig. 7 gives T0 between about 6e-5 and 0.65 K for all 25 films, for fit windows starting at 5 or 15 K. Mott's law R = R0 exp[(T0/T)^(1/4)] is the variable-range limit, valid when T is well below T0, so that the optimal hop is longer than the localisation length. Here (T0/T)^(1/4) is between about 0.05 and 0.6 (0.18 to 0.32 for the Fig. 5 film), so the exponent never reaches order one and the hopping range is shorter than the localisation length. Taking T0 = 18/(k N(E_F) xi^3) and an assumed density of states N(E_F) of 1e22 per eV per cm^3 (an order-of-magnitude assumption), T0 of 0.05 K implies a localisation length of about 75 nm and T0 of 1e-4 K about 600 nm, longer than the columns (25 nm) and the superconducting xi (7 nm).
The measured quantity is a 15 % upturn: weak localisation, electron-electron interaction corrections and tunnelling between columns give upturns of this kind, and for granular films a stretched-exponential law with exponent 1/2 is standard (C-011; Lee and Ramakrishnan, C-014, unverified judgement). The T^-1/4, T^-1/2 and 1/T lines in Fig. 5 differ by 0.01 to 0.03 in ln R; no residuals, no fit-quality number and no local-exponent analysis are given, and only one film is shown. The films analysed (R_s up to 740 Ohm/sq) are metallic or superconducting; the one film with a strongly rising R(T) (6 sccm, Fig. 1) is not analysed. "Insulating regime" is not what Fig. 7 covers.

**Literature.** The review of granular systems opened here (C-011) discusses ln R proportional to T^-1/2 in strongly coupled granular arrays and a critical conductance separating insulating and metallic behaviour; it supports treating a columnar film as granular, which the paper's own picture does. Reference 36, on VRH, is listed but never cited in the text.

**Alternatives.** Weak localisation and interaction corrections; granular tunnelling (T^-1/2). None is fitted or excluded.

**Standard practice.** VRH is claimed after a local-exponent or Zabrodskii analysis over more than a decade in T, with T0 compared with T and the implied localisation length compared with the sample (P-25, P-7).

**Strongest reading.** Over about 5 to 48 K, ln R of one film is approximately linear in T^-1/4, with a slope that implies T0 far below the temperatures used. This is an empirical description; VRH as a mechanism is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5 axes and slope; Fig. 7 (T0 at most 0.65 K against fit temperatures of 5 K and above); C-011
- **Would settle it:** a local-exponent plot for several films and the 6 sccm film over 2 to 100 K, with T0 and the implied localisation length stated.
- **Summary:** ln R is roughly linear in T^-1/4 for one film, but T0 of 0.05 K or less is far below the 5 to 50 K fit window, so VRH as a mechanism is not shown.

### C-03: The most extended linear regime is ln R against T^-1/4

**Check.** In Fig. 5 the 3D Mott curve is the straightest of the three for this film over about 5 to 48 K; the Arrhenius curve is visibly curved and the Efros-Shklovskii curve slightly so. As an observation about one film it is shown. The sign of the difference is small (curvature of 0.01 to 0.03 in ln R) and no quantitative measure is given; the consequence for mechanism is taken up in C-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** for the film shown, T^-1/4 gives the straightest line of the three plots.

### C-04: T0 increases with sheet resistance

**Claim (verbatim).** "with the characteristic temperature T0 increasing monotonically with sheet resistance over four orders of magnitude" (Abstract 5)

**Internal evidence.** Fig. 7 (25 films) shows T0 from about 6e-5 K to about 0.65 K, four decades, against R_s from about 15 to 740 Ohm/sq, 1.7 decades. The trend is clear (a quadratic fit in log-log, an exponent of about 2.5 read from the end points). At a given R_s the scatter is a factor of about 5 (at 200 Ohm/sq T0 spans 2e-3 to 1e-2 K), so "monotonically" holds for the trend. The "four orders" belong to T0, not to R_s; the abstract wording is ambiguous, and the text (p2) says the films span "almost three orders of magnitude" in R_s, which Fig. 7 does not show (Fig. 3d reaches 1300 Ohm/sq). The fit window is 15 to 50 K in the text and 5 to 50 K in the Fig. 7 caption; no T0 uncertainty is given. All films are below 740 Ohm/sq.

**Literature.** none needed.

**Alternatives.** If T0 is the slope of ln R against T^-1/4 (C-02), it measures the relative size of the low-T upturn, which grows with R_s for many mechanisms, so the correlation is expected and does not test VRH.

**Standard practice.** Fit uncertainties and the window sensitivity are given (P-3, P-10).

**Strongest reading.** The fitted T0 increases with R_s across 25 films, with a factor 5 scatter at fixed R_s.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** T0 rises with R_s in Fig. 7 over four decades of T0 and 1.7 decades of R_s.

### C-05: The T0 scaling confirms disorder-driven localisation

**Claim (verbatim).** "the monotonic scaling of the characteristic hopping temperature T0 with sheet resistance confirms disorder-driven localization as the governing mechanism in the normal state" (Conclusion)

**Internal evidence.** (1) "Disorder" is measured by R_s and nothing else (A-04), and T0 comes from the same R(T) curves; the correlation links two numbers derived from the same resistance data. (2) T0 is not in the VRH regime (C-02), so it is not a hopping energy scale and "localisation" is not shown by it. (3) The low-T upturn in a film grows with R_s in several mechanisms (C-04), so the scaling does not select VRH. (4) Within the Mott framework a larger T0 means a shorter localisation length; the stated T0 values (at most 0.65 K) imply localisation lengths far above the film's microstructure (C-02), so nothing here shows localised states. (5) "Confirms" and "governing mechanism" need a test against alternatives (P-7) and a second independent measurement (P-12), neither of which is present. Reading the paper itself, the Abstract says "insulating regime" and Fig. 7 stops at 740 Ohm/sq, with the 6 sccm film absent.

**Literature.** C-003 (full text of the preprint) reports that in ZrNx localisation accompanies interstitial N and loss of mobile carriers rather than structural disorder per se, measured by STEM, Hall effect and EDX.

**Alternatives.** Composition and carrier density; granular tunnelling; weak localisation and interaction corrections.

**Standard practice.** An independent measure of disorder and of the localisation length, and a test against alternatives (P-7, P-12, P-25).

**Strongest reading.** The fitted T0 rises with R_s (C-04), which is compatible with localisation increasing with R_s. That the films are localised, that disorder is the governing mechanism, or that the scaling "confirms" it, is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Fig. 7, Fig. 5; Sec. III p5; C-003
- **Would settle it:** an independent disorder measure (composition, Hall density and mobility, Ioffe-Regel parameter) and a test of T^-1/2 and weak-localisation forms against the same data.
- **Summary:** T0 rises with R_s, but T0 is not a hopping scale and no alternative is excluded.

### C-06: VRH range against deposition temperature

**Claim (verbatim).** "room–temperature deposited films exhibit good agreement with 3D Mott VRH down to ∼ 15 K, while films deposited at 250 ◦ C deviate from VRH behavior below ∼ 8 K" (p5)

**Internal evidence.** Fig. 6 (three panels, not labelled by deposition temperature). Top panel: measured ln R and the Mott line coincide for T^-1/4 above about 0.55 (T below about 11 K) and the data depart from the line at higher T (T^-1/4 below 0.5, T above 16 K). Middle panel: the line is followed for T^-1/4 above about 0.6 (T below about 8 K), and the data depart at higher T, with a minimum near 75 K. Bottom panel (500 C): ln R is flat to about 0.5 % from 39 K to 1.9 K. The qualitative trend with deposition temperature, VRH-like upturn fading and flat metallic behaviour at 500 C, is shown. The stated limits, "down to 15 K" for room-temperature films and "below 8 K" for the 250 C films, read the other way from Fig. 6, which shows agreement below those temperatures and departure above them; the text window of 15 to 50 K used for T0 (Figs. 5, 7) is where the top panel departs. Which panel is which, and the "smoothed" curve of "ZrN15", are not identified (Fig. 6 caption). The smoothing method is not given.

**Literature.** none needed.

**Alternatives.** none needed for the observation.

**Standard practice.** Panels labelled by growth condition; smoothing described (P-8, P-9).

**Strongest reading.** The ln R against T^-1/4 plot is closest to linear at low T for the room-temperature film, over a narrower range at 250 C, and flat at 500 C; the quoted temperature limits do not match the figure.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; p5 text
- **Would settle it:** labelled panels with fit windows and the raw (unsmoothed) data.
- **Summary:** the trend with deposition temperature is shown, but the quoted limits read opposite to Fig. 6.

### C-07: Superconducting films on the same trend

**Check.** Fig. 7 does not mark which of the 25 films are superconducting, and Fig. 8 (16 films) has different counts per power density (11, 3 and 2 against 5, 5 and 15). The statement cannot be read from the figure.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7 legend and symbols; Fig. 8
- **Would settle it:** mark superconducting films in Fig. 7.
- **Summary:** Fig. 7 does not distinguish superconducting from non-superconducting films.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate (C-03 and C-04 Supported; C-02, C-05, C-06 Partially Supported; C-01, C-07 Unsupported)
- Claims that other groups depend on: C-02, C-04, C-05 (D-01, D-02, E-02)
- Registry changes made in this phase: none
