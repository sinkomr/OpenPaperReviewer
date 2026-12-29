# Phase 3: Group B, KOH etching and window formation

### B-01: Initial etch rate

**Check.** Read from the inset; the 510 µm series starts much lower (about 0.25 µm/min), which the paper ascribes to native oxide.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2 inset
- **Summary:** Most early points lie near 0.95–1.25 µm/min.

### B-02: Literature (100) rate

**Claim (verbatim).** "the expected silicon etch rate in 15 wt.% KOH at 80 ◦ C is approximately 1.5 µm/min in the (100) direction6" (Sec. III, p.4)

**Internal evidence.** Used as the dashed line in Fig. 2 and for the 4–5 h estimate (380/1.5 = 253 min).

**Literature.** Only the abstract of Ref. 6 was reached, and it gives no rate [C-006].

**Alternatives.** The measured 1.2 µm/min could reflect temperature or concentration rather than a departure from the literature.

**Standard practice.** Comparison needs matched concentration and temperature (P-15).

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-006
- **Would settle it:** The table in Ref. 6 giving this value.
- **Summary:** The full text of the cited review could not be reached; its abstract gives no rate.

### B-03: Literature (111) rate

**Claim (verbatim).** "the etch rate in the (111) direction is much lower, approximately 0.02 µm/min35 ." (Sec. III, p.4)

**Internal evidence.** The value sets the 38 µm mask widening used in Fig. 2 (top axis and estimate line).

**Literature.** Yu et al. study Si{111} surface morphology at 30 wt% KOH, 85 °C, with isopropanol. The full page was read and no rate in µm/min or nm/min, and no 15 wt% or 80 °C condition, was found [C-035].

**Alternatives.** The value may be right and come from another source.

**Standard practice.** An input constant should be traceable.

**Strongest reading.** The (111) rate is far below the (100) rate; 0.02 µm/min is not established by the cited work.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-035
- **Would settle it:** A measured rate, or a source that states it for 15 wt%, 80 °C.
- **Summary:** The cited article gives no etch rate and used 30 wt% KOH at 85 °C.

### B-04: Etch rate falls with depth

**Claim (verbatim).** "We show how the silicon etch rate decreases" (Abstract; Sec. III, p.4; Fig. 2 inset)

**Internal evidence.** 520 µm points (read ±0.03 µm/min): 0.95 (42 min), 0.97 (75), 0.90 (210), 0.81 (275), 0.74 (325), a 24 % fall. 510 µm points: 1.25 (150), 1.21 (220), 1.22 (255), no fall. 500 µm: 0.95, 1.24, 1.05, no trend. The dashed 'fit to the experimental data' runs through the 520 µm points only. At 75 min the 500 and 520 µm series differ by about 28 %, far more than the plotted bars.

**Literature.** Depth-dependent rates in deep cavities are plausible; no source was opened that tests it.

**Alternatives.** The bath was 80 ± 4 °C. With an assumed activation energy of 0.6 eV (recalled, not verified), d ln R/dT = Ea/(kB T²) = 0.056 K⁻¹, so ±4 K is about ±22 %, as large as the reported fall. KOH concentration drift by evaporation and oxide regrowth after each drying are not excluded either.

**Standard practice.** One chip per series is apparent; no replicate and no temperature log (P-13, P-15).

**Strongest reading.** The 520 µm series slowed by about a quarter between 75 and 325 min.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2 inset
- **Would settle it:** Depth against time for several chips at logged bath temperature.
- **Summary:** Only the 520 µm series falls; the 510 µm series stays near 1.22 µm/min to 255 min.

### B-05: Mass transport as cause

**Claim (verbatim).** "the silicon etch rate decreases due to limited mass transport inside the deepening pyramidal cavities" (Abstract; Sec. III, p.4)

**Internal evidence.** The text says the transport 'became increasingly restricted' and later that the decrease 'is consistent with restricted mass transport'. No flow, stirring, concentration or depth-controlled comparison is shown. A transport limit set by depth should appear in all three nearly equal windows; the 510 µm series, followed to 255 min, does not show it.

**Literature.** None cited for this mechanism.

**Alternatives.** Temperature drift within ±4 K (about ±22 % in rate, on the assumption in B-04); evaporation; oxide regrowth between measurements; profilometer limits at high aspect ratio, which the paper says stopped measurements. None is excluded.

