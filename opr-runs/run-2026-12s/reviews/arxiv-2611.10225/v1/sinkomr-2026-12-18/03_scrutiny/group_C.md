# Group C: Temperature dependence of the single-mode parameters (200-350 K)

### C-01: Single-mode Hr from 3200 to 2000 Oe

**Check.** Fig. 4(b) shows the single mode at 3210 Oe at 350 K and 2010 Oe at 200 K (+-30 Oe, 300 dpi crop). The caption does not state the frequency; recomputing Eq. 3 with the Fig. 5 parameters (g_eff, 4 pi M_eff) at 14 GHz gives 3.22, 2.69, 2.48, 2.31 and 2.18 kOe at 350, 300, 275, 250 and 225 K, against 3.21, 2.68, 2.48, 2.28 and 2.20 kOe read from Fig. 4(b): agreement to +-30 Oe, so the panel is at 14 GHz (the same as Fig. 3(a), S3). The caption should say so. At 200 K the same calculation gives 1.60 kOe against 2.01 read, a difference of 410 Oe (see C-07).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The plotted single-mode Hr(T) matches the text values and the 225-350 K Kittel parameters at 14 GHz.

### C-02: g_eff falls to 1.8 at 200 K

**Claim (verbatim).** "It reaches a maximum of about 2.45 ± 0.03 between 300 and 330 K. It then falls to about 1.8 ± 0.2 at 200 K" (p. 13)

**Internal evidence.** Fig. 5(a): 2.45 +- 0.07 (300 K), 2.21 +- 0.09 (275 K), 1.95 +- 0.10 (250 K), 1.89 +- 0.18 (225 K), 1.80 +- 0.22 (200 K) (300 dpi crop). The values from 250 K down are within one standard deviation of g = 2.0-2.1; the decline from 300 K to 275 K is about 2 standard deviations. The text says "This trend must be read with care", because g_eff and 4 pi M_eff are "strongly correlated". Below 275 K, 4 pi M_eff (5.8-17.7 kOe) is much larger than Hr (about 2.2-2.5 kOe at 14 GHz), so f is approximately g mu_B sqrt(Hr 4 pi M_eff)/h and only the product g^2 M_eff is fixed by the data: two parameter pairs with the same product g^2 M_eff, (g, M_eff) = (1.80, 17.7 kOe) and (2.45, 9.55 kOe), give Hr that differ by under 5 Oe at 3-5 GHz, 20 Oe at 9 GHz, 90 Oe at 14 GHz and 170 Oe at 17 GHz (calculation), against linewidths of about 1 kOe. At 200 K the fitted pair predicts 1.60 kOe at 14 GHz where 2.01 kOe is measured (C-01).

**Literature.** [29] (C-008) is cited for the trend and could not be read; by its title it concerns insulating CrX3. In undoped Fe5GeTe2, g is "weakly" temperature dependent, 2.05-2.23 [8] (C-002). A g below 2 would be unusual for Fe-Co metals (by the textbook relation mu_L/mu_S = (g - 2)/2, recalled and not checked against a source in this run, g < 2 means an orbital moment opposite to the spin).

**Alternatives.** A fit artefact of the g-M_eff degeneracy; contamination by the incipient second mode at 200-250 K; unsaturation; a real change.

**Standard practice.** Fix M_eff from magnetometry or show the covariance (P-24); a wider frequency range at each temperature.

**Strongest reading.** The fitted g_eff decreases from 2.45 at 300 K to about 2.2 at 275 K; the values at 250 K and below (1.8-1.95 +- 0.1-0.2) are not distinguishable from g about 2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a), p. 13; Fig. 4(b) (14 GHz) against Eq. 3 at 200 K; C-004
- **Would settle it:** Hr(f) data at 200-275 K shown with M_eff fixed from M(H), or covariance ellipses for (g, M_eff).
- **Summary:** The decrease below 300 K is real at 275 K; below 250 K the fit cannot separate g from M_eff.

