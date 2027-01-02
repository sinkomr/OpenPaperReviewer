# Group A: Molecules, monolayers and data handling

### A-01: characterization data for AZ1-AZ4

**Claim (verbatim).** "Details on the synthe tic procedures and physicochemical characterizations (NMR, HRMS) for compounds AZ1–AZ4 are given in the Supporting Information." (p. 4; SI pp. 23-27)

**Internal evidence.** The SI gives procedures, listings and spectra (Fig. S1). Several listings do not fit the structures. AZ1 ¹H shifts are about 2 ppm high (aryl CH₃ at 4.38, SiMe₃ at 1.97, aromatics to 9.86). The AZ2 listing adds up to 20 aromatic H against 12 in C26H28N2S3Si and gives SiMe₃ as 1H; the AZ2 spectrum itself is roughly consistent after rescaling its integrals. The AZ3 listing has 12 aromatic H against 14. HRMS errors, recomputed from the printed masses: AZ1 3.9, AZ2 -11.6, AZ3 11.7, AZ4 4.4 ppm; compound 5, 35 ppm; the TMS precursor of 5, -13 ppm; compound 6, -12 ppm.

**Literature.** [24] supports the protecting-group chemistry at abstract level [C-007].

**Alternatives.** Transcription or referencing errors in the listings are the likely reading for AZ2 and AZ3; nothing in the paper shows which applies to AZ1.

**Standard practice.** Listings that match the structure, and HRMS within a few ppm (P-17, unverified judgement).

**Strongest reading.** The data are supplied and the masses are near the expected formulas; AZ4's listing is consistent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 24-27, Fig. S1
- **Would settle it:** Re-referenced and re-integrated NMR listings, a purity measure for each compound, and repeated HRMS.
- **Summary:** Listed NMR integrals and shifts for AZ1-AZ3 do not fit the structures, and the AZ2 and AZ3 HRMS values miss by about 12 ppm.

### A-02: thickness and tilt

**Check.** cos θ = t/l reproduces the tilt angles of Table S2 (for example 0.96/1.65 gives 54°; 1.53/2.09 gives 43°). The stated ±0.2 nm corresponds to roughly ±10° that the text does not carry (P-10).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Tilt angles follow from the tabulated thicknesses and lengths.

### A-03: area per molecule formula

**Claim (verbatim).** "The area occupied per molecule is estimated from the nominal diameter of the molecules d ≈ 0.45 nm … by A=(π/4)(d/cosθ)2" (SI p. 29, Table S2)

**Internal evidence.** A cylinder of diameter d tilted θ from the normal cuts the surface in an ellipse of area πd²/(4 cos θ), not π(d/cos θ)²/4. With d = 0.45 nm the Table S2 batch #2 values become 0.27, 0.22, 0.29 and 0.26 nm² for AZ1-AZ4, against the listed 0.5, 0.3, 0.5, 0.4.

**Literature.** Elementary geometry; no source needed.

**Alternatives.** None: the formula stretches both ellipse axes.

**Standard practice.** Recompute (P-3).

**Strongest reading.** The ordering of packing densities (AZ2 densest in batch #2) is unchanged because both formulas are monotonic in θ. The DFT cell (0.43 nm²) is then less dense than the estimate, and N would be nearer 20 than 10, lowering Γ by about 1.4, which the paper's own Fig. S4 shows to be tolerable for relative comparisons.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI p. 29, Table S2
- **Would settle it:** Corrected areas, N and the statement that the DFT density lies in the measured range.
- **Summary:** The area formula overstates the area by 1/cos θ, a factor of about 1.4 to 2.

### A-04: trace rejection

**Claim (verbatim).** "the raw set of I-V data was scanned and some I-V curves were discarded from the analysis: -At high currents, the I-V traces that reached the saturating current during the voltage scan" (SI p. 31)

**Internal evidence.** Criteria are given and counts tabulated (Table S3). Overall yields are 42.6% and 68%; for AZ1 cis, batch #2, 199 of 552 traces are kept. In Fig. 1e the retained traces pile up at about 5×10⁻⁷ A at -1 V, the compliance level, and Fig. S11 shows the AZ1 cis mean close to it. The high end of that cis distribution is therefore cut off.

**Literature.** No source needed.

**Alternatives.** Low yield could also come from contact instabilities; the paper does not break rejections down by cause.

**Standard practice.** Rejection counts per criterion and a check that ratios do not change with a wider amplifier range (P-9, P-11).

**Strongest reading.** The rule is stated and applied; the quoted sentence is true. Truncation lowers cis means near ±1 V and could distort the SEL fits there, more than the ±0.75 V medians.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 31-32, Table S3, Fig. 1e
- **Would settle it:** Rejections split by cause per data set, and AZ1 cis re-measured on a range that does not clip.
- **Summary:** The rule is stated, but compliance rejection truncates at least the AZ1 cis distribution and its effect is not assessed.

## Group A summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
