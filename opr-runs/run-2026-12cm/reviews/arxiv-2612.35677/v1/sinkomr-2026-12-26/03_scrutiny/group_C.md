# Group C: Super-resolution data and procedure

The deposited patches, SuperRes outputs and per-image metrics [C-009] were downloaded and analysed in this run. Procedure in `05_methods.md`, Topic 3.

### C-01: registration-score filter

**Claim (verbatim).** "…only pairs with s(i) ≥ 0.70 are retained, which results in n = 17074 pairs." (Sec. 4.6.3)

**Internal evidence.** The deposited file names carry each pair's score. The counts are 15476, 799 and 799, total 17074, but 2489 training, 102 validation and 56 test pairs score below 0.70; the minimum is 0.50 [C-009]. So 2647 of 17074 pairs (15.5 %) break the stated rule. The paper's own text agrees with the data and not with Sec. 4.6.3: "0.50 < registration score < 0.97" (Sec. 2.3.1), and Figs. 6, 9, S9 and S10 show scores of 0.624 to 0.699.

**Literature.** Not needed.

**Alternatives.** A different filter on an unrounded or first-step score could explain it; no such score is described.

**Standard practice.** The exclusion rule applied to the reported set (P-9, P-12).

**Effect.** All 56 low-score test pairs and 97 % of the 102 low-score validation pairs improve in IoU. With the stated filter applied to the deposited metrics, the mean IoU gain is +0.021 (70.8 % improved) on test and −0.001 (42.6 % improved) on validation, against +0.027 and +0.010 for the full sets [C-009].

**Strongest reading.** n = 17074 pairs with scores from 0.50 were used, as Sec. 2.3.1 says. The reported results are those of these pairs, so correcting Sec. 4.6.3 leaves the conclusions standing; the test gain stays positive under the stricter rule.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2.3.1; Figs. 6, S9; C-009
- **Would settle it:** The threshold actually applied, or results retrained and re-evaluated with the 0.70 rule.
- **Summary:** About 15 percent of pairs score below the stated cut, and they carry much of the IoU gain.

### C-02: spatially separated evaluation sets

**Claim (verbatim).** "Since patches from neighboring sections of the specimen are similar, a random partition would yield validation and test data that are highly correlated with the training data. Therefore, the partition is based on the positions of the patches within the specimen." (Sec. 4.7.1)

**Internal evidence.** Patches are assigned by their centre to a corner cuboid; no buffer is mentioned, and a 64-voxel patch is about 1 µm wide in an ET field of 4.9 µm. For each held-out ET patch with 20–80 % foreground, the central quarter was searched by normalised cross-correlation in all 15476 training ET patches [C-009]. A match above 0.99 exists for 29 % of 378 validation and 23 % of 342 test patches; above 0.95 for 70 % and 39 %. Mirrored or transposed templates, a null control, give 0 % above 0.975 and 0.8 % and 10 % above 0.95. The figure in the synthesis shows two matches.

**Literature.** Non-independent train and test samples are a recognised form of leakage [C-003].

**Alternatives.** Smooth, mostly empty patches can correlate by chance; the foreground filter and the null control address this. Grouping the tested patches by match strength (above 0.99 against 0.95 or less) shows no consistent effect: mean IoU gain 0.071 against 0.046 on test, 0.022 against 0.041 on validation. The groups also differ in content, so this does not measure the effect of the overlap.

**Standard practice.** A buffer of at least one patch width between training patches and the held-out block, over all three slice orientations (P-17).

**Strongest reading.** Patch centres are separated by position, which is better than a random split; the image content is not disjoint.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 4.7.1; C-009; C-003
- **Would settle it:** Retraining with all training patches that intersect the held-out cuboid removed.
- **Summary:** Many held-out patches reappear, shifted, inside training patches.

### C-03: checkpoint choice

**Claim (verbatim).** "For illustration, we chose a single GAN checkpoint – the 75-epoch model – that achieved the highest validation IoU (Figure 7)." (Sec. 2.3.2)

**Internal evidence.** Fig. 7 shows epoch 15 above epoch 75 (about 0.716 versus 0.714). Epoch 75 is highest only among every fifth epoch from 60 (Sec. 4.7.4). Sec. 2.3.2 gives the floor as 40 instead; epoch 75 is highest under either floor. The threshold of 21 maximises validation IoU at epoch 75 (0.7144, recomputed [C-009]). Test IoU spread was said to have motivated IoU as the criterion (Sec. 2.3.3; P-18), a mild use of the test set.

**Literature.** Selecting on a noisy validation score can over-fit [C-011]; the paper says so (Sec. 4.7.4).

**Alternatives.** Not applicable.

**Standard practice.** One stated selection rule, fixed before test results are seen.

**Strongest reading.** Epoch 75 has the highest validation IoU among the candidates the authors allowed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7; Secs. 2.3.2, 4.7.4
- **Would settle it:** A statement of the single candidate rule.
- **Summary:** Highest only within a restricted candidate set, stated inconsistently.

## Group C summary

- Verdicts: 0 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: none
