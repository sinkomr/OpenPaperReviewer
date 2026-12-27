# Group D: Domain-wall velocity observations

### D-01: Opposite trends of the two walls with Cu thickness

**Check.** Fig. 6b at μ0Hx = 100 mT (readings with a factor of about 1.3 uncertainty): fast wall 0.05, 0.08, 0.2 m/s and slow wall 4e-4, 9e-5, 4e-6 m/s for Cu(2), Cu(4), Cu(7). The slow wall slows although its drive field rises (14, 15, 21 mT), which is robust. The fast wall speeds up partly because the drive is also larger (+50%); the paper chose the drive so that the velocities at Hx = 0 are equal (about 2e-3 m/s for all three), so the comparison is of the effect of Hx at equal zero-IP-field velocity, not of mobility at a fixed field. The paper states that the fields differ, so this is a stated feature of the design.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 6b shows the opposite trends; the fast-wall rise is not separable from the larger drive field.

### D-02: Creep regime in every sample

**Claim (verbatim).** "The driving OOP field was selected separately for each sample so that the measured velocity ranges were approximately comparable, while DW motion remained in the creep regime in every sample" (p. 13)

**Internal evidence.** SI: depinning fields 27, 30, 32 mT (Fig. S1, read 27.5, 30.5, 32); drive fields 14, 15, 21 mT give Hz/Hd = 0.52, 0.50, 0.66, below threshold. At Hx = 0 the velocity is about 2e-3 m/s, far below the depinning velocity of about 4 to 6 m/s (Fig. S1, end of the creep fits at Hd). With Hx = 100 mT the fast wall reaches 0.05 to 0.2 m/s, still far below v(Hd). Hd was fitted at Hx = 0; [27] (C-002) shows Hd and the pinning parameters change with Hx, and the paper does not refit them at 100 mT, but a change of tens of percent in Hd would not move 0.2 m/s toward the threshold regime. The lowest field plotted in Fig. S1 is 18 to 21 mT, so the creep-law fit does not cover the drive fields of Cu(2) and Cu(4) (Q-15).

**Literature.** [29] (C-001, full text): the creep and depinning fit and the meaning of Hd are as used; the creep regime is H < Hd.

**Alternatives.** That some velocities lie closer to the depinning regime under Hx is not excluded in detail.

**Standard practice.** v(Hz) over the drive range at fixed Hx, shown as ln v against Hz^-1/4 (P-26).

**Strongest reading.** At Hx = 0 and at the Hx used for the asymmetry all velocities are well below the depinning velocity, consistent with creep.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S1, p. 24; Sec. 2.3, p. 13; C-001
- **Summary:** Hz/Hd of 0.5 to 0.66 and velocities far below v(Hd) place all samples in creep.

### D-03: Shape of v(Hx) for the two walls

**Check.** Fig. 6b: the ↑↓ velocity rises with positive Hx for all three samples with a slope change near 40 to 60 mT; the ↓↑ velocity falls, becomes flat, and rises again at larger Hx (clearly for Cu(2) and Cu(4), weakly for Cu(7)). The flat minimum sits near 60 to 90 mT, broad and with scatter of about 30%, so "near 50-70 mT" is a loose description of it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 6b shows the described shapes; the minimum is broad.

### D-04: Plateau of A(Hx) and the definition of Asat

**Check.** Fig. 6c: Cu(2) points at 90 to 170 mT lie at 125 to 170 (line 140); Cu(4) at 700 (90 mT) rising to about 1100 by 130 mT (line 900); Cu(7) at 4.4e4 (90 mT), 5.4e4, 5.0e4, 6.7e4, 7.6e4 (130 mT), 6.1e4, 5.8e4 (150 mT) (line 4.9e4). The curves flatten, but the Cu(7) values still scatter by about ±30% and have no clear plateau, so Asat carries an uncertainty of order 20% that is not quoted. The average over Hx > 90 mT is a definition, and the definition is stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A(Hx) flattens above about 90 mT in Fig. 6c, with Cu(7) scatter of about 30%; Asat is defined as stated.

### D-05: Velocity ratio of about 50,000 in Cu(7)

**Claim (verbatim).** "We observe a dramatic enhancement of the asymmetry between the velocities of DWs with opposite chirality in the creep regime, reaching a velocity ratio of approximately 50000 in the sample with a 7-nm-thick Cu buffer layer." (Abstract; p. 14)

