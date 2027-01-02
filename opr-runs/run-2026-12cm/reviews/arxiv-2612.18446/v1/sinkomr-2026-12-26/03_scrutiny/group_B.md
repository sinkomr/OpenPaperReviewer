# Group B: Micromagnetic simulation

### B-01: Material parameters and mesh

**Check.** l_ex = sqrt(2A/(mu0 Ms^2)) = 9.1 nm, so 4 nm cells are below it. Evidence: p. 4.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** l_ex = sqrt(2A/(mu0 Ms^2)) = 9.1 nm, so 4 nm cells are below it.

### B-02: Neglect of crystalline anisotropy

**Claim (verbatim).** "Magnetocrystalline anisotropy was neglected because shape anisotropy dominates the magnetic response of the elongated structure" (p. 4)

**Internal evidence.** No estimate is given. With K1 ≈ −1.1e4 J/m^3 (the textbook bulk value, recalled), 2|K1|/Ms = 2 × 1.1e4 J/m^3 / 4.8e5 A/m = 0.046 T. The shape scale mu0 Ms/2 = 0.30 T. The switching fields discussed are 0.03–0.07 T.

**Literature.** An atomistic study finds cubic anisotropy contributes significantly to barriers of moderately elongated magnetite nanocrystals [C-003]; those are far smaller and less elongated than these.

**Alternatives.** Grain orientation, which Fig. 1c shows to be textured, could raise or lower local nucleation fields.

**Standard practice.** A run with cubic K1 oriented as measured by 4D-STEM would settle the size (P-8). The paper states that grain-dependent anisotropy is not included.

**Strongest reading.** Shape sets the easy axis; switching fields may shift by an amount not small against 30 mT.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-003
- **Would settle it:** Repeat the loop with cubic anisotropy, oriented from the 4D-STEM map.
- **Summary:** Shape dominates the easy axis, but the cubic anisotropy field is comparable with the simulated 30 mT switching fields.

### B-03: Narrower antiparallel interval

**Claim (verbatim).** "The tomography-derived model reveals a substantially narrow field interval over which the two halves adopt an antiparallel magnetization configuration compared with a manually constructed model" (Abstract, sentence 3)

**Internal evidence.** Blue: plateau from 32.5 to 71.5 mT, 39 mT wide. Black: the descending branch goes from m_z ≈ 0.6 at about −27 mT to −0.93 by −37 mT, with one short step near −0.43. The ascending shelf near +0.67 (≈ +34 to +45 mT) is still much narrower. The interval itself is never quantified.

**Literature.** The blue values agree with those [30] reports [C-001].

**Alternatives.** Differences in parameters between the two runs could contribute; this bears on the cause (B-04), not on the two curves differing. Single field sweep, no relaxation-criterion test.

**Standard practice.** The claim is about model outputs and the plotted curves show it (P-6).

**Strongest reading.** As written: the two computed loops differ in this way.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; C-001
- **Summary:** The blue loop holds a plateau over about 39 mT; the black loop has no plateau near zero magnetization, and no step wider than about 10 mT on the descending branch.

### B-04: Geometry as the cause

**Claim (verbatim).** "The results demonstrate that minor geometrical features can substantially alter the magnetization-reversal pathway" (Abstract, sentence 6)

**Internal evidence.** Only two loops are compared. The twin is one particle; the other model was built from 2D projections in [30], of a different particle. Half lengths, volumes, gap width and overall size are not listed for either, so how "minor" the difference is cannot be judged. The paper's own solver settings for the older curve are not restated.

**Literature.** [30] gives the batch core size (485 ± 40 nm by 100 ± 10 nm) in its main text, but no half dimensions or gap width there; its simulation parameters are in an SI that could not be opened [C-001].

**Alternatives.** Different half volumes, gap, aspect ratios, total length, mesh or parameters could each change the loop. The twin also has through-holes and ragged inner surfaces (Fig. 2b), which are not small changes of shape.

