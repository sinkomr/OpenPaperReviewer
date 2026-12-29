# Phase 3: Group C

### C-01: Parent anomalous Hall resistivity

**Check.** Fig. 4(g) gives 2.43 at 290 K and Fig. 4(a) about 2.3 at 300 K; the quoted 2.35 is the 300 K zero-field value in the text, a difference within reading. Fig. 3 disagrees in size, which is treated under C-03.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 4 shows about 2.3 to 2.4 uOhm cm at 290 to 300 K.

### C-02: Parent additional Hall resistivity

**Claim (verbatim).** "Pristine Mn3Sn crystals exhibit … additional Hall resistivity of about … 1.95 µΩ cm … at 290 K." (Abstract; Sec. IV)

**Internal evidence.** Fig. 4(a) shows a real overshoot in the loop near 17 mT and Fig. 4(g) gives a residual maximum of 1.95 at 290 K. The residual is rho minus a scaled M loop from a different instrument. The stated antisymmetrization, [rho(H) - rho(-H)]/2, does not say how the two sweep branches are paired, which matters for hysteretic loops. The text gives 1.7 at 300 K, matching Fig. 4(g). The overshoot above saturation (about 3.5 against 2.3) is visible in the loops of Fig. 4(a,c) before any subtraction. (Table I's 1.41 is headed rho_Add_xy, another geometry.)

**Literature.** Kimbell et al. note that inhomogeneous anomalous Hall response can be mistaken for a topological signal (abstract) [C-008].

**Alternatives.** Two AHE components with different coercivity and sign; field misalignment or branch mixing in antisymmetrization; mismatch of demagnetization between the SQUID and transport samples. None is excluded by a measurement.

**Standard practice.** Raw data and branch pairing (P-8, P-9, P-10, P-20).

**Strongest reading.** The measured loop has a hump that a single term proportional to M does not reproduce, of up to about 2 uOhm cm with this subtraction. The claim says no more than that; what causes the hump is judged under E-02.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. 3, Fig. 4(a,g), Table I; C-008
- **Would settle it:** Not needed for the claim; branch-resolved antisymmetrization and M(H) on the same bar would give the value an uncertainty.
- **Summary:** The hump is visible in the raw loops and the stated subtraction gives about 1.95; its value carries no uncertainty and its cause is judged separately.

### C-03: Co versus parent Hall resistivity at 0.2 T

**Claim (verbatim).** "the ρzx increases significantly (1.8 times) from 5 µΩ cm (Mn3Sn) to nearly 9 µΩ cm (Mn2.75Co0.25Sn)" (Sec. III C, p.4, Fig. 3)

**Internal evidence.** Fig. 3 maxima are about 4.6 and 9.3 (cooling), ratio 2.0; heating 3.8 and 7, ratio 1.8. But Fig. 4 is flat by 0.15 to 0.28 T and should equal Fig. 3 at 0.2 T. Parent: Fig. 3 about 2.85 at 300 K and 3.6 at 285 K, Fig. 4 2.3 and 2.05. Co at 300 K: about 5.3 against 2.75 (ratio 1.9). Co at 210 to 220 K heating (about 7) agrees with Fig. 4 (7.2). Reading errors are about 0.4 or less. The ordinary term at 0.2 T is about 0.1 and cannot explain it.

**Literature.** None needed; this is internal.

**Alternatives.** The two were extracted differently: for Fig. 3 the longitudinal contribution (Fig. S1) was subtracted (Sec. III C, p.4), while the loops were antisymmetrized. A residual offset, geometry factor, crystal or thermal history could explain the gap; the paper does not reconcile them. If Fig. 3 is the weaker set, so are the 5 and 9 in this claim.

**Standard practice.** Cross-check between protocols (P-14, P-16).

**Strongest reading.** The Co crystal has a larger Hall resistivity magnitude than the parent; the factor depends on which data set is used.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 4(c,d,g,h)
- **Would settle it:** One table of rho_zx at 0.2 T from both protocols for the same crystal, with geometry factor and thermal history.
- **Summary:** Fig. 3 gives this ratio for the cooling branch, but Fig. 3 and the Fig. 4 isotherms disagree by up to a factor of about two.

### C-04: Parent Hall signal vanishes below 280 K

**Claim (verbatim).** "the magnitude of ρzx gradually decrease with decreasing temperature and vanish below 280 K, where Mn3Sn enters into NSS phase" (Sec. III C, p.6, Fig. 4(c))

**Internal evidence.** Fig. 4(c,g): about 0.45 at 280 K and zero at 278 K. Fig. 3(a) at 0.2 T: about 4 at 280 K and 4.6 near 269 K on cooling; about 3.5 at 278 K on heating. Fig. 4(g) puts the NSS boundary at 278 K, and the text on p.4 puts the sharp jump at 269 K.

**Literature.** Yan et al. report the hysteretic AHE only above 270 K (abstract) [C-006].

**Alternatives.** Isotherms taken after warming from low temperature would follow the heating branch, but the heating branch is already at full size by 279 K. Thermometer offset of several kelvin between runs is possible and not discussed.

**Standard practice.** State thermal protocol for a first-order transition (P-8, P-16).

**Defence.** The sentence describes the Fig. 4(c) isotherms, and Fig. 2(a) independently puts TS at 278 K, so the loss of the parent signal at the reorientation stands; only the temperature needs reconciling. Hence Minor.

**Strongest reading.** The parent AHE is lost at a first-order transition somewhere between about 265 and 280 K, depending on the data set.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a) against Fig. 4(c,g)
- **Would settle it:** The thermal history of both measurements, and isotherms at 270 to 278 K after cooling from above 300 K.
- **Summary:** Fig. 3(a) shows a parent Hall signal of 3.5 to 4.5 uOhm cm at 269 to 278 K, where Fig. 4 shows none.

