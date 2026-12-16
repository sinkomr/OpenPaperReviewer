# Group E: Josephson-array model and the critical-current oscillations

Evidence note. The I_c(H) figure on which this group rests ("Ref. [XX]", "figure 26", normalised to I_c(0) = 156 mA) is not in v2. The earlier version (v1) contains it as Fig. 26: I_c/I_c0 of Cu20wt%Nb at 4 K, 5 Oe steps from 0 to 200 Oe, no error bars, with a solid curve (exponent 1/2) and a dotted curve (exponent 2) drawn on it, and the 4 K M(H) inset (H* ≈ H_c1J = 15 Oe). I read v1 Fig. 26 by eye at 2x magnification, so values below are approximate. Where a verdict depends on v1, the block says so; for v2 alone the figure is simply absent and these claims would be Cannot Evaluate. I judged them on v1 because v1 is the same paper's earlier version and its figure is the one the v2 text describes.

### E-01: Central maximum at low field followed by a long tail

**Check.** The central maximum is shown: v2 Fig. 18 (4 K) gives I_c from about 0.16 to 0.10 A over 0-16 Oe, and v1 Fig. 26 shows I_c/I_c0 falling from 1.0 at H = 0 to 0.69 at 15 Oe, 0.29 at 50 Oe, then a tail of 0.02 to 0.10 up to 200 Oe. This is the usual behaviour of a Josephson-coupled granular sample and is what the model of [23] is said to reproduce (C-001, abstract only: "the critical current peak at H=0"). Limits: one sample (Cu20wt%Nb) at one temperature (4 K) is shown, although the claim writes I_c(H,T); the tail is absent from v2; and v2 Fig. 17, labelled for the same sample and temperature, shows I_c of 35-40 mA that does not change from 1.9 to 20 Oe, which disagrees with Fig. 18 (D-03). Magnet remanence and heating at the voltage criterion are not discussed (P-10, P-30).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 18, Fig. 17; paper: v1 Fig. 26; C-001
- **Would settle it:** I_c(H) at several temperatures with a stated criterion, on more than one sample.
- **Summary:** A central maximum and tail are shown at 4 K for one sample; temperature dependence is not, and Figs 17 and 18 disagree.

### E-02: Small oscillations of period ΔH ≈ 24 Oe

**Claim (verbatim).** "small oscillations of period ΔH≈24 Oe" (Abstract; p. 30-32, Eq. 56)

**Internal evidence.** The figure is not in v2, which says only that the oscillations are "very clearly observed" (p. 31). In v1 Fig. 26 the data fall smoothly to 0.29 at 50 Oe and then drop to 0.02 at 55 Oe, a factor of 14 in one 5 Oe step that the paper does not explain. Above that, the points show local maxima near 65, 85-90, 110, 135 and 150 Oe, 0.075 to 0.10 high, against minima of 0.02 to 0.06. The authors mark guide lines at 40, 65, 88, 112 and 136 Oe; the maxima at 65, 110 and 135 sit on these lines, and no maximum is seen at 40. The size of the modulation (about 0.03 to 0.05 of I_c0) is no more than 1.5 to 2 times the point-to-point scatter at 150-200 Oe, where no oscillation is marked. There are no error bars, no repeat sweeps and no sweep-direction check, and the sampling gives about five points per period. The period itself is not read from the data: Eq. 56 takes it "from this curve (dashed line for the exponent 2)", and for the model it follows from the inputs (E-07). The I_c scale is also doubtful: Fig. 17 shows I_c of 35-40 mA, independent of field, for the sample the 156 mA of Fig. 26 is attributed to (D-03).

**Literature.** The model cited ([23]) is described in the abstract I could open as reproducing the peak at H = 0; the abstract does not mention oscillations (C-001). Nothing opened reports periodic I_c(H) in a random 3D Cu-Nb assembly. Work on Nb-Cu nanocomposite films with a "random 3D network of Josephson junctions" (C-008, abstract only) is cited by neither the paper nor the oscillation claim.

**Alternatives.** Field-sweep artefacts (magnet settling and remanence on a PPMS, field steps near the Hall-calibrated zero), voltage-criterion effects from heating or flux flow, noise of a single sweep, and ordinary vortex-pinning structure in I_c(H). The paper reports a control for none; the Hall sensor residual (0.21 Oe) concerns only zero field.

**Standard practice.** An oscillation claim needs repeat sweeps in both field directions, error bars, a test that the period follows a stated variable (temperature, sample geometry), and an amplitude above noise (P-6, P-10, P-11, P-12, P-21).

