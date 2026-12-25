# Phase 3: Group D, Magnetic diffraction

### D-01: Magnetic reflections

**Check.** Weak peaks sit at L = 4.5 to 16.5; (0,0,4.5) vanishes near 0.10 K and under field.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a, b, d
- **Summary:** Peaks at half-integer positions that vanish near TN.

### D-02: Moments not purely along c

**Check.** Correct: only components perpendicular to Q contribute, so any (0,0,L) magnetic intensity requires in-plane moment.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 7
- **Summary:** Moments parallel to Q give no magnetic intensity.

### D-03: A-type order

**Claim (verbatim).** "Below TN = 0.1 K, single-crystal neutron diffraction reveals A-type antiferromagnetic order" (Abstract)

**Internal evidence.** The paper's F = 3f[M2 - i e^(-in pi) M1] (written for (H,H,L)) gives |F|^2 proportional to |M1|^2 + |M2|^2 for real moments (perpendicular components). The same ±i relative phase holds at every magnetic position of k = (0,0,3/2), because Er1 sits at z = 1/2 and every magnetic L is half-integer. So no unpolarized Bragg reflection fixes the angle between M1 and M2. Also, k makes layers of one sublattice, c/3 apart, antiparallel. Layers alternate Er2, Er1 every c/6, so a collinear structure has the sequence ++−−, not antiparallel neighbours throughout; the latter would put magnetic peaks at integer L. The paper's Fig. 4e draws ++−−, although the text describes "AFM stacking between the layers" (A-type).

**Literature.** Not needed.

**Alternatives.** Any angle between the two sublattice moments (the two collinear choices are shifted versions of ++−−, the others non-collinear), or unequal moments on the two sublattices. In the dipolar sums the fields of the two neighbouring layers cancel for this k (this review), so dipoles do not select among them.

**Standard practice.** Describe the order by what k fixes and state the degeneracy (P-25).

**Strongest reading.** Antiferromagnetic order with k = (0,0,3/2): ferromagnetic layers, alternating in sign within each Er sublattice, with a significant in-plane moment. "A-type" holds only sublattice by sublattice.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: structure-factor equation and I(Q), p. 7; k and Fig. 4e
- **Would settle it:** A corrected description (FM layers, ++−− in the collinear case, sublattice angle undetermined). Fixing the angle would need a probe other than unpolarized Bragg intensities, such as a local probe or a symmetry or energy argument.
- **Summary:** The order is not simple A-type: k implies ++−− collinear stacking, and Bragg intensities cannot fix the Er1–Er2 moment angle.

### D-04: In-plane moment

**Claim (verbatim).** "with the ordered moment predominantly oriented within the ab plane, despite the pronounced paramagnetic easy-axis anisotropy." (Abstract)

**Internal evidence.** (0,0,L) gives the in-plane sum; absent (1,1,L) peaks limit c components. Because the sublattice moments do not interfere, the in-plane conclusion does not depend on how M1 and M2 are oriented relative to each other; the numerical bound assumes they are equal. The wording about easy-axis strength is judged under C-04.

**Literature.** Not needed.

**Alternatives.** A c component below the sensitivity is allowed and the paper says so.

**Standard practice.** Threshold choice is judged under D-05.

**Strongest reading.** As written, excluding the word "pronounced" (C-04).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, c; Note 1, Fig. S1
- **Summary:** In-plane intensity is measured and no c-axis signal is seen at the positions that would show it.

### D-05: Bound on Mc

**Claim (verbatim).** "we estimate Mc < 0.35 µB /Er3+ for both single-domain and three-domain structures" (Sec. III.D, p. 7; Note 1)

**Internal evidence.** I_lim = 22 is two thirds of the weakest observed (0,0,10.5) intensity 33(5); the noise of the (1,1,L) scans is not used. Absolute calculated intensities and scale factor are not given, so the bound cannot be recomputed. It assumes M1 = M2.

**Literature.** Not needed.

**Alternatives.** A different threshold moves the bound.

**Standard practice.** Derive limits from the measured noise at each position (P-10).

**Strongest reading.** A c component well below the in-plane one is indicated; the number is approximate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Note 1, Fig. S1
- **Would settle it:** Upper limits on integrated intensity from the (1,1,L) scans, with calculated intensities.
- **Summary:** The detection threshold is set from a signal peak, not from the background noise where the absent peaks are sought.

### D-06: Ordered moment 0.9 muB

**Claim (verbatim).** "Fitting their intensities yields a root-mean-square in-plane ordered moment of 0.9(1) µB /Er3+ at 57 mK [Fig. 4(c)]." (Sec. III.D, p. 7)

**Internal evidence.** Fig. 4c: L = 10.5 observed about 2.2±0.35 against calculated 3.25, about 3 standard deviations. How the absolute scale was fixed is not stated. The paper does say the intensity has not saturated.

**Literature.** Not needed.

**Alternatives.** Absorption or extinction corrections.

**Standard practice.** State scale factor, corrections and R factor (P-5).

**Strongest reading.** An in-plane moment of order 1 muB.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Would settle it:** Scale-factor and refinement details.
- **Summary:** Normalization and fit quality are not described, and one of five reflections disagrees.

### D-07: Field suppression

**Check.** About 4±2 at 20 mT and 7±2.5 at 25 mT, so a small remainder is not excluded; "vanishes" holds to that level.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d
- **Summary:** Falls from about 71 to a few units by 20 mT.

### D-08: Field-polarized state

**Check.** About 190 at zero field, about 570 at 0.1 T and 610 at 0.4 T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d
- **Summary:** Matches the plotted curve.

## Group D summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
