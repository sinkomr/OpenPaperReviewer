# Group F: Quality factor

### F-01: Q rises with solid film thickness

**Claim (verbatim).** "we find that the quality factor smoothly increases (by up to 2×) with neon film thickness" (V, p. 4; Fig. 4 (solid films))

**Internal evidence.** Fig. 4 circles rise smoothly between about 0.1 and 2 µm in both modes. The factor is 1.9 for the differential mode and 1.4 for the common mode. All points are on one device; the baseline question is in F-03.

**Literature.** [C-015] also sees internal Q improve with neon (NbTiN, mK).

**Alternatives.** Coupling or background changes with loading, or a temperature offset between points.

**Standard practice.** Fit method not stated (P-14). (P-5, P-14)

**Strongest reading.** For solid films at 23.5 K the fitted loaded Q rises with inferred thickness.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Solid-film points rise from 0.46 to 0.89 ×10^3 (differential) and 0.27 to 0.38 (common).

### F-02: Same rise for liquid films

**Claim (verbatim).** "for both liquid and solid films (Fig. 4)" (V, p. 4)

**Internal evidence.** Differential squares lie between 0.81 and 0.90 ×10^3 from 0.9 to 100 µm with no trend (0.84 at 0.9 µm, 0.83 at 30 µm); common squares are flat at 0.37 ×10^3.

**Literature.** Not a literature question.

**Alternatives.** Below 0.8 µm no liquid data are plotted, so a rise there is neither shown nor excluded.

**Standard practice.** P-4. (P-4)

**Strongest reading.** Liquid-covered resonators follow the solid-film values at the same thickness, on the high-Q plateau.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Would settle it:** Measure Q for liquid films below 1 µm.
- **Summary:** Liquid points sit on the solid-film plateau above 0.8 µm and do not themselves show a rise with thickness.

### F-03: Two-fold increase

**Claim (verbatim).** "We also observe a two-fold increase in the quality factor of the resonators at the level of 103 with added neon" (Abstract; V, VI)

**Internal evidence.** Differential 0.46 to 0.89 ×10^3, common 0.27 to 0.38. Fig. 5 gives loaded Q of the differential mode about 0.68 ×10^3 at 23.5 to 26 K, the temperatures of Fig. 4; against that value the thick-film gain is about 1.3, and a 20 nm film would have lowered Q by a third. Fig. 5 does not say which cooldown or cell condition it shows. The common mode agrees between the two figures.

**Literature.** None for this device.

**Alternatives.** A different cooldown, drive power or fitting background for Fig. 5; a real loss added by the first neon.

**Standard practice.** No bare point in Fig. 4 (P-5); no fit description (P-14). (P-2, P-3, P-5, P-14)

**Strongest reading.** Within the Fig. 4 data set, the differential Q nearly doubles and the common Q rises by about 40 % from about 20 nm to a few µm.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4, 5
- **Would settle it:** Plot the bare-cell Q of the same cooldown on Fig. 4, or say why Fig. 5 differs.
- **Summary:** Holds for one mode relative to its thinnest-film point; the other rises 1.4 times, and Fig. 5 shows a bare differential Q far above Fig. 4's baseline.

### F-04: CeO2-only model rejected

**Claim (verbatim).** "A dielectric loss model attributing all the loss to the decreasing participation ratio of the CeO2 buffer layer is insufficient to explain the data" (Fig. 4 caption; V, App. C)

**Internal evidence.** Fig. 6b: buffer δp about −3 to −8 %; the model line rises at most about 7 % against 93 % observed. The jagged points suggest mesh noise of a few percent, which does not matter here.

**Literature.** [C-003] gives the participation framework.

**Alternatives.** A wrong CeO2 permittivity is covered by the shaded band.

**Standard practice.** Appropriate. (P-15)

**Strongest reading.** The buffer layer losing participation cannot by itself produce the rise.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The buffer participation falls by under 10 %, far too little for a 90 % rise in Q.

### F-05: Dielectric loss ruled out

**Claim (verbatim).** "rule out dielectric loss as the limiting factor" (Abstract; V, VI)

**Internal evidence.** With Eq. 1 and fixed qi, no lossy region in Fig. 6b loses more than about 10 % of its participation (surface gains), so no choice of qi gives a factor near two. This goes beyond the CeO2 case the paper plots, and supports the conclusion for dielectric filling. It assumes the qi do not change. Section V also cites conductor loss as typical of YBCO [18, 19], and the small surface participation would need a large loss tangent to set Q near 500; participations are not given, so this cannot be checked.

**Literature.** [C-015] finds Q gains that persist after neon removal and reads them as surface cleaning (NbTiN). The paper cites this as a possibility [21].

**Alternatives.** Neon passivating or altering a lossy surface; a lossy adsorbate; coupling or background changes.

**Standard practice.** No measurement separates channels (P-6). (P-6, P-15)

**Strongest reading.** Dielectric filling with unchanged loss tangents does not explain the increase.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: V, Figs. 4, 6b
- **Would settle it:** Vary temperature or power to separate loss channels, or coat and then remove neon and re-measure.
- **Summary:** Redistribution of field among materials of fixed loss is excluded; neon changing a surface loss tangent, and the origin of the absolute Q, are not tested.

### F-06: Conductor-limited YBCO

**Check.** [C-012]: conductor losses dominate, with Q saturating below 40 K; its internal Q reaches about 9100, ten times that here. [C-013] (abstract) concerns surface impedance only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** [19] states conductor loss dominates in high-Tc resonators; it does not explain why neon would change it.

### F-07: Films that lower loss

**Check.** [C-014] attributes an average 8 % loss reduction under solid hydrogen to terahertz absorption; [C-015] proposes surface cleaning by neon.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both sources report these.

## Group F summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