### C-05: Co values at 300 K and Rs

**Claim (verbatim).** "With further increase in temperature, ρAzx decreases to 2.7 µΩ cm at 300 K. The maximum estimated value of Rs is 1.83 cm3/C at 210 K" (Sec. III C, p.6)

**Internal evidence.** The 2.7 uOhm cm at 300 K matches Fig. 4(b). For Rs: cell a = 5.67, c = 4.53 A, two formula units, gives 63.1 A^3 per f.u., so 1e-3 muB/f.u. = 147 A/m. Co at 300 K: with M - chi H = 2.7e-3 (Fig. 4(b) right axis), mu0 M = 4.99e-4 T and Rs = 2.75e-8 ohm m / 4.99e-4 T = 55 cm^3/C; with the 3.6e-3 remanence of Sec. III B, 41 cm^3/C. Quoted: 0.55. Parent: 2.2e-3 to 4.4e-3 gives 28 to 57 cm^3/C; quoted C = 0.59. The 210 K value of 1.83 cannot be recomputed (M not shown) but is on the same scale. The same value 0.55 appears as Rs on p.5.

**Literature.** No source needed.

**Alternatives.** A different definition of M (for example in Gaussian units with 4 pi) does not remove a factor of 100 with the stated Eq. 2.

**Standard practice.** Recomputable derived numbers (P-15).

**Strongest reading.** The 2.7 uOhm cm stands; Rs needs correction by roughly two orders of magnitude. rho_Add uses the scaled M curve and is not affected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(a,b)
- **Would settle it:** Recompute Rs with units stated.
- **Summary:** The quoted Rs values are roughly 75 to 100 times too small for the plotted resistivity and magnetization.

### C-06: Ordinary Hall coefficient

**Check.** R0 = 4.3e-3 cm^3/C gives 0.13 uOhm cm at 0.3 T, about 5% of the parent signal, so the ordinary term is small. The fits and high-field data are not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The ordinary term implied is small compared with the signal.

### C-07: 75 K hysteresis in Co crystal

**Claim (verbatim).** "In case of, Mn2.75Co0.25Sn shows … a broad jump at 185 K. Then ρzx decreases to zero at 170 K, with a broad hysteresis of width 75 K." (Sec. III C, p.4)

**Internal evidence.** Fig. 3(b): midpoints about 177 K (cooling) and 187 K (heating); branches differ from about 165 to 260 K. Neither number is 75 K, and no definition is given.

**Literature.** None needed.

**Alternatives.** Sweep-rate lag; rate not stated.

**Standard practice.** P-3, P-16.

**Strongest reading.** Broad thermal hysteresis with about 10 K midpoint separation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b)
- **Would settle it:** A stated definition of the width.
- **Summary:** Branches differ over a wide range, but the transition midpoints are only about 10 K apart.

### C-08: 15 K hysteresis in parent

**Claim (verbatim).** "A pronounced thermal hysteresis is observed between the heating and cooling cycles, with a hysteresis width of 15 K." (Sec. III C, p.4)

**Internal evidence.** Fig. 3(a): midpoints about 267 K (cooling) and 275 K (heating); onset of cooling to end of heating is about 263 to 279 K.

**Literature.** The companion preprint reports resistivity hysteresis from 273 to 280 K [C-001].

