# Phase 3: Group D

### D-01: sigma A = 1.80 mW/K^4

**Claim (verbatim).** "the combined thermal boundary resistance data at the two coldest temperatures fits well to σA=1.80 [mW/K4]" (pp. 13-14)

**Internal evidence.** Each fit line in Fig. 11 can be inverted: sigma A = P / (T^4 - T_bath^4). End points at 975 nW (209, 221.5, 276, 360.5 mK at 50, 150, 250, 350 mK) give 0.51, 0.51, 0.51 and 0.52 mW/K^4. With 1.80 mW/K^4 the 50 mK curve would end near 153 mK, not 209 mK (calculation; reading uncertainty 1.5 mK, about 3 %).

**Literature.** The T^4 form follows the acoustic-mismatch picture [C-008].

**Alternatives.** A different definition of the constant could give a factor 4 (B against sigma), but 0.51 x 4 = 2.0, not 1.80.

**Standard practice.** A quoted fit constant should reproduce its own plot (P-9).

**Strongest reading.** The data follow a T^4 law with sigma A of about 0.51 mW/K^4.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 14; Fig. 11
- **Would settle it:** Give the fitted value, the fit method and which value was used in Figs. 12a and 13.
- **Summary:** Quoted constant is 3.5 times what Fig. 11 plots.

### D-02: rejection above bath

**Check.** Fig. 11 shows the hot chip warming with dissipated power at all four bath temperatures.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown in Fig. 11.

### D-03: nulling removes hot-cold gradient

**Check.** Matching the cold thermometer to the bath does not null the hot-cold difference: the same paragraph says the hot chip is warmer than the bath. The measurement gives net lift at a cold temperature equal to the bath, across a finite hot-cold difference.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 15; Fig. 11
- **Would settle it:** Reword as lift at T_cold = T_bath.
- **Summary:** The hot side is warmer than the bath, by the paper's own account.

### D-04: 370 nW heat lift

**Claim (verbatim).** "Our maximum measured heat lift is 370 nW at 325 mK (with an electrical work input power of 1.55 µW)." (p. 15; Fig. 13a)

**Internal evidence.** The load is the electrical power into one over-biased electron thermometer. Its junctions are about 1 um^2 (p. 16) with 621 ohm um^2, so 370 nW through two in series needs about 17 uA and 21 mV, far above the 0.34 mV gap voltage (calculation). Far above the gap a junction splits its power about equally between its two electrodes. About half would then enter the normal island and half the superconducting electrodes, which are bumped to the hot side. The paper calls the element an Ohmic heater and models under 1 % recombination in cooler counter-electrodes, which suggests that much of that half drains to the trap.

**Literature.** No source is cited for the method.

**Alternatives.** Heat leaving through the superconducting leads and the heater island's bumps would be counted as lifted although it never loaded the cold chip.

**Standard practice.** Heat-load calibrations normally use a heater whose whole power is deposited in the load (P-13); no uncertainty or load curve at fixed temperature with varied load is shown (P-2).

**Strongest reading.** The cooler held the chip at bath temperature with 370 nW dissipated in an on-chip element; the lift from the chip may be as low as about half that.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 15-16
- **Would settle it:** A four-wire resistive heater with superconducting leads wholly on the cold chip; equal lift from it would falsify this concern.
- **Summary:** Heater power may be overcounted by up to about a factor of two.

### D-05: summary: 1.55 uW heat lift

**Claim (verbatim).** "The maximum measured heat lift was 1.55 µW at 325 mK" (Summary, p. 16)

**Internal evidence.** Marked as not headline: it restates the headline heat-lift claim D-04 with the wrong quantity. Page 15 and Fig. 13a give 370 nW of lift with 1.55 uW of electrical work in; 370/1550 = 0.239, the quoted COP. The summary prints the work input as the heat lift.

**Literature.** Not a literature matter.

**Alternatives.** None: the two numbers are labelled in Fig. 13a.

**Standard practice.** Summary values should match the body (P-8).

**Strongest reading.** The reported maximum lift is 370 nW (subject to D-04).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 15; Fig. 13a
- **Would settle it:** Replace 1.55 uW by 370 nW.
- **Summary:** The summary's heat lift is the input power, 4.2 times the lift.

### D-06: COP 0.239

**Claim (verbatim).** "the maximum Coefficient Of Performance was 0.239 at 325 mK" (Summary, p. 16; p. 15)

**Internal evidence.** 370 nW / 1550 nW = 0.239 at 325 mK. It inherits the heater-power question of D-04.

**Literature.** No outside benchmark needed.

**Alternatives.** If only about half the heater power loaded the chip, COP would be about 0.12.

**Standard practice.** An uncertainty and a fully deposited heat load are expected (P-2, P-13).

**Strongest reading.** The ratio of dissipated test power to cooler work was 0.239.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: p. 15
- **Would settle it:** As D-04.
- **Summary:** Ratio is arithmetic; its numerator may be overcounted.

### D-07: second-law efficiency 2.24 %

**Claim (verbatim).** "the maximum 2nd Law Efficiency was 2.24% at 275 mK." (Summary, p. 16; p. 15)

**Internal evidence.** COP / COP_Carnot with COP_Carnot = T_c/(T_h - T_c). At 275 mK (COP about 0.19), 2.24 % needs T_h about 307 mK. Page 15 says only a limited efficiency estimate is possible; the summary quotes 2.24 % without that caveat. Fig. 13a plots 330 mK, which gives 3.8 %. The Fig. 11 calibration with 1.44 uW gives 304 mK and 2.0 %. Fig. 13b therefore agrees roughly with Fig. 11 and not with Fig. 13a (calculation, about 15 % reading uncertainty).

