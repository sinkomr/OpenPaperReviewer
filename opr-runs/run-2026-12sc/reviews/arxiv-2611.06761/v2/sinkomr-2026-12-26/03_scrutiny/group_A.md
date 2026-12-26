# Group A: Context and imported statements

### A-01: Sub-GHz amplifiers are less developed

**Check.** The introduction names resonant JPAs and MSAs below 1 GHz and the cited predecessor [C-001] makes the same point; no broadband sub-GHz alternative of comparable performance was found in this review's searches.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A fair description of the field.

### A-02: JPA bandwidth and compression point from Oakes et al.

**Claim (verbatim).** "e.g. Oakes et al. [23]: a 3 dB bandwidth of ≈ 8 MHz and an input 1 dB compression point of −116 dBm." (Sec. I, p. 1)

**Internal evidence.** Imported numbers; nothing in the paper.

**Literature.** In the arXiv version of Oakes et al. [C-006] the input 1 dB compression point is −116 dBm, as cited. The JPA bandwidth given there is 19.2 MHz (Fig. 1 caption), not 8 MHz. The published Phys. Rev. X version, which may differ, could not be opened.

**Alternatives.** The 8 MHz may come from the published version or refer to a different operating gain.

**Standard practice.** P-13: the number cannot be recomputed here.

**Strongest reading.** The compression point is confirmed; the bandwidth is not. Either value leaves the point (narrow band) intact.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. I; C-006
- **Would settle it:** Check the bandwidth against the published Phys. Rev. X 13, 011023.
- **Summary:** Compression point matches; the 8 MHz bandwidth is not in the preprint (19.2 MHz there) and the published version was not reachable.

### A-03: What the predecessor reported

**Check.** Faramarzi et al. [C-001] introduce the 450 mm TiN device and report gain tunable over 450–850 MHz and noise over 500–800 MHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the source.

### A-04: Idler occupation at 100 mK

**Check.** Recomputed from Eq. (1): n(200 MHz, 100 mK) = 9.9 and n(2 GHz, 100 mK) = 0.62.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Arithmetic correct.

### A-05: Gain needed to overcome HEMT noise

**Check.** 1.5 K is 156 quanta at 200 MHz and 63 at 500 MHz; 100 quanta behind 25 dB (316×) is 0.32 quanta, the same ratio as in footnote 49. The datasheets [51], [52] were not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Order of magnitude is right.

### A-06: Lower pump power than early KI-TWPAs

**Check.** Eom et al. [C-008] show gain curves at −8.0 and −9.4 dBm (about 115–160 µW) at the amplifier input and quote about 100 µW; the present 0.3–0.5 µW is more than two orders lower.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Consistent with the source.

## Group A summary

- Verdicts: 5 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
