# Group B: Baseline and cathode exchange at 4.4 K

### B-01: Pre-exchange baseline run

**Check.** A plain operating observation. The stored energy is the design value; the cathode tip then sees 19.7 MV/m and the cavity wall about 42 MV/m, so this run is not at 30 MV/m on the cathode.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III, p. 5
- **Summary:** A direct operating report; no time trace is shown.

### B-02: Baseline X-ray level

**Check.** Stated with a distance; detector type and background are not given. The vertical-test background in Fig. 2 (about 0.01 mR/h) is a different geometry and cannot be compared directly.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III, p. 5
- **Summary:** A monitor reading quoted with its distance.

### B-03: Calorimetric Q0

**Claim (verbatim).** "A calorimetric measurement yielded Q0 = 2.4×109" (Sec. III, p. 5)

**Internal evidence.** From P = ωU/Q0 with ω = 2π × 185.7 MHz and U = 21.4 J, Q0 = 2.4×10⁹ means a dynamic load of 10.4 W. The static load, the flow or boil-off calibration and the uncertainty are not given.

**Literature.** [C-001] gives 2.2×10⁹ for the blank cavity at 30 MV/m, so the order is plausible.

**Alternatives.** Static-load drift or heater calibration error of a few watts would move Q0 by tens of percent; nothing shown bounds it.

**Standard practice.** Heat load, static background and uncertainty (P-1, P-4).

**Strongest reading.** A calorimetric estimate near 2×10⁹ was obtained at 21.4 J with the plug recessed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, p. 5
- **Would settle it:** The measured dynamic and static heat loads and the resulting uncertainty on Q0.
- **Summary:** A single value without uncertainty, method or heat-load data.

### B-04: Agreement with the cold test

**Claim (verbatim).** "consistent with the standalone cold test of the cavity" (Sec. III, p. 5)

**Internal evidence.** The embedded image of Fig. 2 was measured: Q0 = 1.72×10⁹ (±0.03×10⁹, pixel reading) at Ec = 30 MV/m, the same stored energy as the calorimetry. The curve passes 2.4×10⁹ near 18 MV/m. 2.4/1.72 = 1.40. The implied dynamic loads are 14.5 W and 10.4 W.

**Literature.** [C-001] Fig. 5 plots the same fourth vertical test and also reads about 1.7×10⁹ at 30 MV/m.

**Alternatives.** The two states differ: with no plug the sharp port edge sees 46.5 MV/m and losses in the open port may differ, so a higher Q0 with the plug in is physically possible. That would explain a difference; it does not make the values consistent, and the paper offers neither the explanation nor an uncertainty wide enough to cover 40%.

**Standard practice.** Both values with uncertainties, and the reason for any difference (P-3).

**Strongest reading.** Both measurements put Q0 between 1.7 and 2.4×10⁹, above the 1×10⁹ minimum stated in [24]; the calorimetric value is 40% higher than the cold-test value at the same stored energy.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2, p. 4; Sec. III, p. 5; C-001
- **Would settle it:** Uncertainties on both Q0 values and a calorimetric measurement in the flush position, with an explanation of the 40% difference.
- **Summary:** Fig. 2 gives Q0 of about 1.72e9 at 30 MV/m equivalent, not 2.4e9.

### B-05: Plug removed and reinserted at 4.4 K

**Claim (verbatim).** "Complete plug removal and reinsertion were demonstrated with the cavity at 4.4 K." (Abstract, p. 1; Sec. III, p. 6)

**Internal evidence.** Sec. III describes the path 3 to 2 to 1 and back with the cavity at 4.4 K. The number of full exchanges is given as one in this passage, while p. 6 also speaks of repeated insertion and removal.

**Literature.** [C-004] reports in-situ UHV cathode replacement on a CW SRF gun (cavity at 4 K, cathode at room temperature) at another facility, so the claim is within known capability.

**Alternatives.** None applicable to the procedural fact.

**Standard practice.** The number of cycles and attempts would normally be stated (P-7).

**Strongest reading.** The plug was taken out to the suitcase and put back with the cavity cold.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III, p. 6; C-004
- **Summary:** A direct procedural report consistent across the paper.

### B-06: Pressure during exchange

**Claim (verbatim).** "During the exchange, the pressure remained below 1×10-9 Torr except for brief transients associated with gate-valve operation." (Abstract, p. 1; Sec. III, p. 6)

**Internal evidence.** Sec. III: below 1×10⁻⁹ Torr between gate-valve operations, transients to 2×10⁻⁸ Torr in the CIS chamber and 6×10⁻⁹ Torr on the cavity side. Consistent with the abstract.

**Literature.** No external check needed.

**Alternatives.** A warm-end gauge can under-read pressure near a cryogenic surface; this does not change the stated readings.

**Standard practice.** A pressure-time trace would be good to have; it is optional for the claim as worded.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III, p. 6
- **Summary:** Text gives the bound and the transient peaks of 2e-8 and 6e-9 Torr.

### B-07: High-field condition re-established

**Claim (verbatim).** "the pre-exchange high-field conditions were re-established without additional multipacting conditioning" (Abstract, p. 1; Sec. III, p. 6)

**Internal evidence.** Sec. III states that the cavity returned to the pre-exchange condition and that no further conditioning was needed. That condition is 21.4 J with the plug recessed about 2 mm.

**Literature.** [C-001] reports that multipacting at 9.5 to 12.5 MV/m was conditioned out in the earlier module test, so its absence after exchange is a meaningful observation.

**Alternatives.** One cycle may not sample the particle or gas release risk; that bears on generality, not on what was observed.

**Standard practice.** Repeat cycles (P-7).

