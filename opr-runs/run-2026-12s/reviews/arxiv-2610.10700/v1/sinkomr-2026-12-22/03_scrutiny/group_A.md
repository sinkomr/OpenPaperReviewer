# Phase 3: group A, Fabrication and device design

### A-01: shadow-mask and surface-restoration process

**Check.** Fig. 2 and App. F describe the flow and Fig. 2d shows a metallized device. SC1 recipe details are not given (methods topic 1). Whether SC1 restores the surface is judged in A-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2; paper: App. F
- **Summary:** The process is described and imaged.

### A-02: no organics after cleaning

**Check.** The stencil, spacer and clamping steps in App. F use no resist on the device chip. This is a statement of procedure; no surface analysis tests for contamination.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: App. F
- **Summary:** Follows from the stencil process as described; no surface analysis was done.

### A-03: SC1 removes the damage layer

**Claim (verbatim).** "cleaning to remove the amorphous damage layer" (Sec. III, p. 3 (also Fig. 2a caption: "SC1 wet etch to remove ion-mill damage"))

**Internal evidence.** No TEM, XPS or AFM of these devices or witness pieces is shown. Removal is asserted. The etch time, temperature and removed thickness are not given.

**Literature.** Ref. 9 lists its "Ion Mill" treatment as RIE, SC1, Ar ion mill, SC1, and its TEM of that sample shows an amorphous layer of about 3 nm; the layer was gone after 500 °C annealing [C-003]. Ref. 12 cleaned with acid and does not test SC1 [C-004]. Ref. 9 describes its step only as an SC1 (10:1:1) corrosive dip, with no duration, so a longer or different SC1 treatment could behave differently; this is not shown.

**Alternatives.** Table IV variants 4 and 5 (same stack, gap and shadow mask; T1/Te 0.36(17) with the final SC1 clean, 0.09(6) without) show that SC1 cleaning helps, but not what it removes. Better lifetimes after SC1 treatment (App. H) could come from removing residue, lowering roughness or other surface change, without the amorphous layer being removed.

**Standard practice.** A surface-restoration claim is normally backed by microscopy or spectroscopy of the treated surface (P-27).

**Strongest reading.** SC1 treatment goes with longer lifetimes in this fabrication comparison; that it removes the amorphous layer has not been shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III; C-003; C-004
- **Would settle it:** Cross-section TEM of ion-milled LN from this process before and after the SC1 steps.
- **Summary:** No microscopy here; a cited study still saw an amorphous layer after ion milling and SC1.

### A-04: thickness of the milled amorphous layer

**Claim (verbatim).** "Ion milling, for example, the standard technique for patterning chemically inert LN, amorphizes exposed surfaces and creates a ∼10 nm layer hosting a dense population of two-level system (TLS) defects that couple to mechanical modes via strain" (Sec. I, p. 1)

**Internal evidence.** The number is taken from the literature.

**Literature.** Ref. 9 images an amorphous layer of about 3 nm on ion-milled LN [C-003]. No 10 nm figure was found in ref. 9 or in the preprint versions of refs. 10 and 11 searched for it; both assume a 5 nm damaged LN layer [C-005] [C-011].

**Alternatives.** A different milling energy or angle could give a thicker layer; no such source is named.

**Standard practice.** A quoted thickness should be traceable to one of the cited works.

**Strongest reading.** Ion milling leaves a nanometre-scale amorphous layer on LN.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003; C-011
- **Would settle it:** A source that measures a ~10 nm layer after LN ion milling, or correction of the number.
- **Summary:** Ref. 9 reports about 3 nm, not about 10 nm.

### A-05: earlier electrode-distance attempts

**Claim (verbatim).** "earlier attempts to improve lifetime simply by increasing the electrode-to-mode distance did not yield significant gains [12]" (Sec. I, p. 1)

**Internal evidence.** Imported by citation.