**Internal evidence.** Fig. 6b at 100 mT: 0.2 m/s and 4e-6 m/s, ratio 5e4; at 150 mT: 0.5 and 8e-6 m/s, ratio 6e4. Fig. 6c Cu(7): 4.4e4 to 7.6e4 over 90 to 150 mT, mean about 5.8e4 (the quoted 5e4 is about 15% below that mean, inside the scatter). Fig. 6a (Cu(7)) independently shows the right wall displaced about 345 µm and the left wall without displacement beyond the resolution (about 1 to 2 µm), so a ratio of at least a few hundred is visible directly. One sample per thickness; no error bars. How the slow-wall velocity of 4e-6 m/s was measured is not stated: a 2 ms pulse moves such a wall about 10 nm, so hundreds of pulses (or a different domain or protocol from the one that gives the fast wall) are needed to produce a displacement a MOKE image resolves (Q-1, Q-2).

**Size and symmetry checks.** Nominally symmetric Pd/Co/Pd needs broken inversion symmetry for v(↑↓, Hx) ≠ v(↓↑, Hx); the two Co interfaces grow differently, so that is allowed. Magnitude: ln(5e4) = 10.8, a barrier difference of about 11 kBT. From Hz = 21 mT, Hd = 32 mT, v(21 mT) = 2e-3 and v(Hd) of about 4 m/s (Fig. S1), the barrier at Hx = 0 is about 7 to 8 kBT (my estimate), so the walls differ by about ±5 kBT around it: large, but what creep can turn into this ratio. DMI at the measured size cannot supply it (F-01). A misalignment of the IP field adds Hx sin θ to Hz: 1° at 100 mT is 1.7 mT, 8% of Hz, and with d ln v/d ln H of about 19 that gives A of about 20, growing in proportion to Hx and not saturating; the plateau of Fig. 6c shows that a misalignment of that size is not what produces A above 90 mT. The alignment is not stated (Q-19).

**Literature.** [19] (C-004, abstract): the same system gave a maximal reliable ratio of 6600 in Pd(12.5); the scale and its rise with bottom-Pd roughness agree.

**Alternatives.** (1) A misjudged slow-wall velocity: it would change A by a factor of a few, not remove a ratio of this size; no repeats are shown. (2) IP misalignment: ruled out as the source of the plateau, as above. (3) Pinning of the slow wall at the FIB nucleation site or a local defect: not excluded; one wall per sample. (4) Time-dependent effects at 1e-6 m/s: not examined.

**Standard practice.** For a ratio of five decades: repeat samples or repeat domains, error bars, stated pulse train and resolution, alignment bound (P-20, P-24).

**Strongest reading.** In the Cu(7) film, at its chosen drive field and IP fields of 90 to 150 mT, the right-wall and left-wall velocities differ by a factor of the order of 5e4 (4e4 to 8e4), and by at least a few hundred on the domain image itself.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b, 6c, p. 15; Fig. 6a; Fig. S1; C-004
- **Summary:** Fig. 6b,c give 4e4 to 8e4 for Cu(7); the single-sample, undocumented slow-wall measurement limits confidence in the number.

### D-06: Asymmetry rises with Cu thickness and roughness

**Check.** Fig. 6d: Asat 137 (Cu2), 390 (Cu3), 880 (Cu4), 5.0e4 (Cu7); Sq (Co surface) 0.24, not measured, 0.59, 0.835 nm; both rise monotonically. Cu(3) has no STM data but sits between the others in A. The statement is the plain co-variation.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6d, Fig. 4a
- **Summary:** Asat and Sq both rise monotonically with Cu thickness in Figs. 6d and 4a.

### D-07: Roughness plays an important role in both series

**Check.** In the Pd-series Sq rises 0.24 to 0.75 nm while Asat rises 137 to 4100; in the Cu-series Sq rises 0.24 to 0.835 nm while Asat rises 137 to 5e4. Two different growth routes (varying Cu, varying Pd) therefore give the same sign of dependence on Sq, with a shared start at Cu(2) = Pd(3). Other quantities also change in each series (layer thickness, Hc, Keff), so the evidence is a co-variation, which "indicates" and "plays an important role" describe fairly. The next paragraph of the paper itself sets limits on it (E-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Both series show Asat rising with Sq, a consistent but correlational indication.

## Group D summary

- Verdicts: 7 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-04, D-05, D-06
- Registry changes made in this phase: none
