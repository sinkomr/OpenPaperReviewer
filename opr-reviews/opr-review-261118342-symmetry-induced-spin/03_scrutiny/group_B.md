# Group B: Magnetotransport observations

### B-01: Incomplete sequences in single-gate sweeps

**Check.** Fig. 1(c) shows Rxy plateaus at the stated values for the three Vbg traces, with some integers skipped, as stated; the dashed reference lines make the assignment checkable.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: Missing plateaus from two surfaces and screening

**Check.** Attributing missing plateaus to two surface carriers with different gate response is the standard reading in HgTe 3D TIs [7, 8] and in BiSbTeSe2 [C-003]; the paper offers it as an attribution, not a new result.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-03: Region II is surface-state only

**Claim (verbatim).** "In region II, the Fermi level is in the bulk gap, where only the topological surface states are responsible for transport." (p. 3)

**Internal evidence.** Region II has the sharpest transitions and single-LL steps (Fig. 2a); its boundaries are drawn by hand (white lines) and kept fixed at 1 T and 2 T (Fig. S4). The k·p fan places the bulk gap at n ≈ 1.5–2.9 × 10¹¹ cm⁻² along P–Q (Fig. 3a, orange band), close to nP–nQ = 1.06–2.92 (A-05). The lower edge of the orange band (≈ 1.5) lies above nP, so part of P–Q near P may already include massive states according to the paper's own k·p; no transport-based criterion (e.g. absence of a second carrier in low-field Hall) is given for the boundaries.

**Literature.** The regime classification follows [26], which was not opened in this run [C-007, unverified].

**Alternatives.** Parallel conduction by a low-density massive state near the region boundary would add LLs; it would add pairs of LLs (E-01) rather than single-LL steps, which the paper observes inside region II.

**Standard practice.** P-20: the Fermi level position is inferred from the pattern and k·p, not shown by an independent measurement. Adequate for the interior of region II.

**Strongest reading.** In the interior of region II transport is dominated by the two topological surface states; the boundary positions are approximate.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a), Fig. 3(a)

### B-04: Mirror symmetry of the map about P–Q

**Claim (verbatim).** "They form an intricate distorted grid-like pattern, with a remarkable symmetry with respect to the diagonal axis P–Q" (pp. 2–3)

**Internal evidence.** In Fig. 2(a) the transitions on either side of P–Q mirror each other by eye. Fig. S5 quantifies it: after optimisation the rms difference between σxy and its reflection is 0.094 e²/h, compared with 0.342 e²/h for the initial estimate, outside a hatched region (regions III/IV) that is excluded. The symmetry is therefore measured, not only asserted. But the axis scaling (A-04) is chosen to maximise this symmetry, so the residual 0.094 e²/h is the best achievable over the two free Vbg coordinates, not a test with a predefined axis (P-7).

**Literature.** Not applicable.

**Alternatives.** A grid of two families of straight transition lines with different slopes is symmetric about some diagonal after a suitable linear rescaling for any pair of independent layers; the non-trivial content is that the curved, eye-shaped features also mirror, which Fig. 2(a) shows.

**Standard practice.** Processing is described and the raw σxy map is shown (Fig. S3) (P-12, P-13). Robustness to the excluded region and to the Vtg coordinates of P and Q is not shown (P-14).

**Strongest reading.** The σxy map in region II is, to within 0.094 e²/h rms, mirror-symmetric about a line found by optimisation.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(a); SI C; Fig. S5

### B-05: P–Q is the line of equal top and bottom density

**Claim (verbatim).** "which we will later identify as the line where the densities at the top and bottom side of the device are equal, while the bulk is unoccupied." (p. 3)

**Internal evidence.** The identification rests on the mirror symmetry of the map (B-04) and the assumption that the two surfaces are mirror images. The layer stack is nominally symmetric about the HgTe (80 nm Hg0.3Cd0.7Te on both sides, SI A), but the outer environment differs (HfOx/Au above, CdTe/GaAs below). The paper itself says top and bottom densities are "ill-defined near the equal-density line" (p. 7), so equal density is defined by the symmetric electrostatic configuration, and the best evidence for that configuration is the symmetry of σxy itself.

**Literature.** Not applicable.

**Alternatives.** If the two surfaces differed (e.g. in Fermi velocity), the map would not be mirror-symmetric about any line after a linear rescaling; the observed symmetry argues against a large difference.

**Standard practice.** An independent check (e.g. B = 0 resistance maxima of each surface, or the CN line being perpendicular to P–Q, which the paper notes) supports the assignment. Adequate.

**Strongest reading.** P–Q is the line of electrostatically symmetric configuration, which the paper reasonably equates with equal densities.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a); Fig. S5; p. 7

### B-06: Lozenges away from P–Q, avoided crossings on it

**Claim (verbatim).** "Away from the equal density line P–Q, the Hall plateaus form a characteristic pattern of lozenges. The pattern at the equal-density line is markedly different: The transitions do not intersect, but form avoided crossings, leading to peculiar eye-shaped features." (p. 3)