**Literature.** No outside benchmark needed.

**Alternatives.** A different sigma A or Carnot convention could have been used; neither is stated.

**Standard practice.** Derived efficiencies should state the temperatures used (P-9). It also scales with the heat lift of D-04.

**Strongest reading.** About 2 %, as an upper estimate.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: Figs. 11, 13a, 13b
- **Would settle it:** Tabulate T_c, T_h, load and work for each point.
- **Summary:** Order 2 % holds with the Fig. 11 calibration; inputs conflict and lift is uncertain.

### D-08: plotted rejection temperatures

**Claim (verbatim).** "The hot side chip’s temperature can be calculated using the total power that goes into that chip, namely the load plus electrical work in." (p. 15; Fig. 13a)

**Internal evidence.** With T_h^4 = T_bath^4 + (load + work)/(0.51 mW/K^4): 179 mK at 150 (plotted 207), 304 at 275 (plotted 330), 349 at 325 (plotted 372), 432 at 425 (plotted 456). The plotted points are 23 to 32 mK high and imply a sigma A of 0.11 to 0.24 mW/K^4 that varies with temperature (calculation; reading uncertainty about 5 mK). The Fig. 13 caption also swaps (a) and (b).

**Literature.** Not a literature matter.

**Alternatives.** Another calibration for this run would explain it, but none is reported.

**Standard practice.** Derived temperatures should follow from the stated calibration (P-9, P-14).

**Strongest reading.** The hot chip was warmer than the bath under drive, by less than Fig. 13a shows if Fig. 11 applies.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 11; Fig. 13a
- **Would settle it:** State the formula and constant used for Fig. 13a.
- **Summary:** Fig. 13a temperatures do not follow from the Fig. 11 calibration.

### D-09: COP comparable to Peltier

**Check.** The COP numbers fall in the quoted range, but COP depends strongly on the temperature ratio spanned, which differs greatly between the two cases; the 2 % second-law figure is the closer comparison. The blog source (ref 43) was not opened.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 15
- **Would settle it:** Compare at equal T_h/T_c.
- **Summary:** COP alone is not a like-for-like comparison.

### D-10: 2.43 uW/cm^2

**Check.** 370 nW / 0.1521 cm^2 = 2.43 uW/cm^2. The value is only as good as the lift in D-04.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: p. 15
- **Would settle it:** As D-04.
- **Summary:** Arithmetic correct; inherits the lift uncertainty.

### D-11: 42 uW/cm^2 at full fill

**Claim (verbatim).** "in principle increasing the junction fill factor closer to 100% would enable a heat lift of 42 μW/cm2." (p. 15)

**Internal evidence.** Total junction area is 2242 x 786 um^2 = 1.762 mm^2, 11.6 % of the chip, so 370 nW over junction area is 21 uW/cm^2. The value 42 results from dividing by 1122 x 786 um^2, one junction per island instead of two. Scaling by the 74 % array fill alone would give 3.3 uW/cm^2 (calculation).

**Literature.** Not a literature matter.

**Alternatives.** Correcting also for the 80 % yield would give 26 uW/cm^2, still not 42.

**Standard practice.** A projection should follow from the stated geometry (P-9).

**Strongest reading.** Junctions covering the whole chip would give about 21 uW/cm^2 if lift scaled with junction area, before D-04 and new loads.

**Severity.** The number appears only as an "in principle" or follow-on projection on pp. 15-16. The abstract gives no figure, and the summary (p. 17) names fill factor and junction resistance only qualitatively, so correcting it leaves those conclusions standing.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 3, 15
- **Would settle it:** Show the calculation; use both junctions per island.
- **Summary:** Projection is a factor of two high by the paper's own areas.

### D-12: above 1 mW/cm^2 with 17 ohm um^2

**Claim (verbatim).** "Implementing this value in our cooler would increase the tunneling heat moved by 36x, raising the projected heat lift to above 1 mW/cm2." (pp. 15-16)

**Internal evidence.** 621/17 = 36.5. Applied to 21 uW/cm^2 (D-11) this gives 0.77 mW/cm^2, below 1 mW/cm^2; only the doubled value 42 gives 1.5.

**Literature.** Hätinen et al. report 17 ohm um^2 barriers in Al-AlOx-Nb coolers operated above 1 K, where Al is normal and Nb superconducting [C-005].

**Alternatives.** Andreev current grows faster than tunnel current as barriers thin, and recombination, back-leak and hot-side heating grow with power; none is included in linear scaling.

**Standard practice.** A projection of this size is normally run through the thermal model (P-15).

**Strongest reading.** Lower-resistance barriers would raise the tunnelling current; the net lift density has not been estimated.

**Severity.** The number appears only as an "in principle" or follow-on projection on pp. 15-16. The abstract gives no figure, and the summary (p. 17) names fill factor and junction resistance only qualitatively, so correcting it leaves those conclusions standing.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** D-11
- **Basis:** paper: p. 15; C-005
- **Would settle it:** Model the 17 ohm um^2 case with the same 3D code.
- **Summary:** Rests on the factor-of-two slip and on linear scaling.

## Group D summary

- Verdicts: 1 Supported, 5 Partially Supported, 1 Unsupported, 5 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, D-11
- Registry changes made in this phase: splits or merges, or none: none
