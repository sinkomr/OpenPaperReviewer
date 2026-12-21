# Group C: Response to bias: observations and quantities

All Fig. 3 numbers below were digitized from the figure (see `00_extraction.md`, section 3). Depths are in units of 10^15 at/cm². Reading uncertainty: about ±0.3 at.% on a concentration and about ±3 % on an integral.

### C-01: +1 V lowers the lithium concentration in the cathode

**Claim (verbatim).** "The application of a potential of +1 V to the anode results in a decrease in lithium concentration within the cathode" (p. 4)

**Internal evidence.** Fig. 3 shows it. Averaged over depths 1700 to 3000, Li is 20.0 at.% in the first 0 V profile, 17.2 at.% at "1V", 20.4 at.% in the second 0 V profile and 20.5 at.% at "-1V". The drop of 2.8 at.% is sustained over the whole peak, and compares with a point-to-point scatter of about 1.0 at.% between the two 0 V profiles. Integrated from depth 1400 to 3300, the +1 V profile holds 43 ×10^15 Li/cm² less than the first 0 V profile, 8.4 % of the total. The four curves carry independent noise, so they are separate measurements (P-19).

**Literature.** Voltage-driven lithium depletion of a thin-film cathode, seen by depth profiling, is known ([C-006], [C-004], abstracts); the observation is of an expected kind.

**Alternatives.** A different beam spot with a different local stack, or a change caused by beam dose. The return of the profile at the second 0 V measurement argues against a monotonic drift with dose. The paper does not say whether the four profiles share a spot (P-7, P-22), so spot-to-spot variation is not excluded by anything stated.

**Standard practice.** One sample, one bias cycle, no error bands (P-20). The effect is several times the scatter, so the observation does not hinge on the missing error bars.

**Strongest reading.** The profile labelled "1V" has about 14 % less lithium in the cathode region than the profiles taken at 0 V before and after it. That is the claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, +1 V against both 0 V profiles
- **Summary:** In Fig. 3 the cathode-region Li falls from about 20.0 to 17.2 at.% at +1 V, several times the scatter between repeated 0 V profiles.

### C-02: The lithium goes to the LCO/LAGP interface

**Claim (verbatim).** "it indicates a localized redistribution of a limited amount of lithium from the cathode toward the LCO/LAGP interface" (p. 5); the sentence before it places the accumulation "at the adjacent LCO/LAGP interface on the electrolyte side" (pp. 4–5).

