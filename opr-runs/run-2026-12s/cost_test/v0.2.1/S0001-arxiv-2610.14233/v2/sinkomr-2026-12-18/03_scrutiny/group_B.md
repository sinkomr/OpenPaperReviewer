# Group B: Electrical transport

Fig. 2 re-read at 300 dpi (p. 7). Reference files used: `ref_19.md`, `ref_18.md`, `ref_65.md`, `ref_22.md`, `ref_17.md`.

Recomputed for this group (the paper's printed n and mu; thickness 50 nm nominal):
- Consistency of rho, n and mu: rho = 1/(e n mu), with the low-temperature n and mu against the low-temperature rho of Fig. 2a (re-read in Phase 7 from the 300 dpi panel: 3.4, 10.2, 12.8 x10^-4 Ohm cm at 2.5 K and 5.1, 12.9, 14.3 x10^-4 Ohm cm at 300 K for the 100, 150 and 200 C films; +-0.3). 100 C: 1/(1.602e-19 C x 5.5e26 m-3 x 3.1e-3 m2/Vs) = 3.7e-6 Ohm m = 366 uOhm cm (Fig. 2a: 340). 150 C: n = 3.6e26, mu = 1.7e-3: 1.0e-5 Ohm m = 1020 uOhm cm (Fig. 2a: 1020). 200 C: n = 3.0e26, mu = 1.65e-3: 1.26e-5 Ohm m = 1260 uOhm cm (Fig. 2a: 1280). At 300 K the 100 C film (n = 5.0e20, mu = 23) gives 543 uOhm cm against 510 read. All agree within the reading uncertainty, as they must, since mu_H = R_H/rho by definition.
- RRR from n and mu for the 100 C film: (5.5 x31)/(5.0 x23) = 1.48 against the printed 1.4 (1.5 from the Fig. 2a values above).
- Sheet conductance: R_s = rho/t = 3.7e-6/50e-9 = 73 Ohm for 100 C (G = 353 e2/h), 252 Ohm for 200 C (G = 102 e2/h).

### B-01: all samples metallic, resistivity increasing monotonically with T

**Check.** Fig. 2a: all three films have positive dRho/dT at high T and RRR 1.1-1.4. The 200 C film has a minimum near 125 K and a further dip near 8 K, as the paper itself describes in the next paragraphs (Fig. 2b, c), so "monotonically" is not exact for it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 2a, 2b, 2c
- **Would settle it:** a wording correction.
- **Summary:** Metallic with RRR 1.1-1.4, but the 200 C film's own resistivity minima contradict "monotonically".

### B-02: Hall resistivity linear in field to 9 T (200 C film)

**Check.** Fig. 2d: straight lines through the origin at 2.5-250 K with a positive slope; the inset (7-9 T) shows near-linear traces. Linearity at the percent level supports a single dominant carrier type or similar T-independent ratios; it does not exclude two bands with compensating field dependence of small size. The 150 and 100 C data are in the supplement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 2d shows linear Hall resistivity with positive slope for the 200 C film.

### B-03: carrier density and resistivity suggest Sn vacancies; 200 C approaches 1:1 (headline)

**Claim (verbatim).** "The higher carrier density and lower resistivity seen in films annealed at 100 oC are suggestive of Sn vacancies which act as native acceptor defects, while films annealed at 200 oC approach the 1:1 stoichiometry." (Abstract)

**Internal evidence.** Fig. 2a, e: the 100 C film has n = 5.5x10^20 cm-3 and rho = 3.4x10^-4 Ohm cm (2.5 K), against 3.0x10^20 and 1.3x10^-3 Ohm cm for 200 C. A p-type carrier density of 10^20-10^21 cm-3 in SnTe is the usual consequence of Sn vacancies (the paper cites [47], not opened); the inference is standard and hedged ("suggestive"). The composition measurement (Fig. S2) that would show the stoichiometry is not available. A film whose EDS Te:Sn ratio is 2:1 (A-10) cannot be a vacancy-doped single-phase SnTe; the paper does not reconcile the two. Moreover the Hall n and rho are those of the film plus the Bi2Te3 buffer in parallel (no separation is attempted), and n_3D depends on an unmeasured thickness (B-04).

**Alternatives.** Te inclusions, buffer conduction and thickness change on annealing alter n and rho without any change in vacancy density.

**Strongest reading.** The carrier density falls by a factor of 1.8 and the resistivity rises by a factor of about 3.8 (2.5 K; 2.8 at 300 K) between the 100 C and 200 C films; this is consistent with a lower Sn-vacancy density at higher annealing temperature, but composition evidence is not available and the paper's own EDS ratio for the 100 C film conflicts with the picture.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: Fig. 2a, 2e, p. 5 (EDS ratio), Fig. S2 not available
- **Would settle it:** Fig. S2 with standards, plus a composition method that is insensitive to the buffer, and a Hall measurement with a measured thickness.
- **Summary:** The density and resistivity trend is shown; the vacancy and stoichiometry attribution rests on unavailable EDS and conflicts with Te:Sn of 2:1.

### B-04: carrier density of about 5.5x10^20 cm-3 in the 100 C film

**Check.** Fig. 2e agrees with the quoted values (5.5 to about 5.0 x10^20 cm-3 for 100 C; 3.0 to 2.5 for 200 C, reading +-0.1). n_3D = 1/(e R_H t) needs the film thickness t; the paper gives only the nominal 50 nm and does not measure it; an uncertainty of even 20 % in t changes n and mu by the same factor. The single-carrier Hall formula includes the buffer in parallel (the buffer-only conductance is not given), and SnTe has more than one valence-band contribution (Q-14), so n_H is an effective density. No uncertainty is stated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e, p. 3, p. 6
- **Would settle it:** a measured thickness and the Hall coefficient with its uncertainty.
- **Summary:** The plotted values agree with the text, but n_3D rests on an unmeasured nominal thickness and a single-band assumption.

### B-05: carrier density in good agreement with the literature

**Check.** The comparison range is wide (2x10^17 to 3.4x10^21 cm-3, four orders of magnitude), so a value of 3-5.5x10^20 cm-3 falls within it. Of the sources opened: [19] reports Hall densities from 1.0x10^21 down to 8x10^18 cm-3 (C-007); the stated lower bound of 2x10^17 cm-3 is not in [18] or [19]; [49] was not opened. The sputtered-film range from [22] could not be checked (abstract only, C-010).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; C-007; C-008
- **Summary:** True for a four-decade range; the 2x10^17 lower bound is not in [18, 19] and the [22] numbers were not opened.

### B-06: mobility lower than epitaxial films, comparable to sputtered films

**Check.** [19] reports mobilities of 60-720 cm2/Vs (C-007), as the paper states. The paper's values, 15-31 cm2/Vs, are lower, as stated. The sputtered-film value (7-13 cm2/Vs) in [22] could not be verified (abstract only). Since the paper's mobility is a Hall mobility of the film plus buffer, with the unmeasured thickness (B-04), the comparison is approximate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f; C-007
- **Summary:** The [19] range is accurate; the [22] range was not opened.

### B-07: resistivity minimum near 125 K and a dip near 8 K (200 C)

**Check.** Fig. 2b, c show both features. Their size is small: the 8 K feature is below 1 % of rho_xx (inset axis 12.85-13.15 x10^-4 Ohm cm), and the 125 K minimum is about 3 % deep (Phase 7 re-reading of Fig. 2a: 12.78 at 2.5 K, 12.41 at the minimum, x10^-4 Ohm cm). Both are reproducible in the field series of Fig. 2b inset and 2c. The ordinate of Fig. 2c (14.70-14.90 x10^-4 Ohm cm) does not match Figs. 2a, b, where the 125 K minimum lies at 12.4-12.6; the shape is unaffected, but the scale of Fig. 2c is not that of the other panels (cosmetic).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both features are visible in Fig. 2b, c: the 8 K dip is below 1 % and the 125 K minimum about 3 % of rho_xx.

### B-08: the anomalies cannot be explained within the Drude framework

**Claim (verbatim).** See the registry (p. 6).

**Internal evidence.** The paper argues that n and mu "evolve smoothly over the same temperature range". But mu_H = R_H/rho_xx is defined from the same rho_xx, so rho = 1/(e n mu_H) holds exactly: any anomaly in rho must appear as an anomaly in n or mu_H. Features of 1-3 % in rho are at or below what Fig. 2e, f can show (the 200 C n_H changes by 17 % over the range and the mobility is plotted on a 14-32 cm2/Vs axis). The statement is therefore not a test of the Drude description. The observed field dependence of the 8 K dip (Fig. 2b inset) is a better argument, but it was not what the sentence rests on.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e, 2f, p. 6
- **Would settle it:** n(T) and mu(T) at the 0.1 % level, or the field dependence alone.
- **Summary:** mu_H = R_H/rho_xx makes the argument circular, and 1-3 % anomalies lie at or below the plotted resolution of n and mu.

### B-09: rho = a - b ln T + gamma T^p fits the minimum

**Check.** Fig. 2c shows gray data and dashed fits over 90-170 K for fields 0.1-9 T; the curves follow the data to within the line width. The form has four parameters (a, b, gamma, p) and covers a 3 % feature over 80 K, so a good fit is not strongly discriminating; Note S1 and Fig. S3a (alternatives) are not available. As a statement that the form describes the data, it holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c
- **Summary:** Fig. 2c shows the four-parameter form following the 90-170 K data.

### B-10: the logarithmic term understood within the metallic granular framework

**Check.** The framework [51-53] is cited; the paper gives no microstructure evidence (no grain size, no AFM or SEM image in the main text) and shows the failure of alternatives only in Fig. S3a (not available). A four-parameter fit does not select a mechanism; other sources of a -ln T term in a film on a metallic buffer (electron-electron interaction in a disordered 2D or 3D conductor, a parallel Bi2Te3 channel, weak localization) are not discussed. The wording is hedged ("can be understood").

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: pp. 7-8, Fig. 2c
- **Would settle it:** grain-size evidence and Fig. S3a and Note S1.
- **Summary:** A granular-metal reading is compatible with the fit but is not tested against other ln T mechanisms or by microstructure.

## Group B summary

- Verdicts: 3 Supported, 6 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04
- Registry changes made in this phase: none
