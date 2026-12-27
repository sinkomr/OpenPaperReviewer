# Group D: Normal-state transport and variable-range hopping

### D-01: Weak temperature dependence at 150 to 250 K

**Claim (verbatim).** "At higher temperatures, approximately 150–250 K, the resistance exhibits weak temperature dependence characteristic of a disordered metallic regime." (Sec. III p4)

**Check.** The only data above 50 K are the three unlabelled panels of Fig. 6 (T^-1/4 from 0.24, i.e. ≈300 K). The bottom panel (ln R ≈ 2.37 to 2.42) and the middle panel (a shallow minimum near 100 K) are consistent with weak, metallic-like dependence above the minimum; the top panel falls monotonically on warming and has no metallic regime. So the statement holds for some films and not for the one in the top panel; no film or R□ is identified, and "best described by a monotonic, metallic–like conduction model" is not tested against any model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 6
- **Would settle it:** R(T) from 2 to 300 K for each identified film.
- **Summary:** Two of the three Fig. 6 panels look metallic-like at high T; the third does not.

### D-02: Smooth crossover from 150 K to 50 K

**Check.** In Fig. 6, the middle and bottom panels have a resistance minimum near 110 K and 50 K (T^-1/4 ≈ 0.33 and 0.38), below which R rises. That is a crossover in R(T). Calling the region below the minimum "hopping–dominated" is not demonstrated: weak localization and electron-electron interaction corrections also give a rising R below a minimum. No film is identified and no other film is shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Blocked by:** D-01
- **Basis:** paper: Fig. 6
- **Would settle it:** the local activation energy w(T) = d ln R/d ln T for each film over 5 to 300 K.
- **Summary:** A resistance minimum is visible in two panels; "hopping-dominated" is not shown.

### D-03: T^-1/4 gives the most extended linear regime

**Claim (verbatim).** "The most extended linear regime is obtained for ln R versus T −1/4 , while the T −1/2 and 1/T representations exhibit systematic curvature over the same interval." (Sec. III p4-5; Fig. 5; the sentence is split across a page break in the extraction)

**Internal evidence.** Fig. 5 shows one film. Over ≈5 to 50 K (read from the T^-1/4 axis, 0.375 to 0.67) ln R changes only from ≈6.35 to ≈6.49, i.e. R changes by ≈15 %. The Arrhenius curve is clearly curved. The T^-1/2 (ES) curve differs from its straight line by of order 0.005 in ln R (≈0.5 % of R) and sits close to the T^-1/4 curve, so with a total change of 0.14 in ln R, the plot does not discriminate Mott from ES. No quantitative comparison (residuals, reduced χ², fit-range scan) is given. The caption says 15 to 50 K, but the axes run to ≈5 K. The film is not identified.

**Literature.** Standard practice for separating hopping laws uses a plot of local activation energy against T and a resistance range spanning decades [C-011, not opened; unverified judgement].

**Alternatives.** Weak localization or interaction corrections (ln T, T^1/2), and a small negative temperature coefficient, all produce 15 % changes over a decade in T and are not tested.

**Standard practice.** P-24, P-25, P-11.

**Strongest reading.** T^-1/4 and T^-1/2 forms both describe the 5 to 50 K data of one film with a 15 % resistance change, and 1/T is worse.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Would settle it:** local activation energy w(T) and fits of all three forms (and a power law) on several films with a wider R(T) change.
- **Summary:** Arrhenius is clearly worse; Mott and ES are not distinguished by a 15 % change in R.

### D-04: Low-temperature transport well described by 3D Mott VRH

**Claim (verbatim).** "In the insulating regime, low-temperature transport is well described by 3D Mott variable-range hopping (VRH)" (Abstract; Sec. III p4-5; Figs. 5-7)

**Internal evidence.** The VRH law is ln R = ln R0 + (T0/T)^(1/4), so T0 is the fourth power of the slope of ln R against T^-1/4. In Fig. 5 the slope is ≈0.47 ± 0.03 (ln R 6.348 to 6.485 over T^-1/4 0.38 to 0.67), giving T0 ≈ 0.05 K, consistent with Fig. 7. The paper's T0 values (Fig. 7: ≈5e-5 K to ≈0.65 K) are far below the fit temperatures (5 to 50 K): (T0/T)^(1/4) lies between ≈0.03 and ≈0.6, so R varies by only a few tens of per cent, as in Fig. 5. Mott VRH assumes the optimal hop, R_hop = (3/8)ξ(T0/T)^(1/4), exceeds the localization length, which needs T0 well above T (reviewer's recollection of the standard condition; source not opened, C-011). A rough estimate with T0 = 18/(kB N(EF) ξ³) and an assumed N(EF) ≈ 6e46 J^-1 m^-3 gives ξ ≈ 600 nm at T0 = 1e-4 K, ≈75 nm at 0.05 K and ≈33 nm at 0.6 K, at or above the 200 nm film thickness and the 21 to 34 nm columns for most films; even a hundred-fold larger N(EF) leaves ≈7 nm at the largest T0. That is not strong localization. "Insulating regime": the films of Figs. 5 to 8 have R□ ≈ 20 to 700 Ω/□, far below h/e² ≈ 25.8 kΩ; several superconduct at 2 to 3.8 K (Fig. 8), and R(5 K)/R(90 K) is ≈1.1 to 1.6 in Fig. 1; only the 6 sccm film (not in Figs. 5 to 8) is clearly insulating-like. In Fig. 6 the Mott line follows the data only below ≈16 K (top) and ≈8 K (middle), and the bottom panel is flat.

