# Scrutiny, group F: Context, novelty and implications

### F-01: No comparably high Q previously reported

**Check.** The nearest comparisons read are 4e4 at 492 kHz with SQUID readout [C-009] and 2e6 at 250 kHz without SQUID coupling [C-005]. One web search found no SQUID-coupled resonator near 1e6 in this band.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** No counter-example turned up in the sources read or a short search; a novelty search cannot be exhaustive.

### F-02: Low-frequency comparison resonator

**Check.** [24] was confirmed only as a bibliographic record; its repository copy was blocked by the network policy [C-011].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-011
- **Would settle it:** Read [24].
- **Summary:** The source could not be opened.

### F-03: Frequency dependence of dielectric loss

**Check.** The abstract of [25] reports Q up to 1.6e6 at 250–1500 Hz and says nothing about f² scaling [C-010]; no open copy was found.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-010
- **Would settle it:** Quote the relation and its conditions from [25].
- **Summary:** The abstract of [25] does not address the frequency scaling and the full text was not available.

### F-04: SQUID-read comparison near 492 kHz

**Check.** Confirmed in the arXiv version of [26] [C-009].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** [26] reports Q of about 40 000 at 492.027 kHz with SQUID readout.

### F-05: Q demonstrated without SQUID coupling

**Check.** Confirmed [C-005]. The Q0 measured here, (1.79 ± 0.09)e6, is lower than that value; the paper does not comment.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** [27] reports an unloaded Q of (2.06 ± 0.02)e6 near 250 kHz.

### F-06: Q requirement attributed to the GUT-scale search

**Check.** Table II of [14] has Q = 20e6 in the baseline and two other scenarios; Q = 2e6 appears only in the higher-volume (17 m³) scenario with −20 dB amplifier noise at 10 mK [C-001]. The statement holds as a lower end, not as the requirement.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** Quote 2e6 as the lowest-Q scenario and its conditions.
- **Summary:** In [14] the baseline is Q = 2e7; 2e6 is one scenario that needs a larger volume and stronger back-action reduction.

### F-07: Q sufficient for an axion search

**Claim (verbatim).** "Q remains sufficiently high to enable subsequent integration of a similar system into a low-mass axion search experiment [14], in particular DMRadio-50L [37, 38]." (Sec. IV, p. 6)

**Internal evidence.** Measured Q is 1.5–2.0e6 over the whole flux period, unbiased 1.79e6. The 2e6 threshold in the introduction is stated for the GUT-scale search, not for DMRadio-50L.

**Literature.** [14] states that the DMRadio-50L pickup "will also allow the experiment to use a resonator with a Q-factor of ∼ 106" [C-001] (superscript flattened: 10^6). The measured range is above this. [37], read in the arXiv version, states no Q threshold [C-012]. [38] is in preparation.

**Alternatives.** Q inside the 50L magnet and pickup sheath is not tested here; the claim says "a similar system" and "subsequent integration".

**Standard practice.** A sufficiency claim needs a stated target (P-6); the target is in [14], though the paper does not quote the number.

**Strongest reading.** As written, for Q. It says nothing about whether the noise level of 2–7 K is acceptable.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; paper: Fig. 3
- **Summary:** Measured Q of 1.5-2.0e6 exceeds the Q of about 1e6 that [14] states for DMRadio-50L; noise requirements are not addressed.

### F-08: Working prototype

**Check.** The chain works and its limitations (excess noise, bias-dependent Q) are reported and listed as future work, so the word prototype is appropriate.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A functioning SQUID-read high-Q resonator is demonstrated; its open noise problem is stated by the paper.

## Group F summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
