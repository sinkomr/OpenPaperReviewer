# Group B: Ordinary Hall response

### B-01: Hole-dominated, weakly T-dependent Hall

**Check.** Fig. 3a curves nearly coincide with positive slope; bulk reports agree [C-005][C-009].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a; C-009
- **Summary:** Visible in Fig. 3a and consistent with bulk.

### B-02: Flakes non-linear, unlike bulk

**Claim (verbatim).** "contrary to the bulk measurements, our curves for exfoliated flakes are not linear" (Sec. III, p.4)

**Internal evidence.** Figs. 3a, 3b show curvature in the flakes.

**Literature.** The preprint of ref. [19], one of the two bulk works cited, reports 'an unambiguous kink of Hall resistivity around Hc = 3.2 T for H//c below TN' and calls it an anomalous Hall effect (its Fig. 4) [C-005]. It notes that an earlier work found linear ρxy. Ref. [17] (abstract) reports a temperature-independent carrier concentration [C-009].

**Alternatives.** The difference from bulk may lie in resolution and plotting scale as much as in the samples.

**Standard practice.** A same-scale comparison with a bulk crystal.

**Strongest reading.** Curvature in the flakes over 0–14 T is shown; bulk crystals are not uniformly reported linear: a Hall anomaly below TN was already published.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III; C-005
- **Would settle it:** Subtracted-slope residuals of a bulk crystal from the same batch.
- **Summary:** A cited bulk study already reports a Hall kink below TN.

### B-03: Multiband ordinary Hall response

**Claim (verbatim).** "Higher-accuracy measurements in nanostructures up to 14 T further evidence a non-linear normal Hall response due to several electronic bands" (Abstract)

**Internal evidence.** The broad S-shape is present at all temperatures up to 100 K (Fig. 3b), and two-band fits reproduce it with low fields excluded (Fig. S1b).

**Literature.** ARPES reports hole bands and a small electron-like feature at EF [C-001].

**Alternatives.** Curvature from contact geometry or inhomogeneity is not tested, but a temperature-persistent S-shape in three devices with known multiple pockets is most simply multiband.

**Standard practice.** Fit parameters are degenerate (SI C), which limits values, not the qualitative reading (P-6).

**Strongest reading.** As written; the band parameters are not determined by it.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; C-001
- **Summary:** Persistent S-shape consistent with known hole and electron states.

### B-04: Majority holes and minority electrons confirmed

**Check.** The signs agree with ARPES [C-001], but SI C states that all four parameters were free with no independent constraint and compensate each other; in Fig. S2 ne varies about tenfold with temperature. The fit is consistent with ARPES; it does not confirm the electron population.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI C, Fig. S2
- **Would settle it:** A joint fit with shared densities, or quantum oscillations.
- **Summary:** Degenerate four-parameter fits are consistent with, not a confirmation of, an electron pocket.

### B-05: Carrier density from high-field slope

**Check.** The slopes are consistent with Fig. 3a (5.5×10^20 cm−3 ↔ 1.13 µΩ cm/T) and the quoted mobilities recompute (17, 39, 28 cm2/Vs). But with two carrier types and µB ≈ 0.16 at 13 T, 1/(e·slope) is an effective Hall number, not the 'total carrier density'; the fits in Fig. S2 give much smaller nh and ne. No uncertainties are given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III, Fig. S2
- **Would settle it:** Relabel as effective Hall density, with uncertainties.
- **Summary:** The numbers are effective Hall densities, not total carrier densities.

### B-06: ARPES shows unchanged bands across TN

**Claim (verbatim).** "ARPES studies show no band reconfigurations with temperature above and below TN [1]" (Sec. III, p.4)

**Internal evidence.** Asserted by citation only.

**Literature.** Ref. [1] reports that the topological surface states show no observable change across the transition, and for the bulk states expects folding and reconstruction but says 'We do not identify the effects in the bulk electronic structures because of low spectral intensity of the tr-ARPES data' [C-001] (preprint v2; published version not opened).

**Alternatives.** Exchange splitting of bulk valence bands on canting or ordering would change the ordinary Hall background; nothing in the paper excludes it.

**Standard practice.** The cited work should test the states that carry the current, the bulk valence bands.

**Strongest reading.** ARPES saw no change of the surface states; it did not establish this for the bulk bands that dominate transport.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** High-resolution bulk-band ARPES above and below TN, or quantum oscillations across the transition.
- **Summary:** The cited ARPES work does not show that the bulk bands are unchanged across TN.

### B-07: Carrier densities temperature independent

**Claim (verbatim).** "charge carrier densities are mostly temperature independent" (Sec. III, p.4)

**Internal evidence.** The high-field slope changes little (Fig. 3a). The paper's own two-band fits give nh for the 110 nm flake rising from about 1.3×10^20 (2 K) to 4×10^20 cm−3 (30 K) and ne falling about tenfold (Fig. S2). In Fig. 3b the non-linear part at 13 T is about 1.6 (2 K), 1.5 (23 K), 1.0 (30 K), 1.4 (40 K) and 1.2 µΩ cm (100 K), each ±0.05. Each curve has its own linear slope removed, so these gaps are not the gaps between the Hall curves and do not give the background error at low field. Fig. S3 shows residuals at 35 and 40 K, against the 30 K background, within about 0.07 µΩ cm.

**Literature.** Ref. [17] (abstract) finds the carrier concentration unchanged by magnetic order in bulk [C-009].

**Alternatives.** The fit degeneracy can account for part of the parameter variation (SI C says so), in which case the densities are undetermined rather than shown constant. Above TN the choice of background temperature matters little (Figs. S3, S6d); a change that sets in with magnetic order is not tested by that.

**Standard practice.** Bound the ordinary term below TN, where it is used (P-7).

**Strongest reading.** The net high-field Hall slope is nearly constant; the carrier densities, and the ordinary term below TN, are not shown to be.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3a, S2; C-009
- **Would settle it:** Densities or an ordinary-Hall background constrained below TN (quantum oscillations, or a global fit with magnetic terms), with the residual that follows.
- **Summary:** The paper's own fits vary severalfold and are degenerate; constant densities below TN, which the subtraction assumes, are not shown.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-06, B-07
- Registry changes made in this phase: none