**Standard practice.** A controlled study varies one feature at fixed everything else (P-3).

**Strongest reading.** A tomography-based geometry and an idealized one give very different simulated loops.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, p. 8
- **Would settle it:** Loops for the twin and for a smooth model with the same half volumes, lengths, gap and parameters; then add features one at a time.
- **Summary:** The two models differ in particle, dimensions and construction; no single minor feature is varied.

### B-05: Idealized-model numbers

**Claim (verbatim).** "two distinct switching events at 32.5 ± 0.5 and 71.5 ± 0.5 mT, producing a plateau at a normalized magnetization of approximately 0.04" (p. 5)

**Internal evidence.** Read at 600 dpi, the blue plateaus sit at ±0.060 ± 0.005. The fields agree with Fig. 2a.

**Literature.** [30] reports these fields, and m = 0.040 for the zero-field antiparallel state [C-001]; the plateau under an applied field rises slightly above that.

**Alternatives.** The text may quote the zero-field value.

**Standard practice.** Text and figure should agree (P-6).

**Strongest reading.** The switching fields hold; the plateau is about 0.06 where plotted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a, p. 5; C-001
- **Would settle it:** State the field at which 0.04 applies.
- **Summary:** The fields match the plot and [30], but the plotted plateau is at 0.060 ± 0.005, not 0.04.

### B-06: Saturation and surface deviations

**Check.** Panels c and g show patches concentrated on the ragged inner surfaces. Evidence: Figs. 2c, 2g.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Panels c and g show patches concentrated on the ragged inner surfaces.

### B-07: Field of state (e)

**Claim (verbatim).** "shown in Figures 2 (b-i) for applied fields of +100, −20, −30, −50, −100, 20, 30, and 50 mT" (p. 5)

**Internal evidence.** Marker (e) lies at −40 ± 1 mT on the axis; −50 mT is the labelled tick to its left. All other markers agree with the list.

**Literature.** Not a literature question.

**Alternatives.** A typographical error in either the list or the figure.

**Standard practice.** Text and figure should agree (P-6). The text's "At ±50 mT" sentence inherits the problem.

**Strongest reading.** State (e) is at the field the figure shows, −40 mT, or the figure is mislabelled.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a, p. 5
- **Would settle it:** Correct the list or the marker.
- **Summary:** Marker (e) in Fig. 2a is at −40 mT, not −50 mT.

### B-08: Antiparallel-like state near 30 mT

**Check.** Panels d and h show the right half reversed and much of the left half not; the right half is slightly shorter. Evidence: Figs. 2d, 2h.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Panels d and h show the right half reversed and much of the left half not; the right half is slightly shorter.

### B-09: Mechanism of reversal

**Claim (verbatim).** "The reversal process is governed by the interplay between dipole-dipole coupling and the shape anisotropy of the two ferrimagnetic halves" (Abstract, sentence 4)

**Internal evidence.** The model contains exchange within the magnetic cells, magnetostatics and Zeeman energy. No run isolates a half, changes the gap or removes the other half's stray field. Reversal in Fig. 2 is patchy, so local nucleation matters too.

**Literature.** [30] did isolate the coupling for its idealized model (one half alone switches at a different field) [C-001]; that does not carry over to this geometry.

**Alternatives.** Local nucleation at rough surfaces, or exchange through bridges between the halves (B-10), could set the fields.

**Standard practice.** An attribution needs a control run (P-3).

**Strongest reading.** In a model with these energy terms, both magnetostatic coupling and shape act; their relative importance for this particle is not measured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5, Fig. 2
- **Would settle it:** Simulate each half alone and the pair at several separations.
- **Summary:** Neither coupling nor shape is varied for the twin, so their roles are not separated from local non-uniform nucleation.

### B-10: Nonmagnetic gap

