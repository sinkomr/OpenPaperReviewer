# Group D: SOFC experimental maps

Passages re-read for this group: Sec. 3.2 (pp. 8–9), Table 2, and Fig. 7 viewed as the extracted image at native resolution (3395 × 2925 pixels, about 6 image pixels per data pixel).

How Fig. 7 was read. Each of the 147 × 147 data pixels was sampled at its centre in all nine panels and converted to a value through that panel's colour bar. The inset disc and the red annotations were excluded, leaving about 6,570 of the 7,879 masked pixels. The bottom row was confirmed to be |HQNN − Rietveld|/Rietveld by recomputing it from the two upper rows (agreement within 0.01–0.03). Shares and medians below carry a reading uncertainty of a few hundredths; the table is in `00_extraction.md`.

### D-01: Dataset sizes of about 10,000 and about 20,000 patterns

**Claim (verbatim).** "a three-phase solid oxide fuel cell containing ca. 10,000 patterns and a four-phase lithium-ion battery containing ca. 20,000 patterns" (Abstract)

**Internal evidence.** Table 2 gives the number of patterns "inside the complete experimental mask" as 7,879 for the SOFC and 18,343 for the battery, and its caption says the processor acquired features for "all masked experimental patterns". Sec. 2.4 repeats 18,343. Sec. 3.2 repeats "ca. 10,000" for the patterns processed "through the IBM quantum processor". The battery figure rounds to the stated one (18,343 is 8% below 20,000). The SOFC figure does not: 10,000 is 27% above 7,879, and the full image (147 × 147 = 21,609 pixels) is not 10,000 either (P-15).

**Literature.** Not applicable.

**Alternatives.** "ca. 10,000" may count something else, such as an earlier mask; the paper gives no such number.

**Standard practice.** One count per dataset throughout.

**Strongest reading.** 7,879 SOFC patterns and 18,343 battery patterns, 26,222 in total, were processed. The paper's phrase "tens of thousands" stands.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Abstract; Sec. 3.2; Table 2
- **Would settle it:** Replacing "ca. 10,000" with the Table 2 count, or stating what the 10,000 counts.
- **Summary:** Table 2 gives 7,879 SOFC patterns, not about 10,000; the battery count of 18,343 fits "ca. 20,000".

### D-02: The maps resolve the anode support, electrolyte and cathode layer

**Check.** In Fig. 7 the HQNN row reproduces the Rietveld row feature for feature: the NiO-rich support with its seven channels, the YSZ-rich rim, and the thin LSM ring on the outside. Summed over the pixels where each phase is present, the HQNN and Rietveld totals agree within 2% for all three phases (ratios 1.01, 1.01, 0.99, digitised). The axes of the maps carry no scale bar, but the pixel size follows from the stated 20 µm step.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7, top and middle rows
- **Summary:** The HQNN maps of Fig. 7 show the same three regions as the Rietveld maps, with phase totals agreeing within 2%.

### D-03: Relative errors typically below 5–10% in the bulk

**Claim (verbatim).** "Across the vast majority of the bulk active ceramic matrix, relative errors remain minimal, typically below 5–10%" (Sec. 3.2, p. 9)

**Internal evidence.** The paper gives no number behind this sentence: no histogram, mean or percentile, only the bottom row of Fig. 7 on a colour scale from 0 to 1, where 0.05 and 0.10 are both near-black (P-3, P-24). Digitised: for YSZ the median relative error is 0.06, with 38% of pixels below 0.05 and 74% below 0.10; for NiO the median is 0.04, with 51% below 0.05 and 86% below 0.10 (90% in the NiO bulk). The two phases make up the bulk matrix. So the typical error sits at the lower figure quoted and three quarters to nine tenths of pixels lie below the upper one. The LSM layer, which is not the bulk, is worse: median 0.105 and 18% of pixels above 0.25.

**Literature.** Not applicable.

**Alternatives.** The comparison is with a Rietveld map whose own uncertainty is not given (P-4, P-25), so the figure measures agreement between two analyses, not accuracy. The claim is worded as agreement, so this does not undercut it.