### C-03: g_eff evolves with the magnetic environment

**Claim (verbatim).** "Such a temperature dependence suggests that the effective gyromagnetic response evolves with the magnetic environment." (p. 13)

**Internal evidence.** The only evidence is the trend of Fig. 5(a), discussed in C-02. No measurement of a changing environment (site-resolved, XMCD, neutron) accompanies it.

**Alternatives.** The degeneracy of g and M_eff below 275 K; a bias from the unresolved second mode; real change. Nothing in the paper excludes the first two.

**Strongest reading.** The fitted g_eff decreases on cooling; whether this is physical is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: p. 13, Fig. 5(a)
- **Would settle it:** the same fit with M_eff fixed from M(H) at each temperature.
- **Summary:** The interpretation rests on a fitted trend that the paper itself says needs care; it is hedged.

### C-04: alpha decreases to 0.096 at 200 K

**Claim (verbatim).** "Gilbert damping (α) gradually decreases from ∼ (0.18 − 0.19) at 340-320 K to (∼ 0.096) at 200 K" (p. 15)

**Internal evidence.** Fig. 5(b) gives 0.191 at 330 K and 0.091 at 200 K (+-0.003, crop); the text's 0.096 is 5% above the plot. The slope of Delta H against f follows from alpha and g through slope = 2 alpha/(g mu_B/h): 72 Oe/GHz at 200 K, 87 at 300 K, 110 at 330 K (using the Fig. 5 values). Between 200 and 300 K alpha rises by a factor 1.64, g_eff by 1.36 and the measured slope by 1.20: in logarithmic terms 63% of the change in alpha is the change in g_eff, which C-02 shows is not well constrained below 275 K. With g held at 2.45 and the slope unchanged, alpha at 200 K would be 0.124 rather than 0.091. Near TC (320-340 K) the text itself says alpha is "an effective damping, not the true Gilbert damping". The Delta H0 term grows to 190 Oe at 200 K (Fig. S4), where the fitted slope is then lower.

**Literature.** For comparison, undoped crystal: 0.007-0.032 [8] (C-002); in [8] (Fig. 5b) alpha_eff is about 0.026 at 300 K, 0.032 at 200 K and 0.007 at 10 K, so between 300 and 200 K it rises on cooling and only below 200 K does it fall; the fall in alpha reported here over 300-200 K is the opposite trend to the undoped crystal.

**Alternatives.** The slope falls on cooling in the raw linewidths (72 versus 110 Oe/GHz), so a real decrease of the frequency-dependent linewidth is established; its size in alpha depends on the g_eff trend.

**Standard practice.** Report the slope with its uncertainty (P-3, P-4).

**Strongest reading.** The frequency-dependent linewidth decreases by about one third between 330 and 200 K; alpha falls from about 0.19 to somewhere between 0.09 and 0.12 depending on how g_eff is treated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a,b), Fig. S4, p. 13-15; calculation in 07_verification.md
- **Would settle it:** alpha re-derived with g_eff fixed at its 300 K value or taken from the saturated high-field limit.
- **Summary:** The linewidth slope does fall on cooling; the fall in alpha is partly (about 60% in log terms) the fall in the poorly constrained g_eff.

### C-05: Damping large relative to other systems

**Check.** Against metallic ferromagnets (alpha 0.004-0.015, [32]-[35], not opened) the statement is not in doubt. Against vdW magnets, the sources the review opened ([8], 0.007-0.032; [17], 0.0603; [16], below 0.02 in the abstract and below 0.08 for the thinnest film in its Table 1; C-002, C-005, C-003) are all well below 0.15; [30] (C-007, abstract only) is a Hall-effect study of (Fe,Co)3GeTe2 with no damping in its abstract, and [31] (C-009) could not be read, so the citation attached to the claim does not carry it, but the claim stands on the other sources.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 15; C-002, C-003, C-005
- **Summary:** The opened comparison sources give lower damping; the cited [30] shows none in its abstract.