**Literature.** Ref. 12, Fig. 3: at the lowest temperature the off-defect and on-defect devices are close (roughly 2×10^5 and 1.3×10^5, read from the figure, at different drive powers). Fig. 2b at 800 mK shows the off-defect group about ten times higher inside the bandgap [C-004].

**Alternatives.** None needed.

**Standard practice.** A summary of another work should carry its conditions.

**Strongest reading.** At base temperature, moving the electrodes off the defect gave only a small gain in ref. 12.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004
- **Would settle it:** Stating the temperature and drive power for which ref. 12 saw no significant gain.
- **Summary:** Ref. 12 found little gain at 10 mK but about tenfold higher Qi at 800 mK.

### A-06: spacing changes only κe

**Claim (verbatim).** "This spacing controls the external coupling rate κe while leaving the intrinsic material properties unchanged." (Sec. II, p. 2)

**Internal evidence.** Table II: defect cells 700×1100, 600×1000 and 550×950 nm and frequencies 4.20, 3.35 and 3.60 GHz for the 360, 2800 and 4760 nm devices. The paper itself later assigns extra loss at 360 nm to the metal–LN interface, so intrinsic loss is not unchanged.

**Literature.** Ref. 12 reports added loss from aluminium on the defect [C-004].

**Alternatives.** Differences in κi between designs could come from frequency or geometry.

**Standard practice.** A coupling sweep used to separate losses normally keeps everything else fixed (P-6).

**Strongest reading.** The spacing is the main control of κe.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table II
- **Would settle it:** A gap sweep at fixed defect geometry and frequency.
- **Summary:** Defect size, frequency and nearby metal also differ between the three designs.

### A-07: range of κe

**Claim (verbatim).** "we tune κe over more than three orders of magnitude on chips processed with the same fabrication protocol" (Sec. II, p. 2)

**Internal evidence.** Calculation: 11 970 Hz / 25 Hz = 479 = 10^2.68. The simulated values give 10 800/110 = 98. The Te points in Fig. 1c also span 13 µs to 6.4 ms, a factor of about 480.

**Literature.** None needed.

**Alternatives.** No resonator in Fig. 1c or Fig. 11 variants 1–3 has a smaller Te ratio that would widen the range.

**Standard practice.** Recompute from the table (P-17).

**Strongest reading.** κe is tuned over a factor of about 480.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table II
- **Would settle it:** Correcting the statement to "about 2.7 orders of magnitude".
- **Summary:** 11.97 kHz / 25 Hz is 480, under three orders of magnitude.

### A-08: no membrane distortion

**Claim (verbatim).** "Characterization of the mask-to-device alignment shows no evidence of systematic membrane distortion across a 6.5 × 4.5 mm2 membrane" (Sec. III, p. 4)

**Internal evidence.** App. G: 81 markers over a 2.5 mm × 4 mm region; residuals limited by measurement uncertainty, bound ≤ 500 nm. That area is 10 of 29 mm², about a third.

**Literature.** None.

**Alternatives.** Distortion larger near the membrane edges would not be seen.

**Standard practice.** A statement should match the area surveyed.

**Strongest reading.** No distortion was resolved, to about 500 nm, over a 2.5 × 4 mm region.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: App. G
- **Would settle it:** A marker map covering the full membrane.
- **Summary:** The distortion was mapped over 2.5 × 4 mm, not the whole 6.5 × 4.5 mm membrane.

### A-09: mask reuse and annealing

**Claim (verbatim).** "The shadow-mask is reusable and the process is compatible with post-release annealing." (Sec. III, p. 3)

**Internal evidence.** No data on either point in the main text or appendices.

**Literature.** None cited.

**Alternatives.** Not applicable.

**Standard practice.** Capability statements need a demonstration.

**Strongest reading.** The process could plausibly allow both.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III
- **Would settle it:** Data on a reused mask and on an annealed, shadow-metallized device.
- **Summary:** No reuse count or annealed device is reported.

## Group A summary

- Verdicts: 2 Supported, 4 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-06
- Registry changes made in this phase: none
