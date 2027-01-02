# Group C: ligand model

Reviewer digitization used below: Fig. 2b and 2d curves from the embedded 4299-pixel image. It reproduces the paper's correlations (Pb-Sn 0.74 against 0.75; full one-layer model 0.64 against 0.66).

### C-01: model matches the ddPDF

**Claim (verbatim).** "The calculated differential PDF of this simple model matches well with the experimental ddPDF." (p. 2)

**Internal evidence.** The stated PCC is 0.66 over 3-8 Å, the window used to select the ligand poses. Digitized one-layer model against data: 0.64 at 3-8 Å, 0.12 at 8-15 Å, -0.02 at 10-30 Å. The SI states that the calculated PDF is stretched below 4.5 Å with diffpy.morph (SI p. 6), inside the scoring window. The first Sn-S peak is at about 2.35 Å in Fig. 2c and about 2.0 Å in Fig. 2d, a shift that a bond length should not take. The amplitude is rescaled freely. For comparison, a single cosine fitted to the data has PCC 0.86 at 3-8 Å (it has four fitted parameters, so it is a yardstick, not a rival structural model).

**Alternatives.** Agreement in a narrow window can arise from any scatterer at a suitable height above a PbS lattice (Fig. 3). Shifted copies of the Pb-Sn curve reach PCC up to 0.5 against the data at 3-8 Å.

**Standard practice.** Report agreement over the whole range and against competing models (P-14).

**Strongest reading.** The model reproduces several features between about 4.5 and 8 Å and does not describe the data beyond 8 Å.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** A-02
- **Basis:** paper: Fig. 2b-d, Fig. S4e, SI p. 6
- **Would settle it:** a fit scored over the full range, without the stretch, with residuals shown.
- **Summary:** Agreement is confined to the selection window; a stretch is applied below 4.5 Å.

### C-02: radial alignment and bidentate binding

**Claim (verbatim).** "Comparison with a PbS NC model decorated with Sn2S64– ligands indicates ligands are aligned ∼radially, suggesting bidentate binding." (abstract)

**Internal evidence.** The single-ion screen (Fig. S4a) prefers low tilt: the 95th percentile region lies below about 22°. But the best bin reaches a mean r of only 0.505 (legend of Fig. S4a), the 90th percentile region used for the model extends to about 40°, and the preferred region touches the 6.5 Å search limit. The 80-ligand models from three percentile regions look broadly similar (Fig. S6) and only the best PCC is quoted. Model and data agree only at 3-8 Å (C-01).

**Literature.** Ref. 3 is on CdSe, reports that thiostannates keep a tetrahedral SnS4 motif, and notes lower adaptability of Sn2S6⁴⁻ to the surface from its rigid rings, while reporting from DFT on CdSe (100) that the ligand still maximizes its denticity by distorting its SnS4 tetrahedra [C-001]. That makes multidentate binding plausible; it is not a measurement on PbS (111). An NMR study by overlapping authors finds Sn2S6⁴⁻ is the only species in NMF solution [C-002], which supports the choice of ion.

**Alternatives.** Monodentate binding, bound SnS4 units, other adsorption sites (every ion is centred over a Pb pair by construction), and core residual (A-02). None is compared at the NC level. Binding denticity is assumed by the placement and is not a fitted quantity.

**Standard practice.** Compare competing binding geometries in the full model (P-14); keep optima inside the search range (P-15).

**Strongest reading.** Given intact Sn2S6⁴⁻ centred over Pb pairs, near-normal orientations of the Sn-Sn axis score better than strongly tilted ones at 3-8 Å. Bidentate binding is not tested.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S4a, Fig. S6, SI p. 5; C-001
- **Would settle it:** full-range fits of monodentate, bidentate and SnS4 models, or Sn K-edge EXAFS on these PbS NCs.
- **Summary:** Low tilt is preferred within an assumed geometry; binding mode is not discriminated.

### C-03: Pb(111) to terminal S distance of 3-3.5 Å

**Claim (verbatim).** "The best distance between the Pb (111) surface of the NC and the terminal S atoms on the ligand ion is found to range from ∼3-3.5 Å" (p. 3)

**Internal evidence.** The screen covers ion-centre distances of 5-6.5 Å (SI p. 4). In Fig. S4a the 85th and 90th percentile outlines reach the 6.5 Å edge, and the map is still high there. With terminal S about 3 Å below the ion centre for an upright ion (Sn-Sn about 3.5 Å, Sn-S about 2.3 Å), 6.0-6.5 Å corresponds to about 3.0-3.5 Å.

**Alternatives.** Larger distances were not searched.

