# Phase 3: Group D, Zero-bias peaks and end-to-end correlation

### D-01: Zero-bias peaks in both regimes

**Claim (verbatim).** "zero-bias peaks (ZBPs) in local conductance are present both within the predicted topological range of magnetic fields and in theoretically trivial regimes, including at zero magnetic field" (Abstract)

**Internal evidence.** Gate maps at 0, 1 and 2 T show zero-bias features at many gate voltages; at 0 T, 13 % of gate points have negative zero-bias curvature at both ends (Fig. 4l), and higher fields more.

**Literature.** Trivial zero-bias peaks in flux-tuned junctions are documented [C-006].

**Alternatives.** Not needed: the claim is existence.

**Standard practice.** The zero-field and 2 T data act as trivial-regime controls (P-3).

**Strongest reading.** As claimed.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a-l
- **Summary:** Zero-bias features are visible in trivial regimes, including zero field.

### D-02: Gate dependence does not differ between regimes

**Claim (verbatim).** "we do not see a significant difference between the VG dependence of ZBPs in the expected topological or trivial regimes (Fig. 4d-e & g-h) even over a region of VG that includes the Dirac point" (p.5)

**Internal evidence.** Maps at 1 and 2 T look alike; correlated-peak fractions are 58 and 61 % (deposit). Conductance and RN extrema near VG ≈ -10 V place the Dirac point inside the range.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** Comparison is by eye plus one statistic.

**Strongest reading.** No visible difference between 1 and 2 T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d-l
- **Summary:** 1 T and 2 T maps are alike.

### D-03: Both ends have zero-bias peaks most of the time

**Claim (verbatim).** "We find that both regimes contain ZBPs on either end (see Fig. 4c,f,i,l) the majority of the time." (p.5)

**Internal evidence.** The cited Fig. 4l shows 'correlated peaks' of 13 % at 0 T and 3 % at 0.25 T (deposit: 12.6, 2.8), both trivial. In device B the fraction exceeds half from 1 to 3.5 T (51 to 65 %) and is 47 % at 4 T. In device C it never exceeds half: 6 to 12 % up to 1 T, 25 % at 2 T, 50 % at 3.5 T [C-003].

**Literature.** Not needed.

**Alternatives.** "On either end" could mean on at least one end. The share of gate points without correlated dips is then 64 % at 0 T but 46 % at 0.25 T in device B, about half. The paper's preceding text uses "a ZBP on either end" for the positive correlation expected of Majorana modes, and the cited panels count correlated peaks, so the both-ends reading is taken.

**Standard practice.** State the fields to which it applies.

**Strongest reading.** In device B at 1 to 3.5 T, both ends show negative zero-bias curvature at about half or more of gate voltages; device C does not exceed half.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4l, Fig. S3l; C-003
- **Would settle it:** Restate with field range and device.
- **Summary:** The zeroth lobe, a trivial regime, has 3 to 13 %, not a majority.

### D-04: Third-derivative test quantifies end-to-end ZBP correlation

**Claim (verbatim).** "To quantify this, we evaluated the end-to-end correlation using the relative signs of the third derivative of the current at zero bias" (p.5; Figs. 4, S3)

**Internal evidence.** The statistic counts gate voltages where d²G/dV² is negative at both ends. That is negative curvature, not an identified peak, with no amplitude threshold, smoothing window or chance level given. Recomputed from the deposited maps with a quadratic fit within ±20 µV [C-003]: fraction both negative vs product of the two single-end fractions (independent ends) is B: 0.13/0.15, 0.63/0.62, 0.59/0.59 (0, 1, 2 T); C: 0.06/0.09, 0.36/0.39, 0.42/0.44 (0, 2.5, 4 T). Correlation coefficients are -0.14 to +0.05. The fractions of Fig. 4l are reproduced to within about 6 points.

**Literature.** No benchmark source; basic probability (P-11).

**Alternatives.** A large 'correlated peaks' fraction follows from each end alone often having negative curvature.

**Standard practice.** Report the chance level or a correlation coefficient, the fit window, and allow for neighbouring gate points being correlated.

**Strongest reading.** The sign statistic can show correlation only as an excess over chance; the deposited maps show none. The paper's reading that the ends show no positive correlation (p.5) therefore stands, with the baseline added.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c,f,i,l; C-003
- **Would settle it:** The same plots with the independent-ends expectation and a peak-finding criterion.
- **Summary:** Coincidence counts equal chance; the missing baseline needs adding, and the paper's no-correlation reading stands.

### D-05: No difference in correlations between higher lobes