### C-06: 4 pi M_eff increases on cooling

**Claim (verbatim).** "which increases with cooling, from 2.7 ± 0.3 Oe at 350 K to 17 ± 3 Oe at 200 K [Fig. 5(c)]" (p. 15)

**Internal evidence.** Fig. 5(c) and S2(b): about 2.7 kOe at 350 K, 17.7 +- 3.6 kOe at 200 K; the text units (Oe) are 1000 times too small, and the text uncertainty at 200 K (3) differs from the figures (3.6). The direction of the change is robust: at 14 GHz the single-mode Hr falls on cooling while 4 pi Ms rises. The size at 200 K is not: the Kittel pair at 200 K misses the 14 GHz Hr (C-01), and with g between 1.8 and 2.45 the single-frequency constraint (Hr = 2.01 kOe at 14 GHz) gives M_eff between 13.4 and 6.3 kOe (calculation).

**Strongest reading.** 4 pi M_eff increases on cooling below 300 K, to a value of order 6-18 kOe at 200 K depending on g_eff.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(c), S2(b), Fig. 4(b); calculation in 07_verification.md
- **Would settle it:** M_eff from a fit with g fixed.
- **Summary:** The increase on cooling is robust; the 200 K magnitude and the text's units are not.

### C-07: Anisotropy evolves strongly toward easy-plane on cooling to 200 K

**Claim (verbatim).** "The effective magnetic anisotropy evolves strongly with temperature, with an increasingly pronounced easy-plane contribution upon cooling toward 200 K." (Abstract; pp. 15-16)

**Internal evidence.** K_U = (Ms/2)(4 pi Ms - 4 pi M_eff), with 4 pi Ms from M(H) (Fig. S2(a): 4.9 kOe at 200 K, 3.3 kOe at 300 K) and M_eff from the Kittel fit. Recomputed at 200 K: Ms = 4900/4 pi = 390 emu/cm^3, K_U = 195 x (4900 - 17700) = -2.5e6 erg/cm^3, as plotted. Five checks. (1) Fig. 5(d) has no error bars, though 4 pi M_eff is +-20% at 200 K; the M_eff error alone gives +-0.7e6 erg/cm^3 (28%). (2) The Kittel parameters at 225-350 K reproduce the 14 GHz Hr to +-30 Oe, but at 200 K they predict 1.60 kOe against 2.01 kOe measured (410 Oe, many times the reading uncertainty); the K_U(200 K) point is the one that makes the trend steep. (3) Because 4 pi M_eff is much larger than Hr below 275 K, K_U depends on g_eff(T) through the g-M_eff degeneracy (C-02): with g held at 2.45 at all temperatures, the same 14 GHz Hr(T) gives K_U = -0.03, -0.07, -0.13, -0.14 and -0.27e6 erg/cm^3 at 300, 275, 250, 225 and 200 K; with g = 2.1, -0.33 to -0.85e6; the paper's -2.5e6 needs g = 1.8 with M_eff = 17.7 kOe. (4) The density used to convert Ms from emu/g (Fig. S1(b)) to emu/cm^3 is not stated; 62 emu/g at 200 K (read from Fig. S1(b), +-3) gives 5.8 kOe for a density of 7.4 g/cm^3 (computed from the cell a = 4.0196 A, c = 9.800 A, one formula unit, at 46% Co in [15], C-001), against the quoted 4.9 kOe, a 15% difference that carries straight into K_U. (5) The quantity includes every non-shape contribution (surface, finite-size in-plane demagnetising factors, strain, g bias) and is labelled "magnetocrystalline".

**Literature.** Undoped crystal: K_eff = -4.8e5 erg/cm^3 at 100 K [8] (C-002); the paper's value at 200 K is five times larger, in a Co-doped crystal reported as easy-plane at 28% [15] (C-001).