**Strongest reading.** Distances below about 2.9 Å score poorly; the upper bound of 3.5 Å comes from the search limit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-01
- **Basis:** paper: Fig. S4a, SI p. 4
- **Would settle it:** repeat the screen with the range extended to at least 8 Å.
- **Summary:** The preferred region runs into the edge of the search range.

### C-04: tilt ≲25°

**Claim (verbatim).** "The tilt of the ligand’s long axis relative to the (111) surface normal is ≲ 25◦ and trends higher for smaller distances" (p. 3)

**Internal evidence.** The 95th percentile region in Fig. S4a stays below about 22°. The 90th percentile region, which the SI says is used to interpret the data, extends to about 38-40°. A trend of higher tilt at smaller distance is visible in the 95th percentile region but not clearly in the 90th.

**Strongest reading.** Tilts in the adopted model are up to about 40°, with the best-scoring bins below about 20°.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S4a, SI p. 6
- **Would settle it:** a tilt distribution with its range for the adopted model.
- **Summary:** The bound fits the 95th percentile region, not the 90th used in the model.

### C-05: 90th percentile model scores best

**Check.** SI p. 6 reports PCC 0.66 for the 90th percentile model as the best of those built; the digitized value is 0.64. The other scores are not listed, and the SI mentions an 80th percentile case that Fig. S6 does not show.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The quoted score is reproduced; the other scores are not given.

### C-06: Pb-Sn pairs dominate

**Claim (verbatim).** "Calculated partial PDFs show that the oscillatory signal is dominated by nanocrystal-Pb to ligand-Sn correlations." (abstract)

**Internal evidence.** Fig. 2c shows Pb-Sn as the largest partial beyond about 3.5 Å, with Pb-S(ligand) next. Pair weights (Z of 82 × 50 against 82 × 16) agree with this.

**Alternatives.** As a statement about the calculated partials it does not depend on the fit quality.

**Strongest reading.** As written, for the model. Attribution of the measured signal is C-07.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The plotted partials and scattering weights agree.

### C-07: the measurement reports Sn positions

**Claim (verbatim).** "so that the measurement principally reports the positions of the ligand Sn atoms relative to the underlying periodic Pb sublattice." (p. 2)

**Internal evidence.** Rests on the Pb-Sn PCC of 0.75 at 3-8 Å. Digitized: 0.06 at 8-15 Å. That the single partial scores above the full model means the other partials, which must be present, worsen agreement.

**Alternatives.** Core residual (A-02), which also carries lattice periodicity.

**Strongest reading.** If the model is right, the Pb-Sn term would dominate; the data support this only loosely at 4.5-8 Å.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-02, C-01
- **Basis:** paper: Fig. 2b-c
- **Would settle it:** an element-specific measurement (Sn anomalous or isomorphous contrast) of the same solutions.
- **Summary:** A property of the model is applied to data it matches only in a narrow window.

### C-08: one layer suffices

**Check.** Fig. 2d shows the one- and two-layer curves nearly the same at 3-8 Å (PCC 0.66 against 0.61). This is sufficiency within that window only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A second layer changes little in the scored window.

### C-09: insensitivity to further ions

**Claim (verbatim).** "If there are additional Sn2S64– ions associated to the NC beyond the bound layer, the ddPDF is insensitive to them." (p. 4)

**Internal evidence.** The two-layer model gives a similar 3-8 Å shape and a slightly lower PCC (Fig. 2d), with visible differences beyond 15 Å. The text also cites the salt independence (B-03); added salt is subtracted as background and need not add bound-shell ions, so it does not test this.

**Strongest reading.** At 3-8 Å, a second ordered layer of this kind would not be distinguished.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, Fig. S3b
- **Would settle it:** a sensitivity estimate against noise and subtraction uncertainty.
- **Summary:** The model test supports weak sensitivity; the salt test does not bear on it.

### C-10: further layers already disordered

**Claim (verbatim).** "which suggests that they are already significantly disordered." (p. 2)

**Internal evidence.** The paper's own second layer is oriented in the same tilt range as the first and is still barely distinguishable (Fig. 2d). Insensitivity to an ordered layer cannot indicate disorder.

**Strongest reading.** The data do not constrain the order of further ions.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d, p. 4
- **Would settle it:** a measurement shown to detect an ordered second layer.
- **Summary:** An ordered second layer would look the same.

### C-11: K+ and (100) facets matter little

**Check.** Figs. S7 and S5 show nearly coincident curves; (100) occupancy changes some peak heights slightly.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The plotted sensitivity tests show small changes.

## Group C summary

- Verdicts: 4 Supported, 6 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-06
- Registry changes made in this phase: none
