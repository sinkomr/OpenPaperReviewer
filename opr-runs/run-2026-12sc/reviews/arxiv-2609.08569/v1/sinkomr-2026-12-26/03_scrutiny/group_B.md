# Phase 3: Group B, Yield and geometry

### B-01: Yield above 90% of high-quality junctions

**Claim (verbatim).** "both wafers overall produced a very high yield of more than 90% of high-quality JJs" (4, p.8 (also abstract: "high yield of over 90 % on wafer-scale"))

**Internal evidence.** v1 gives no number of junctions tested or working, and no definition of "high-quality". The histograms hold 33 (wafer A) and 32 (wafer B) entries. In the open deposit [C-004], which states that shorted and ohmic junctions were omitted, wafer A has curves for 33 of 36 possible positions at 2-4.2 µm (9 chips x 4 widths): at least 92%. Wafer A 1 µm: 6 curves, of which 3 are not working junctions (3A7 RN ≈ 18 kΩ and 4C13 ≈ 170 kΩ, essentially open; 3B1 shows no gap structure). Wafer B has about 29 of 40 non-1 µm positions; absent files may be bonding failures (the deposit says so), so no yield follows either way.

**Literature.** Published process work quotes defect densities or working/tested counts [C-007].

**Alternatives.** Omitted files can be wiring faults or junction failures; the two cannot be separated from outside.

**Standard practice.** P-17: working/tested per wafer and width, with the pass criterion.

**Strongest reading.** On wafer A, at least about 90% of the measured 2-4.2 µm positions gave working junctions. Above 90% for both wafers and all widths is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.8; C-004
- **Would settle it:** A table of fabricated, bonded, measured and passing junctions per wafer, chip and width, with the pass criterion.
- **Summary:** No tested or working counts and no quality criterion; the open data allow about 90% only for wafer A at widths of 2 µm and more.

### B-02: CMP improves reliability and so gives the yield

**Claim (verbatim).** "which in turn effectively improves the reliability of our JJ production process resulting in a high yield" (Abstract)

**Internal evidence.** No wafer made by the lift-off route with the same trilayer and masks is reported, and no yield for it. The paper's own thickness-ratio test (p.6) shows that yield depended strongly on top-electrode thickness.

**Literature.** The group's earlier CMP-free process reports a yield of about 90% for its non-anodized wet-etched and anodized variants [C-001], comparable to the value claimed here.

**Alternatives.** Yield differences can come from trilayer thickness, resist, or batch.

**Standard practice.** P-4: a split-wafer comparison.

**Strongest reading.** The CMP route can produce working junctions; that it raises yield or reliability is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: abstract, p.6; C-001
- **Would settle it:** Yield of CMP and lift-off halves of one trilayer wafer.
- **Summary:** There is no lift-off control processed and counted alike.

### B-03: Top-electrode thickness governs yield

**Check.** The 100/14/100 nm case is quoted as "roughly 70%" functioning with 40% low quality; neither a count nor a definition of low quality is given, and section 4 contains no yield table. The two proposed causes are stated as assumptions. Counts per wafer would make this testable.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** Working/tested counts for both stacks.
- **Summary:** No counts, curves or criterion for either thickness.

### B-04: Sub-micron yield drop and slurry residue

**Check.** Fig. 8 shows particles at 1 µm junctions, which makes the explanation plausible, but no sub-micron yield numbers or cleaned-wafer test are given. The paper words the cause as likely.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** Sub-µm yield with and without a scrubbing step.
- **Summary:** No sub-micron data; the particle explanation is offered as likely and is untested.

### B-05: Junctions down to 1 µm realised

**Check.** Fig. 10 shows a hysteretic 1 µm junction (RN 1653 Ω, gap 2.79 mV). The open data [C-004] contain that curve (recomputed RN 1654 Ω) and gap-structured curves for further 1 µm junctions, including 8 wafer B chips. The claim is existence, not yield or scaling (see G-01).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 10 and several deposited 1 µm curves show hysteretic junction characteristics.

### B-06: Edge junctions narrowed by up to 500 nm

**Check.** Fig. 8 outer junction is 817 x 584 nm (up to 416 nm below design), but section 4.1 reports Δw_out = -815 ± 94 nm from Ic and -499 ± 97 nm from RN. "Up to 500 nm" matches the RN fit only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** One stated width-loss figure with its method.
- **Summary:** The paper's own fit gives a mean outer-region reduction of 815 nm.

## Group B summary

- Verdicts: 1 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