**Internal evidence.** Fig. 2(a) and Fig. 4(c) show, along P–Q, dark plateau regions bounded above and below by transitions that bend away from each other, while away from P–Q the two families of lines cross. The same pattern is visible at 1 T (Fig. S4a). At 2 T (Fig. S4b) region II shows mostly one family of lines and the eye pattern along P–Q is not evident by eye; the paper does not discuss this (P-32). The 5 mV × 0.2 V gate grid (SI B) is fine compared with the eye size (∆Vtg ≈ 43 mV, D-06).

**Literature.** Not needed for an observation.

**Alternatives.** A gradient map can show apparent bending if transitions are broadened near a crossing; but Fig. 2(b) shows a real even plateau on P–Q (B-07), so a region of quantized σxy exists between the transitions, which a mere broadened crossing would not give.

**Standard practice.** The raw σxy map (Fig. S3) supports the gradient map (P-13).

**Strongest reading.** At 0.75 T and 1 T the transitions avoid each other along P–Q, as stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(a), Fig. 4(c), Fig. S4(a)

### B-07: Odd and even plateaus at symmetric gating

**Claim (verbatim).** "In the topological surface state regime, we observe Hall plateaus at both odd and even integers when we gate the device symmetrically, i.e., with equal density at the top and bottom." (Abstract)

**Internal evidence.** Fig. 2(b) shows Rxy along P–Q descending through clear plateaus at h/8e², h/10e², h/12e², h/14e² and weaker shoulders at h/9e², h/11e², h/13e²; ν = 7 is reached at P. The caption lists "ν = 7, 8, 9, . . . , 14"; the text lists "ν = 7, 8, . . . , 14, 15", but Rxy in Fig. 2(b) ends near 1.75 kΩ (ν ≈ 14.7), so ν = 15 is not shown on P–Q (P-3, cosmetic). Rxx along P–Q is not shown, so the vanishing of Rxx on the weaker odd plateaus cannot be checked (P-21); the raw Rxx map (Fig. S2a) is on a log colour scale and shows minima along P–Q but cannot be read quantitatively. One device, one cooldown, one field (P-15).

**Literature.** In BiSbTeSe2 with matched densities only odd plateaus were seen [C-003], which is what makes the even plateaus here notable.

**Alternatives.** Parallel bulk or massive-state conduction would add LLs, but would produce pairs and poorer quantization, not the single-LL sequence seen (B-03). Inhomogeneous density across a 540 × 180 µm bar would smear rather than create plateaus.

**Standard practice.** P-21: four-terminal Rxx and Rxy together along the cut, and reproduction in a second device, would be normal for a headline plateau sequence. Rxy alone is sufficient for the existence of the even plateaus.

**Strongest reading.** Along the symmetric line at 0.75 T, Rxy shows every integer from 7 to 14, the even ones clearly quantized and the odd ones weaker.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b); Fig. S2

### B-08: Odd plateaus weaker than even

**Check.** Fig. 2(b) shows wider, flatter plateaus at ν = 8, 10, 12, 14 than at ν = 9, 11, 13, as stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-09: The even–odd difference reflects different origins

**Claim (verbatim).** "as a result of their different origins: The odd integer filling factors are the ones expected in a naive model of two independent Dirac-type surface states. The even filling factors occur at the avoided crossings." (p. 3)

**Internal evidence.** The paper's own k·p spectrum at ΔV = 0 (Fig. 4a) puts the even gaps (within a pair, e.g. 7.0 → 7.8 meV, 2α = 0.76 meV) well below the odd gaps (between pairs, e.g. 4.5 → 7.0 and 7.8 → 10.4 meV, about 2.5 meV). With the same LL broadening, the larger odd gaps should give the more robust plateaus; Fig. 2(b) shows the opposite. "Different origins" names the gaps but does not explain why the even ones are stronger. The experimental α of (1.0 ± 0.2) meV (D-04) is also larger than the k·p 0.38 meV, pointing the same way.

**Literature.** None cited.

**Alternatives.** Exchange enhancement of the splitting, as for spin gaps in ordinary 2D systems, or a larger inter-surface coupling than the k·p model gives, would make the even gaps larger; neither is discussed.

**Standard practice.** A comparison of gap sizes (activation energies or plateau widths vs temperature) would test it (P-8).

**Strongest reading.** Even and odd plateaus come from different gaps (intra-pair and inter-pair); why the intra-pair gaps are the more robust is not shown and runs against the k·p energies.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b); Fig. 4(a); p. 8
- **Would settle it:** temperature-dependent activation gaps of even and odd plateaus along P–Q, compared with the k·p splittings.

### B-10: Even-only and odd-only sequences parallel to P–Q

**Check.** Fig. 2(c) shows ν = 8, 10, 12, 14 (red) and ν = 9, 11, 13 (blue) along the two dotted lines, as the caption says; the text adds ν = 15 for the odd series, which the blue trace may reach at its right end (≈ 1.7 kΩ) but which is not labelled. This is the expected behaviour of two independent surfaces offset by one LL, and acts as the in-paper control for B-07 (P-6).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-11: Sharper transitions in region II from surface-state mobility

**Check.** The transitions in region II are visibly sharper (Fig. 2a). Attributing this to higher surface-state mobility is consistent with [C-005], which reports high-mobility n-type topological surface states and lower-mobility p-type massive states in HgTe; no mobility per carrier type is measured here.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group B summary

- Verdicts: 10 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-05, B-06, B-07
- Registry changes made in this phase: none
