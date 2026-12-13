# Group B: SGM maps of Isw and G

Passages re-read: p. 3–4, Fig. 1c–f (rendered at 400 dpi), SI p. 10–12, Figs. S1, S2.

### B-01: Background reduction of Isw with the tip over the junction centre

**Check.** Fig. 1c shows lower Isw (≈185–195 nA) near the centre than at the map edges (≈220–235 nA), and Fig. S1 shows the opposite sign at Vtip = −10 V (Isw up to ≈260 nA at the centre), as expected for a gate acting on hole-doped graphene. Consistent with the tip acting as a weaker top gate (C-04).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: Multiple intersecting circular fringes in the Isw map

**Claim (verbatim).** "Interestingly, in addition to the background modulation described above, we also observe multiple circular fringes that intersect each other." (p. 3)

**Internal evidence.** Fig. 1c shows several concentric, intersecting arcs on top of the background, coherent over many pixels and rows, so they are not pixel noise. Fig. 1d gives a 32 nA difference between a fringe maximum and minimum, and Fig. 1f shows ~20–30 nA oscillations along a line cut. Isw is a stochastic switching value; the number of sweeps per pixel and the spread of Isw at a fixed pixel are not given (P-48), but spatially coherent arcs extending over micrometres cannot come from switching noise. Shapes are better described as ellipses elongated along x than circles, which is immaterial.

**Literature.** SGM maps of mesoscopic conductors commonly show concentric fringes that follow iso-potential lines of the tip [C-007].

**Alternatives.** Scan artefacts (line-by-line drift) would produce horizontal streaks, not arcs. Topographic crosstalk is unlikely in flying mode at constant height. Tip-height or capacitive variations were not tested (P-47), but they would not produce intersecting arc families.

**Standard practice.** Repeat maps and opposite tip bias are given (Figs. 3c–f for G, Fig. S1 for Isw). Switching statistics would be good to have (optional here).

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c, 1d, 1f

### B-03: ΔIsw = 32 nA between fringe maximum and minimum

**Check.** The legends of Fig. 1d read Isw = 225 nA and 193 nA and G = 110.2 and 106.5 e²/h; 225 − 193 = 32 nA. No uncertainty on Isw is given (P-3, P-21); the fit uncertainty of ±0.1 e²/h on G is a statistical fit error only.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-04: G map shows the same fringes

**Claim (verbatim).** "In this map we observe a clear spatial modulation analogous to that pertaining to Isw . Multiple circular intersecting fringes are present, which share the same spatial pattern as in the Isw map." (p. 4)

**Internal evidence.** Fig. 1e, from the same V–Ibias dataset, shows the same arc families and a central minimum. Because Isw and G come from the same sweep at each pixel, their maps are aligned by construction. Fig. 1f shows co-located extrema along ytip = 0.

**Literature.** Calado et al. [C-003] report that Ic oscillations "clearly match the oscillations in GN" measured just above Ic, as here.

**Alternatives.** None that would produce the same pattern in G but not be shared by Isw; the shared origin is the point of the claim.

**Standard practice.** A 2D correlation coefficient between the Isw and G maps would quantify "same pattern"; it was computed for GDC vs GLI (Fig. S2d) but not for Isw vs G. Optional.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1e, 1f; C-003

### B-05: IswRn constant and gate-independent in Josephson junctions [40, 41]

**Claim (verbatim).** "It is well known that in Josephson junctions a positive correlation exists between normal-state resistance Rn and switching current Isw . While both quantities are gate-tunable, the Isw · Rn product is observed to be constant and independent of back-gate voltage [40, 41]." (p. 4)

**Internal evidence.** None needed beyond the citations. The first sentence has the sign reversed: a constant IswRn means Isw falls as Rn rises, a negative correlation with Rn (positive with G = 1/Rn), which is how the paper then uses it.

**Literature.** Ben Shalom et al. [C-002]: "Eq. (1) suggests that IcRn should be a constant. This holds well in our SGS devices away from the NP", but also that the FP oscillations "in the critical current are roughly 3 times larger in amplitude than those in Rn", so the oscillatory part of IcRn is not constant. Calado et al. [C-003] show Ic oscillations matching GN, "as expected for Josephson junctions"; no explicit statement on a constant product was found in its text.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** IcRn is approximately constant over gate voltage away from the neutrality point in ballistic graphene junctions [C-002], while FP oscillations in Ic are larger than those in Rn; the stated "positive correlation" with Rn is a sign slip.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002; C-003; paper: p. 4
- **Would settle it:** rewording to "Isw is positively correlated with G (IswRn approximately constant)", with the caveat from [41] on FP oscillations

### B-06: IswRn link observed here

**Claim (verbatim).** "This direct link is also observed here in the switching current reported in Fig. 1c and in the conductance map of Fig. 1e." (p. 4)

**Internal evidence.** The positive Isw–G correlation is visible. The product is not constant across a fringe: Isw/G = 225/110.2 = 2.04 vs 193/106.5 = 1.81 (nA per e²/h), an 11% drop from fringe maximum to minimum, while G changes by 3.4% and Isw by 15%. Over Fig. 1f, Isw spans ≈185–235 nA (±12%) and G ≈105–113 e²/h (±4%). The relative modulation of Isw is about four times that of G. The paper also notes that R = 1/G is a sub-gap value, not Rn.

