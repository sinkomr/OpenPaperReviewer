# Group G: Module passband

### G-01: Band centre

**Check.** (326.8+375.7)/2 = 351 GHz; (330.5+375.3)/2 = 353 GHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 12
- **Summary:** Midpoints of the half-maximum edges are about 351 and 353 GHz.

### G-02: Low-edge cutoffs

**Claim (verbatim).** "for Array 1 the low cutoff 3 dB point occurs at 327 GHz while for Array 2 the low cutoff 3 dB point occurs at 330 GHz" (Sec. 3.1.3, p. 13)

**Internal evidence.** Read from Fig. 12: 326.8 and 330.5 GHz (±0.5). Thirty central, high-signal detectors per array. Array 2's edge is much more gradual than Array 1's, and both bands ripple by about 20% with different phase; neither is discussed. No uncertainty or definition of the shaded bands.

**Literature.** None needed.

**Alternatives.** FTS alignment shifts, which the paper names as the dominant systematic.

**Standard practice.** Uncertainty on each edge (P-18).

**Strongest reading.** As written for the detectors averaged.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 12
- **Summary:** The curves cross half maximum at these frequencies; no uncertainty is given.

### G-03: High-edge cutoff

**Check.** Read from Fig. 12: 375.7 and 375.3 GHz (±0.7). Attribution to the common filter fits the agreement of the two arrays.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 12
- **Summary:** Both curves cross half maximum at 375-376 GHz.

### G-04: Passband against design

**Claim (verbatim).** "a passband comparable to designed specifications" (Abstract)

**Internal evidence.** The paper gives the filter cutoffs (500-370 GHz) and a 364 GHz target for the next filter, but never states the design band.

**Literature.** [C-001] gives the design band as 330 to 370 GHz with a 330 GHz waveguide cutoff; [C-007] says the same. Measured edges differ by -3 to 0 GHz (low) and +5 GHz (high), about 1%.

**Alternatives.** FTS frequency systematics of unstated size.

**Standard practice.** State design edges beside measured ones (P-20); an optional clarification for this claim.

**Strongest reading.** As written, for two arrays' central detectors; the high edge is 5 GHz above design and the paper says a new filter is being made.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 12; C-001
- **Summary:** Measured edges of 327-330 and 375 GHz are within a few GHz of the 330-370 GHz design given in the cited feedhorn work.

### G-05: Re-plating confirmed by module passbands

**Claim (verbatim).** "The full module passband measurements have confirmed that re-plating the feedhorns with additional gold is a viable option for increasing the waveguide cutoff" (Sec. 4, p. 14)

**Internal evidence.** The module data give 327 GHz (Array 1) and 330 GHz (Array 2). Sec. 3.1.3 says these confirm NIST VNA measurements showing that added gold shifts the cutoff, "as was applied to the feedhorns of Array 2", citing ref. [24]; the claim sentence cites [24] too.

**Literature.** [C-001] reports a cutoff of about 320 GHz after the first plating (VNA and FTS) and a second plating of all 350 GHz arrays to tune it to about 330 GHz. It shows no post-plating cutoff values or plot; this paper supplies them. By waveguide theory the cutoff scales as 1/diameter, so 320 to 330 GHz needs about 8 µm less radius.

**Alternatives.** The plating history of Array 1 differs between the accounts (D-03). Either way Array 2, replated in both, lies above the earlier value: 320 GHz [C-001] or the 326 GHz NIST edge of Array 1. No FTS uncertainty is stated (G-06).

**Standard practice.** The same part before and after, with uncertainties, would be stronger (P-8); an added control, not a condition for "a viable option".

**Strongest reading.** As written, read with the cited feedhorn work: replated horns reach the intended edge.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 12; Sec. 3.1.3; C-001
- **Summary:** The replated array's edge is at 330 GHz, above the roughly 320 GHz first-plating cutoff in the cited feedhorn work.

### G-06: Run-to-run agreement

**Claim (verbatim).** "The difference between the low-edge cutoff for Array 1 and the corresponding cutoff measured at NIST and shown in Fig. 8 is also within the expected uncertainty for our FTS." (Sec. 3.1.3, p. 13)

**Internal evidence.** Difference 327 - 326 = 1 GHz. No uncertainty value anywhere. The path range (d ≈ 4 × 7 cm = 28 cm) implies resolution of order 1 GHz, which suggests the statement is plausible.

**Literature.** None.

**Alternatives.** A real change between runs (for example further plating) cannot be excluded without the number.

**Standard practice.** Give the uncertainty (P-18).

**Strongest reading.** The two values differ by 1 GHz, which is probably small.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.1.3, p. 13
- **Would settle it:** An FTS frequency uncertainty budget, for example from repeat runs or a known line.
- **Summary:** The expected uncertainty is never stated.

### G-07: Overlap with the upper water line

**Check.** Fig. 12: transmission falls to near zero about 379-382 GHz, where the response is still about 0.1-0.2; a narrow line near 368.5 GHz lies inside the band.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 12
- **Summary:** The band's upper tail overlaps the deep absorption around 380 GHz.

### G-08: FTS alignment

**Claim (verbatim).** "This allowed us to iterate on and fine tune the FTS positioning until good alignment was demonstrated." (Sec. 3.1.3, p. 13)

**Internal evidence.** The routine is described; its result is not shown and no criterion is given, although alignment is called the dominant systematic.

**Literature.** The 280 GHz work [C-004] called its own FTS results preliminary pending better alignment.

**Alternatives.** Residual misalignment shifting or reshaping bands.

**Standard practice.** Show the map or quantify the residual (P-19).

**Strongest reading.** Alignment was iterated using signal-to-noise maps.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1.3
- **Would settle it:** The final illumination map over the focal plane and the change of band edges with FTS position.
- **Summary:** No illumination map or alignment criterion is shown.

## Group G summary

- Verdicts: 6 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
