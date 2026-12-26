# Group D: RF bias

### D-01: bias reduces loss

**Claim (verbatim).** "We additionally find that applying an RF substrate bias during deposition reduces the loss compared to films deposited without bias." (Abstract)

**Internal evidence.** At 25/26 sccm tan δ goes from 9.14e-4 to 3.68e-4 (2.5 times lower); at 21/30 from 4.68e-4 to 1.04e-4 (4.5 times). Flows are identical within each pair.

**Alternatives.** Run-to-run or chip variation: unlikely to give two reductions of this size, but chips and depositions are not counted. Pair-breaking cut: too small (B-03). Change of F: too small, since the index barely changes.

**Standard practice.** Paired comparison is the right control (P-3). A repeat deposition is good to have.

**Strongest reading.** As written, for 5 W at these two ratios.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table I, Fig. 3
- **Summary:** Two matched pairs show reductions of 2.5 and 4.5 times.

### D-02: best value

**Claim (verbatim).** "Applying an RF substrate bias during deposition further reduces the measured loss tangent, allowing us to reach tan δ = 1.04 × 10−4 ." (Sec. V, p. 5)

**Internal evidence.** Table I: 1.04e-4 with σ 8.2e-6 (7.9%) for 21/30 sccm with bias. The fit takes F = 1; the signal from 0.1 to 1.25 K is only about 5e-5 in Δf/f, and this fit is not shown.

**Alternatives.** B-03 limits the cut-off bias to a few percent.

**Strongest reading.** As written, as a measured TLS value F tan δ for this recipe, with an uncertainty that covers resonator scatter only.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table I
- **Summary:** Reported value with resonator scatter; fit not shown.

### D-03: composition not the main cause

**Claim (verbatim).** "This implies that the reduction in loss is not primarily driven by a large change in overall film composition." (Sec. IV, p. 4)

**Internal evidence.** Bias lowers the index by 0.04 and 0.10. Across the unbiased series a lower index goes with higher loss, so the bias effect runs against what an index shift alone would give.

**Alternatives.** The index depends on density and hydrogen as well as Si:N. Bias raises stress and, per [5], density, so a similar index could hide a composition change. No Si:N, H or N–H measurement is given.

**Strongest reading.** The reduction is not explained by the change in refractive index.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I, Sec. IV
- **Would settle it:** RBS/ERD (or XPS) and FT-IR on the matched pairs.
- **Summary:** Index alone does not fix composition or hydrogen content.

### D-04: what [5] showed

**Check.** Ref. [5] could not be opened (closed access; no open copy of the article found) [C-005]. A search-engine excerpt, which does not count as reading the source, mentioned composition changes at 35 W RF, well above the 5 W used here; whether [5] reports the effect at low power needs to be checked against the article.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. IV
- **Would settle it:** Check the RF power range and N–H data in ref. [5].
- **Summary:** The cited article was not accessible.

### D-05: N–H explanation

**Claim (verbatim).** "Because N–H related defects have been identified as a likely source of TLS loss in SiNX [13], an inhibition of N–H bonds from an applied RF bias offers a plausible explanation for the loss we observe." (Sec. IV, p. 4; Sec. V)

**Internal evidence.** Only the stress change is measured.

**Literature.** [C-001] correlates NH2 with TLS density; its low N–H films were also the highly compressive ones. The bias step rests on [5], not read here [C-005].

**Alternatives.** Densification or fewer voids, change in total hydrogen, or a change at the dielectric–metal interface from ion bombardment of the NbTiN surface.

**Standard practice.** FT-IR, which the paper names as needed.

**Strongest reading.** N–H reduction is one candidate hypothesis, untested on these films.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV; C-001
- **Would settle it:** FT-IR N–H and Si–H areas on the matched pairs.
- **Summary:** A candidate mechanism with no bond measurement, as the paper acknowledges.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-04
- Registry changes made in this phase: none
