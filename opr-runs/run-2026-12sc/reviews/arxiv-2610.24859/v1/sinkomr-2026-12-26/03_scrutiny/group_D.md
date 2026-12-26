# Group D: receiver performance

### D-01: IRR above 10 dB over the full band

**Claim (verbatim).** "measured image rejection exceeds 10 dB over the full IF band" (§V; §I and Table III say 4–20 GHz)

**Internal evidence.** Fig. 8 is plotted from 3.5 to 19.5 GHz; no receiver data appear between 19.5 and 20 GHz. Enlarging the embedded image, the USB marker at 18.1 GHz is centred at about 9.8 ± 0.3 dB, that is at or just under 10 dB. LSB minima are about 11–12 dB. Elsewhere in 4–19.5 GHz both sidebands' plotted points are above 10 dB, though the LSB error bar at 5.1 GHz extends down to about 4–5 dB.

**Literature.** Receiver-level IRR of this order is usual for 2SB SIS receivers [C-003][C-004].

**Alternatives.** Not an interpretation claim. The accuracy depends on the Kerr extraction (D-04).

**Standard practice.** State the measured range and the minimum with its uncertainty (P-3).

**Strongest reading.** IRR is about 10 dB or higher from 4 to 19.5 GHz, typically much higher.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8b
- **Would settle it:** IRR data to 20 GHz and the tabulated minimum of each sideband.
- **Summary:** Data stop at 19.5 GHz and the USB touches about 9.8 dB near 18 GHz; "about 10 dB from 4 to 19.5 GHz" is shown.

### D-02: Average rejection

**Check.** The values are consistent by eye with Fig. 8b; they could not be recomputed because the two traces overlap, and whether the average is of dB values or of linear ratios is not stated (P-17).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8b
- **Summary:** Plausible from the figure; averaging rule not stated.

### D-03: Above 11 and 15 dB over nearly the entire band

**Check.** In Fig. 8b the USB falls below 11 dB only near 11.8 and 18.1 GHz. The LSB falls below 15 dB in a few narrow intervals (about 11–14 dB near 18.3 and 19.4 GHz). "Nearly the entire band" covers this.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8b
- **Summary:** Consistent with Fig. 8b within the hedge "nearly".

### D-04: Image-rejection formulas

**Claim (verbatim).** "R1 = MU/ML · (ML − MDSB)/(MU − MDSB), R2 = ML/MU · (MU − MDSB)/(ML − MDSB)" (Eqs. 16–17)

**Internal evidence.** With the paper's own definitions, M_U = G1U/G2U, M_L = G1L/G2L and M_DSB = (G1U+G1L)/(G2U+G2L). Solving gives R1 = G1U/G1L = (M_U/M_L)(M_DSB − M_L)/(M_U − M_DSB) and R2 = G2L/G2U = (M_U − M_DSB)/(M_DSB − M_L). As printed, Eq. 16 has the opposite sign and Eq. 17 is the reciprocal of Eq. 16. Example: G1U = 100, G1L = 1, G2U = 1, G2L = 80 gives true R1 = 100, R2 = 80; the printed equations give −100 and −0.01.

**Literature.** The method is cited to Kerr et al. [C-010], which was not reached; the finding rests on the algebra above.

**Alternatives.** A transcription error. Negative ratios could not have been plotted in dB, so the data in Fig. 8 were presumably computed with other expressions.

**Standard practice.** P-22.

**Strongest reading.** The three-ratio method is a recognised approach; the printed formulas are wrong.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §IV-B, Eqs. 16–17 and the definitions of M_U, M_L, M_DSB
- **Would settle it:** corrected equations and confirmation that Fig. 8b used them.
- **Summary:** As printed, Eq. 16 has the wrong sign and Eq. 17 gives −1/R1 instead of R2.

### D-05: LSB noise temperature higher by 10 K

**Claim (verbatim).** "The LSB noise temperature is higher by 10 K on average" (§IV-B)

**Internal evidence.** Digitised Fig. 8a over 4–19.5 GHz: USB averages about 64 K, LSB about 82 K; the mean difference is 18 K (median 18 K). Overlap of markers and lines allows perhaps ±3 K. By eye the difference is 20 K or more from 10 to 14 GHz and from 16 to 19.5 GHz.

