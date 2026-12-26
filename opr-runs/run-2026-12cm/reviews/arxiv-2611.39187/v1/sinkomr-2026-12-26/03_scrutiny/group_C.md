# Phase 3: Group C, thermal recovery and its validation

### C-01: low-load imprints recover almost completely

**Claim (verbatim).** "whereas imprints produced at 25–50 mN recovered almost completely." (Abstract; §4 bullet 2)

**Internal evidence.** Table 6 at 50 mN: ~100, 85 ± 8, 88 ± 7, 81 ± 8 %. At 25 mN: "immeasurable", "< 100", "~ 100", "~ 100". p. 19–20 says the 25 mN imprints were "practically impossible to measure after annealing" and that the ~100 % entries mean "complete or below the detection limit". The paper states this limit, but the abstract and conclusions drop it ("almost completely", "essentially completely"). Fig. 9 gives sample 2 at 50 mN 0.89→0.43 µm, about 50 % (see C-04).

**Literature.** No outside source is needed for this check.

**Alternatives.** Imprints of depth 0.05–0.18 µm (h_max(1−η) at 25 mN) can vanish into a surface with Rz 0.11–0.24 µm while a sizeable fraction remains.

**Standard practice.** Report a detection limit and give recoveries as lower bounds, 1 − (limit/h_before) (P-17).

**Strongest reading.** At 50 mN recovery is at least about 80 % in Table 6; at 25 mN residual imprints fall below what the confocal measurement resolves.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 6 and p. 20; Fig. 10
- **Would settle it:** AFM profiles of the 25 and 50 mN imprints before and after annealing.
- **Summary:** At 50 mN three deposits recover 81–88 %; at 25 mN values are not measurements but a detection-limit statement.

### C-02: thermal recovery decreases with load

**Claim (verbatim).** "Thermal recovery decreases systematically with increasing indentation load in all four samples." (§3.4, p. 20; Abstract)

**Internal evidence.** Table 6 (50→500 mN): S1 ~100, 90, 74, 60; S2 85, 77, 58, 35; S3 88, 85, 61, 47; S4 81, 74, 52, 36 %. From Fig. 9 depths, sample 2 gives about 52, 63, 59, 35 %, not monotonic (C-04).

**Literature.** No outside source is needed for this check.

**Alternatives.** Larger imprints are better resolved, so a detection floor inflates low-load recovery; the 100–500 mN trend is well above it.

**Standard practice.** As done for 100–500 mN.

**Strongest reading.** An overall fall with load, seen from 50 to 500 mN in both Table 6 and Fig. 9; step by step it is monotonic for sample 2 only in Table 6.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 6, p. 20
- **Summary:** Table 6 falls monotonically from 50 to 500 mN in all four; Fig. 9 disagrees for sample 2 but keeps the overall fall.

### C-03: thermal recovery range at 500 mN

**Claim (verbatim).** "at 500 mN the recovery on unloading ranged from 29 to 67 % and the thermal recovery from 35 to 60 %" (Abstract (thermal part))

**Internal evidence.** Fig. 9 at 500 mN gives before/after 2.20/0.89, 1.75/1.14, 1.50/0.79, 1.50/0.96 µm: 60, 35, 47, 36 %, equal to Table 6.

**Literature.** No outside source is needed for this check.

**Alternatives.** —

**Standard practice.** Ten indents each.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 6, p. 20; Fig. 9, p. 21
- **Summary:** Table 6 and Fig. 9 agree at 500 mN.

### C-04: sample 2 low-load thermal recovery

**Claim (verbatim).** "Thermal recovery was computed by equation (2) using confocal microscope measurements and is summarized in Table 6." (§3.4, p. 19; Table 6; Fig. 9)

**Internal evidence.** From Fig. 9 (±0.03 µm), sample 2 before/after: 50 mN 0.89/0.43 µm → 52 ± 4 % (Table 6: 85 ± 8); 100 mN 0.75/0.28 → 63 ± 4 % (77 ± 10). The 50 mN "before" depth of 0.89 µm is larger than the maximum depth under load: Table 4 gives 657 ± 63 nm and no curve in Fig. 5b passes about 730 nm. From Tables 4–5 the expected residual is 657 × 0.40 = 0.26 µm (50 mN) and 1168 × 0.38 = 0.44 µm (100 mN). Samples 1 and 4 agree with the curves to within 5 % at 50–500 mN.

**Literature.** No outside source is needed for this check.

**Alternatives.** A swapped or mis-scaled data column in Fig. 9, or a confocal baseline offset for sample 2. Which of Fig. 9 and Table 6 is right cannot be decided from the paper.

