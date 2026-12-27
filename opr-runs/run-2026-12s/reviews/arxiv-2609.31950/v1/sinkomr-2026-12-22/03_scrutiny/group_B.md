# Group B: ODMR observations

### B-01: ND1 jump

**Check.** Fig. 2d: successive steps of about 12 MHz except 29 MHz between 22.8 and 23.2 mT.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b-d
- **Summary:** Visible in Fig. 2d between 22.8 and 23.2 mT and in both sweep maps.

### B-02: ND and MOKE coercive fields

**Check.** 22.9 - 21.0 = 1.9 mT; sqrt(0.3^2 + 0.4^2) = 0.5 mT; ratio 3.8. The offset may be physical (location, sweep rate, laser heating, H calibration); none is discussed. No conclusion depends on the agreement.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4 (21.0 ± 0.4 mT); p. 6 (22.9 ± 0.3 mT)
- **Would settle it:** MOKE and ODMR at the same spot, sweep rate and laser power.
- **Summary:** The two quoted values differ by 1.9 mT, about 3.8 combined standard uncertainties.

### B-03: Direction of the ND1 step

**Check.** The line plots show the lower (0 to -1) resonance, which falls as |H| rises; the step is downward. The field increases. The same inversion applies to 'positive' and 'negative frequency jump' in the abstract and to 'decrease in frequency' for ND2 (p. 6). The field-change reading is unaffected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d
- **Would settle it:** Restate as an increase of Zeeman splitting or field.
- **Summary:** The plotted resonance moves down (about 2279 to 2250 MHz), not up.

### B-04: ND1 field step

**Check.** Background slope of Fig. 2d about -25 MHz/mT, or -12.5 MHz per step; extra shift at the jump 29 - 12.5 = 16.5 MHz (reading +/- 4 MHz); 16.5/25 = 0.66 +/- 0.15 mT. No uncertainty is quoted in the paper; its effect on distance is taken up in C-06.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d
- **Summary:** A direct estimate from Fig. 2d gives about 0.66 mT.

### B-05: ND2 field step is negative

**Check.** Ridge fit to the rendered maps: +35.0 and +33.4 MHz (+/-1.4). An upward step of the lower resonance is a smaller splitting. The word 'frequency' is inverted relative to the plotted branch (see B-03); 'magnetic field' is right.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a-b
- **Summary:** The lower resonance steps up by about 34 MHz in both sweeps, which means the field falls.

### B-06: No change near the centre

**Claim (verbatim).** "a negligible change near the center" (Abstract; p. 6; conclusions)

**Internal evidence.** No step is visible by eye in Fig. 3c,d. But the simulated Bz at the centre is 0.167 mT before and after with opposite sign (Fig. 4c), a change of 0.33 mT, more than half the 0.6 mT reported as a jump for ND1. ND5 is not at the centre in Fig. 2a but about 1.7 um from the left outline, where Fig. 4c implies a step of about 0.38 mT. A ridge fit of the Fig. 3c,d pixels (one centroid per 0.5 mT column; straight line in |H| plus a step; slope about 28 MHz/mT) gives -6.8 +/- 1.0 and -4.9 +/- 1.1 MHz at 22.25 mT, i.e. about +0.2 mT with the sign expected inside the strip. 22.25 mT is close to the switching field fitted for ND2 (22.0 to 22.5 mT); at 22.9 mT the steps are only -0.5 +/- 1.8 and -2.2 +/- 1.5 MHz. This is an indication from rendered figures, not a detection.

**Literature.** Ampere's law for the edge currents gives a finite positive step everywhere inside the strip [C-001].

**Alternatives.** A 0.1-0.3 mT step is 3-8 MHz, below the 14 MHz that H moves the line per 0.5 mT column, so it is easy to miss by eye.

**Standard practice.** P-2: a null result needs an upper bound.

**Strongest reading.** ND5 shows no step visible by eye; any change is well below ND2's and probably below ND1's, and may be about 0.2 mT.

**Authors' best reply.** The centre step in Fig. 4c is only about 12% of the step next to the edge, so it is negligible by comparison. But it is more than half the 0.6 mT that is reported as a clear jump for ND1, and no bound on the ND5 data is given.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c-d; Fig. 4c
- **Would settle it:** A fitted step for ND5 with uncertainty, or finer field steps around Hc.
- **Summary:** No step is visible, but no bound is given and the paper's own simulation predicts about 0.3 mT there.

### B-07: Novelty relative to FMR work

**Claim (verbatim).** "We note that such pronounced spatial variation has not been reported in previous ferromagnetic resonance studies. 26" (p. 7)

**Internal evidence.** FMR studies measure resonance spectra, not static field steps, so the comparison is between different observables.

**Literature.** Rable et al. report site-dependent FMR signals with distinct behaviour at edges and in the bulk of Permalloy features, seen with nanodiamonds [C-004].

**Alternatives.** Not applicable.

**Standard practice.** A priority statement names the observable compared.

**Strongest reading.** A sign-changing static field step has not been shown in the cited study.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004
- **Would settle it:** State which quantity is new compared with ref. 26.
- **Summary:** The one FMR study cited does report edge-versus-interior differences, though not static field steps.

### B-08: Three responses tied to position

**Claim (verbatim).** "the ND sensors resolve three distinct local responses depending on their positions relative to the strip: a positive frequency jump at the edge, an unexpected negative jump just outside the strip" (Abstract)

**Internal evidence.** Field steps of opposite sign for ND1 and ND2 are clear. In Fig. 2a both lie on the drawn outline to within a pixel (about 0.35 um), ND1 on the right edge and ND2 on the left, so 'at the edge' versus 'just outside' is inferred from the signal sign itself. ND1 is later placed 740 nm inside the strip (p. 8), about two image pixels from where it appears. One ND represents each class. 'Positive' and 'negative' refer to field, not to the plotted resonance (B-03).

**Literature.** Pick-and-place with AFM verification of nanodiamond position has been done [C-003].

**Alternatives.** The sign difference is also what two NDs on either side of an edge give, which is the authors' reading; nothing independent fixes the sides.

**Standard practice.** P-7: one ND per class. P-11: no independent positions.

**Strongest reading.** NDs near the two edges show field steps of opposite sign, and one interior ND shows a much smaller or no step.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; Figs. 2d, 3
- **Would settle it:** AFM or SEM positions of the NDs relative to the edge, and more NDs per class.
- **Summary:** Two field-step signs and one unseen step are shown, one ND each; which side of the edge ND1 and ND2 sit on is not measured.

### B-09: Sweep labels of Fig. 3

**Check.** Fig. 3a runs from -35 to 0 mT, 3b from -5 to +30 mT. Panels c and d have the same labelling issue.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 3 axes; Fig. 2 caption
- **Would settle it:** Correct the caption.
- **Summary:** Panel (a) shows negative H and (b) positive H, opposite to the labels and to Fig. 2's convention.

## Group B summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-04, B-05, B-06, B-08
- Registry changes made in this phase: none