**Alternatives.** Unchanged g with a real but smaller anisotropy; contamination of the 200 K fit by the incipient second mode; unsaturation (the single-mode fits at 225-275 K are at Hr of 2.2-2.5 kOe, above saturation per Fig. S1(b)).

**Standard practice.** Error bars on derived K_U, M_eff from a fit whose covariance with g is shown or constrained (P-4, P-24).

**Strongest reading.** Below 300 K the in-plane Kittel analysis gives a negative K_U (easy-plane) whose magnitude grows on cooling, by about 0.03 to 0.3e6 erg/cm^3 at 200 K at fixed g and up to 2.5e6 with the paper's g_eff(T); the sign and the growth hold for g_eff constant or falling (K_U grows by a factor of about 9 for g = 2.45 and 2.6 for g = 2.1 between 300 and 200 K, from the 14 GHz single-mode field alone), while the size of the change, the -2.5e6 value and the 200 K point do not follow from the data shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(c,d), Fig. 4(b), Fig. S2, pp. 13-16; calculation in 07_verification.md
- **Would settle it:** Hr(f) at 200-275 K with covariances, K_U with error bars, and a fit with g fixed from the 300 K value; M(H) along the hard axis (H parallel to c) for an independent anisotropy field.
- **Summary:** An easy-plane contribution that grows on cooling is indicated; its size and the 200 K value are uncertain by up to a factor of ten, and the 200 K fit misses its own 14 GHz Hr by 410 Oe.

### C-08: K_U about -2.5e6 erg/cm^3 at 200 K

**Claim (verbatim).** "its magnitude increases considerably upon cooling, reaching approximately (-2.5× 106 ) erg/cm3 at 200 K" (p. 16)

**Internal evidence.** See C-07: the value is reproduced from the plotted parameters (K_U = 195 x (4900 - 17700) = -2.5e6), has no error bar, rests on the 200 K Kittel pair that misses the 14 GHz Hr by 410 Oe, and depends on g_eff = 1.8. At 14 GHz alone, Hr = 2.01 kOe at 200 K gives K_U between -0.27e6 (g = 2.45) and -1.65e6 (g = 1.8), a factor of 6 below to 1.5 below the quoted value.

**Literature.** C-002: -4.8e5 at 100 K in the undoped crystal.

**Strongest reading.** At 200 K, K_U is negative with magnitude between about 3e5 and 2.5e6 erg/cm^3, with the larger values requiring g_eff below 2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(d), Fig. 4(b), p. 16; calculation in 07_verification.md
- **Would settle it:** as C-07.
- **Summary:** The quoted value is arithmetically correct from its inputs and no error bar is given; the inputs themselves are uncertain by a large factor.

### C-09: Broadening around 300-320 K

**Check.** Fig. 4(c): single-mode Delta H (14 GHz) 1480 Oe at 300 K, 1445 at 310 K, 1570 at 320 K, 1105 at 350 K (+-30 Oe); the rise from 275 K (1200 Oe) is as stated. Against the Fig. 5 parameters Eq. 4 gives 1280, 1311 and 1528 Oe at 300, 310, 320 K, so the 300 and 310 K points are 200 and 130 Oe above, and Fig. 2(d) at 14 GHz gives about 1150-1190 Oe at 300 K, 300 Oe below Fig. 4(c); the same-temperature panels differ by more than the reading uncertainty. The broadening as such is present in both.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The linewidth rises toward TC in both representations; the absolute 300 K value differs by 10-25% between Fig. 4(c) and Fig. 2(d).

## Group C summary

- Verdicts: 3 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate (C-01, C-05, C-09 Supported; C-02, C-04, C-06, C-07, C-08 Partially Supported; C-03 Unsupported)
- Claims that other groups depend on: C-07 (F-06), C-02 (C-03), C-08 (F-06)
- Registry changes made in this phase: none