**Standard practice.** Figure and table generated from the same per-indent data (P-3).

**Strongest reading.** Thermal recovery of sample 2 at 250 and 500 mN (58, 35 %) is consistent between table and figure.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 6, p. 20; Fig. 9, p. 21; Fig. 5b and Tables 4–5
- **Would settle it:** Release the per-indent confocal depths and regenerate Fig. 9 and Table 6.
- **Summary:** For sample 2 at 50 and 100 mN, Fig. 9 depths give about 52 and 63 %, not 85 and 77 %, and exceed what the curves allow.

### C-05: confocal validated on sample 4

**Claim (verbatim).** "The two methods agree closely: the mean residual depths differ by 2–6 % at all five loads, and the per-indent correlation is strong (r = 0.91–0.95 between 50 and 500 mN)" (§3.4, p. 19 (sample 4))

**Internal evidence.** Sample 4 h_max(1−η): 253, 422, 912, 1452 nm; Fig. 9: 0.26, 0.40, 0.89, 1.50 µm (+3, −5, −2, +3 %).

**Literature.** No outside source is needed for this check.

**Alternatives.** —

**Standard practice.** A scatter plot of the two depths would be better (P-10).

**Strongest reading.** As written, for sample 4.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 19; Fig. 9
- **Summary:** For sample 4, Fig. 9 depths match h_max(1−η) within 5 % at 50–500 mN; per-indent data are not shown.

### C-06: confocal and curve depths agree, generally

**Claim (verbatim).** "Residual depths measured by confocal profilometry agree with those from the load–displacement curves within a few %" (§4 bullet 4, p. 29)

**Internal evidence.** Fig. 9 against h_max(1−η) (50, 100, 250, 500 mN): S2 +240, +69, +7, +17 %; S3 about −45, −30, +1, +5 %; S1 and S4 within 5 %. Ratio-of-means is approximate, but S2 at 50 mN exceeds every single h_max (C-04).

**Literature.** No outside source is needed for this check.

**Alternatives.** Sample-specific confocal error or a plotting error.

**Standard practice.** Validate every sample, as the data exist (P-15).

**Strongest reading.** Agreement is shown for sample 4, and Fig. 9 also agrees for sample 1.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 9, p. 21; Tables 4–5, p. 15
- **Would settle it:** Per-indent comparison for all four samples.
- **Summary:** The check was made on sample 4 only; Fig. 9 differs from the curve-derived depth by up to a factor of 3.4 for sample 2.

### C-07: imprints stable at room temperature

**Claim (verbatim).** "The two measurements agree to within a median of 1.5 % for all imprints deeper than 0.1 µm, confirming that the residual imprints are stable" (§3.4, p. 19)

**Internal evidence.** Sound design: repeat before annealing as a null. The statement covers only imprints deeper than 0.1 µm, and recovery within days of indentation is not addressed.

**Literature.** No outside source is needed for this check.

**Alternatives.** —

**Standard practice.** —

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 19
- **Summary:** A repeat after about four months is a sound control; raw values are not shown and shallow imprints are excluded.

### C-08: roughness unchanged by annealing

**Check.** Fig. 10 shows two pre-anneal and one post-anneal value per sample, all overlapping; sample 2 Ra shows the largest drop, within bars.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Post-anneal Ra, Rq, Rz lie within or close to the pre-anneal error bars.

### C-09: disappearance is genuine recovery

**Claim (verbatim).** "annealing does not change the surface roughness, so that the disappearance of low-load imprints reflects genuine recovery." (§4 bullet 4, p. 29; §3.5)

**Internal evidence.** The floor exists whether or not roughness changes. Rz of 0.11–0.24 µm is as large as or larger than the 25 mN residual depths computed from Tables 4–5 (55, 152, 84, 175 nm). p. 19 says sample 1 residual depths were "so low that microscopic measurement was impossible", while p. 21 says the imprints "were reliably measurable before annealing".

**Literature.** No outside source is needed for this check.

**Alternatives.** Partial recovery leaving a remnant below the floor.

**Standard practice.** State the depth noise floor (P-17).

**Strongest reading.** Low-load imprints become much shallower on annealing, and increased roughness is not the reason they vanish.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §3.5, p. 21; Fig. 10; p. 19
- **Would settle it:** AFM of the same imprints.
- **Summary:** Unchanged roughness rules out new masking, not a roughness-set detection floor comparable to the residual depth.

## Group C summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: the abstract sentence "Both decreased…" is split into B-05 (unloading) and C-02 (heating)
