# Group B: Experimental phase behaviour and structure

### B-01: gelation concentration

**Check.** Fig. 3 has a fluid point at c_p/c_p(gel) ≈ 0.75 and gel points at ≈1.1 near φ = 0.19 and 0.28, so 0.03 g/L is located to roughly ±25% with few points. No uncertainty is quoted (P-2). The diagram stops at 6.4, below the 11.7 sample.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** consistent with the plotted state points

### B-02: percolation above φ ≈ 0.13

**Check.** Fig. 3 shows clusters at φ ≈ 0.05 and 0.125 and gels from φ ≈ 0.14, and the paper limits the statement to its imaging volume.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** matches the state points, scoped to the imaging volume

### B-03: second peak in g(r)

**Check.** Fig. 4a shows no second peak at 2.67, a weak one at 3.33 and a clear one at 5.33 and above.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** visible in Fig. 4a

### B-04: tracking verified by rendering

**Claim (verbatim).** "To verify the tracking results, we rendered the droplets … the yellow contacts are located between droplets in a reasonable manner." (Sec. III B)

**Internal evidence.** A rendering of fitted positions cannot reveal errors in them, and contacts were placed at midpoints by construction, so they lie between droplets whatever the data. In Fig. 4a g(r) at 2.67 and 3.33 is non-zero from r ≈ 0.5d, which for droplets with 10% polydispersity and stated near-hard cores indicates mistracked or motion-displaced positions. No tracking error, overlay on raw images or missed-particle rate is given (P-5).

**Alternatives.** Particle motion during the stack (about 5 s per droplet, τ_B ≈ 11 s) could produce the overlaps in weak gels.

**Strongest reading.** For the three strong gels g(r) is small below 0.8d, so positions are probably usable there.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II D, III B, Fig. 4
- **Would settle it:** fitted outlines overlaid on raw slices and an estimated position error.
- **Summary:** a rendering of the output does not verify it

### B-05: neighbour number rises with deeper quench

**Claim (verbatim).** "For gels with a deeper quench … more neighbors are observed, and the peaks shift to the right to 8." (Sec. III B)

**Internal evidence.** Fig. 6a shows the opposite under its own legend: 11.7 (green) peaks at Z = 5, 6.7 (orange) at 8, 5.3 (blue) at 8–9. The same paragraph says about 20% of droplets at 5.3 have five neighbours; in the figure the curve with 19% at Z = 5 is the 11.7 one (P-9). Fig. 5 and Fig. 4a (higher first peak at 11.7) do not decide it.

**Alternatives.** The legend may be reversed. Then the text is right about the experiment, but the comparison with simulation in C-04 reverses. Or the legend is right and coordination falls with attraction strength.

**Strongest reading.** Z distributions differ between samples; which sample has which cannot be told from the paper.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6a and Sec. III B
- **Would settle it:** the data files for Fig. 6 with sample labels.
- **Summary:** Fig. 6a legend shows the opposite trend

### B-06: 0.16 g/L has fewer contacts

**Claim (verbatim).** "The state point with cp = 0.16 gl−1 display fewer contacts compared to the two higher polymer concentrations." (Sec. III B)

**Internal evidence.** 0.16 g/L is 5.3. In Fig. 6b the 5.3 curve has the most contacts (peak 8), and 11.7 the fewest (peak 5) (P-9).

**Alternatives.** Reversed legend, as in B-05.

**Strongest reading.** Contact-number distributions differ; the direction is unresolved.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6b and Sec. III B
- **Would settle it:** as B-05.
- **Summary:** Fig. 6b shows 0.16 g/L with the most contacts

### B-07: contacts resemble neighbours

**Check.** Fig. 6a and 6b have similar shapes and peak positions for each colour. The closeness partly reflects that contacts are sought only between near neighbours (Sec. II D).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** the two panels agree

### B-08: maximum Z of 14

**Check.** Fig. 6a has a non-zero point at Z = 15 for 5.3, so the stated maximum does not match the plot; the comparison with earlier work is unaffected.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 6a
- **Would settle it:** the maximum from the data.
- **Summary:** the plot extends to 15

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05, B-06
- Registry changes made in this phase: none