**Standard practice.** A mechanism claim needs a test whose outcome differs between causes (P-5).

**Strongest reading.** Transport limitation is one possible cause of the fall seen in one series. This narrower statement is what Sec. III, p.5 says ('consistent with restricted mass transport'), and it is all that stands: the data do not show it to be the cause.

Marked headline because the abstract states it as something shown. The abstract sentence survives in the hedged form of Sec. III; Sec. IV does not rest on the mechanism.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III, Fig. 2 inset
- **Would settle it:** Stirred against unstirred etching at controlled temperature, or rate against cavity depth at fixed time.
- **Summary:** Transport limitation is only a possible cause; no measurement separates it from temperature, concentration or oxide effects.

### B-06: Non-linear window dimensions

**Claim (verbatim).** "leading to non-linear final window dimensions" (Abstract)

**Internal evidence.** d against a0 is fitted 'using a linear approximation'; no curvature is demonstrated. After 13 h of etching to beyond break-through, the film size follows from mask size, wafer thickness and (111) etching, d ≈ a0 + 2u − √2 h; the (100) rate history does not enter.

**Literature.** Geometry of (111)-bounded cavities (54.74°).

**Alternatives.** Wafer thickness 380 ± 15 µm changes √2 h by ±21 µm, comparable to the measured films of 16–64 µm. Chip-to-chip undercut differences add to this. Neither is measured.

**Standard practice.** Thickness should be measured per chip (P-16).

**Strongest reading.** Measured d rises faster than a0 (slope 1.37 ± 0.13 from a refit), a marginal departure from unity whose cause is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2; Sec. III
- **Would settle it:** Final size for chips of measured thickness, against d = a − √2 h.
- **Summary:** Data are fitted by a straight line; only the slope departs from 1, and no link to the rate is shown.

### B-07: Fitted slope

**Claim (verbatim).** "a linear fit to the experimental data yields a slope of 1.371 instead of the expected value of 1.0." (Sec. III, p.5; Fig. 2)

**Internal evidence.** Refit of the six points read from Fig. 2: slope 1.371, standard error 0.13; the 95 % interval (4 degrees of freedom) is about 1.01 to 1.74. Dropping the d = 0 point at 490 µm gives 1.30; dropping it and the 540 µm point gives 1.60. The d = 0 point is a closed window and does not belong to a linear law in d.

**Literature.** None.

**Alternatives.** Thickness scatter (B-06).

**Standard practice.** Uncertainty should be quoted (P-3).

**Strongest reading.** Slope about 1.4 ± 0.1 for these chips.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Would settle it:** Slope with its uncertainty over more chips.
- **Summary:** Slope reproduces, but carries no uncertainty and ranges 1.3–1.6 with the points used.

### B-08: Slope reflects kinetics

**Claim (verbatim).** "This deviation reflects the non-linear etching kinetics." (Sec. III, p.5)

**Internal evidence.** No calculation connects the rate polynomial to the slope. All chips had the same 13 h.

**Literature.** Geometry only.

**Alternatives.** Thickness tolerance (±21 µm in d); position-dependent undercut; the roughly 5 µm uncertainty the paper puts on a0; the censored point at 490 µm. The conclusions instead attribute the same discrepancy to consumption of the (111) sidewalls (B-13), so the paper gives two explanations.

**Standard practice.** P-5.

**Strongest reading.** The measured slope differs from 1; the reason is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; Sec. II wafer tolerance
- **Would settle it:** Measured thickness and undercut for each chip.
- **Summary:** Once etched through, size depends on geometry and undercut, not on the (100) rate history.

### B-09: Green line as model prediction

**Claim (verbatim).** "The final window dimensions predicted by the fitted etch-rate model are also shown as a green line in Fig. 2 (bottom)." (Sec. III, p.5)

**Internal evidence.** Legend: 'Estimate: d = 1a − 523.17'. 523.17/√2 = 369.9 µm, so it is d = a − √2 h with h ≈ 370 µm, a thickness stated nowhere (the text uses 380 ± 15 and 395). With a = a0 + 38 µm it gives d(490) ≈ 5 and d(540) ≈ 55 µm, as drawn. Unit slope is built in.

**Literature.** None needed.

