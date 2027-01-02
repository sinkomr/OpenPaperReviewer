# Phase 3: Group E, before and after on s3

### E-01: s3 values before and after

**Claim (verbatim).** "before cutting, device s3 exhibits a two-terminal resistance of around 0.986 ℎ/𝑒 at 2 K under an external magnetic field |𝐵| > 6 T and a backgate voltage of 33 V. After cutting, the quantized transport persists, with the two-terminal resistance reaching ∼ 0.980 ℎ/𝑒" (p. 8)

**Internal evidence.** Fig. 3e,f: plateaus near 0.98 at |B| > 7 T before and after (pixel reading of the after trace 0.97-0.99; some field dependence near ±12 T). Both values are below h/e², as in D-03, so they carry a systematic offset of about 1.4% and 2.0% at least; the 0.6% before/after difference is within that. Both traces also dip to about 0.4 h/e² near ±4.5 T, which one chiral channel cannot produce and the paper does not discuss; it indicates parallel conduction or a measurement artifact in the transition region. The dip is outside the quantized range and looks the same before and after, so it does not itself bear on the effect of the cuts.

**Literature.** No external source needed.

**Alternatives.** Parallel bulk conduction lowering a larger series value toward h/e²: Rxx was not reported for s3, so this is not excluded by data, though a field-independent plateau over 6-12 T argues against it.

**Standard practice.** P-2, P-8, P-14: gate voltages differ (33 V, 12 V) and no gate sweeps are shown.

**Strongest reading.** A near-h/e² two-terminal plateau is present before and after.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c-f
- **Summary:** The stated values match the plotted plateaus to within their precision.

### E-02: origin of the gate-voltage change

**Claim (verbatim).** "The difference in the operating backgate voltage may result from the Fermi level shift induced by environmental exposure during the ex situ AFM cutting process." (p. 8)

**Internal evidence.** Hedged suggestion; no gate sweeps before or after, and the exposure conditions are not given.

**Literature.** Air exposure changes the MnBi2Te4 surface (oxide formation, work function 4.4 to 4.0 eV) [C-005], so the mechanism is plausible.

**Alternatives.** Thermal cycling, charge trapping in SiO2, or damage near the cuts.

**Standard practice.** P-14: Rxx or two-terminal resistance against Vg before and after.

**Strongest reading.** A possibility, not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8; C-005
- **Would settle it:** Gate sweeps before and after cutting.
- **Summary:** Plausible but no evidence in the paper.

### E-03: strong evidence of immunity from s3

**Claim (verbatim).** "The survival of the well-quantized resistance plateau, despite this invasive physical modification, provides strong evidence that the topological chiral edge states are immune to such engineered geometric deformations." (p. 8)

**Internal evidence.** The plateau persists (E-01). Ideal two-terminal resistance is h/e² for any connected single-channel loop; for one field sign the current must pass slit s3-B, shown to be through (Fig. S6), so backscattering there large enough to raise R by several percent is excluded. Limits: one device; only one two-terminal pair; no Rxx or Ryx for s3; gate voltage changed; s3-A is only about 0.7 µm long; plateaus sit 1.4% and 2.0% below h/e²; an unexplained sub-h/e² dip near ±4.5 T lies outside the quantized range and is unchanged by cutting.

**Literature.** Expected from edge-state theory [C-001].

**Alternatives.** Parallel conduction compensating added series resistance (not excluded without Rxx).

**Standard practice.** P-3, P-14: four-terminal data before and after at matched carrier density.

**Authors' best reply.** Same device, same plateau, with a through-cut (s3-B) on one chiral path, and multi-terminal data on s2 and s4 (pp. 6-7, Fig. S2). This shows persistence; s2 and s4 have no before data or depth profiles, and s3 has no Rxx or gate sweeps.

**Strongest reading.** The near-h/e² two-terminal plateau of one device is retained after two slits, at the few-percent level.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, S6; p. 8
- **Would settle it:** Rxx, Ryx and three-terminal data on one device before and after cutting, with gate sweeps.
- **Summary:** Persistence is shown; 'strong' rests on one two-terminal comparison with uncontrolled gate condition.

### E-04: dashed line as h/e²

**Claim (verbatim).** "The dashed lines denote the quantized value ℎ/𝑒 ." (Fig. 3 caption, p. 7)

**Internal evidence.** Pixel measurement of a 600 dpi render against the panel's own axis ticks: the dashed line is at about 0.98 h/e² in Fig. 3e and about 0.95 h/e² in Fig. 3f (reading uncertainty about ±0.01), not 1.00. In 3f the data (0.97-0.99) lie on or above the line, although they are below h/e².

**Literature.** Not applicable.

**Alternatives.** A plotting slip is the ordinary explanation; the review draws no inference about its origin.

**Standard practice.** P-10.

**Strongest reading.** The line marks an approximate plateau level.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3e,f (axis ticks against dashed line)
- **Would settle it:** Replot with the line at 1.000.
- **Summary:** The lines captioned h/e² are drawn below 1 on the figure's own axis.

### E-05: width of cut s3-A

**Claim (verbatim).** "Cut-s3-A 10" (Table S2, p. 25, trench width in nm)

**Internal evidence.** Fig. S3d shows the s3-A slit with a 500 nm scale bar; the dark line spans about 0.1 µm (about ±0.04 µm given the blur), roughly ten times the tabulated 10 nm. The tabulated length (0.7 µm) agrees with the image and caption.

**Literature.** Not applicable.

**Alternatives.** Blur broadens the image, but a 10 nm slot would barely be resolved and an AFM tip tends to make narrow trenches look narrower rather than wider.

**Standard practice.** P-9.

**Strongest reading.** The slit is narrow, of order 100 nm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S3d, Table S2
- **Would settle it:** A calibrated line profile across s3-A.
- **Summary:** Tabulated width disagrees with the paper's own image by about an order of magnitude.

## Group E summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: E-04 and E-05 added (figure reference line; table width)