**Literature.** Refs. 32 to 34 and 36 (ZrNx hopping papers) are listed but never cited, so T0 is not compared with other ZrNx films. No VRH source was opened; C-011 only states the standard condition and is unverified.

**Alternatives.** Weak localization and electron-electron interaction (ln T, T^1/2) corrections for metallic films with R□ ≪ h/e², fluctuation conductivity above Tc (Tc is 2 to 3.8 K and the window reaches 5 K), granular tunnelling (ES-like) and a simple negative temperature coefficient. The paper tests none.

**Standard practice.** T0 compared with T and with a localization length from independent data; wide-range w(T) analysis; alternatives tested (P-8, P-11, P-24, P-25).

**Strongest reading.** In the 5 to 50 K window, one film (Fig. 5) has a resistance that rises by ≈15 % on cooling and is described about as well by T^-1/4 as by T^-1/2; fits of this form to many films give T0 values far below the fit temperature. This does not identify Mott VRH as the conduction mechanism.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: Fig. 5 axes (ln R 6.35 to 6.49); paper: Fig. 7 (T0 ≤ 0.65 K at T ≥ 5 K); paper: Fig. 8 (Tc 2.1 to 3.8 K); paper: Fig. 6
- **Would settle it:** the local activation energy w(T) and a comparison of T^-1/4, T^-1/2, ln T and T^1/2 forms for films with R(T) changing by an order of magnitude or more, together with an independent estimate of ξ_loc.
- **Summary:** T0 ≈ 5e-5 to 0.65 K ≪ T = 5 to 50 K and ΔlnR ≈ 0.14: no hopping regime is established.

### D-05: Fit window 15 to 50 K

**Check.** The text (p5) and the Fig. 8 discussion give 15 to 50 K. The Fig. 7 caption gives 5 to 50 K, and the curves of Fig. 5 (caption "15-50 K") span about 5 to 50 K on their own axes. Since films with Tc of 2 to 3.8 K and "saturation" below 15 K (p5) enter the 5 to 15 K range, the window matters for T0. It must be one of these; the paper says both.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7 caption; paper: Sec. III p5; paper: Fig. 5 axes
- **Would settle it:** the stated fit window per film.
- **Summary:** The fit window is 15-50 K in text and 5-50 K in the Fig. 7 caption and Fig. 5 axes.

### D-06: VRH range narrows with deposition temperature

**Claim (verbatim).** "room–temperature deposited films exhibit good agreement with 3D Mott VRH down to ∼ 15 K, while films deposited at 250 ◦C deviate from VRH behavior below ∼ 8 K" (Sec. III p5; Fig. 6)

**Internal evidence.** The three Fig. 6 panels carry no deposition temperature or sample label. If top, middle and bottom are the room-temperature, 250 °C and 500 °C films, then the Mott line matches the data only below ≈16 K (top) and below ≈8 K (middle), and departs above, which is the opposite end of the T axis from "agreement with 3D Mott VRH down to ∼ 15 K" and "deviate from VRH behavior below ∼ 8 K". The bottom panel is nearly flat, consistent with the text's metallic 500 °C film. The assignment is inferred, not given. This also bears on D-04: the fit range used for T0 (15 to 50 K or 5 to 50 K) lies largely in the region where Fig. 6 shows the line failing.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; paper: Sec. III p5
- **Would settle it:** labelled panels (deposition temperature, film, fit range) and the same ranges stated in the text.
- **Summary:** Unlabelled panels cannot be matched to the text, and the departures appear at the high-T end.

### D-07: Lower deposition temperature gives more insulating films

**Check.** For ref. [28] the abstract reports "a general trend of decreasing superconducting critical temperature ... as the deposition temperature is reduced" and a "transition from metallic to dielectric behavior with colder deposition" [C-005]; this supports the sentence for MBE ZrN on GaN. Ref. [29] has a title about nitrogen concentration; its content was not read (metadata only) [C-006]. The paper's "reduction in disorder" is an interpretation of one unlabelled panel set.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-06
- **Basis:** C-005; C-006
- **Would settle it:** R(T) of labelled films at several deposition temperatures and the content of ref. [29].
- **Summary:** Ref. [28] supports the trend; ref. [29] could not be read.

## Group D summary

- Verdicts: 0 Supported, 4 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-04 (E-01, E-03, E-04, E-07, E-08, F-01, F-02)
- Registry changes made in this phase: none