**Strongest reading.** In one sweep of one sample at 4 K there are weak modulations of I_c between about 55 and 150 Oe with roughly 24 Oe spacing between maxima; they are not shown to exceed the scatter.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: p. 30-32 (figure absent in v2); paper: v1 Fig. 26; paper: v2 Fig. 17 against Fig. 18; C-001
- **Would settle it:** repeated I_c(H) sweeps in both directions with error bars and a fit of the period and its uncertainty.
- **Summary:** The figure is not in v2; in v1 the modulation is weak, has no error bars or repeats, and is not distinguished from scatter, for a tier-3 claim.

### E-03: Attributed to quantum interference between coupled grains

**Claim (verbatim).** "attributed to quantum interference between coupled grains" (Abstract; p. 32-33)

**Internal evidence.** The attribution is Eqs 57-62: Φ0 = ΔH·⟨a⟩ gives ⟨a⟩ = 8.6e-9 cm², a circle of diameter 1.0475 μm (arithmetic checked; Eq. 61 writes the unit as m, which is a slip for cm). Four problems. (1) The same ΔH is accounted for twice in two incompatible ways. In Eqs 45-55 the model sets the period from the sample size, R = w/2 = 0.1 cm, a Josephson depth λ_j ≈ 0.06 cm and H1 = 15 Oe; in Eqs 57-62 it comes from a micrometre contact area. If the first holds, the period says nothing about grain spacing; if the second holds, the effective-medium fit does not determine it. (2) The relation to a circle is one choice among several. From the paper's own grain values, a = π(d/2)² gives ΔH = 18 Oe, d² gives 14 Oe, d·D with D = 2.2 μm gives 7.8 Oe; "excellent agreement" at 13 % holds only for the chosen geometry, and no uncertainty is given. (3) Interference at a single period requires many junctions of nearly equal area and orientation; the paper's own model is for random orientation [23], and the regularity of spacing is not shown (A-05). (4) The sample size, flux pinning and other geometric lengths could also set a field scale.

**Literature.** [23] concerns randomly oriented point contacts (C-001, abstract only) and does not describe interference at a microscopic period.

