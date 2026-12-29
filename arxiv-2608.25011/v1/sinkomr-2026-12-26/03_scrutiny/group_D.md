# Group D: Multiplexing-rate mitigation

### D-01: Faster multiplexing reduces aliasing

**Claim (verbatim).** "Faster multiplexing reduces aliasing (abstract)"

**Internal evidence.** No spectrum or NET at a second rate. Folding the Fig. 2b multiplexing-off curve (this review) gives about 334, 273, 214 and 165 pA/√Hz at 13.7, 18.8, 27.4 and 55 kHz.

**Literature.** Ref. [4] [C-001] measured about 9% NET gain at 150 GHz for row length 100 to 65 cycles.

**Alternatives.** Shorter rows can add settling artefacts that offset the gain.

**Standard practice.** A measured NET or noise against rate in the paper, or a citation for it (P-9).

**Strongest reading.** Holds as sampling theory and was measured for 150 GHz in earlier work.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; C-001
- **Summary:** Follows from folding and earlier 150 GHz data.

### D-02: Nyquist beyond the roll-off

**Claim (verbatim).** "by shifting the multiplexing Nyquist frequency beyond the excess noise roll-off (abstract)"

**Internal evidence.** Fig. 2b: at 13.7 kHz sampling the Nyquist frequency is 6.9 kHz, while the multiplexing-off noise is still about 200 at 10 kHz and 130 at 20 kHz and reaches the 73 line only near 35 kHz. Getting beyond that needs sampling near 70 kHz, about 0.35 µs per row for 41 rows.

**Literature.** Ref. [4] [C-001] measured a 1.3 µs settling time (90th percentile; it also says rows could be about 1 µs), giving about 18.8 kHz (at most about 24 kHz) for 41 rows: Nyquist near 9 to 12 kHz.

**Alternatives.** Partial reduction of folding explains any gain without passing the roll-off. Reply: "roll-off" may mean its corner, which 9 kHz about reaches at 0.58 Rn. But at 0.26 Rn (Fig. 2a), where the excess is largest, noise still peaks near 15 kHz, above any of these Nyquist frequencies.

**Standard practice.** Show the achieved rate against the measured spectrum (P-9).

**Headline status.** This is the explanatory clause attached to D-01; the headline result is D-01, which stands, so D-02 is not treated as headline.

**Strongest reading.** Faster multiplexing folds less noise; it does not move the Nyquist frequency beyond the roll-off at any rate reported.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 2b; C-001
- **Would settle it:** The achieved multiplexing rates and the spectra measured at them.
- **Summary:** The achievable Nyquist stays inside the excess noise.

### D-03: Settling-time measurements

**Claim (verbatim).** "SQUID settling-time measurements were performed and used to establish the minimum row length (§5, p. 7)"

**Internal evidence.** §1 says these measurements are presented; no figure, value or row length appears.

**Literature.** Ref. [4] [C-001] shows them for BA 150 GHz (65 cycles), without being cited for this.

**Alternatives.** Not applicable.

**Standard practice.** Show or cite the result (P-9).

**Strongest reading.** Done in earlier work for 150 GHz; not presented here.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §1, §5; C-001
- **Would settle it:** The row length and settling data, or a citation to ref. [4] at that sentence.
- **Summary:** Announced data are not in the paper.

### D-04: Two strategies demonstrated

**Claim (verbatim).** "Two operational mitigation strategies were demonstrated. (§6, p. 8)"

**Internal evidence.** Only the temperature scan (Fig. 4) is shown. No multiplexing-rate result appears.

**Literature.** Ref. [4] [C-001] demonstrated the rate strategy for BA 150 GHz; nothing for 220/270 GHz.

**Alternatives.** Not applicable.

**Standard practice.** Both results shown or cited (P-5).

**Strongest reading.** Temperature shown here for both receivers; rate shown elsewhere for 150 GHz only.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §5-6; C-001
- **Would settle it:** NET against row length for both receivers, shown or cited.
- **Summary:** Rate strategy not demonstrated in this paper.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
