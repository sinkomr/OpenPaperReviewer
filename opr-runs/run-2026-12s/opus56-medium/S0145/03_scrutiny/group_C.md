# Group C: Saturation magnetization, Ku and magnetostriction

### C-01: Ms rises in compression and falls in tension

**Claim (verbatim).** "their saturation magnetization increases under compressive strain and decreases under tensile strain" (Abstract; p. 3; Fig. 4(a))

**Internal evidence.** Fig. 4(a): Ms = 10.2 at 0%; 8.0 at +0.25% (−22%); 11.65 at −0.25% (+14%), in 10^5 A/m. At −0.03% it is slightly lower (10.05), not higher.

The supplement says SQUID samples were made by Method 2: deposited on convex or concave molds and then flattened. A given film can have only one strain that way, so each point is a different deposition. The main text says only that this route was used "in addition" (p. 2). The number of films, their areas and their measured thicknesses are not given. The small error bars are unexplained and cannot include film-to-film spread if there is one film per point.

Ms is moment divided by nominal volume. An error of 14–22% in thickness times area gives the whole effect.

**Literature.** The size is unusual. In the calculation the paper cites for the normal trend, a uniform 1% compression (12 times the volume change of a 0.25% strain, even ignoring Poisson contraction) lowers the Co2FeAl moment from 5.0 to 4.96 µB, under 1% [C-003].

**Alternatives.** (1) Film thickness or composition differing with mold curvature and target distance. (2) Area error on small polyimide pieces. (3) Growth on a curved surface changing density, oxidation or magnetic dead layers. (4) Substrate background subtraction. None is tested. A sign that follows curvature does not exclude (1) or (3), since convex and concave molds differ systematically.

**Standard practice.** One film measured flat and bent, or a flat companion film from each run, with thickness by X-ray reflectivity (P-7, P-9). MOKE loops are normalized, so they give no second measurement of Ms (P-11).

**Strongest reading.** Apparent magnetization differs between films grown on concave and convex molds, in the order concave (tension) < flat < convex (compression) at 0.12 and 0.25%. That is a real pattern worth following up. That strain causes it is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(a); paper: supplement S2 and table of strain methods; C-003
- **Would settle it:** SQUID on a single film, grown flat, at 0%, +0.25%, −0.25% and 0% again, on low-moment curved holders; the areal moment then cancels thickness and area.
- **Summary:** Ms differs between films grown on differently curved molds; with one value each and no thickness check, strain is not shown to be the cause.

### C-02: Inversion shows a modified magnetoelastic response

**Claim (verbatim).** "This inversion indicates a fundamentally modified magnetoelastic response in the Al-rich regime." (p. 3)

**Internal evidence.** The paper measures one composition. "Al-rich regime" as the cause needs a comparison with a stoichiometric film grown on the same molds; none exists.

**Literature.** The comparison rests on refs. [24–26], which do not give a measured Ms(ε) for a Heusler film (C-03).

**Alternatives.** A stoichiometric film made by Method 2 could show the same pattern, if growth geometry causes it.

**Standard practice.** A Co2FeAl control through the identical procedure (P-7). The claim needs it.

**Strongest reading.** One nominal composition shows the pattern of C-01. The easy-axis response of the same film is entirely conventional.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-01
- **Basis:** paper: p. 3; paper: Fig. 4(a)
- **Would settle it:** The same Method 2 series on a Co2FeAl film.
- **Summary:** No stoichiometric film was measured in the same way, so the trend cannot be assigned to the Al-rich regime.

### C-03: Opposite to commonly reported behaviour

**Claim (verbatim).** "which is opposite to the behavior commonly reported in Heusler alloys [24–26]" (p. 1; repeated p. 3)

**Internal evidence.** The statement rests on three citations, with no measured example.

**Literature.** [24] is a DFT study of Co2FeAl: the moment falls from 5.0 to 4.92 µB at −3% uniform strain and stays at 5.01 µB up to +4% [C-003]. That supports the direction, for a calculation and a tiny effect. [25] studies the anomalous Nernst effect in Co/Pt multilayers, not a Heusler alloy; its abstract reports no Ms trend [C-004]. It does report that the signal rises when films grown on bent substrates are left in compression and falls in tension, and assigns part of the change in transport to defects formed as the substrate relaxes. [26] is a review of strain-decoupled sensors; a search of its full text finds no Heusler alloy and no strain dependence of Ms [C-005].

**Alternatives.** Not applicable.

**Standard practice.** Cite measured Ms(ε) for Heusler films if "commonly reported" is meant.

**Strongest reading.** One first-principles study of Co2FeAl finds the opposite sign, with a much smaller size. A commonly reported experimental trend is not documented.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 1; C-003; C-004; C-005
- **Would settle it:** References with measured Ms(ε) on Heusler films, or a stoichiometric control.
- **Summary:** Only [24] supports the trend, as a small effect in a calculation; [25] is on Co/Pt transport and [26] is a sensor review without such data.

### C-04: Ku quantifies the strain-dependent anisotropy

**Claim (verbatim).** "The strain-dependent anisotropy is quantified through the uniaxial anisotropy constant Ku , extracted from the hard-axis saturation field." (p. 3; Fig. 4(b))

**Internal evidence.** The supplement computes Ku = µ0 Hs Ms/2 from SQUID loops, which are in-plane and out-of-plane (Fig. S8). Shape anisotropy alone, µ0 Ms²/2, compared with Fig. 4(b), in 10^6 J/m³:

| Strain | µ0Ms²/2 | Ku plotted | Ratio |
|---|---|---|---|
| 0 | 0.66 | 0.88 | 1.34 |
| +0.25% | 0.40 | 0.51 | 1.27 |
| −0.25% | 0.85 | 0.96 | 1.13 |

So Ku mostly follows Ms². The in-plane anisotropy that bending controls is visible in the MOKE hard-axis loop: at +0.12%, ½ × 9.5e5 A/m × 0.030 T = 1.4 × 10^4 J/m³, against 6.55 × 10^5 plotted, a factor of 46. The MOKE hard-axis field also rises with tension (about 5, 10, 30, more than 30 mT), while Fig. 4(b) falls.

The Fig. S8 field axis must also be wrong: a film with µ0Ms = 1.3 T cannot saturate out of plane at 13 mT. The plotted Ku implies Hs of 1.3–1.7 T, so the axis is probably in kOe.

**Literature.** Extraction from the in-plane anisotropy field under bending is the method of the paper cited for comparison [C-001].

**Alternatives.** An in-plane anisotropy of 10^6 J/m³ would need a hard-axis field near 1.7 T; the MOKE loops exclude it.

**Standard practice.** In-plane hard-axis loops at each strain (P-24). The data exist in Figs. 2 and S6.

**Strongest reading.** Ku as plotted describes the field needed to pull the magnetization out of the film plane. It does not measure strain-induced anisotropy.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(b), p. 5; paper: Figs. S6(d), S8; paper: supplement S7
- **Would settle it:** Ku from the in-plane hard-axis MOKE loops, taken to saturation at all strains.
- **Summary:** Ku near 10^6 J/m³ is the out-of-plane shape anisotropy; the in-plane strain anisotropy in the paper's own loops is about 50 times smaller and moves the other way.

### C-05: Shape of Ku against strain

**Check.** Fig. 4(b): tension 0.88, 0.72, 0.655, 0.507; compression 0.88, 0.81, 0.77, 0.96 (10^6 J/m³). What the quantity represents is judged in C-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(b)
- **Summary:** The sentence describes the plotted values correctly, whatever Ku means.

### C-06: Value of the magnetostriction coefficient

**Claim (verbatim).** "The extracted value λ = 4.8 × 10−6" (p. 3; Fig. 4(c))

**Internal evidence.** The supplement uses Ku = (3/2) λσ. The line in Fig. 4(c) runs from 0.72 × 10^6 J/m³ at 6.5 to 0.505 × 10^6 at 53.5. The axis reads "Stress(σ)", without a unit.

- If the axis is in MPa: slope = −0.215e6 / 47e6 = −4.6 × 10^-3, so λ = −3.0 × 10^-3.
- With stress recomputed from supplement S2 (E = 234 GPa, ν = 0.33): σ = 79 MPa at 0.03% and 656 MPa at 0.25%, so λ = (2/3)(−0.215e6 / 577e6) = −2.5 × 10^-4.

Neither has the sign or size of 4.8 × 10^-6. The two stress scales differ by a factor of 12. The line also does not pass through zero, as the formula requires. A unit slip could change the power of ten but not the sign: the plotted slope is negative.

A check the other way: λ = 4.8 × 10^-6 with 315 MPa gives K = 2.3 × 10^3 J/m³ and an in-plane saturation field of 4.8 mT at +0.12%. The loop in Fig. S6(d) saturates near 30 mT.

**Literature.** See C-07.

**Alternatives.** Compression data or another analysis may have given 4.8 × 10^-6; none is shown.

**Standard practice.** Fit of in-plane anisotropy against stress, with uncertainty (P-24).

**Strongest reading.** λ is positive (B-09). The in-plane loops suggest 2–3 × 10^-5, a rough estimate that uses the disputed Ms.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-04
- **Basis:** paper: Fig. 4(c), p. 5; paper: supplement S2, S8
- **Would settle it:** The fit inputs and units for Fig. 4(c), or λ recomputed from in-plane loops.
- **Summary:** The fitted line falls with stress, so it gives a negative λ of order 10^-4 to 10^-3 by the paper's own formula, not +4.8 × 10^-6.

### C-07: λ agrees with earlier reports

**Claim (verbatim).** "is consistent with previous reports" (p. 3)

**Internal evidence.** No values from the cited works are quoted.

**Literature.** [47] measures 13.8 × 10^-6 for Co2FeAl on Kapton [C-001], 2.9 times the value here. [48] calculates polycrystalline values for Co2FeAl of roughly 15–30 × 10^-6 (Fig. 3b) and compares them with [47] [C-002].

**Alternatives.** A real composition effect could lower λ; it would be a difference, not agreement.

**Standard practice.** Quote the reference values and uncertainties.

**Strongest reading.** The sign agrees and the order of magnitude is similar for a different composition.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** C-06
- **Basis:** paper: p. 3; C-001; C-002
- **Would settle it:** A stated uncertainty on λ and the reference values side by side.
- **Summary:** Same sign and rough size, but the cited values for Co2FeAl are about 3 to 6 times larger.

### C-08: In-plane anisotropy dominates

**Check.** Shown at three strains. The comparison is independent of the field scale, which is mislabelled (see C-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S8
- **Summary:** In-plane loops saturate at once and out-of-plane loops need a much larger field, at 0 and ±0.25%.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: none