**Literature.** The larger relative modulation of Ic than of Rn matches what [C-002] reports (~3×) and attributes to oscillating Thouless-like energy, not to IcRn being constant.

**Alternatives.** A stronger Isw modulation could come from FP-dependent changes of the effective junction length (as in [C-002]) or from switching-statistics effects; neither is discussed.

**Standard practice.** Plotting Isw·R across the map, or Isw vs G as a scatter plot, would show the relation (P-17).

**Strongest reading.** Isw and G are positively correlated across the map; their product varies by ~10% with the fringes.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1d legends, Fig. 1f; C-002
- **Would settle it:** a scatter plot of Isw against G for all pixels of Figs. 1c,e, with Isw·R mapped

### B-07: G and Isw equivalent for investigating the fringes

**Claim (verbatim).** "Local maxima and minima in these two plots are aligned, as exemplified by the guiding black dashed lines. For this reason, it is equivalent to consider either the sample conductance or the switching current when investigating the origin of the fringes" (p. 4)

**Internal evidence.** In Fig. 1f (one line cut, averaged over three rows) the six guide lines fall on coincident extrema in Isw and G. Both quantities come from the same sweep at each pixel, so alignment is expected whatever the mechanism, provided both respond to the tip. The amplitudes are not equivalent: the relative Isw modulation is ~4× that of G (B-06). The positions of fringes can therefore be studied in G, but a statement about how Isw depends on the interference (the superconducting mechanism, G-01, G-02) needs more than the positions, because the extra Isw modulation is not explained by the G modulation.

**Literature.** [C-002] treats the larger Ic oscillations as physics beyond Rn ("not a trivial consequence of oscillating Rn"); [C-003] uses the Ic–GN match as support for FP in Ic.

**Alternatives.** Isw could respond to the tip also through mechanisms that do not change G (e.g. a change of the effective junction length or of the induced gap), which would leave fringe positions shared but amplitudes different, as observed.

**Standard practice.** Two-dimensional correlation of the Isw and G maps; comparison at several Vtip and VBG (P-13, P-22).

**Strongest reading.** The fringe positions in G and Isw coincide along ytip = 0, so the spatial origin of the fringes can be studied in G; the size of the Isw modulation is not accounted for by G.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d, 1f; C-002
- **Would settle it:** a pixel-by-pixel comparison of Isw and G (correlation and Isw·R maps), showing whether the Isw fringe contrast follows from G alone

### B-08: Lock-in and DC conductance maps consistent

**Claim (verbatim).** "In the Supporting Information we demonstrate that measurements performed either by extracting the sample conductance from V -Ibias curves (as shown in Fig. 1e) or with a lock-in amplifier give consistent results and share the same oscillatory pattern." (p. 4)

**Internal evidence.** After a shift of (−500, −180) nm chosen by maximizing a Pearson coefficient, the GDC map (Fig. S2e) and GLI map (Fig. S2c) show similar arc families, and the line cuts at ytip = 2 µm (Fig. S2f) have aligned extrema at seven guide lines. The maximum Pearson coefficient is not stated; the colour scale of Fig. S2d tops at 0.5 and is labelled "e²/h", which is the wrong unit for a correlation coefficient. Much of the correlation can come from the shared smooth dome rather than the fringes; a correlation of the detrended maps would test the fringes specifically. The absolute values differ: GDC ≈ 105–113 e²/h vs GLI ≈ 72–80 e²/h at the same VBG and Vtip, which the paper attributes to excess current at low bias. So the results agree in pattern, not in value.

**Literature.** Not needed.

**Alternatives.** The 0.5 µm shift is comparable to the fringe spacing (~0.3–0.5 µm), so an alignment chosen to maximize correlation could favour a match; the large shared dome reduces this risk because it fixes the centre.

**Standard practice.** Report the coefficient, compute it on detrended maps (P-9, P-19).

**Strongest reading.** The fringe pattern recorded by lock-in reproduces the one from V–I curves, apart from an offset in G and a re-alignment.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2a–f, SI p. 11–12
- **Would settle it:** the Pearson coefficient of the background-subtracted maps at the optimal shift

### B-09: Isw map at opposite tip bias shows comparable features

**Check.** Fig. S1 (a 6 × 1.2 µm strip, about a dozen rows, one artefact row at ytip ≈ 0.55 µm) shows the opposite-sign background (Isw enhancement over the junction). Circular fringes cannot be resolved at this size and resolution; the SI text says "circular fringes of approximately constant switching current are present", which the figure does not show clearly.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S1
- **Would settle it:** a full 2D Isw map at Vtip = −10 V with the resolution of Fig. 1c

### B-10: "Exceptional reproducibility and stability" of the fringes

**Check.** The basis is one pair of maps (GDC and GLI) taken in different cool-downs or approaches, which match after a 0.5 µm re-alignment (B-08). That shows the pattern recurs; "exceptional" and "temporal stability" are not quantified (no time interval, no repeat maps under identical conditions).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI p. 11–12, Fig. S2
- **Would settle it:** repeated maps under identical settings with the time between them and a correlation coefficient

## Group B summary

- Verdicts: 4 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-04 (G-10), B-07 (G-01)
- Registry changes made in this phase: none