**Literature.** None.

**Alternatives.** The plotted curves might differ from the data used for the average.

**Standard practice.** P-14.

**Strongest reading.** The LSB is higher by roughly 18 K on average.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 8a
- **Would settle it:** the mean of the plotted data.
- **Summary:** Fig. 8a shows a mean offset near 18 K, not 10 K.

### D-06: M_DSB range

**Claim (verbatim).** "The value of MDSB remains typically between approximately 0.85 and 1.05 over most of the band" (§IV-B)

**Internal evidence.** Digitised Fig. 8c, 4–19.5 GHz: 0.77 to 1.58. About 57 % of the band is within 0.85–1.05 and 34 % is below 0.85 (mostly 0.80–0.85). Above 19 GHz it rises to 1.58, a 2 dB power difference between the chains.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** P-15.

**Strongest reading.** M_DSB is about 0.8–1.05 up to 18 GHz and climbs to about 1.6 at the upper edge.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 8c
- **Would settle it:** the stated range over the whole band.
- **Summary:** The typical range is nearer 0.8–1.05, and the band edge reaches 1.58.

### D-07: IRR structure and reflections

**Check.** The claim is hedged ("consistent with"). Quasi-periodic IRR structure is what standing waves produce, and reflection-limited IRR is reported in [C-004] and analysed in [C-005]. No period analysis or cascade model is given, so other frequency-dependent causes (RF hybrid, mixer gain) are not excluded (P-7).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8b; C-004; C-005
- **Summary:** A hedged consistency statement in line with published 2SB behaviour.

### D-08: The hybrid does not dominate the IRR

**Claim (verbatim).** "these results are consistent with the standalone hybrid characterization and confirm that the IF hybrid does not dominate the observed IRR" (§V)

**Internal evidence.** By Eq. 1, the worst measured imbalance (0.62 dB, 7.1°) alone gives about 23 dB, so imbalance alone cannot produce the 10–13 dB minima. It is, however, close to the quoted average rejections (18.5 and 21.9 dB), and at the upper error bars (about 0.75 dB, 11°) it gives about 19.5 dB. The hybrid's reflections and isolation (Fig. 7) are a second route to IRR loss that the paper itself raises in §IV-A, and no test or model removes it. The receiver was measured with one hybrid at one LO frequency.

**Literature.** Unbalanced reflections can dominate IRR when balance is good [C-004]; [C-003] found RF imbalance from standing waves limited their receiver.

**Alternatives.** Hybrid mismatch interacting with mixers or amplifiers; RF hybrid; mixer gain difference.

**Standard practice.** Cascade model, or a receiver measurement with a reference hybrid (P-6, P-21).

**Strongest reading.** The hybrid's amplitude and phase imbalance is not enough to explain the deepest IRR minima. Whether the hybrid's mismatch contributes to them is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 1, Fig. 6b, Fig. 7, Fig. 8b, §IV-A
- **Would settle it:** IRR of the same receiver with a second, well-characterised IF hybrid, or a full cascade model.
- **Summary:** Imbalance alone cannot cause the minima, but hybrid reflections and isolation are not excluded.

### D-09: Abstract range 10–20 dB

**Claim (verbatim).** "this level of IF balance is consistent with the observed imagerejection performance in the 10–20 dB range, for the full receiver" (Abstract)

**Internal evidence.** The body gives averages of 18.5 and 21.9 dB and Fig. 8b reaches above 30 dB, so the observed values are not confined to 10–20 dB; one average lies outside it.

**Literature.** None.

**Alternatives.** "10–20 dB" may mean the floor of the data.

**Standard practice.** P-11, P-13.

**Strongest reading.** Receiver IRR is mostly 10 dB or more, with averages near 20 dB.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Abstract, §IV-B, Fig. 8b
- **Would settle it:** an abstract that states the minimum and the averages.
- **Summary:** The stated range understates and does not match the body's averages and peaks.

## Group D summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02
- Registry changes made in this phase: none
