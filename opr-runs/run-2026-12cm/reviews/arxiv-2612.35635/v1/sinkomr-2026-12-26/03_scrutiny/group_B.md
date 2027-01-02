# Phase 3: Group B, Confocal pair structure

### B-01: Coordination number from g(r)

**Claim (verbatim).** "Across the fifteen conditions, nc = 2.1 to 3.8 (mean 3.0)." (p. 4, Fig. 3H)

**Internal evidence.** Eq. 2 with the stated shell limits gives the values in Table S1. The count agrees on average with an independent mask count. No per-condition uncertainty, cell number or stack number is given for the dense set.

**Literature.** No outside source needed.

**Alternatives.** Segmentation errors in dense stacks and the choice of shell start (0-9% effect, stated) are the main alternatives; neither changes the range much.

**Standard practice.** Cell and stack counts and an uncertainty would be expected (P-18). (P-26, P-3, P-18)

**Strongest reading.** Within the prepared dense suspensions, cells have about three first-shell neighbours.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table S1; Fig. 3H
- **Summary:** First-shell integration is standard and agrees on average with a direct contact count.

### B-02: Agreement with direct contact count

**Check.** SI S1 gives a mean ratio of 1.05 (0.89 to 1.37) and a correlation of 0.3; the text says the counts scatter. The statement is about the average. Both counts use the same segmentation masks, so they do not test segmentation errors.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SI S1
- **Summary:** Mean ratio 1.05; the per-condition spread is large and disclosed.

### B-03: Rouleaux with cross-links

**Check.** Fig. 3G has its mode at 2 for IPS 20, 40 and 80, and Fig. 3D shows stacks joined at branch points.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3D,G
- **Summary:** The rendering and the histogram mode agree with chains plus branch points.

### B-04: First peak sharpens with IPS

**Check.** Fig. 3E and Fig. 3F (peak about 62 at IPS 60, Hct 20) agree with the stated range; SI values of ln g_max 3.1 to 4.1 correspond to 22 to 60.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3E; Fig. S3C
- **Summary:** Consistent with the plotted curves and the SI values of ln g_max.

### B-05: Weak rise of n_c, no hematocrit correlation

**Check.** Refit of the fifteen values (Table S1 plus the Hct 15%, IPS 80% value read from Fig. 3H) gives n_c = 2.40 + 0.0112 IPS, r = 0.44, standard error 0.0063, as reported.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S1; Fig. 3H
- **Summary:** Recomputed slope 0.0112 per percent, r = 0.44, t = 1.8 with 13 degrees of freedom (p about 0.1).

### B-06: Dense first shell applies at band volume fraction

**Claim (verbatim).** "The first shell measured in dense networks is therefore not an artifact of crowding." (p. 4, Fig. 3I; SI S12)

**Internal evidence.** SI S12: without Percoll there is no contact peak, and at 3% with IPS 20 and 80% a first shell appears whose g(r)-weighted integral is not smaller than the dense one (80 against 81-91 um^3; 337(22) against 113 and 186 um^3). So the contact peak is not created by crowding. The integral is normalised by each sample's own density, so it is not a neighbour count. Per cell, 3% suspensions have 1.4 neighbours at IPS 80% against 3.2 to 3.9 (SI S12) and, computed here from 80 um^3, about 0.3 at IPS 20% against 2.5 to 2.8. n_c is what multiplies W_tw in the drive, so SI S12's statement that the dense values are conservative does not follow.

**Literature.** Not needed.

**Alternatives.** The dilute stacks have lower lateral sampling, motion blur and few cells (stated), which may account for part of the difference.

**Standard practice.** A matched-resolution dilute series across IPS would be needed. (P-13, P-17)

**Strongest reading.** A contact peak also forms at 3%, so it is not produced by crowding; the number of neighbours per cell is not the same as in dense samples.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI S12; Fig. 3I
- **Would settle it:** Image banded samples, or 3% suspensions at matched resolution and several IPS, and count neighbours per cell.
- **Summary:** The contact peak exists at 3%, but neighbours per cell are far fewer than in dense samples, so the dense n_c does not carry over.

### B-07: Density-matched confocal media

**Claim (verbatim).** "The stained pellet was suspended at a volume fraction of φRBC = 0.18 to 0.3 in IPS:PBS-OP mixtures with volume ratios of 25:75, 35:65, 40:60 and 50:50." (Methods p. 10)

**Internal evidence.** The same section says the fifteen conditions span "hematocrit 15 to 25% and IPS 25 to 87%", and Table S1 has IPS 60, 80 and 87. Media with at most 50% IPS cannot give these, and 0.18 to 0.3 excludes 15%.

**Literature.** Not needed.

**Alternatives.** An incomplete list of mixtures is the ordinary explanation.

**Standard practice.** Methods should list every medium used. (P-15)

**Strongest reading.** The preparation statement is incomplete or wrong; the data themselves are not shown to be affected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods p. 10-11; Table S1
- **Would settle it:** State the media composition and volume fraction for each of the fifteen conditions.
- **Summary:** The analysed set includes IPS 60, 80 and 87% and hematocrit 15%, which this list cannot produce.

## Group B summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