**Standard practice.** A per-phase error distribution in the text; the claim would be easier to hold to if "vast majority" had a number.

**Strongest reading.** In the NiO–YSZ matrix the HQNN and Rietveld weight fractions differ by a median of 4–6% of the Rietveld value, with 74–86% of pixels within 10%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7, bottom row (digitised, see 00_extraction.md)
- **Summary:** Digitised from Fig. 7: median relative error 6% (YSZ) and 4% (NiO), with 74% and 86% of pixels below 10%.

### D-04: The thin LSM cathode layer is captured

**Claim (verbatim).** "the fine, high-concentration LSM cathode layer deposited along the outer perimeter (highlighted by the enlarged circular insets) is clearly captured by the HQNN" (Sec. 3.2, p. 9)

**Internal evidence.** The HQNN LSM map of Fig. 7 shows the same one-to-two-pixel ring as the Rietveld map, with the same bright segments. Digitised over 1,033 pixels with Rietveld LSM above 2 wt.%: total LSM agrees within 1%, the root-mean-square difference is 6.9 wt.%, the median relative error is 0.105, and no pixel away from the ring shows HQNN LSM above 5 wt.% where Rietveld has none. The inset is one region the authors chose (P-20); the whole-ring numbers above do not depend on it.

**Literature.** Not applicable.

**Alternatives.** The sentence goes on to say this demonstrates that "subtle, localised diffraction signals are successfully preserved". The LSM signal in this layer is not subtle: Rietveld gives up to 100 wt.% LSM there. That inference is part of F-06, not of this claim.

**Standard practice.** As for D-03.

**Strongest reading.** As written: the layer is located correctly and its LSM content agrees with Rietveld to about 10% of the value per pixel.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7, LSM column
- **Summary:** The HQNN LSM map shows the same perimeter ring as Rietveld, with total LSM agreeing within 1% and a median pixel error near 10%.

### D-05: No blurring or bleed-through between channels

**Check.** Each pixel's pattern is processed on its own, with no spatial operation, so the method cannot blur the image; that part is true by construction and shows nothing about the model. For bleed-through between phases the figure can be checked: in the digitised maps no pixel has an HQNN value above 5% of scale for a phase whose Rietveld value is below 2% of scale, for any of the three phases.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7; Sec. 2.4 (pixel-wise processing)
- **Summary:** Pixel-wise processing cannot blur, and Fig. 7 shows no HQNN signal for a phase where Rietveld finds none.

### D-06: Discrepancies confined to interfaces, attributed to low signal and partial volume

**Claim (verbatim).** "Minor localised discrepancies are primarily confined to sharp … structural interfaces and exterior sample boundaries, where low signal-to-noise ratios and partial volume effects present challenging diffraction profiles for both classical and quantum feature extractors." (Sec. 3.2, p. 9)

**Internal evidence.** The location is as stated: the bright pixels of the Fig. 7 error maps lie along the outer rim and the channel edges. The cause is asserted, not tested.

**Literature.** Not applicable.

**Alternatives.** (1) The error is |HQNN − Rietveld|/Rietveld, which grows wherever the Rietveld value is small, as it is for each phase at the edge of its region, whatever the quality of either analysis. (2) The Rietveld reference may itself be least reliable there; its per-pixel uncertainty is not given (P-25). (3) The softmax head cannot output exactly zero. The paper shows no error against signal level, and no absolute-difference map, that would separate these from the stated causes (P-8).

**Standard practice.** An absolute-difference map beside the relative one, and error plotted against total intensity.

**Strongest reading.** The larger relative discrepancies are at interfaces and edges; why is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7, bottom row; Sec. 3.2
- **Would settle it:** Maps of absolute difference and of pattern intensity, and the Rietveld standard uncertainties per pixel.
- **Summary:** The errors are at interfaces and edges as stated; the attribution to low signal and partial volume is untested and the relative metric alone would produce it.

## Group D summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01 (F-03); D-03, D-04 (F-04)
- Registry changes made in this phase: none
