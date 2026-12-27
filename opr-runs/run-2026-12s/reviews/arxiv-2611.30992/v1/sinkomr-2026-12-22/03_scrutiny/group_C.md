# Group C: Circular dichroism

### C-01: Dichroism follows the mode

**Claim (verbatim).** "The dichroism spectrum ∆α− −∆α+ peaks at the mode from 4.5 T on and follows it from 0.15 to 0.22 THz, growing from 1.9 to 4.8 cm−1" (§4.1, p. 3, Fig. 2c)

**Internal evidence.** Fig. 2c: peaks of 1.9 to 4.8 cm⁻¹ from 4.5 to 7 T that move from 0.15 to 0.22 THz; Fig. 2a shows the line in σ− only, Fig. 2b only weak structure (about ±0.2 cm⁻¹ near the line at 7 T).

**Literature.** Field-induced circular dichroism of a ∆Sz = −1 resonance is expected [C-002].

**Alternatives.** A polarimetric offset or acquisition drift would not give a resonance that disperses with field. Window birefringence or Faraday rotation is non-resonant.

**Standard practice.** Field reversal, the usual check that dichroism is odd in B (P-13), is not reported; the helicity label rests on the sign of the gyromagnetic ratio (S6.2). Both are optional for the existence of the dichroism, not for an independent measurement of its sense.

**Strongest reading.** A resonant circular dichroism tied to the magnon.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a-c
- **Summary:** The resonant dichroism disperses with field.

### C-02: Half-sum matches prediction

**Check.** The numbers agree (1.04-1.09 against 1.02-1.08), but this is not an independent test. With E± = Ex(1 ∓ iEy/Ex), (Δα− + Δα+)/2 = Δαx − (1/L) ln|1 + (Ey/Ex)²|, so the half-sum over Δαx is 1 plus a second-order term fixed by |Ey/Ex|, whatever the noise or calibration of Ex. The paper itself gives grain-locked values within 0.04 of the B values, so it cannot discriminate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2d; Eq. (S6)
- **Summary:** True as stated, but close to 1 by construction and not diagnostic.

### C-03: Half-difference excludes grain-axis precession

**Claim (verbatim).** "The half-difference, 0.98–1.13 from 5 to 7 T, matches precession about B, 1.03–1.08, and excludes precession about each grain’s axis, 0.77–0.79." (§4.2, p. 3, Fig. 2d)

**Internal evidence.** Fig. 2d: 1.13, 1.09, 0.98, 1.07, 1.11 at 5-7 T against 1.03-1.08 (about B) and 0.77-0.79 (grain axes). Recomputed line-center dark/active from half-sum and half-difference, e.g. at 5 T (1.04 − 1.13)/(1.04 + 1.13) = −0.04, agrees with p. 15.

**Literature.** The 7/4 and 1/4 weights follow from a random average of elliptical projections; recomputed ∫₀¹(1±u)²/2 du = 7/6 and 1/6 against 2/3.

**Alternatives.** Texture: needles with c in the pellet plane push the grain-locked value toward 0, further from the data, as S3 says.

**Standard practice.** The plotted error bars (about ±0.01) reflect noise only; the points scatter by about ±0.07 and the 4.5 T value is 1.41, outside both predictions (P-11). The separation of 0.2 to 0.3 between hypotheses at 5-7 T is larger than this scatter.

**Strongest reading.** At 5-7 T the half-difference agrees with precession about B within the point-to-point scatter and is inconsistent with uniform grain locking.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d; S3; S6.3
- **Summary:** The hypotheses differ by more than the scatter, although the error bars understate it.

### C-04: Active channel more than 20 times stronger

**Claim (verbatim).** "the dark channel carries between −0.04 and +0.03 of the active one, so the active channel is more than 20 times stronger" (§4.2, p. 3; abstract; §7)

**Internal evidence.** The number comes from the dark channel at one frequency: dark/active = −0.04, −0.02, +0.03, −0.00, −0.01 at 5-7 T (p. 15). The paper's own supplement fits the dark channel with the line shape of the active one and obtains −0.17 to +0.13 at single fields and −0.06 to +0.06 averaged over 5.5-7 T (−0.09 to +0.01 over 5-7 T), and states: 'we take this spread ... as the systematic uncertainty of the dark fraction' (p. 3). A ratio above 20 needs |dark/active| < 0.05, which that uncertainty does not guarantee. Negative line-center values (an emission-like dark absorption) show an offset of the same size as the 0.05 threshold. Fig. 2b shows structure of about ±0.2 cm⁻¹ near the line at 7 T (read from a 300 dpi crop), 4% of the active peak; at 4.5 T the same structure gives −0.15.

**Literature.** No outside source bears on the measured ratio. Theory gives a ratio far above 20 [see D-02], which makes the claim plausible but is not a measurement.

**Alternatives.** A residual dark-channel background (run-to-run drift, structure below the line) is the ordinary source of the spread; nothing in the paper removes it.

**Authors' best reply.** All five line-center ratios are within 0.04, and a negative dark absorption is unphysical, so only the positive side bounds it (+0.01 averaged over 5-7 T). But the positive side still reaches +0.13 at single fields and +0.06 over 5.5-7 T (7.7 and 17 times), and the negative values show offsets of the size of the 0.05 threshold.

**Standard practice.** A ratio should be quoted with its systematic uncertainty (P-2, P-8). The abstract and §7 give it without one.

**Strongest reading.** The dark channel is consistent with zero. Taking the stated spread as a magnitude, the active channel is at least about 6 times stronger at each field from 5.5 to 7 T (|dark| ≤ 0.17) and about 17 times averaged over 5.5-7 T (|dark| ≤ 0.06). The data still separate this from the grain-locked ratio of 7 in the average.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §4.1, p. 3; S6.3, pp. 15-16; Fig. 2b
- **Would settle it:** Repeated, interleaved analyzer runs (or field reversal) that reduce the dark-channel structure below ±0.02 of the active line.
- **Summary:** The stated systematic uncertainty does not secure a factor of 20.

### C-05: Precession about each grain's own axis is ruled out

**Claim (verbatim).** "which rules out precession about each grain’s own axis" (Abstract; §4.2)

**Internal evidence.** Three estimators: the half-difference (C-03), the field-averaged line-shape amplitude (at most +0.06 against 0.14 for grain axes), and the analyzer line separation (C-06).

**Literature.** A powder of isolated isotropic-g spins in Faraday geometry absorbs one handedness only [C-002]; the same field-dominated behaviour is expected here.

**Alternatives.** A mixture of grain-locked and field-locked absorption is not excluded: the paper bounds the grain-locked part at about a quarter (line center) or about 45% (averaged estimators) (p. 16). Single-field line-shape values (up to +0.13) come close to 0.14.

**Standard practice.** Random orientation is assumed; pressing preference toward c ⊥ k makes the test more stringent (P-5).

**Strongest reading.** Uniform precession about each grain's c axis is inconsistent with the data; a minority of such absorption is not excluded by them.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d; S6.3, p. 16
- **Summary:** The uniform grain-axis hypothesis is excluded by estimators that do not share one failure mode.

### C-06: Analyzer line separation

**Check.** S6.3 gives 25.9 ± 4.4, 29.7 ± 3.0 and 32.7 ± 2.8 GHz with χ² 0.6 for B and 13.4 for grain axes. The 6 T point alone is compatible with both; 7 T carries most weight. It uses the same two runs as the other estimators but a different observable.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: §4.2; S6.3
- **Summary:** The line separation favours precession about B.

## Group C summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-04, C-05
- Registry changes made in this phase: none
