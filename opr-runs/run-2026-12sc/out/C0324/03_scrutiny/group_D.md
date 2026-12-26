# Group D: Vortex imaging

### D-01: Triangulations from extracted positions

**Claim (verbatim).** "the Delaunay triangulation obtained from the extracted vortex positions" (Fig. 3 caption)

**Internal evidence.** The main text gives no extraction algorithm, threshold or error estimate; it lists "vortex-coordinate extraction" among the contents of the Supporting Information (p. 9), which was not available. In Fig. 3a the 50 and 80 Oe images have horizontal streaks and features that merge; the text says identification becomes "increasingly difficult". Dot counts are compatible with H/Φ0 (counted dots in Fig. 5a,b at 80 Oe: about 710 and 770, hull areas 192 and 197 µm², i.e. about 77 and 81 Oe), so the number is right; the individual positions are not thereby validated.

**Literature.** Not applicable.

**Alternatives.** Peak-finding on noise would return the right density if constrained by it, while randomizing local geometry.

**Standard practice.** State the algorithm (possibly done in the Supporting Information), show positions overlaid on raw images, estimate false and missed detections (P-7, P-12, P-18).

**Strongest reading.** Positions at 10–30 Oe are plausibly reliable; those of the 5 mTorr film at 50–80 Oe are unverified.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; p. 5; p. 9
- **Would settle it:** Raw images with overlaid positions and repeat scans of one area to measure reproducibility.
- **Summary:** Extraction is described in unsupplied material; accuracy for the noisy 5 mTorr images is doubtful from Fig. 3a.

### D-02: Cluster-like against uniform vortex configurations

**Claim (verbatim).** "Cryogenic magnetic force microscopy reveals a spatially heterogeneous, cluster-like vortex configuration in the 5 mTorr film, whereas the 7 mTorr film hosts a more uniform distribution" (Abstract)

**Internal evidence.** At 10 Oe, where both films are clearly resolved, the 5 mTorr image does show pairs, chains and voids, and dcenter is smaller (about 1.09 against 1.25 µm). At 10–20 Oe, however, the sixfold fraction and ⟨|ψ6|⟩ are equal in the two films (Fig. 4f,i). The differences in those quantities appear at 30–80 Oe, where the 5 mTorr images degrade.

A test with positions digitized from Fig. 5b (7 mTorr, 80 Oe). Displacing every position by a Gaussian error of 0.10–0.15 µm (a quarter to a third of the nearest-neighbour spacing) takes the sixfold fraction from 0.51 to 0.43–0.36 and the interaction-energy spread from 0.49 to 0.95–1.4 ε0. Replacing 10 % of the positions with random ones, kept at least 0.30 µm from any other (about the smallest spacing in the data), gives 0.45 and 1.1 ε0; 20 % gives 0.44 and 1.35 ε0. The digitized 5 mTorr values are 0.45 and 1.56 ε0 (⟨|ψ6|⟩ 0.40 against 0.43 for 7 mTorr, also reached). So errors of this size could account for the sixfold and ψ6 differences and much of the wider energy spread. Random errors would not produce the smooth large-scale variation seen in Fig. 5c, unless detection quality varies across the image.

**Literature.** Grain boundaries can pin vortices and shape their arrangement [C-008].

**Alternatives.** (i) Detection errors from a noisier scan. (ii) Tip-induced vortex motion, suggested by the streaks. (iii) Real pinning differences from any source, including composition. (iv) One field of view per field and film. The paper excludes none.

**Standard practice.** Matched signal-to-noise, several areas, scan-reversal or repeat scans (P-13, P-18).

**Strongest reading.** At low field the 5 mTorr film's vortices are more clumped than the 7 mTorr film's, in one field of view each.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4f,i, 5b
- **Would settle it:** Several areas per film with matched noise, and repeat scans at 50–80 Oe.
- **Summary:** Low-field clumping is visible; much of the higher-field contrast could arise from position errors.

### D-03: Larger dcenter at 7 mTorr

**Check.** Fig. 4e shows larger dcenter for 7 mTorr at each common field. The stated reading is hedged and confined to the field of view.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The plotted values support the hedged statement.

### D-04: Higher 60° fraction

**Check.** The inset of Fig. 4d gives 17.4–18.6 % against 17.7–20.6 %; at 30 Oe the 5 mTorr value is higher. The "60° fraction" comes from a three-Gaussian decomposition with fixed centres whose definition and uncertainty are not given. A difference of 1–3 points is weak evidence of ordering.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c,d
- **Would settle it:** Fit uncertainties, or the raw fraction of angles in a window about 60°.
- **Summary:** A small, model-dependent difference that reverses at one field.

### D-05: Sixfold fraction 40 % against 50 %

**Check.** Fig. 4f: 5 mTorr 38–45 %; 7 mTorr 38, 43, 52, 45, 48 % at 10–80 Oe and 46–50 % above. The films are equal at 10 and 20 Oe, and most of the 7 mTorr values lie within a few points of 50 %, so the sentence reports the plotted numbers. Whether the difference reflects the films is judged under D-02 and D-08. For scale, random (Poisson) points give about 29 %.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The stated fractions match Fig. 4f; the films differ only from 30 Oe upward.

### D-06: Sharper first g(r) feature

**Check.** Fig. 4g: first peak 1.30 against 1.03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The plotted peak is higher for 7 mTorr.

### D-07: Higher mean ψ6

**Check.** Fig. 4i: equal at 10–20 Oe, higher for 7 mTorr at 30–80 Oe (3 of 5 common fields), which is "modestly higher at most fields". The bars are the spread within an image, not uncertainties of the mean.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The literal statement matches the figure.

### D-08: More ordered configuration after improving connectivity

**Claim (verbatim).** "consistently support a more homogeneous and locally ordered vortex configuration after improving the GB connectivity." (p. 6)

**Internal evidence.** The metrics share one set of extracted positions, so their agreement is not independent support. See D-02 and D-05. "After improving" presumes A-01.

**Literature.** Not applicable.

**Alternatives.** As D-02.

**Standard practice.** As D-02 (P-9, P-18).

**Strongest reading.** The extracted 7 mTorr positions are more ordered than the extracted 5 mTorr positions.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4
- **Would settle it:** As D-02.
- **Summary:** All metrics inherit one position set of unshown accuracy, and the cause is not isolated.

## Group D summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-08
- Registry changes made in this phase: none