**Alternatives.** The artefacts of E-02; geometric resonance of the macroscopic strip (the model's own R/λ); vortex-lattice commensurability. None is excluded.

**Standard practice.** To attribute I_c oscillations to interference: show the period scales with an independent geometric or ring parameter, or that it varies with field orientation, and compare with a model that takes the area from measurement (P-8, P-12, P-32). None of these is done.

**Strongest reading.** The period of 24 Oe, if real, corresponds to a flux quantum through an area of 8.6e-9 cm², which is the area of a micrometre-scale loop; whether that is the origin is not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-02, E-13
- **Basis:** paper: Eqs 45-62, p. 29-33; C-001
- **Would settle it:** the period measured against field orientation and for samples with a different grain spacing.
- **Summary:** One order-unity area relation with a free geometry is used to explain a period the model attributes to sample size; no alternative is excluded.

### E-04: Flux gradients destroy phase coherence and suppress the oscillations at higher field

**Check.** This is an explanation, with no measurement of phase or coherence. The model description (Eqs 38-46) concerns a pseudo-phase in a field-penetrated medium, but no calculation of the decay of oscillation amplitude is given. The v1 data show no clear damping between 55 and 200 Oe; the amplitude at 150-200 Oe is similar to the scatter. The alternative that the oscillations are small and noisy at all fields, or are lost under the voltage criterion when I_c falls to about 0.03 of I_c0 (5 mA), is not excluded (P-8, P-12).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-02, E-12
- **Basis:** paper: p. 30-33; paper: v1 Fig. 26
- **Would settle it:** the oscillation amplitude against field with error bars, and the model amplitude from Eqs 45-46.
- **Summary:** A mechanism is stated; no coherence measurement or amplitude calculation is offered, and damping is not visible in v1.

### E-05: Described by an effective-medium theory

**Check.** What the evidence supports: the cited model gives a central maximum of I_c(H) (C-001, abstract only), and the solid curve of v1 Fig. 26 (exponent 1/2) follows the overall decay, within a factor of about 1.5 for 0-50 Oe and about 2 at 55-140 Oe. It has no oscillations beyond a shoulder at about 40 Oe. The oscillations are the claimed feature, and the dotted curve that has them lies 2 to 3 times above the data. The step at 55 Oe is not reproduced. The equations as printed also do not give the plotted curves: Eq. 54 as printed has I_c(0) = 0 and rises linearly with H to about 11 at 200 Oe (ζ = 0.27 Oe⁻¹, H1 = 15 Oe), whereas the plotted curves start at 1 and fall. I cannot tell which expression was plotted. Eq. 45 is stated for H < H1 and is used up to 200 Oe with H1 = 15 Oe. No fit statistic is given (P-2, P-9, P-11, P-31).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-08, E-09
- **Basis:** paper: Eqs 45-55; paper: v1 Fig. 26; C-001
- **Would settle it:** the expression actually plotted, with a fit and residuals.
- **Summary:** The model reproduces a decaying peak; it does not reproduce the oscillations or the step, and the printed equations differ from the plotted curves.

### E-06: Supporting a three-dimensional Josephson junction array in a Cu matrix

**Claim (verbatim).** "supporting a three-dimensional Josephson junction array in a Cu matrix" (Abstract; Title; p. 34)

**Internal evidence.** Four strands, each partial. Two-step magnetisation and a field-dependent lower step (B-01, B-02) fit a granular superconductor; they do not show that the weak links are Josephson junctions through Cu. The SEM description of the array (spacing, size) is internally inconsistent (A-03, A-05, A-09). The interference attribution (E-03) is unsupported. The model fit (E-05) covers the envelope only. No junction-level evidence (the temperature dependence of I_c, a Shapiro response, or a coupling energy from I_c) is given; the coupling energy of Eqs 31-37 is k_B T, not a measurement.

**Literature.** A Cu-Nb alloy study I opened (C-002, abstract only) attributes conduction to percolating Nb chains with a small proximity contribution; a Nb-Cu nanocomposite film study (C-008, abstract only) reports a random 3D network of Josephson junctions with two resistive transitions, so the picture is not new but also not established for these samples.

**Alternatives.** Percolating Nb chains; two Nb populations; surface Nb skin (A-06).

**Standard practice.** An array claim wants structure (regular spacing), junction-level I_c(T) behaviour, and an interference test (P-8, P-13, P-27).

**Strongest reading.** The samples behave as granular superconductors with a weakly coupled intergranular response, consistent with a network of weak links; a regular 3D Josephson array through Cu is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-02, E-03, A-03
- **Basis:** paper: Figs 1-8, Eqs 27-37, p. 34; C-002; C-008
- **Would settle it:** junction-level data (I_c(T) of the weak-link response) and SEM statistics of grain spacing.
- **Summary:** A granular response with weak coupling is shown; a 3D Josephson array through Cu is not, and its structural and interference supports fail.

### E-07: Magnetic and transport results related without any change or adjustment

**Check.** The paper's own steps show adjustments. (1) H1 = 15 Oe is read from an M(H) inset at 4 K, while Eq. 45 defines H1 as H_c1 (400.03 Oe) and the text elsewhere uses H_c1J = 99.93 Oe. (2) R/λ = 1.5 is chosen, not measured; with it, ζ = 2.7(R/λ)/H1 = 0.27 Oe⁻¹ and a period 2π/ζ = 23.3 Oe. The printed ζ = 0.065 would give 97 Oe, and H1 = 99.93 Oe would give 155 Oe, so the period depends on which input is taken. (3) The exponent is changed from 1/2 to 2 (Eq. 55). (4) The I_c(0) = 156 mA and the factor 0.82 set the scale. So the 24 Oe is an output of chosen inputs (P-7, P-9, P-11).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-08, E-09
- **Basis:** paper: Eqs 45-56, p. 29-32 (recomputed)
- **Would settle it:** a fit with the number of free parameters and their uncertainties stated.
- **Summary:** The paper's steps choose H1, R/λ and the exponent, so the correlation is not parameter free.

### E-08: The adjustment through Eq. 55 satisfactorily follows the data

**Check.** On v1 Fig. 26, the exponent-1/2 curve passes through the mean of the tail, but lies 30 to 50 % below the data at 25-50 Oe and 8 times above the point at 55 Oe; the exponent-2 curve (the one with oscillations) lies 0.12 to 0.23 against data of 0.02 to 0.10 over 55-200 Oe. No fit statistic or residual is shown, and as noted in E-05 the printed Eqs 54-55 are not the plotted shapes (P-9, P-11, P-23).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: v1 Fig. 26; paper: p. 32 (figure absent in v2)
- **Would settle it:** a fit with residuals for each curve.
- **Summary:** The solid curve follows the average decay; the oscillating curve does not match the data amplitude, and nothing quantifies agreement.

### E-09: The exponent-2 curve gives a clearer idea of the agreement

**Check.** The exponent in Eq. 54 is replaced by 2 only to enlarge the oscillation amplitude (p. 32). It is not a model result: Eq. 45 has exponent 1/2. In v1 Fig. 26 the resulting dotted curve is 2 to 3 times above the data over 55-200 Oe, so it makes the disagreement in amplitude clearer. The paper's phrase "excellent agreement" for this curve is not borne out by the figure (P-7, P-9, P-11).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-08
- **Basis:** paper: v1 Fig. 26; paper: Eqs 54-55, p. 32
- **Would settle it:** the derivation that gives exponent 2, or the fit of both curves with residuals.
- **Summary:** An ad hoc change of exponent enlarges the oscillations; the resulting curve lies well above the data.

### E-10: E_J estimated as k_B T

**Check.** The k_B T = E_J estimate is a standard order-of-magnitude relation for a coherence transition and the arithmetic is right. The inputs are wrong: the values used as "T_cJ^MxT" (7.31 and 7.64 K) are the T_c(H) of the ac data (Figs 3-6), while the T_cJ of the magnetisation data is 6.5-7.0 K (Figs 1-2). The result changes by 10 to 15 %, which does not matter for an order of magnitude. The estimate is classical, so it says nothing about quantum fluctuations (F-01) (P-4, P-16, P-17).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs 31-37, p. 27; paper: Figs 1-6
- **Would settle it:** E_J from a measured junction critical current.
- **Summary:** A valid order-of-magnitude estimate with mislabelled temperature inputs.

### E-11: R/λ ≈ 1.5 is typical for granular superconductors

**Check.** No source or value is given for what is "typical", and the paper's R is the half-width of the strip (0.1 cm) while λ_j ≈ 0.06 cm is derived from the same ratio (Eq. 52), so the 1.5 is an input that returns itself. I found nothing opened that sets a typical value (P-4, P-17).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs 48-52, p. 31
- **Would settle it:** a cited range of R/λ for Nb granular samples.
- **Summary:** "Typical" is asserted; the ratio is chosen and then used to obtain λ_j.

### E-12: Oscillations dampen completely exactly at H_c2J

**Check.** In v1 Fig. 26 the data end at 200 Oe, within 1 Oe of H_c2J = 199.25 Oe, so there is no information above it, and the point-to-point scatter at 150-200 Oe is as large as the modulation at 60-140 Oe. "Exactly" is not supported: the amplitude falls to the scatter level without a visible threshold. The value 199.25 Oe is quoted to five figures from a loop, and its temperature is 2 K (B-06), whereas Fig. 26 is at 4 K (P-3, P-10, P-22).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-02, B-06
- **Basis:** paper: v1 Fig. 26; paper: p. 32
- **Would settle it:** I_c(H) beyond 200 Oe at the same temperature as the H_c2J reading.
- **Summary:** The data stop at the field named, and H_c2J is for 2 K while the I_c(H) is for 4 K.

### E-13: Excellent agreement of the interference distance with SEM

**Claim (verbatim).** "it's at excellent agreement with the results measured for this distance in the scanning electron microscopy experiments" (p. 33)

**Internal evidence.** The agreement is 1.0475 against 1.20 μm, 13 %. The compared quantities differ: a circle diameter derived from an area (Eqs 57-62) and a mean inter-grain distance. The paper's own SEM numbers cannot all hold (A-09), and the Conclusion also lists 1.0475 μm as the SEM grain size (A-03), so the number is not independent. Other geometries from the same grain numbers give 8 to 18 Oe (E-03). The SEM statistics are not in v2; in v1 sample 11-02 shows a centre spacing of about 10 μm, for which Φ0/d² would be 0.2 Oe. (P-3, P-4, P-17, P-32).

**Literature.** No outside source bears on it beyond [16], which I could reach only as metadata (C-012).

**Alternatives.** The agreement may be a coincidence of an order-unity geometric choice.

**Standard practice.** A comparison needs the quantity measured and the same definition on both sides, with uncertainty.

**Strongest reading.** A micrometre-scale length follows from the period; its match to an SEM spacing is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-02, A-09
- **Basis:** paper: Eqs 57-62, p. 33; paper: p. 6; paper: v1 Fig. 6; C-012
- **Would settle it:** the SEM statistics, with the definition of d_m and the same definition applied to the interference area.
- **Summary:** The compared quantities differ, the SEM values conflict with each other, and the geometry factor is free.

### E-14: Unprecedented for this type of arrangement

**Check.** A novelty claim with no survey. A Nb-Cu nanocomposite film with a random 3D Josephson network and two resistive transitions exists in the literature (C-008, abstract only), and I_c(H) interference in Josephson arrays is a well-covered subject (C-010, record only; I did not read it). Whether oscillations as described are new depends on E-02, which is unsupported (P-12, P-14).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: p. 24; C-008
- **Would settle it:** a literature search on I_c(H) oscillations in 3D granular superconductors.
- **Summary:** Novelty is asserted without a survey, and the result it refers to is not established.

## Group E summary

- Verdicts: 0 Supported, 5 Partially Supported, 7 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02 (F-02 indirectly), E-03, E-05, E-07
- Registry changes made in this phase: none (E-04 and E-05 were set to non-headline in the registry when the headline list was fixed at six claims, before this phase)
