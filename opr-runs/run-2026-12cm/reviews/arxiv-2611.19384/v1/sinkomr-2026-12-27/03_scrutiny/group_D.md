# Group D: Pore size and uniformity

### D-01: Simulated field uniformity against pore size

**Claim (verbatim).** "These results suggest that pore size governs not only the pressure-induced electric-field enhancement but also its spatial uniformity." (§2.4)

**Internal evidence.** Fig. 3A uses colour limits 2–4×10⁵ V/m and strains 20–95 %; Fig. 3B uses 2.5–5×10⁵ V/m and 0–90 %. The uniform look of the 90 % small-pore map can come from clipping at the top of its scale. The strains also exceed what the material allows: from the recipe (3.0 g BaTiO3, 1.65 g PDMS, 4.5 g citric acid) and handbook densities assumed here (6.0, 1.03, 1.66 g/cm³), porosity is about 0.56, so strain near full pore closure is about 0.56 in confined compression; ±20 % on densities keeps it below 0.66. Independently, C ∝ ε/d with ε not falling means 95 % strain needs C/C0 ≥ 20, while Fig. 2B reaches 235/20 ≈ 12 (2:1) and 56/11 ≈ 5 (no filler). This second argument assumes the measured electrode lay wholly or mostly under the indenter; its area is not stated. The first does not: PDMS is close to incompressible, and a layer about 1 mm thick under a 15 mm indenter has little room to flow sideways.

**Literature.** Smaller features averaging out over a fixed layer thickness is expected physics; no source is cited.

**Alternatives.** Differences in modelled porosity, thickness, domain size and colour scale could each produce the visual difference.

**Standard practice.** P-14, P-8.

**Strongest reading.** A smaller pore-to-thickness ratio should give a smoother field at the emitter; the size of the effect is not quantified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3A, B; Fig. 2B; §4 recipe
- **Would settle it:** Plot field standard deviation over mean for both models at equal porosity, strain (≤ porosity) and scale.
- **Summary:** Qualitative trend is plausible; maps use different scales and strains, and strains beyond the porosity.

### D-02: Two pore sizes fabricated and imaged

**Check.** Fig. 3C, D show two visibly different pore-size distributions. The images look like transmitted-light micrographs, not SEM; their scale bars carry no value; §4 gives one recipe and no particle sizes, porosity or thickness for either type.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3C, D; §4
- **Would settle it:** Citric-acid size fractions, measured size distributions, porosity and thickness of both layers.
- **Summary:** Two pore populations are visible, but their sizes, porosity and fabrication are not documented.

### D-03: Fewer emission deficiencies with small pores

**Claim (verbatim).** "Pore-size engineering further suppresses local emission deficiencies" (Abstract)

**Internal evidence.** Fig. 3E, F show darker blotches in the large-pore disc at 1697 kPa; Fig. 3G, H show a smaller non-emissive fraction for small pores at high pressure (bars about 0.2 against under 0.05); Fig. 3J shows missing array elements with large pores. The threshold that defines non-emissive is not given. At 565 kPa the large-pore device is the brighter one.

After a smooth brightness trend is removed, the grey-level CV of the small-pore disc at 1697 kPa is about half that of the large-pore one (see D-04).

**Literature.** No outside source needed.

**Alternatives.** The two layers may differ in porosity, thickness or capacitance, which would change the overall drive on the emitter; capacitance curves for them are not shown (P-5).

**Standard practice.** One device per type, no repeats (P-11).

**Strongest reading.** In the pair of devices shown, the small-pore one has fewer dark patches at high load.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3E–H, J; §4
- **Would settle it:** Several devices of each pore size matched in porosity and thickness, with a stated threshold.
- **Summary:** Visible in one pair of devices; pore size is not isolated from other differences.

### D-04: Ninefold reduction in CV

**Claim (verbatim).** "At approximately 1.70 MPa, the CV decreased from 0.08 for the large-pore device to 0.009 for the small-pore device…" (§2.4)

**Internal evidence.** Fig. 3I plots about 0.072 and 0.008. The images that the figure summarizes do not show this. From the page rendered at 395 dpi, grey-level standard deviation over mean at 1697 kPa, after subtracting the dark background, inside circles of 0.85, 0.65 and 0.40 of the disc radius is 0.20, 0.16, 0.11 (large) and 0.18, 0.13, 0.10 (small). Averaging in blocks to suppress pixel noise gives 0.18, 0.15, 0.10 and 0.17, 0.12, 0.09. The ratio is about 1.1–1.2, and the small-pore disc has a visible brightness gradient. A CV of 0.009 would be 1.3 grey levels on a mean of 140. A gamma-encoded image compresses variation, so linear intensity would give a larger CV, not a smaller one. At 565 kPa the same procedure gives values (0.2–0.5) of the order plotted. The most favourable processing tried, removing a fitted smooth (quadratic) brightness trend from each disc, gives 0.15, 0.11, 0.09 (large) and 0.067, 0.055, 0.045 (small): a ratio of about 2, with the small-pore value still five or more times 0.009.

**Literature.** No outside source needed.

**Alternatives.** The plotted CV may come from flat-field-corrected or raw frames, a much smaller region or a thresholded map; none is described. The published panels are compressed and may be contrast-adjusted, which this measurement cannot undo.

**Standard practice.** P-6, P-13: region, dark subtraction, saturation and definition are all unstated; one device per type (P-11).

**Strongest reading.** The small-pore device is somewhat more uniform, with fewer sharp dark patches; at most about twofold on fine-scale variation in these panels.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 3E, F images at 1697 kPa against Fig. 3I
- **Would settle it:** Release the raw frames and analysis code and state the region used; recompute CV.
- **Summary:** The published 1697 kPa images give CV of about 0.1–0.2 for both devices, not 0.08 against 0.009.

## Group D summary

- Verdicts: 0 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
