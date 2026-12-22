# Group D: Update characteristics, variability and retention

### D-01: Programming voltage

**Claim (verbatim).** "For devices annealed at 450 °C, programming below 1.8 V is achieved" (Abstract)

**Internal evidence.** Figs. 3(a) and 6 use 500 µs pulses within −1.6 to +1.2 V. Fig. 5(a): at 5 µs the negative peak is −1.58 V and the sweep reaches about −2 V; at 500 ns the peak is −1.95 V and the sweep reaches −2.95 V. The abstract gives no pulse width.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Quote operating voltage with pulse width (P-7).

**Defence pass (Phase 7).** The claim says such programming is achieved, not that it holds at every speed. Sec. III-B and III-D state the 500 µs pulse width with the −1.6/+1.2 V window, and Fig. 5(a) shows the pulse-width dependence openly. The claim is established as written; the missing pulse width in the Abstract is a note, not a narrowing.

**Strongest reading.** Full-range programming below 1.8 V with 500 µs pulses (about 1.8 V or less at 50 µs); not at 500 ns.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III-D; paper: Fig. 5(a)
- **Summary:** Achieved with 500 µs pulses (−1.6/+1.2 V); note that the Abstract omits the width and 500 ns pulses need about −2 to −3 V.

### D-02: Cycle-to-cycle variation at 450 °C

**Claim (verbatim).** "with a cycle-to-cycle variation below 3 %" (Abstract)

**Internal evidence.** Sec. III-B gives a 1.5 % median after wake-up and Sec. III-D below 1 % over four cycles. The statistic is not defined (B-04).

**Literature.** [18] reported below 1 % for a related stack [C-002].

**Alternatives.** Not applicable.

**Standard practice.** Define the statistic and the number of devices (P-3).

**Strongest reading.** As written, for the devices tested.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III-B; paper: Sec. III-D
- **Summary:** The 450 °C values in the text (1.5 % median, below 1 %) lie under 3 %.

### D-03: Summary variability figures

**Claim (verbatim).** "The devices show analog potentiation and depression with cycle-to-cycle variability below 1.5 % and device-to-device variability of 1.8 %" (Sec. IV)

**Internal evidence.** Sec. III-D gives 2.3 % for the 500 °C chip, above 1.5 %. Sec. III-C restricts 1.8 % to the 5000 µm² devices without naming the quantity. Read from Fig. 4(a) at 5000 µm²: LRS 0.029, 0.0285, 0.028, 0.028 (spread about 2 %), HRS 0.0104, 0.0095, 0.0094, 0.0092 (about 6 %); at 2000 µm² LRS varies 0.021-0.036 (about 25 %).

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Give n, the statistic and the area (P-3, P-11).

**Strongest reading.** 450 °C, 5000 µm², low-resistance state. The abstract's claim (below 3 %) is unaffected, so this is Minor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III-C; paper: Sec. III-D
- **Would settle it:** Table of variability per temperature, area, state and device count.
- **Summary:** 500 °C shows 2.3 % cycle-to-cycle, and 1.8 % device-to-device is quoted only for 5000 µm² devices.

### D-04: Relaxation drift

**Claim (verbatim).** "The LRS (HRS) shows a relaxation drift of 7.5 ± 0.4 % (9.5 ± 0.6 %)" (Sec. III-B, Fig. 3(b))

**Internal evidence.** At about 7e3 s the means are near 0.925 and 0.096, matching 7.5 and 9.5 %. The shaded bands there are about ±0.045 and ±0.06 for three devices; if these are standard deviations the standard error is about 3 %. Neither the band nor the ± is defined.

**Literature.** Not needed.

**Alternatives.** The ± may be a fit uncertainty, which would not describe device spread.

**Standard practice.** Define both (P-3). Longer times and temperature are needed for any retention statement; the paper claims only short-term relaxation and says retention must improve.

**Strongest reading.** Drift of roughly 8-10 % of the window in 2 h, device spread several per cent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b)
- **Would settle it:** Define the ± and the band; give per-device values.
- **Summary:** Mean drifts match the plot; the quoted ±0.4-0.6 % is about ten times narrower than the plotted bands.

### D-05: More gradual updates