**Internal evidence.** The direction is shown: lithium is lost at depths 1400–3300 and gained at greater depth. The localization is not. The +1 V curve lies above the first 0 V curve from depth about 3350 to about 6375, the end of the axis. Of the 54 ×10^15 Li/cm² gained beyond depth 3300, 23 lie between 3300 and 4500 and 31 between 4500 and 6300, where the pristine profile is a flat 2.4 at.% and the +1 V profile averages 4.3 at.%. More than half of the displaced lithium therefore appears at least 700 ×10^15 at/cm² (roughly 65 nm on the paper's own thickness scale) beyond the point where the pristine Li profile has fallen to half (depth about 3790). The loss is not interfacial either: it extends over 1400–3300, the full width of the Li-bearing layer, and is as large on the side facing the top Cu as on the side facing the electrolyte.

Fig. 3 marks no layer boundaries and shows no other element, so the LCO/LAGP interface cannot be located in it. Fig. 2 cannot be used to locate it, because the pristine Li profile there (peak at 1900, half-maximum 1200–2750) does not coincide with the "0 V, 1st" profile of Fig. 3 (peak at 2525, half-maximum 1600–3790). On the Fig. 2 scale, depths beyond about 3500 are the Fe2O3 anode, the lower Cu and the substrate.

**Literature.** Not needed.

**Alternatives.** The long tail could be instrumental: multiple scattering and straggling spread the signal of deep lithium to greater apparent depth. If so, the depth resolution at this depth is hundreds of 10^15 at/cm², and a localization at the interface cannot be read from the data either way.

**Standard practice.** Layer markers (Co, P, Fe, Cu for each bias state) on the same axis, and the depth resolution at that depth (P-18, P-21).

**Strongest reading.** At +1 V lithium leaves the cathode layer across its whole thickness and appears at greater depth, spread over at least 3000 ×10^15 at/cm² on the far side of the cathode. Whether it sits at the interface, in the electrolyte, in the anode or beyond is not determined.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, +1 V minus 0 V (1st) at depths 3300–6300; Fig. 2 against Fig. 3 pristine Li profiles
- **Would settle it:** the Co, P, Ge, Fe and Cu profiles for each bias state on the axis of Fig. 3, with the simulated depth resolution for Li at the interface depth.
- **Summary:** Li leaves the whole cathode layer and appears deeper, but over half of the gain lies 65 nm or more past the pristine Li edge and no layer boundary is marked.

### C-03: Not a uniform shift of the profile

**Check.** In Fig. 3 the rising edges of the +1 V and 0 V curves coincide (half-maximum at depth 1600 and 1600), the peak is lower at +1 V (19.7 against 22.2 at.%) and the trailing side is higher (half-maximum at 4050 against 3790). A rigid shift would move both edges together. The shape changes; the sentence is right.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** The leading edge is unchanged while the peak drops and the trailing side rises, which is a change of shape, not a shift.

### C-04: Total lithium is conserved

**Claim (verbatim).** "Integration of the lithium signal across the LCO and LAGP layers shows that the total lithium content remains constant within experimental uncertainty." (p. 5; Abstract 4)

**Internal evidence.** The paper gives no integrals, no limits of integration and no uncertainty. The figure allows the check. Integrated over depths 0 to 6300, the four profiles hold 512, 525, 511 and 499 ×10^15 Li/cm² (0 V, +1 V, 0 V, −1 V). The spread is ±2.6 % about the mean, within the reading uncertainty of about 3 %. Over a narrower window that might stand for "the LCO and LAGP layers", 800 to 4500, the values are 465, 448, 466 and 455: the +1 V profile is 3.7 % low, because part of the displaced lithium lies deeper than 4500 (C-02, C-05).

**Literature.** Not needed.

**Alternatives.** Not applicable to an integral.

**Standard practice.** The integrals and their uncertainties would normally be tabulated (P-3), and the result shown to be stable against the choice of limits (P-11). The check is also not a sensitive one: a loss or gain of about 5 % of the lithium, half the size of the effect itself, would pass it.

**Strongest reading.** Over the plotted depth range the integrated lithium is the same in all four states to within about 5 %. Given that ERDA quantification is rarely better than that, this is the claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, integrals of the four profiles
- **Summary:** The four Fig. 3 profiles integrate to 499–525 ×10^15 Li/cm², equal within about 5 %, though the paper tabulates nothing.

### C-05: No lithium goes into the current collector or substrate

**Claim (verbatim).** "The applied electric field therefore does not extract lithium from the analyzed structure or induce measurable lithium losses into the current collector or substrate." (p. 5)

**Internal evidence.** The first half follows from C-04: lithium stays within the profiled depth. The second half needs the positions of the collector and substrate in Fig. 3, which the figure does not give. What the figure shows is that the +1 V excess continues to the end of the axis: between depths 4500 and 6000 the +1 V curve averages 4.3 at.% against 2.4 at.% before bias, an excess of about 31 ×10^15 Li/cm², roughly 6 % of the total. In Fig. 2 the lower Cu collector peaks at depth 4100 and the substrate signal dominates beyond about 4500. Read against Fig. 2, the excess sits at depths assigned to the anode, the lower collector and the substrate. Fig. 3 is offset from Fig. 2 (C-02), so this reading is not certain; the second half, though, is the paper's to show, and nothing shown supports it.

**Literature.** Not needed.

**Alternatives.** An instrumental tail from lithium that is really at the LCO/LAGP boundary would give the same curve (C-02). The paper does not address it.

**Standard practice.** Marker elements on the same axis for each bias state (P-18).

**Strongest reading.** Lithium is not lost from the depth range analysed, within about 5 %: that is the first half of the sentence, and it holds. That none of it reaches the depths of the collector or substrate is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, integrals of the four profiles and +1 V excess at depths 4500–6300; Fig. 2, positions of the lower Cu and substrate
- **Would settle it:** the Fe, Cu and Al profiles for the +1 V state on the axis of Fig. 3, showing where the anode, collector and substrate begin.
- **Summary:** No Li is lost from the profiled depth (C-04), but the +1 V excess runs to the end of the axis, at depths Fig. 2 assigns to anode, collector and substrate.

### C-06: About 9.3 % of the lithium is redistributed

**Check.** From the digitized Fig. 3, the +1 V profile has lost 43–44 ×10^15 Li/cm² from the peak region and gained 54–57 beyond it, out of 512: 8.4–8.6 % and 10.5–11 %. The stated 9.3 % lies between the two, within the reading uncertainty of about ±1.5 percentage points. The number is reproduced. The paper does not say how it was computed and gives no uncertainty (P-2, P-3); with a scatter of about 1 at.% per point the second digit is not significant.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, +1 V minus 0 V (1st)
- **Summary:** Digitizing Fig. 3 gives about 8.5 % lost and about 10.5 % gained, bracketing the stated 9.3 %.

### C-07: ±1 V reversibly redistributes about 9.3 % of lithium in the interface region

**Claim (verbatim).** "we show that an applied bias of ±1 V results in a reversible redistribution of approximately 9.3% of lithium in the interface region, while conserving its total content" (Abstract 4; p. 8)

**Internal evidence.** Three parts of the sentence hold: a redistribution of about 9–10 % at +1 V (C-06), its disappearance when the bias is removed (C-09), and conservation within about 5 % (C-04). Two parts do not.

"±1 V": only +1 V changes the profile. In the cathode region the −1 V profile averages 20.5 at.%, against 20.0 and 20.4 at.% for the two 0 V profiles; beyond depth 4500 it averages 2.3 at.% against 2.4 and 2.3. There is no redistribution at −1 V of the kind seen at +1 V, in either direction. The response is to one polarity.

"in the interface region": the body of the paper gives 9.3 % as a fraction "of the total lithium content in the system" (p. 5), and that is what the figure reproduces. It is not a fraction of the lithium in an interface region, and the lithium involved is not confined to one: the loss spans the whole cathode layer and the gain spans the rest of the plotted depth (C-02).

**Literature.** Not needed.

**Alternatives.** See D-01 for what a one-polarity response suggests.

**Standard practice.** The abstract should state a result no more strongly than the body (P-14) and use one definition of a quantity (P-16); a headline number normally carries an uncertainty (P-3).

**Strongest reading.** A bias of +1 V moves about 9–10 % of the profiled lithium out of the cathode layer to greater depth; the change is gone when the bias is removed, and the total is conserved within about 5 %.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, −1 V against the 0 V profiles; p. 5 against Abstract 4
- **Would settle it:** the difference profile and integrated displaced lithium for each of the four states with uncertainties, and a statement of what the 9.3 % is a fraction of.
- **Summary:** About 9–10 % of total Li moves at +1 V only; −1 V gives no comparable change, and the Li involved is not confined to an interface region.

### C-08: Absolute amount and charge of the redistributed lithium

**Claim (verbatim).** "this fraction represents 2.06 × 10¹⁵ Li atoms per cm⁻². For the 5 mm² area analyzed by ToF-ERDA, this corresponds to approximately 1 × 10¹⁴ lithium atoms, equivalent to a reversible ionic charge of 1.7 ×10⁻⁵ C." (p. 5)

**Internal evidence.** The arithmetic is right given its inputs: 0.093 × 2.21 ×10^16 cm⁻² = 2.06 ×10^15 cm⁻²; × 0.05 cm² = 1.03 ×10^14 atoms; × 1.602 ×10^-19 C = 1.65 ×10^-5 C. The unit "per cm−2" is a slip for cm⁻². No uncertainty is carried through (P-4).

The input conflicts with the figure the fraction came from. Fig. 3 gives the displaced lithium directly, as the area between the +1 V and 0 V curves: 43 to 57 ×10^15, that is (4.3–5.7) ×10^16 Li/cm². This is 21 to 28 times the stated 2.06 ×10^15. On the ERDA scale the same 5 mm² would hold (2.2–2.9) ×10^15 displaced atoms, a charge of (3.4–4.6) ×10^-4 C. The two scales are those of B-03, and the paper offers nothing to choose between them. No current or charge was measured during biasing, so there is no electrical value to compare with either (P-23).

**Literature.** Not needed.

**Alternatives.** None for the arithmetic; for the scale, see B-03.

**Standard practice.** A charge derived from a profile is normally checked against the charge passed in the external circuit (P-23).

**Strongest reading.** The displaced lithium is 9–10 % of the inventory; its absolute amount is either about 2 ×10^15 or about 5 ×10^16 atoms/cm², depending on which of the paper's two lithium scales is right.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-03
- **Basis:** paper: Fig. 3, area between the +1 V and 0 V (1st) curves; p. 5
- **Would settle it:** reconciling the NDP and ERDA lithium areal densities (B-03), and the charge that flowed in the external circuit during the +1 V step.
- **Summary:** The arithmetic is correct, but Fig. 3 itself gives (4.3–5.7) ×10^16 displaced Li/cm², 21 to 28 times the stated value.

### C-09: The profile returns close to its original state at 0 V

**Check.** The second 0 V profile matches the first: 20.4 against 20.0 at.% in the cathode region, 2.3 against 2.4 at.% beyond depth 4500, integrals 511 against 512 ×10^15 Li/cm², and an r.m.s. difference of 1.1 at.% over depths 1000–4500, against 2.3 at.% for the +1 V profile. "Returns close to its original state" is what Fig. 3 shows. It is one cycle on one sample, and how long after removing the bias the profile was taken is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, 0 V (2nd) against 0 V (1st)
- **Summary:** The second 0 V profile agrees with the first within the point scatter of about 1 at.%.

### C-10: Complete reversal on polarity reversal

**Claim (verbatim).** "Upon polarity reversal, the lithium redistribution is completely reversed" (Abstract 5). On p. 6: "Application of −1 V restores the lithium concentration within the cathode."

**Internal evidence.** After the −1 V step the profile is back near the pristine one, so the end state is as described. The cause is not. Fig. 3 shows the redistribution already reversed in the second 0 V profile, taken before −1 V was applied (C-09); the paper says so itself on p. 6 ("Upon removal of the positive bias, the lithium distribution returns close to its original state"). The −1 V step then adds nothing in the cathode region (20.5 against 20.4 at.%). The reversal follows removal of the bias, not reversal of its sign, and "The dependence on polarity demonstrates the reversibility" (p. 6) does not describe the data.

"Completely" is not quantified. The −1 V profile lies below the pristine one between depths 3300 and 4500 by about 24 ×10^15 Li/cm², some 5 % of the total and about half the size of the +1 V effect; its r.m.s. difference from the pristine profile is 1.7 at.%, against 1.1 at.% for the second 0 V profile. With a conservation test good to about 5 % (C-04), reversal is shown to within roughly half the effect size, in a single cycle. The paper's own wording varies between "returns close to" and "complete reversibility".

**Literature.** Not needed.

**Alternatives.** Relaxation at 0 V is what a charged cell does when it self-discharges or is short-circuited; see D-01.

**Standard practice.** Repeated cycles and a residual with uncertainty (P-3, P-7); an abstract that matches the body (P-14, P-16).

**Strongest reading.** The change produced by +1 V disappears when the bias is removed; a following −1 V step leaves the cathode region unchanged. Reversal is shown to within about 5 % of the lithium, once.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, 0 V (2nd) and −1 V against 0 V (1st); p. 6
- **Would settle it:** several +1 V / 0 V / −1 V cycles on one spot with the residual after each step and its uncertainty, and the time between removing the bias and measuring.
- **Summary:** The redistribution is already gone at 0 V before −1 V is applied; reversal is shown once, to within about half the effect size.

## Group C summary

- Verdicts: 5 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-04, C-05, C-10 (D-01); C-09, C-04 (D-03); C-06 (D-05)
- Registry changes made in this phase: none
- Changed in Phase 7 (see `07_verification.md`): C-05 from Unsupported to Partially Supported; the trailing half-maximum of the "0 V, 1st" profile from 3650 to 3790 (C-02, C-03); the lost fraction from 8.6 % to 8.4 % (C-01, C-06)