**Alternatives.** The authors may have used the model to argue break-through and then drawn geometry; the line still does not test the rate model. Sec. IV compares the data with 'the ideal geometric scaling', which is what the line is, so correcting the description leaves the conclusions as they are; the causal reading of the gap is judged in B-06, B-08 and B-13.

**Standard practice.** P-11.

**Strongest reading.** A geometric estimate is compared with the data.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2 legend
- **Would settle it:** The calculation that produces the line from the polynomial.
- **Summary:** The plotted line is d = a − 523.17, pure geometry with about 370 µm thickness; the rate polynomial does not enter.

### B-10: Break-through estimate

**Claim (verbatim).** "Integration of the fitted function gives an estimated minimum etching time of approximately 8 h for a silicon thickness of 395 µm" (Sec. III, p.5)

**Internal evidence.** Integrating the printed cubic reaches 395 µm at 473 min (7.9 h). The cubic follows the 520 µm data only and is extrapolated from about 330 min; it turns upward, to 2.1 µm/min at 780 min. A constant 1.22 µm/min (510 µm series) would give 5.4 h. If the plotted ER is depth divided by time (not stated), integrating it is not the right operation.

**Literature.** None.

**Alternatives.** The 13 h actually used gives a wide margin, so the outcome does not depend on this estimate.

**Standard practice.** P-3.

**Strongest reading.** Break-through takes somewhere between about 5 and 8 h; 13 h is ample.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III polynomial; Fig. 2 inset
- **Would settle it:** A fit to all series with its uncertainty.
- **Summary:** 8 h reproduces, but from a cubic fitted to one series and extrapolated.

### B-11: Mask widening

**Check.** Arithmetic is right given the assumed (111) rate, whose sourcing is judged in B-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III
- **Summary:** Follows from the assumed rate: 0.02 × 780 = 15.6 µm normal, 19.1 µm projected.

### B-12: Films obtained in range

**Claim (verbatim).** "Within the optimized parameter range, stable, square-shaped, free-standing Si3 N4 films with characteristic dimensions below 70 µm were reproducibly obtained." (Sec. III, p.5)

**Internal evidence.** Fig. 2 has one point per mask size; 490 µm gave none.

**Literature.** Not applicable.

**Alternatives.** Selection of intact chips.

**Standard practice.** Yield is the usual measure of reproducibility (P-13).

**Strongest reading.** Free-standing films up to about 64 µm were made.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Would settle it:** Number of chips tried and intact per mask size.
- **Summary:** Films of 16–64 µm are shown, but no counts or yield.

### B-13: Sidewall consumption proven

**Claim (verbatim).** "This discrepancy proves that as the initial mask window expands, the lateral degradation and consumption of the bounding Si(111) sidewalls become significant." (Sec. IV, p.8)

**Internal evidence.** The final backside size a is an axis of Fig. 2 but its ticks are a fixed offset of about 38 µm from a0, matching the calculated widening, so no independent measurement of undercut is shown. Over a0 = 490–540 µm, all chips had the same etch time, so undercut has no obvious reason to grow with mask size.

**Literature.** None.

**Alternatives.** Thickness variation, measurement uncertainty, censored point.

**Standard practice.** P-5.

**Strongest reading.** The data depart from unit slope.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2; Sec. III
- **Would settle it:** Measured final backside opening against mask size.
- **Summary:** No sidewall measurement; a slope cannot prove it, and Sec. III gives a different cause.

### B-14: Highly reproducible large films

**Claim (verbatim).** "allowed for the highly reproducible fabrication of stable, square-shaped, free-standing Si3 N4 films with remarkably large lateral dimensions of 60 × 60 µm2 ." (Sec. IV, p.8)

**Internal evidence.** Fig. 2 shows 62 µm (530 µm mask) and 64 µm (540 µm), one each. The same text calls the fabricated films 'approximately 50 × 50 µm2' (p.5). No survival statistics, pressure test or thermal cycling is reported. With ±15 µm thickness tolerance, a fixed mask cannot by itself give a fixed film size (±21 µm).

**Literature.** None.

**Alternatives.** A favourable chip.

**Standard practice.** P-13.

**Strongest reading.** Free-standing films of about 60 µm can be made.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2; Sec. III
- **Would settle it:** Yield over many chips at the 60 µm design.
- **Summary:** About 62–64 µm films appear, but no replicate or yield supports 'highly reproducible'.

## Group B summary

- Verdicts: 2 Supported, 7 Partially Supported, 3 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