**Claim (verbatim).** "The 500 °C devices show more gradual weight updates, with a peak slope below 3 against 4.5 to 5.4 for the 450 °C devices and the reference [9]" (Sec. III-D, Fig. 6)

**Internal evidence.** Fig. 6(c): 450 °C 4.5 and 4.7; 500 °C 2.6 and 2.85; [9] 5.0 and 5.4. Independent of the window, the 10-90 % widths in Fig. 6(a) are 0.40/0.32 V (450) and 0.52/0.62 V (500). The text says "four cycles" where the caption says five per device; device numbers are not given.

**Literature.** [9] data are replotted from that work; only its abstract was read.

**Alternatives.** Chip-to-chip variation: one chip per temperature.

**Standard practice.** Replicate chips (P-11).

**Strongest reading.** As written for these two chips.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(c); paper: Fig. 6(a)
- **Summary:** Fig. 6(c) peaks match, and Fig. 6(a) shows a broader transition in volts at 500 °C.

### D-06: Offset and window at 500 °C

**Check.** w = 0.5 crossings read from Fig. 6(a) (±0.02 V): 450 °C −1.25 and +0.33 V, midpoint −0.46 V; 500 °C −0.90 and +0.48 V, midpoint −0.21 V. The offset does shrink, by about 0.25 V. The definition of "centre-points" is not given. 1.6 + 1.2 = 2.8 V and 1.2 + 1.2 = 2.4 V.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a)
- **Would settle it:** Define the centre-point.
- **Summary:** Window values follow from the stated limits; half-height midpoints give −0.46 and −0.21 V, not −0.4 and −0.1 V.

### D-07: Linearity improvement

**Claim (verbatim).** "Raising the annealing temperature from 450 to 500 °C improves the LTP/LTD linearity" (Sec. IV)

**Internal evidence.** In Fig. 6(b) the 450 °C weight stays near 0 for roughly the first half of the potentiation pulses, so its range includes many pulses that do nothing. Fig. 6(a) is a vector drawing, so its points were read from the PDF coordinates (re-derived in Phase 7). For each branch the voltage was cut to that branch's own 5-95 % span and the largest distance of w from the straight line joining the ends, as a fraction of the span's rise, was taken (potentiation, depression): 450 °C 0.10, 0.20; 500 °C 0.16, 0.24. Over the full ramps as plotted the values are 0.59, 0.48 against 0.40, 0.28, so 500 °C is better there. Trimming at 1, 2 or 10 % instead gives 0.18/0.31 against 0.23/0.27, 0.14/0.28 against 0.19/0.24, and 0.10/0.13 against 0.08/0.15: in no case does 500 °C keep a clear advantage. The 500 °C branches have only 13 points each, spaced about 0.1 V out to ±1.25 V, although Sec. III-D states 25 mV steps and a ±1.2 V window. The 500 °C transition is broader in volts (D-05), so at a fixed 25 mV step it gives more intermediate levels.

**Literature.** Not needed.

**Alternatives.** The difference in n/N shape comes largely from how the voltage window relates to each transition.

**Standard practice.** Compare with windows chosen by one stated rule, and report a nonlinearity metric (P-16).

**Strongest reading.** 500 °C gives a broader voltage transition and better linearity over the particular ranges used; better linearity under equally optimised ranges is not shown.

**Defence pass (Phase 7).** A ramp from 0 V with each branch scaled to its own first and last pulse (Fig. 6 caption) is a legitimate definition, and under it the claim holds. But the start of a ramp is a free choice of the pulse scheme, the paper does not state that the result depends on it, and the advantage disappears under one common trimming rule. Severity stays Major.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a); paper: Fig. 6(b)
- **Would settle it:** Re-fit both chips with windows set by one rule (for example 5-95 % of the range) and repeat the simulation.
- **Summary:** Holds for the full ramps plotted; with each branch trimmed to its own 5-95 % window, 450 °C deviates from linear no more, and less, than 500 °C.

### D-08: 1.2 V operation at 500 °C

**Check.** Fig. 6(a) red data span about ±1.25 V at 500 µs, marginally beyond the stated 1.2 V. Shorter pulses are not shown for 500 °C, so the statement applies to 500 µs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a)
- **Summary:** The 500 °C loop is traversed within ±1.2 V using 500 µs pulses.

## Group D summary

- Verdicts: 4 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-07
- Registry changes made in this phase: none
