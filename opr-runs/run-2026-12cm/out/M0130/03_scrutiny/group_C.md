# Group C: KPFM values

Method used below: each KPFM image embedded in the PDF was converted back to volts with its own colour bar (nearest colour; median colour residual 0-1 of 255) and linear tick labels from 0. Each colour bar has an arbitrary zero, so only differences within one map (contrasts) can be checked.

### C-02: Sample 1 contrast sign change

**Internal evidence.** In 1(d) the marked Au square averages 0.231 V (std 0.016 V; 229-231 mV when moved by a few pixels). C = +0.326 V would need an MoS2 mean of 0.231 − 0.326 = −0.095 V, below the bottom of the 0-0.464 V colour bar. Area means of 100×100 px (about 0.5 µm) windows anywhere on the map span 127-296 mV, so no pair of such regions differs by more than 169 mV. The bound does not depend on the choice of MoS2 region: the scale starts at 0, so with the marked Au at 231 mV no region, down to a single pixel, can give a contrast above 231 mV. Candidate MoS2 areas give C ≈ +9 mV (white rectangle) and +6 mV (estimated treated footprint). Before ironing 1(b) gives −9 mV (white rectangle) against −29 mV, a small difference within the 18 mV pixel noise.

**Literature.** Not applicable.

**Alternatives.** The table computed from a differently processed or different map than the one shown; a wrong colour-bar label; a transcription error. No processing of the KPFM maps is described. The same decoding reproduces Sample 2 to within 4 mV (C-03).

**Strongest reading.** Contrast in the displayed Sample 1 maps is small both before and after; no large sign reversal is shown. If the stated Au means are right, the MoS2 mean after ironing would be near −73 mV, above the −212 mV before; which of the tabulated numbers is wrong cannot be told.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** A-06
- **Basis:** paper: Fig. 1(d); Table 1
- **Would settle it:** The raw Sample 1 maps with the masks used.
- **Summary:** Fig. 1(d) cannot give +326 mV: the marked Au averages 231 mV on a scale starting at 0.

### C-03: Sample 2 contrasts

**Internal evidence.** Decoding 3(b) and 3(d), taking the white rectangle as MoS2 and the cyan square as Au, gives C = +87 mV (table +87) and +135 mV (table +139).

**Alternatives.** A drifting tip cancels within each map (A-04).

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced from Fig. 3 to within 4 mV.

### C-04: Sample 3 contrasts

**Internal evidence.** In 5(d) the cyan square averages 156 mV. C = +121 mV needs MoS2 at 35 mV, below the 1st percentile of all pixels (81 mV); 0.4 µm-scale window means span 101-247 mV. So no sizeable region gives +121: square windows of 0.2 µm and 0.4 µm give at most about +63 and +51 mV, and even a region of arbitrary shape made of the darkest pixels could average 35 mV only over about 0.1% of the map (0.01 µm²). The white rectangle gives +36 mV. Before ironing, the white rectangle in 5(b) gives about +94 to +102 mV, depending on pixel rounding (table +162). No square of 0.2 µm or larger averages low enough to give +162 (at most about +144), but the margin is small against the noise, so that value is treated as not reproduced rather than contradicted. Noise in 5(b) is about 0.1 V (Au std), larger than the 41 mV change claimed.

**Alternatives.** As for C-02. A different Au area than marked was used: brighter Au windows elsewhere would raise the attainable contrast, but Sec. 2.2 says the cyan squares locate the Au regions used.

**Strongest reading.** The map after ironing shows a contrast of at most a few tens of mV with the marked Au; a decrease from before is plausible, its size is not established.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(d); Table 1
- **Would settle it:** Raw maps and masks for Sample 3.
- **Summary:** The marked Au in Fig. 5(d) allows no sizeable MoS2 region giving +121 mV.

### C-01: potential decreases in all three samples

**Internal evidence.** The HOPG-referenced values in Table 1 fall in all three. But HOPG referencing across maps is not established (A-03); Table 1 contrasts for Samples 1 and 3 do not match the maps (C-02, C-04). Using the adjacent Au as reference, as the paper's own cancellation argument suggests, the tabulated numbers give MoS2 − Au changes of −ΔC = −355, −52 and +41 mV: Sample 3 reverses sign. These figures inherit the Sample 1 and 3 table problems; they show that the choice of reference matters, not what the true shifts are. The abstract's word "referenced" does not remove the difficulty, since HOPG-referenced values cannot be checked from the maps and the S1 and S3 entries of the same table do not match them.

**Alternatives.** Tip work-function change (paper names it); adsorbate charging; humidity; scan-to-scan offsets. No unironed MoS2 control is evaluated, although Figs. 1 and 3 contain untreated flake (P-4).

**Standard practice.** Bracketed reference, unironed control region, uncertainty (P-2, P-3, P-4).

**Strongest reading.** In Sample 2 the MoS2 potential falls by about 50-60 mV (ΔV −59 mV; relative to Au −52 mV, matching the maps).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** A-03, C-02, C-04
- **Basis:** paper: Table 1; Sec. 2.6; Figs. 1, 5
- **Would settle it:** Repeat before/after maps with bracketed HOPG and an unironed MoS2 area in the same frame.
- **Summary:** Only Sample 2 has a shift with a stable reference and contrasts that match its maps.

### C-05: contrast magnitude up in 1 and 2, down in 3

**Internal evidence.** Decoded maps: Sample 1 |C| about 9 then 9 mV (C-02); Sample 2 87 to 135 mV (C-03); Sample 3 about 94-102 to 35 mV with the white rectangles (C-04).

**Strongest reading.** Contrast magnitude increased in Sample 2 and probably decreased in Sample 3.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02, C-04
- **Basis:** paper: Figs. 1, 3, 5
- **Would settle it:** As for C-02 and C-04.
- **Summary:** Sample 2 increase holds; Sample 1 increase is not in the maps; Sample 3 size unverified.

### C-06: uniform central region in Sample 3 after ironing

**Internal evidence.** The straight flake/Au boundary of 5(a,b) (smooth bright Au at lower left) continues through 5(c,d); much of the smooth central patch lies below it, with potential like the marked Au (treated-patch mean 168 mV, Au 156 mV). The paper does not say this.

**Alternatives.** MoS2 extending below the line with residue fully removed; a registered overlay or Raman map would tell.

**Strongest reading.** The central part of the image is uniform; it is not shown to be cleaned MoS2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** A-07
- **Basis:** paper: Fig. 5(a-d)
- **Would settle it:** Registered overlay of 5(a) and 5(c), or a Raman/PL map.
- **Summary:** The central region looks uniform, but much of it lies on the Au side of the flake edge.

### C-07: no monotonic relationship RMS versus shift

**Internal evidence.** The listed pairs (0.19, 0.178), (1.08, 0.059), (0.29, 0.218) are not monotonic. The RMS origin (A-05) and two potential shifts (C-01) are not established; three points cannot test a relation.

**Strongest reading.** The tabulated numbers are not monotonic.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-01, A-05
- **Basis:** paper: Fig. 7; Table 1
- **Would settle it:** Verified values on more samples.
- **Summary:** Both inputs are open to question, so the relation cannot be judged.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-04
- Registry changes made in this phase: none
