# Scrutiny, group B: Inter-chip spacing and tilt

### B-01: Spacerless single-step bonding

**Check.** The violins of Fig. 2d show the spread, and a uniform 248 µrad tilt over 8 mm gives θL/√12 ≈ 0.57 µm rms, close to 511 nm. Two samples.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d
- **Summary:** Consistent with the violins and with the fitted tilts.

### B-02: Spacers set a minimum spacing

**Check.** Fig. 2d: group (b) minima are about 10.05 and 10.1 µm; group (a) reaches about 8.4-8.9 µm. The minima lie slightly below the 10.28 µm spacer height, see B-13. Two samples per group.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d
- **Summary:** Both spacer samples stay above 10 µm, unlike the spacerless ones.

### B-03: Tilt with spacers, single step

**Claim (verbatim).** "This is reflected in an rms spatial standard deviation of 418 nm and a polar tilt angle of θb = (209 ± 84) µrad, comparable to those of samples bonded without spacers." (Sec. III, Fig. 2e; Sec. VI)

**Internal evidence.** Fig. 2e gives θ ≈ 121 and 284 µrad: mean 203, population standard deviation 82 (printed 209 ± 84). The sample standard deviation is 115. The meaning of ± is not stated.

**Literature.** Norris 2024 reports (76 ± 35) µrad for single-step bonding with SU-8 spacers [C-002], at a higher force and a different layout.

**Alternatives.** Two samples cannot separate a spacer effect from run-to-run scatter.

**Standard practice.** State n and the statistic; use the n-1 form for a small sample.

**Strongest reading.** Two spacer samples had tilts of roughly 120 and 280 µrad, in the same range as the two spacerless ones.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2e
- **Would settle it:** Per-sample tilts in a table, and more single-step samples.
- **Summary:** The mean reproduces, but ±84 is the divide-by-n spread of two samples.

### B-04: Tilt direction attributed to the bonder

**Claim (verbatim).** "This indicates the presence of a systematic, process-induced tilt offset, which, given its high reproducibility, we attribute to the flip-chip bonder." (Sec. III)

**Internal evidence.** Four single-step samples have φ between about 1.33 and 2.00 rad (read from Fig. 2e), which is a clear clustering.

**Alternatives.** A cause tied to the chips (bump layout, spacer placement, chip holder) would give the same clustering, because the initial chip orientation was kept identical.

**Standard practice.** Bond single-step with the chips rotated by 180° in the tool and see whether the tilt direction in the chip frame reverses.

**Strongest reading.** Single-step bonds made the same way tilt in a similar direction.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e
- **Would settle it:** A single-step bond at a rotated initial orientation.
- **Summary:** A shared direction is seen; that the bonder causes it is not tested.

### B-05: Spacerless tilt agrees with literature

**Check.** Kosen reports (126 ± 76) µrad [C-001] (largest corner-to-corner angle, 17 modules) and Norris (269 ± 151) µrad [C-002] (plane fit, 4 devices), against (248 ± 118) here. The definitions differ.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; C-002
- **Summary:** Both sources report spacerless tilts of the same order.

### B-06: Tilt after multi-angle bonding

**Claim (verbatim).** "Combined with a multi-angle compression procedure that suppresses systematic tilt, this approach reduces the average post-bonding tilt to (20 ± 12) µrad." (Abstract; Sec. III; Sec. VI)

**Internal evidence.** Fig. 2e gives θ ≈ 40, 18, 10, 13 µrad: mean 20, population standard deviation 12, as printed. All are far below the single-step values (121-357 µrad).

**Literature.** No outside value is needed.

**Alternatives.** A biased reconstruction could hide tilt, but the same method returns large tilts for groups (a) and (b).

**Standard practice.** The noise floor of the fitted angle is not given. With the stated <100 nm per SEM point and nine points over 8 mm, one edge fit has a slope uncertainty of order 13 µrad (100 nm / √60 mm²), so 20 µrad is near the floor and is best read as "a few tens of µrad or less". This is the reviewer's estimate, assuming independent point errors.

**Strongest reading.** With this reconstruction, four multi-angle assemblies have tilts of about 40 µrad or less.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e
- **Summary:** All four multi-angle samples lie at or below about 40 µrad.

### B-07: Factor of reduction

**Claim (verbatim).** "By averaging the system-induced deformation over four orientations, the polar tilt is reduced by more than an order of magnitude to θc = (20 ± 12) µrad." (Sec. III)

