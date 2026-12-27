# Group C: Electroforming features

### C-01: R2 as forming indicator

**Claim (verbatim).** "The trend in Figure S10(b) supports using R2 as a practical branch-level indicator for the no-compliance-current-hit cases." (S5.1, p. 28-29)

**Internal evidence.** Fig. S10(b) is a step: R2 is about 1 below 4.73e7 Ohm and about 0 above. So the code is in effect a resistance threshold near where current at 0.2 V is about 4 nA. It shows where a fit stops resolving the signal, not that a filament has formed. Pre-forming medians are 1.1-5.2 MOhm (Fig. S12), measured near the forming voltage; no pre-forming resistance at 0.2 V is shown.

**Literature.** The instrument specification could not be opened; a search summary quotes 1 nA minimum current [C-002], unverified.

**Alternatives.** Unformed but leaky devices below 47 MOhm, and shorted devices, would fit with R2 near 1 and be coded as formed. Nothing excludes this.

**Standard practice.** Check against an independent state measure or a stated resistance threshold with noise floor (P-14, P-12).

**Strongest reading.** R2 separates branches with resolvable current from branches without; that it tracks forming state is not tested. The noise caveat on p. 21 concerns extracted voltages and resistances, not this criterion.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. S10(b), S12; S5.1
- **Would settle it:** Compare codes with low-bias pre-forming resistance on known unformed, formed and shorted devices, or reference resistors.
- **Summary:** R2 separates high- from low-resistance branches; as a forming indicator it behaves as a resistance threshold and is untested.

### C-02: Dominant classes

**Check.** Table S2 sums: NoEF+EF = 44,594 of 48,942, 48,628 of 53,099, 26,704 of 30,090. The class names inherit the limits of C-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S2
- **Summary:** Follows from the table.

### C-03: Forming-voltage distributions

**Claim (verbatim).** "electroforming voltage shows broad, recipe-dependent distributions rather than a single universal threshold" (p. 7, Fig. 4(c))

**Internal evidence.** Figs. 4(c) and S11 show distinct distributions. HfOxNy has 2,557 events, while Fig. S13 implies about 1,163 successfully formed devices (0.855x408 + 0.887x364 + 0.896x548), a ratio of 2.2; TiOx has 1,044 against about 1,025. So the HfOxNy set must include repeated events on a device or devices with irregular histories. Areas are pooled.

**Literature.** Device-to-device spread of forming voltage is widely reported (not checked here).

**Alternatives.** Repeat "forming" after partial relaxation, compliance-triggered first points, sweep ceiling of 7.5 V (TiOx/AlOy median 6.45 V) and unequal area mix shape the histograms; none is separated.

**Standard practice.** One first-forming voltage per device, by area (P-10).

**Defence (Phase 7).** The claim is about experiment-level events, the unit the paper states (Fig. S11 and p. 29), as defined on p. 21. The stack contrast is large: positive-event IQRs 3.05-5.10 V (HfOxNy) and 5.91-6.82 V (TiOx/AlOy) do not overlap. Repeats and pooled areas are caveats on per-device use, not on the claim as written.

**Strongest reading.** As written, for classified forming events (not first forming per device).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4(c), S11; p. 21; p. 29
- **Summary:** Event voltages are broad and differ clearly between stacks; they are not one first-forming voltage per device.

### C-04: Pre-forming resistance

**Claim (verbatim).** "These results indicate that the resistance before electroforming is strongly recipe-dependent in the present dataset." (S5.1, p. 30)

**Internal evidence.** Medians 2.42, 1.10, 5.22 MOhm with overlapping IQRs (0.99-7.16, 0.86-26.45, 1.37-10.11). Areas pooled; wafers per stack unstated; value taken just before the event, at differing voltages.

**Literature.** None needed.

**Alternatives.** Area mix and different forming voltages (nonlinear conduction) can move the medians.

**Standard practice.** Compare at one read bias and area (P-9).

**Strongest reading.** Medians of this pre-event resistance differ by up to about five times.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S12
- **Would settle it:** Pristine resistance at 0.2 V by stack and area.
- **Summary:** Differences exist; "strongly recipe-dependent" is confounded with area and bias.

### C-05: Success rate vs recipe and area

**Claim (verbatim).** "TiOx exhibits the highest success rate at smaller areas, with 97.7% at 10 × 10 and 98.7% at 20 µm × 20 µm, but drops sharply to 3.8% at 40 µm × 40 µm." (S5.1, p. 31)

**Internal evidence.** Rate = SUCCESS/(SUCCESS+NEVER); pre-formed and irregular devices are left out and not counted per group. The nine n values sum to 4,619 of 6,190 devices, leaving 1,571 (25%) unaccounted. No uncertainties; wafer count unstated.

**Literature.** None checked.

**Alternatives.** Larger devices that start leaky would be removed as pre-formed or coded formed (C-01), changing the rate; a single bad wafer region or a 7.5 V or 10 uA limit could also produce the drop.

**Standard practice.** Report all outcomes per group (P-11, P-15).

**Defence (Phase 7).** Pages 30-31 define the rate as SUCCESS/(SUCCESS+NEVER) and say irregular sequences are left out, so the numbers are what they say; the missing counts call for a caveat.

**Strongest reading.** Among devices that either stayed NoEF or followed the clean sequence, rates differ greatly by stack and area.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S13; S5.1
- **Would settle it:** A table of all four device outcomes per stack, area and wafer.
- **Summary:** A conditional rate with a quarter or more of devices unreported is not a forming yield.

### C-06: Forming polarity counts

**Claim (verbatim).** "HfOx Ny contains 2,557 experiments, of which 2,107 (82.4%) are positive electroforming events and 450 (17.6%) are negative electroforming events." (S5.1, p. 29)

**Internal evidence.** Table S2 gives PoEF 2,097 and NeEF 460: ten events differ in sign from their class. Similarly TiOx/AlOy 186/103 vs 185/104 and TiOx 309/735 vs 307/737.

**Literature.** Not applicable.

**Alternatives.** Sign is taken from the raw voltage at the event, class from the branch pattern; disagreement is possible but not explained.

**Standard practice.** Reconcile (P-3).

**Strongest reading.** 2,557 events, mostly positive.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S2; S5.1
- **Would settle it:** State how a PoEF experiment can have a negative forming voltage.
- **Summary:** Sign counts disagree with class counts without explanation.

## Group C summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none