**Strongest reading.** After the reported exchange the module ran at the same stored energy without reconditioning.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III, p. 6
- **Summary:** A direct operating report: the cavity returned to high field with no new conditioning.

### B-08: No measurable degradation

**Claim (verbatim).** "No measurable degradation in high-field cavity performance" (Abstract, p. 1; Sec. V, p. 7)

**Internal evidence.** No Q0 after reinsertion, no Q0 or X-ray against field before and after, and no statement of what change would have been measurable. The one quantitative performance number, Q0 = 2.4×10⁹, is pre-exchange. The later flush-position run had X-rays about 20 times the baseline bound, which the paper says appeared after the pressure excursion from a filter failure.

**Literature.** [C-004] notes that cathode insertion can deposit lossy particulates, so Q0 is the relevant quantity to re-measure.

**Alternatives.** A Q0 change of tens of percent would not stop the cavity from returning to field, since the RF system supplies the extra power.

**Standard practice.** Q0 and X-ray dose against field before and after, over more than one cycle (P-3, P-7).

**Strongest reading.** The cavity returned to the design stored energy without reconditioning after the reported exchange.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III, pp. 5-6; C-004
- **Would settle it:** Post-exchange calorimetric Q0 at 21.4 J with the same plug position and uncertainty as before the exchange.
- **Summary:** Only return to field is reported; no post-exchange Q0, curve or measurement resolution.

### B-09: No systematic X-ray increase

**Claim (verbatim).** "no systematic increase in field-emission-induced X-rays were observed after plug reinsertion" (Abstract, p. 1; Sec. III, p. 6)

**Internal evidence.** The baseline is given only as an upper bound (below 0.05 mR/h) and no post-exchange value is given. The exchange test ran with the plug recessed. The paper says the 1 mR/h level seen later at the flush position appeared after a filter failure, after the exchange test.

**Literature.** [C-001] Fig. 8 plots points near 1 mR/h at 25 to 26 MV/m in an earlier test of the module (its text says 25 MV/m was reached without measurable field emission), at the end of which a bias-line trip and vacuum excursion occurred. The paper does not give a dated test sequence that says which run is which.

**Alternatives.** A real increase below the detector floor, or a change in emitters visible only at higher surface field, would pass this test.

**Standard practice.** Dose against field before and after, with the detector floor (P-8).

**Strongest reading.** Readings after reinsertion did not rise systematically above the earlier low level, as the authors report it; the numbers are not given.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III, pp. 5-6; Sec. IV, p. 6; C-001
- **Would settle it:** X-ray dose rate against stored energy before and after the exchange, same detector position.
- **Summary:** No post-exchange dose rate, field or detector floor is given.

### B-10: Exchange free of particle damage

**Claim (verbatim).** "demonstrating that the plug exchange was done without detectable particle-induced degradation of the SRF cavity" (Sec. III, p. 6)

**Internal evidence.** The inference rests on return to field and on X-rays, neither quantified after the exchange.

**Literature.** [C-004] identifies particulate deposition from the insertion system as a known risk.

**Alternatives.** One cycle can be lucky; particles can move and become emitters later.

**Standard practice.** Several cycles with quantified dose and Q0 (P-7).

**Strongest reading.** One reported exchange produced no X-ray rise the authors could see.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III, p. 6
- **Would settle it:** Repeated exchange cycles with quantified X-ray and Q0 before and after each.
- **Summary:** Supported as one exchange with no reported X-ray rise; sensitivity is not stated.

### B-11: Active alignment reproducibility

**Claim (verbatim).** "This active alignment provides a transverse positioning reproducibility better than 100 µm and allows for plug exchange without unintended mechanical contact [29-31]" (Sec. III, p. 5)

**Internal evidence.** No alignment data are shown.

**Literature.** [C-015] (ref. [29]) is a design paper that states 100 µm as a target. [C-001] says commissioning with a dummy vacuum stalk confirmed that design specifications were met. Refs. [30] and [31] were not opened.

**Alternatives.** Performance on the cold installed stalk may differ from the bench.

**Standard practice.** Repeatability statistics from the installed system (P-7).

**Strongest reading.** The system met a sub-100 µm specification in bench commissioning, as reported by the program.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, p. 5; C-001; C-015
- **Would settle it:** Recorded transverse positions over repeated insertions into the installed stalk.
- **Summary:** [24] reports the specification met on a dummy stalk; no data for the installed system are shown.

### B-12: Cool-down time constant

**Check.** A direct reading of the outlet gas temperature. It is the gas, not the plug, and the paper says the plug was not measured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III, p. 6
- **Summary:** Direct sensor observation.

### B-13: Reproducible resonant frequency

**Claim (verbatim).** "Repeated cathode insertion and removal at 4.4 K showed a reproducible cavity resonant frequency, indicating consistent plug positioning at the level of measurement sensitivity." (Sec. III, p. 6)

**Internal evidence.** No number is given for the spread, the number of insertions or the frequency shift per unit plug displacement, so 'consistent positioning' cannot be tested. The plug position matters: recessing it 2 mm lowers the tip field from the 30 MV/m flush value to 19.7 MV/m.

**Literature.** No external source needed.

**Alternatives.** An insensitive frequency would look reproducible for large position errors.

**Standard practice.** Frequency spread over N cycles and df/dz (P-1, P-7).

**Strongest reading.** The authors saw no frequency change they could resolve.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III, p. 6
- **Would settle it:** The frequency after each insertion and the computed df/dz, giving an axial position bound in µm.
- **Summary:** No frequencies, number of cycles, sensitivity or position coefficient are given.

## Group B summary

- Verdicts: 6 Supported, 5 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-07, B-08, B-09
- Registry changes made in this phase: none
