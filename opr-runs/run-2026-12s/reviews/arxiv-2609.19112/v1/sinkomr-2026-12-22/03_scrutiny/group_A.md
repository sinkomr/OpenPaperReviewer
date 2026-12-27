# Group A: Samples and long-wavelength damping

### A-01: Both films have low Gilbert damping

**Claim (verbatim).** "both LFO and LAFO films exhibit sharp resonance behavior in the 10 GHz range and Gilbert dampings, αg, well below 1 × 10−3" (p. 2; Fig. 1(b),(c))

**Internal evidence.** Fig. 1(c) shows linewidth against frequency for both films, linear to about 30 GHz. The stated αg are 6.42e-4 and 4.78e-4. From the drawn fit lines, with g = 2, I get about 7.3e-4 and 5.5e-4 (see A-02); both remain below 1e-3.

**Literature.** Low damping in Al-substituted films of this family is reported by the cited O'Mahoney study, abstract only [C-001].

**Alternatives.** Two-magnon scattering and inhomogeneous broadening would add to the linewidth, so they do not make the damping look falsely low by much; spin pumping is not expected with no metal layer stated.

**Standard practice.** A frequency sweep with a linear fit is the usual method (P-22). The field geometry and g factor are not stated.

**Strongest reading.** Both films have αg below 1e-3 under either reading of the fit.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(c); C-001
- **Summary:** The measured slopes give damping below 1e-3 for both films even after allowing for the fit inconsistency.

### A-02: Values of the two Gilbert damping constants

**Claim (verbatim).** "The fitted αg = 4.78 × 10−4 for the 33 nm LAFO film differs only slightly from that of the 14 nm LFO film, αg = 6.42 × 10−4" (p. 2; Fig. 1(c) legend)

**Internal evidence.** Read from the drawn dashed lines (Fig. 1(c), rendered at 1200 dpi): LFO 7.3 Oe at 0 GHz and 15.1 Oe at 30 GHz, slope 0.262 ± 0.003 Oe/GHz; LAFO 4.9 to 10.9 Oe, slope 0.198 ± 0.003 Oe/GHz. For a half width at half maximum, αg = slope × g μB/h = slope × 2.80e-3 GHz/Oe (g = 2), giving 7.3e-4 and 5.5e-4, 14-16 % above the legend. Multiplying by √3/2, the factor for a peak-to-peak derivative width, gives 6.35e-4 and 4.81e-4, close to the legend values. An unweighted fit to the plotted points as I read them gives 6.3 ± 0.4 (LFO) and 5.5 ± 0.2 (LAFO) e-4. The quoted ±0.01e-4 (0.2 %) is far smaller than the scatter in the plotted points allows in that unweighted fit.

**Literature.** The linear linewidth-against-frequency fit is the standard method [C-002]; the width-convention factors used here are textbook relations that I did not check against an opened source.

**Alternatives.** A fitted g near 1.73 would also reconcile the numbers, but that is unusual for Fe3+ and no g is stated. A weighted fit with small errors on selected points could give a different line, but the drawn line itself does not give the legend value.

**Standard practice.** The linewidth definition, g or γ, weighting and the fit uncertainty should be stated (P-22, P-3).

**Strongest reading.** Both damping constants are a few times 1e-4 and LAFO's is not larger than LFO's; the third digit and the ±0.01e-4 are not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c)
- **Would settle it:** State the width definition, g factor and fit weighting, and release the linewidth table.
- **Summary:** Legend values do not follow from the drawn lines for a half-width with g = 2, and the quoted uncertainty is implausibly small.

### A-03: Both films below bulk LFO damping

**Claim (verbatim).** "both of which are well below the damping observed in bulk LFO [25]" (p. 2)

**Internal evidence.** Stated values 4.8-6.4e-4; my recomputed upper values 5.5-7.3e-4.

**Literature.** Pachauri et al. report an effective damping of 0.0021 ± 0.0001 for bulk single crystals (abstract) [C-003].

**Alternatives.** Different fitting conventions could shift values by some tens of percent, not by the factor of about 3 seen.

**Standard practice.** A comparison with a published value and its uncertainty is adequate here.

**Strongest reading.** The films' damping is about a third or less of that bulk value.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003
- **Summary:** The cited bulk value is about three times the film values.

### A-04: Al substitution does not degrade long-wavelength damping

**Claim (verbatim).** "the substitution of non-magnetic Al ions does not noticeably degrade the low-frequency/long-wavelength magnon damping" (p. 2; also p. 5)

**Internal evidence.** LAFO has the smaller slope and intercept in Fig. 1(c). The films differ also in thickness (33 vs 14 nm) and substrate (MAO vs MGO), so the comparison is not of Al content alone; thinner films often carry extra damping.

**Literature.** O'Mahoney et al. report low damping retained with Al substitution, with lowest values of 5e-4 at 10-15 nm (abstract) [C-001]; Zheng et al. report 1.3e-3 for 3 nm LFO [C-004].

**Alternatives.** Thickness and substrate differences could mask a small Al effect; a large degradation is excluded by the low LAFO value itself.

**Standard practice.** A matched thickness series would isolate Al (P-6).

**Strongest reading.** The measured LAFO film damps no more than the measured LFO film at GHz frequencies.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c); C-001
- **Summary:** The Al-substituted film's GHz damping is as low as the parent film's, in agreement with the cited work.

### A-05: Similar strain and static magnetic properties

**Claim (verbatim).** "under nominally similar strain states and with comparable static magnetic properties [32]" (p. 2)

**Internal evidence.** The text gives strains of about +1 % (LAFO/MAO) and +0.7 % (LFO/MGO), both called compressive. No static magnetometry is shown. The FMR resonance fields at 15 GHz differ (2592 vs 2933 Oe, Fig. 1(b)), so effective anisotropy or magnetization differs by an amount the main text does not discuss.

**Literature.** Not applicable: the evidence is in the missing supplement.

**Alternatives.** Different resonance fields could reflect anisotropy, magnetization or thickness.

**Standard practice.** Magnetometry and reciprocal-space maps would normally be shown.

**Strongest reading.** Nothing beyond the stated nominal strains can be assessed.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2, Fig. 1(b)
- **Would settle it:** The Supplemental Material with magnetometry and strain maps.
- **Summary:** The supporting data are in a supplement that is not posted.

### A-06: Crystalline quality of both films

**Claim (verbatim).** "Our laboratory based x-ray diffraction measurements indicate both LFO and LAFO exhibit a high degree of crystalline order [32]" (p. 5; also p. 2)

**Internal evidence.** No diffraction data are in the main text.

**Literature.** Not applicable.

**Alternatives.** Laboratory XRD is weakly sensitive to Li/Al/Fe site disorder, so long-range order would not exclude the antisites discussed in E-02.

**Standard practice.** Rocking curves and superlattice reflections would normally be shown.

**Strongest reading.** Cannot be assessed.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Would settle it:** The Supplemental Material with XRD scans, including Li-ordering superlattice peaks.
- **Summary:** Diffraction data are only in the unavailable supplement.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