**Alternatives.** Sweep-rate lag.

**Standard practice.** P-3.

**Strongest reading.** A first-order transition with about 9 K midpoint hysteresis at 0.2 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a)
- **Would settle it:** A stated definition of the width.
- **Summary:** Midpoints are about 8 to 10 K apart; 15 K matches only the full onset-to-end span.

### C-09: 9 uOhm cm at 210 K

**Claim (verbatim).** "With Co doping (8%), the ρAzx is enhanced to 9 µΩ cm at 210 K" (Sec. IV)

**Internal evidence.** Fig. 4(h): 7.2 at 210 K, maximum 7.4 at 205 K (reading +-0.15). Fig. 4(d): no curve exceeds about 7.6. Table I and p.6 give 9 at 210 K. Fig. 3(b) cooling is about 9.2 at 0.2 T, but heating is about 7, and Fig. 3 disagrees with Fig. 4 elsewhere (C-03).

**Literature.** Internal.

**Alternatives.** A different crystal or thermal branch; the text does not say so.

**Standard practice.** P-14.

**Strongest reading.** The Co crystal reaches about 7.4 uOhm cm in field-swept data near 205 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(d,h)
- **Would settle it:** The data point behind 9 uOhm cm in the Fig. 4 isotherm set.
- **Summary:** The isotherms give about 7.2 at 210 K and at most 7.4; 9 appears only on the cooling branch of Fig. 3(b).

### C-10: Fourfold enhancement

**Claim (verbatim).** "with minute Co doping (8%), anamolous Hall resistivity (ρAzx) is enhanced by 4 times near TS1." (Abstract)

**Internal evidence.** At 210 K the parent signal is zero, so a same-temperature ratio is undefined. Maximum to maximum: 7.4/2.43 = 3.0 (+-0.1). 9/2.35 = 3.8, which uses the value rejected under C-09. At 300 K the ratio is 2.75/2.3 = 1.2. From Fig. 3 it is 2.

**Literature.** Internal.

**Alternatives.** None.

**Standard practice.** P-15.

**Strongest reading.** The largest anomalous Hall resistivity of the Co crystal, near 205 K, is about three times the parent's largest, near 290 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(g,h)
- **Would settle it:** A statement of which two values are compared.
- **Summary:** The plotted maxima give 7.4/2.43 = 3.0; 4 needs the value 9 divided by the parent 300 K value.

### C-11: Additional Hall term suppressed

**Check.** Fig. 4(d) loops show no overshoot at any temperature, and the Fig. 4(b) residual is within about 0.3 uOhm cm against about 2 in the parent. 'Completely' is stronger than a residual of this size; residuals at other temperatures are not shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** No cusp in the Co loops; residual at 300 K is within about 0.3 uOhm cm.

### C-12: Temperature window of the Co AHE

**Check.** Fig. 3(b) and Fig. 4(h) agree on the shape: near zero at 160 to 165 K, maximum at 200 to 220 K, lower at 300 K. This extends the AHE about 100 K below the parent's window.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both data sets show onset near 170 K, a maximum near 200 to 220 K and a fall to 300 K.

### C-13: xy-plane Hall data

**Claim (verbatim).** "the AHE along xy plane (ρAxy) is completely absent at 300 K for parent and Mn2.75Co0.25Sn while ρAddxy contribution is prominent" (Sec. III C, p.7)

**Internal evidence.** Not shown in the main text.

**Literature.** Low et al. report a large xy-plane topological Hall signal in Mn-deficient Mn3Sn (abstract) [C-007]; it does not test these crystals.

**Alternatives.** Cannot be assessed.

**Standard practice.** Show the data.

**Strongest reading.** Nothing can be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. III C
- **Would settle it:** Supplementary Fig. S2(c).
- **Summary:** Evidence is only in supplementary Fig. S2(c).

### C-14: Second crystal

**Claim (verbatim).** "To confirm the reproducibility of the enhancement in AHE, additional measurements were performed on another crystal from the same batch" (Sec. III C, p.6)

**Internal evidence.** Stated only. Given C-03, the second crystal is important.

**Literature.** None.

**Alternatives.** Cannot be assessed.

**Standard practice.** P-17.

**Strongest reading.** A second crystal is said to have been measured.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. III C
- **Would settle it:** Supplementary Figs. S2(a-c).
- **Summary:** The reproducibility data are in supplementary material that was not supplied.

## Group C summary

- Verdicts: 5 Supported, 5 Partially Supported, 0 Unsupported, 2 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-02, C-09, C-10
- Registry changes made in this phase: none
