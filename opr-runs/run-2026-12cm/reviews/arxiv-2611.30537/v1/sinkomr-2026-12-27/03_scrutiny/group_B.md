# Phase 3: Group B, Observed correlations

### B-01: Diffuse rings in [100]

**Check.** Fig. 1c (enlarged) shows overlapping diffuse rings between the Bragg spots, and Fig. 1d shows them in the reconstructed volume.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Rings are visible in the raw zone-axis patterns.

### B-02: Morphology differs from common DRX

**Check.** Ji et al. (read as arXiv:1806.06096v1) show diffuse patterns for Li1.2Mn0.4Ti0.4O2 and Li1.2Mn0.4Zr0.4O2 along [100], [110] and [111] that lack the ring pattern of Fig. 1c [C-002]. The comparison is by eye, and the paper's Fig. 1e is a model, not data.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The published Ti- and Zr-Mn rocksalt patterns look different.

### B-03: 3D-ΔPDF resolves both kinds of correlation

**Claim (verbatim).** "Here, we use three-dimensional electron diffuse scattering and three-dimensional difference pair distribution function (3D-ΔPDF) analysis to resolve occupational and displacive correlations in the model lithium-rich rocksalt Li2.5TiO3F0.5." (Abstract, p. 1)

**Internal evidence.** Fig. 1f shows positive and negative peaks at cation vectors and dipolar features at the cation-anion vector; Supplementary Fig. 10 reproduces them.

**Literature.** Box integration isolating substitutional correlations follows Roth et al. [C-006]; electron 3D-ΔPDF has been demonstrated before [C-007], where dynamical scattering is noted as unresolved.

**Alternatives.** Dynamical or inelastic scattering and punch residuals could distort amplitudes. The match between two crystallites of different size argues against strong thickness effects for the main features.

**Standard practice.** No simulation of dynamical effects and no noise map are given (P-3, P-7). Needed for amplitudes, not for signs.

**Strongest reading.** Signs and positions of the main correlations are resolved; amplitudes are qualitative.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f; Supplementary Fig. 10; C-006; C-007
- **Summary:** The maps show signed peaks and dipolar features, reproduced on two crystallites.

### B-04: Box integration removes displacement

**Check.** Roth et al. state that integral amplitudes relate only to substitutional disorder [C-006]. Supplementary Fig. 4 shows the 7×7×7 boxes enclosing the features; no test of box size is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Established property of the integrated 3D-ΔPDF.

### B-05: Integration error is small

**Claim (verbatim).** "Hence, we can be confident in the signals we observe at (½, ½, 0) and (1, 0, 0) as they are much stronger than the (½, 0, 0) signal." (Results, p. 4; Fig. 1f)

**Internal evidence.** I read the box colours of Fig. 1f against its colour bar (about ±0.02): (½½0) = +0.75; (100) = -1.0 (end of scale, so at least 1); (½00) = -0.40; (1,½,0), also a cation-anion vector, = +0.24; (110) = +0.13. The text calls the (½00) value slight.

**Literature.** None needed.

**Alternatives.** If errors of ±0.4 apply to every box, (100) is secure, (½½0) less so, and (110) and farther boxes are not measured.

**Standard practice.** Quote integrated values as numbers with an uncertainty taken from all null vectors (P-7).

**Strongest reading.** The (100) sign is secure and the (½½0) sign very likely; their sizes carry large uncertainty.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f
- **Would settle it:** A table of integrated values with uncertainties, including every cation-anion vector.
- **Summary:** The null features are about 0.4 and 0.24 of full scale, so (½½0) exceeds the error by less than a factor of two.

### B-06: Like first, unlike second neighbours

**Claim (verbatim).** "We identify an unusual combination of like-cation first-neighbour and unlike-cation second-neighbour preferences" (Abstract, p. 1; Results, p. 4)

**Internal evidence.** Integrated map: positive at (½½0), strongly negative at (100). Both appear on the second crystallite.

**Literature.** Liu et al. treat this regime theoretically [C-001]; DRX reports mostly find Li-TM mixing at first neighbours, as summarized there.

**Alternatives.** Anion-anion pairs share these vectors but O and F scatter nearly alike. Integration error is up to 0.4 of full scale (B-05), below both values.

**Standard practice.** Warren-Cowley values with uncertainties would normally be refined from the data (P-8); none are given, so only signs are established.

**Strongest reading.** The two signs; not the magnitudes.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f; Supplementary Fig. 10
- **Summary:** Both integrated signs are visible on two crystallites.

### B-07: Anions move towards Ti

**Claim (verbatim).** "the asymmetric positive and negative lobes are consistent with displacement of the local position of X towards Ti and away from Li." (Results, p. 4)

**Internal evidence.** In Fig. 1f the positive lobe lies inside and the negative lobe outside ½ cell. Turning on the anion shift changes the model as observed (Supplementary Figs. 8, 11). The X-ray PDF first peak is about 0.1 Å below the average-model peak (Fig. 2f, read ±0.03 Å).

**Literature.** The paper attributes it to Ti-X bonds being shorter than Li-X bonds; its ionic-radius reference was not checked.

**Alternatives.** Cation shifts could mimic part of the dipole; the independent X-ray peak shift makes short Ti-X distances the ordinary reading.

**Standard practice.** No refined magnitude or uncertainty (P-8).

**Strongest reading.** The direction of the shift; the 0.1 Å magnitude is approximate. In my rebuild of the displacement model the mean Ti-X and Li-X distances are 1.98 and 2.08 Å against 2.05 Å ideal.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1f; Fig. 2f, g; Supplementary Figs. 8, 11
- **Summary:** Lobe order, model sweep and the X-ray PDF first peak all point to shorter Ti-X distances.

### B-08: Which vectors carry displacement

**Check.** At (½½0) the experimental peak is nearly symmetric; at (100) the negative core sits slightly beyond 1 cell with a weak positive lobe inside (Fig. 2b, enlarged).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The unintegrated map shows this.

## Group B summary

- Verdicts: 7 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-06
- Registry changes made in this phase: none
