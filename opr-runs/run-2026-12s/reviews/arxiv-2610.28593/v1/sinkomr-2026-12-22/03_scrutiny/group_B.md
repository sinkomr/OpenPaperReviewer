# Phase 3: Group B, Tier 1 (data-only)

### B-01: Steepest-rise fails at low counts

**Check.** Fig. 5b is visibly noisy outside the device and Fig. 5a shows the steepest point after the main rise on the TE line.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5a,b
- **Summary:** Map and profile show the instability.

### B-02: Half-rise gives a stable map

**Claim (verbatim).** "It places the interface at scans 215, 116, 130 and 53 (medians over each region) in the device, TE line, BE line and field, with interquartile ranges over the bins of a region of only 3–8 scans (17 scans in the field), and gives a clean map" (VI-A, p.21, Fig. 5c, S3)

**Internal evidence.** Fig. 5c and S3a show a clean map for 4x4x2, σ=2 and similar maps for stronger kernels. Fig. S3b interfaces (216, 115, 128, 49) agree within 4 scans.

**Literature.** None needed.

**Alternatives.** Stability does not show accuracy: on a broad, two-step 30Si+ rise the midpoint is a convention. That is taken up in E-02.

**Standard practice.** P-7 is met for binning and smoothing, not for the criterion itself.

**Strongest reading.** The half-rise criterion gives a reproducible, low-scatter map.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5c, S3
- **Summary:** Map is stable across the shown kernels.

### B-03: Tier 1a restores topography in sign and size

**Check.** Recomputed: 140 nm / 215 = 0.651 nm per scan; shifts 100, 85 and 162 scans give 65, 55 and 105 nm. The steps come from SIMS shifts, with one global scale, and agree with AFM within 14 nm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: VI-B
- **Summary:** Numbers recompute and agree as stated.

### B-04: Tier 1a+ steps support stack heights

**Claim (verbatim).** "The agreement of the initial steps supports the relative stack heights, but does not independently determine the thickness of each constituent layer" (VI-C, p.23)

**Internal evidence.** The Tier 1a+ steps of 50, 60 and 110 nm equal the differences of the nominal stacks (140-90, 140-80, 140-30). Their agreement with AFM (51, 56, 103 nm) therefore checks the assumed stack heights against an independent measurement, which is what the sentence says. It does not test the correction, and the sentence does not claim that. Section IX states that Tier 1a+ imposes these relationships. Table 2 still prints 50 and 0 for Tier 1a+ where its caption reserves "—" for imposed values.

**Literature.** None needed.

**Alternatives.** None.

**Standard practice.** P-8: inputs should be marked as such; a note, not a reason to lower the verdict.

**Strongest reading.** The claim as written: nominal stack heights agree with AFM steps within 7 nm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: VI-C, IX, Fig. 3, Table 2
- **Summary:** AFM agrees with the nominal stack differences within 7 nm; this checks the inputs, not the correction.

### B-05: Field error of 136 nm from an unconstrained rate

**Claim (verbatim).** "In the field the 30 nm film is followed by the substrate, which sputters about twice as fast, so the field surface ends up 136 nm too high at the end of the profile." (VI-C, p.23)

**Internal evidence.** Below the last interface the film rate is used: 30 nm over 49–53 scans, 0.57–0.61 nm per cycle, so the Tier 1a+ field surface ends near -138 to -149 nm. Inside the AFM image the field corners end at about -241 nm (Fig. S7b; sputtered depth about 242 nm, Fig. S7c; colour-scale readings, ±5 nm). The error is then about 90–105 nm, not 136 nm. The same corner heights give a field RMS of roughly 50 nm over the intermediate stages, consistent with Table 2 (46 and 58 nm). Against the field heights of Fig. 6e (-183 nm at the end) the error would be only 35–45 nm; the two differ by about 58 nm, more than the trench of Fig. S2 (at most about 14 nm).

**Literature.** None needed.

**Alternatives.** 136 nm may rest on a column subset or convention not described; the code could not be opened.

**Standard practice.** P-11: derived values should follow from the stated equations and figures.

**Strongest reading.** Tier 1 cannot know the substrate rate below the film, and here its field surface ends up of order 100 nm too high against the AFM image corners.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: VI-C Eqs. 4-5; Fig. S3b; Fig. S7b,c; Fig. 6e; IX
- **Would settle it:** Report the field rate and surface heights behind the 136 nm, and explain the Fig. 6e versus image-corner field heights.
- **Summary:** A large field error follows; the 136 nm value is not reproduced from the figures (about 90–105 nm).

### B-06: Data-only restores relative topography

**Claim (verbatim).** "The data-only correction requires no additional instrumentation and restores relative topography" (Abstract)

**Internal evidence.** Tier 1a steps are within 14 nm of AFM (B-03); line RMS against intermediate AFM falls from 51–56 to 16–17 nm. In the field the residual is 46–58 nm (the field corners, see B-05). A nominal total thickness is needed for the nm scale.

**Literature.** Data-only z-correction of ToF-SIMS has precedent [C-003].

**Alternatives.** The restoration could reflect the flat substrate assumption alone; it does, by design, and the substrate is flat for this wafer sample.

**Standard practice.** The abstract sentence is read with VI-B, which states that the restoration is approximate.

**Strongest reading.** Relative surface height is restored in sign and to roughly 15 nm between the device and the electrode lines, given a flat substrate and a nominal total thickness.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: VI-B, Table 2
- **Summary:** Restored in sign and approximate size; VI-B says so.

### B-07: Data-only depth unconstrained below last interface

**Check.** This follows from Eqs. 4-5: rates are thickness over scan interval, and no rate exists below the last interface. The device bottom Pt (0.86 nm per cycle assumed, 0.58 from AFM) shows the dependence.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: VI-C
- **Summary:** Follows from the equations and is illustrated by the data.

## Group B summary

- Verdicts: 6 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03, B-05
- Registry changes made in this phase: none