**Claim (verbatim).** "Because the halves are separated by a narrow nonmagnetic gap, direct exchange coupling between them is absent" (p. 5)

**Internal evidence.** p. 4 places nanometre crystallites with an [111] texture inside the gap, and Fig. 1c shows that strip indexed with the same structure as the halves; Fig. 1b shows material crossing the gap. The twin in Figs. 1d and 2 has an open gap. So "nonmagnetic" describes the model, and is not shown for the particle.

**Literature.** [30] treats the halves as separate [C-001].

**Alternatives.** The strip may be oxide of weak magnetization, or a projection overlap; neither is tested. The authors could reply that the reconstructed particle shows an open gap (Figs. 1d, 2b); that holds for the model, but no segmentation threshold is given and the orientation map may be of another particle.

**Standard practice.** Composition and magnetization in the gap would be measured, for example by EELS or from φ_M (P-10).

**Strongest reading.** The model has no inter-half exchange. Whether the particle has none is open, and this bears on the dipole-coupling premise.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4, Figs. 1b, 1c
- **Would settle it:** Fe and O mapping of a tomographic slice through the gap, and a model that keeps any bridges.
- **Summary:** The paper reports crystallites inside the gap; if magnetic they could bridge the halves by exchange.

### B-11: Cause of branch asymmetry

**Claim (verbatim).** "this small asymmetry is attributed to numerical discretization, finite field-step effects, and the selection of closely competing metastable configurations" (p. 5)

**Internal evidence.** The descending branch is essentially complete near −37 mT; the ascending one completes at +46 mT. The step is 1 mT.

**Literature.** None.

**Alternatives.** Metastability with path dependence is a plausible cause; discretization is testable and untested.

**Standard practice.** A mesh, step and damping convergence test (P-9).

**Strongest reading.** The loop is not inversion symmetric; why is not shown. It also indicates that single-sweep switching fields are uncertain at the several-mT level.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, p. 5
- **Would settle it:** Repeat the sweep from negative saturation and with 2 nm cells.
- **Summary:** The plotted completion fields differ by about 9 mT, far above the 1 mT step, and no mesh or step test is shown.

### B-12: Curvature as nucleation sites

**Claim (verbatim).** "Surface curvature and geometrical protrusions locally modify the demagnetizing field and provide preferential sites for reversal nucleation" (p. 5)

**Internal evidence.** Figs. 2c, 2g and 2i show patches near protrusions. No H_demag map is shown and field-by-field nucleation sites are not tracked.

**Literature.** Standard micromagnetics expects edge and defect nucleation (recalled).

**Alternatives.** Voxel staircasing at 4 nm also creates local fields.

**Standard practice.** Compare with a smoothed surface (P-3).

**Strongest reading.** Non-uniform deviations concentrate near the rough surfaces in the model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Would settle it:** Map H_demag and compare with a smoothed geometry.
- **Summary:** Deviations cluster on rough inner surfaces, but no demagnetizing-field map or nucleation sequence is shown.

### B-13: Aspect ratio and switching field

**Claim (verbatim).** "The larger aspect ratio of the longer half gives rise to stronger shape anisotropy, contributing to its larger switching field" (p. 5)

**Internal evidence.** Neither half's length, cross-section nor switching field is quoted. In Fig. 2b the left half is only slightly longer (by about 3 %, read from the panel).

**Literature.** Longer prolate bodies have larger shape anisotropy (textbook, recalled).

**Alternatives.** Differences in thickness, roughness or bridging can dominate a few-percent length difference.

**Standard practice.** Report per-half magnetization against field (P-2).

**Strongest reading.** The expected trend is stated; it is not shown to operate here.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, Fig. 2b
- **Would settle it:** Give each half's dimensions and m_z(B).
- **Summary:** No aspect ratio or per-half switching field is given; the halves look nearly equal in length.

## Group B summary

- Verdicts: 4 Supported, 6 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03
- Registry changes made in this phase: none