**Claim (verbatim).** "end-to-end correlations of zero-bias peaks yield similar results within both the predicted topological and trivial regimes within the higher lobes" (p.5-6)

**Internal evidence.** Device B: 46 to 65 % correlated peaks from 0.6 to 4 T with no alternation. Device C varies more (25 to 50 % between 1.2 and 4 T) without alternation. Recomputation at the fields with deposited maps (B: 1, 2 T; C: 2.5, 4 T) shows coincidences equal to chance [C-003].

**Literature.** Not needed.

**Alternatives.** None: no excess correlation at any field recomputed.

**Standard practice.** Number of gate points (500 per map in the deposit) is not stated; neighbouring points are correlated.

**Strongest reading.** As claimed.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 4l, S3l; C-003
- **Summary:** Higher lobes show no alternation, and no excess over chance at the fields recomputed.

### D-06: Lack of correlation between local and global signatures

**Claim (verbatim).** "Ultimately, the lack of correlation between local ZBP signatures and global signatures emphasises that conclusively identifying Majorana bound states (MBSs) will necessitate a combined approach" (Abstract)

**Internal evidence.** Beyond the first transition no alternation follows the global lobes. At the first transition the single-end and coincident fractions change sharply (B: 3 % at 0.25 T to 46 % at 0.6 T; C: 12 % at 1 T to 39 % at 1.2 T), which SM S1.E calls a strong increase. So local statistics do respond to the first global transition.

**Literature.** Not needed.

**Alternatives.** The step may come from gap softening or field-induced subgap states, not topology.

**Standard practice.** The scope is stated in the body: "within the higher lobes" (p.5), and SM S1.E reports the increase at the first transition.

**Strongest reading.** As claimed, read with the body: zero-bias features do not mark out the topological windows, since they are present at 0 T and 2 T and do not alternate lobe by lobe. The single step at the first transition is a caveat the paper itself reports, and the conclusion that a combined approach is needed does not depend on it.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4l, Fig. S3l, SM S1.E; C-003
- **Summary:** Zero-bias features occur in trivial and topological windows alike; the step at the first transition is stated in SM S1.E.

### D-07: Disorder origin of some zero-bias peaks

**Claim (verbatim).** "The fact this occurs even in theoretically trivial regions suggests that at least some of these ZBPs are driven by disorder effects, rather than a potential topological superconducting phase." (p.5)

**Internal evidence.** Zero-bias features at 0 T, where the model has no topological phase.

**Literature.** Quantum-dot Andreev levels give trivial zero-bias peaks [C-006].

**Alternatives.** Dot states, weak antilocalisation-like features, high transparency (A-05).

**Standard practice.** Hedged appropriately.

**Strongest reading.** Some zero-bias features are non-topological.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a-c; C-006
- **Summary:** Zero-field features cannot be the predicted end modes.

### D-08: Strong increase of correlated peaks on entering topological regime (device C)

**Claim (verbatim).** "we observe a strong increase of correlated zero-bias conductance peaks upon entering the first expected topological regime, but the number does not drop noticeably when reentering the expected trivial regime" (SM S1.E)

**Internal evidence.** S3l: 12 % at 1.0 T, 39 % at 1.2 T, 46 % at 1.4 T, but 25 % at 2 T and 33 % at 2.5 T inside the same window; 46 % at 4 T. The increase is in coincidences. At 0 and 2.5 T, where maps are deposited, these equal chance (D-04); no maps are deposited for the 1.0 to 1.2 T step itself.

**Literature.** Not needed.

**Alternatives.** Independent rise in each end's fraction.

**Standard practice.** Give the chance level.

**Strongest reading.** The count rises at entry and stays comparable at 4 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S3l; C-003
- **Would settle it:** Single-end fractions beside the coincidence fraction.
- **Summary:** The count rises unevenly (25 % at 2 T), and the maps available show no correlation beyond chance.

### D-09: Units of the zero-bias curvature

**Claim (verbatim).** "End-to-end correlation analysis using the product of the the third derivative at zero bias." (Fig. 4 and S3 captions)

**Internal evidence.** Axes read ×10⁻³ e²/(hV²). Features about 0.05 e²/h high and tens of µV wide give curvature near 10⁸ e²/(hV²); the deposited maps give medians of 10⁷ to 10⁸ [C-003]. The plotted numbers fit e²/(h µV²) before smoothing differences. The axes show second derivatives of G, matching the third derivative of I.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** Label units correctly.

**Strongest reading.** Signs, which the analysis uses, are unaffected.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; C-003
- **Would settle it:** The derivative code.
- **Summary:** Description is right; the axis unit is off by many orders.

## Group D summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: splits or merges, or none: none