**Internal evidence.** 209/20 = 10.4 against group (b) and 248/20 = 12 against group (a). With standard errors from 2 and 4 samples, the ratio to group (b) is about 10 ± 5 (reviewer's propagation).

**Alternatives.** Small-sample scatter.

**Standard practice.** Quote the factor with its uncertainty or as "about ten".

**Strongest reading.** Every multi-angle sample has a tilt at least three times smaller than every single-step sample.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2e
- **Would settle it:** More samples in groups (a) and (b).
- **Summary:** The reduction is large; a factor above ten is not resolved.

### B-08: Systematic tilt largely eliminated

**Claim (verbatim).** "The multi-angle bonding procedure largely eliminates this systematic contribution." (Sec. III; Abstract)

**Internal evidence.** Vector means of the Fig. 2e points (reviewer): about 240 (a), 200 (b) and 8 µrad (c). The common component is suppressed by more than twentyfold.

**Literature.** None needed.

**Alternatives.** Chance cancellation with four samples is unlikely, since each individual magnitude is also small.

**Standard practice.** Adequate for the size of the effect.

**Strongest reading.** The procedure as a whole removes the tilt common to single-step bonds. Which part of it does so is B-09.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e
- **Summary:** The common tilt vector drops from about 220 to under 10 µrad.

### B-09: Mechanism: averaging over orientations

**Claim (verbatim).** "By averaging the system-induced deformation over four orientations, the polar tilt is reduced" (Sec. III)

**Internal evidence.** Group (c) differs from group (b) in two ways: three extra compressions, and rotation between them. No group repeats compression without rotation, and none rotates without spacers.

**Literature.** The paper cites no prior test of the mechanism.

**Alternatives.** (1) Repeated 16 N compressions alone press under-compressed regions further until the spacers stop them. (2) Each rotation puts a different side under the higher load, so the sides are seated on the hard stops one after another; this needs rotation and spacers but is not averaging. Indium deforms plastically, so successive tilts do not simply add and average; without hard stops the last compression would be expected to leave much of the tool tilt. The authors could reply that a repeat at the same orientation would reproduce the same tool tilt; but the paper also names particles and surface imperfections as causes of under-compression (Sec. III) and tests no repeat.

**Standard practice.** A control with four compressions at fixed orientation (P-4).

**Strongest reading.** A four-step rotated sequence with spacers gives low tilt.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III, no same-orientation four-compression group
- **Would settle it:** Four compressions without rotation on the same chips; and the rotated sequence without spacers.
- **Summary:** Rotation and repeated compression change together, so averaging is not isolated.

### B-10: No preferred direction after multi-angle bonding

**Check.** The four azimuths are spread (resultant length about 0.04, reviewer). A linear mean and standard deviation of angles depend on where the circle is cut, so the printed centre and width have no meaning; circular statistics would.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e
- **Summary:** The four directions are spread around the circle.

### B-11: Spacing uniformity

**Claim (verbatim).** "lowers the rms inter-chip spacing non-uniformity from 418 nm to 64 nm." (Sec. VI; Sec. III)

**Internal evidence.** Fig. 2d shows the four multi-angle violins much narrower than the others. A 20 µrad tilt over 8 mm gives 46 nm rms, so 64 nm with some bow is consistent. Absolute spacing also rests on the SEM scale and on subtracting two nominal 150 nm Nb films; neither uncertainty is given, but the rms is insensitive to both offsets.

**Literature.** None needed.

**Alternatives.** A smooth quadratic fit removes local roughness, so 64 nm is the rms of the fitted surface.

**Standard practice.** Per-sample values would help.

**Strongest reading.** The reconstructed spacing of the multi-angle samples varies by about 64 nm rms.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, App. B
- **Summary:** Consistent with the violins and the fitted tilts.

### B-12: Larger chips

**Claim (verbatim).** "This parallelism is preserved at processor-relevant chip dimensions of 14.3 × 14.3 mm2, where we measure a residual tilt of (23 ± 8) µrad." (Sec. VI; Sec. III)

**Internal evidence.** A 23 µrad tilt over 14.3 mm gives 95 nm rms, below the quoted total of 158 nm, so bow or other curvature contributes of order 125 nm. No map, per-sample value or description of how equal-size chips (with no exposed ledge) were profiled is given. The non-uniformity is 2.5 times that of the small chips, so "preserved" holds for tilt, not for rms spacing.

**Literature.** None needed.

**Alternatives.** No single-step control exists at this size.

**Standard practice.** Show the maps and per-sample tilts.

**Strongest reading.** Four 14.3 mm assemblies are reported with tilts near 23 µrad and 158 nm rms spacing variation.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Sec. III
- **Summary:** Reported values are self-consistent, though no data are shown.

### B-13: Target spacing recovered from spacer height

**Claim (verbatim).** "Using an approximate Young's modulus of 4 GPa for SU-8 spacers of initial thickness h0 = 10.28 µm, this stress corresponds to a compression of approximately 228 nm, in agreement with the measured reduction in spacing [35]." (App. C)

**Internal evidence.** 16 N / 0.18 mm² = 89 MPa; 89/4000 × 10.28 µm = 228 nm; 10.28 − 10.04 = 240 nm. The arithmetic agrees. But Eq. (A5) is linear elasticity: the strain disappears when the force is removed, and the spacing is measured afterwards. The estimate also puts the whole 16 N on the spacers and none on the indium.

**Literature.** Xu et al. give 4.1 GPa for a micropillar and describe SU-8 as viscoelastic [C-005]; the abstract opened does not report a permanent set.

**Alternatives.** Permanent creep of SU-8; a wafer-average spacer height that differs on these chips (±0.07 µm); SEM scale or Nb-thickness offsets in the spacing.

**Standard practice.** Measure spacer height on the bonded chips after separation, or before bonding on the same die.

**Strongest reading.** An elastic estimate of the right size exists; it does not explain a reduction that remains after unloading.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: App. C, Eq. (A5); C-005
- **Would settle it:** Spacer profilometry on the same die before bonding and after debonding.
- **Summary:** The estimate is elastic strain under load, which recovers on unloading.

## Group B summary

- Verdicts: 8 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-06, B-12
- Registry changes made in this phase: none
