# Review of "Continuous twist engineering of moiré photonic bilayers"

| | |
|---|---|
| Paper | arXiv:2612.40801v1 |
| Notices on the paper | none found (arXiv abstract page, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper stacks two silicon nitride photonic crystal membranes, rotates one against the other while they touch, and records reflection spectra at the same time. The demonstration holds: resonances disperse with twist angle, recur every 60°, repeat over three revolutions and appear for every polarizer setting. The interpretation is weaker than stated. The momentum-folding calculation is compared with the data only side by side, and several strong measured lines have no matching calculated branch. The calculated second-shell branches do not have the shape of the measured low-frequency arcs. The attribution of the near-alignment response to lateral registry and quasi-bound states is an inference from simulation: registry is neither measured nor controlled.

**In plain language.** Two very thin, perforated films are laid on each other and slowly turned, and the colours they reflect change with the angle. That experiment works. The explanations for particular features in the reflected colours are reasonable ideas that the measurements and calculations shown do not yet prove.

## 2. What the paper establishes

- A transfer-stage platform that twists a contacted photonic bilayer continuously with optical readout (A-01, F-04). The centring keeps a mark within about 2 µm over the first 150° of a test turn (A-02, up to about 7 µm over a full turn).
- A rich set of twist-dependent resonances with 60° recurrence, stable over 1080° and seen with crossed, parallel and no polarizers (B-01 to B-04). Their visibility near 30° depends on numerical aperture, shown two ways (B-05).
- The moiré lattice acts as a twist-tunable momentum coupler (C-04).
- A dense resonance pattern confined to about a degree around each alignment, recurring every 60° and differing between alignments (E-01). Twelve alignments are shown.
- Slab thickness near 300 nm by AFM (A-03); the form-factor ratio 0.80 (D-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The folding model accounts for the landscape only in part (C-01)

The paper places the calculated map (Fig. 3d) beside the measured one (Fig. 3e), without overlay or assignment. Laid over each other, the fan from 0° and some flat branches agree qualitatively. Between 22° and 38°, however, three strong measured lines at a/λ ≈ 0.650, 0.644 and 0.638 face one TE and one TM branch, the measured line near 0.682 has none, and many calculated lines have no measured partner. The calculation assumes normal incidence, as stated, although NA = 0.40. The conclusion that the model "establishes the reciprocal-space origin of the measured resonances" goes further than this. **Resolution:** pupil-averaged branches overlaid on the data, with assignments and a tolerance.

![Fig. 3e of the paper with the curves of Fig. 3d laid over it](figures/fig3_overlay.jpg)

*Left, measured map for 0° to 60°; right, the same with the calculated curves in orange. From Fig. 3 of Luque Merino et al., arXiv:2612.40801; CC BY 4.0; cropped, enlarged and overlaid by the reviewer.*

#### I-2: The second-shell assignment of the 30° manifold is not shown (D-01, D-02)

In Fig. 4c the measured features at a/λ ≈ 0.555–0.59 are arcs highest at 30°. In Fig. 4b the first-shell curves there are lowest at 30° and the second-shell curves are mostly steep lines; none follows the arcs.

![Fig. 4b and 4c of the paper](figures/fig4bc.jpg)

*Compare the arcs in the lower half of panel c with the curves in panel b. From Fig. 4 of Luque Merino et al., arXiv:2612.40801; CC BY 4.0; cropped and enlarged.*

Higher-order moiré scattering is expected and was seen in a related SiN bilayer [C-002], so it remains a candidate. **Resolution:** converged, NA-averaged calculations that reproduce the arcs, with first- and higher-shell content separated.

#### I-3: Registry dependence and quasi-BICs are inferred, not measured (E-03, E-04)

No lateral offset is measured or set. Successive alignments differ, but part of the difference map in Fig. 5c is an angle-axis offset: digitizing Fig. 5a,b, the correlation within |θ| < 1.5° rises from 0.06 to 0.42 when one map is shifted by 0.28° (E-02). A real difference remains. The quasi-BIC evidence is a normal-incidence, total-reflectance simulation; no measured feature is matched to a simulated mode and no measured linewidth is given, while the experiment uses crossed polarizers at NA 0.40. **Resolution:** sweep the offset at θ = 0 with a positioner and track one assigned resonance and its linewidth, returning to the start to show reproducibility.

![Fig. 5a to 5c of the paper](figures/fig5abc.jpg)

*Panel c has paired red and blue vertical stripes, as expected when panels a and b are offset in angle. From Fig. 5 of Luque Merino et al., arXiv:2612.40801; CC BY 4.0; cropped and enlarged.*

## 4. Minor and cosmetic points

- C-02: the fan from 0° and some flat branches are reproduced by eye; other lines are not matched one to one.
- C-03: SI S13.5 says bands were sampled along the Γ–M–K–Γ path at equal momentum magnitude. A reviewer empty-lattice calculation shows that this would shift branches by up to about 0.02 in a/λ, but the published Figs. 3d and 4b follow sampling at the exact folded vectors. The SI description should be corrected.
- Page 4 cites ref. 7 among measurements at isolated angles, but ref. 7 varied the twist angle continuously, in a microwave bilayer [C-014].
- A-02: "below 2 µm" holds to about 150°; Fig. S1 reaches about 7 µm.
- A-04, A-06: Fig. 1f periods are the FFT peak closest to theory, and points reach about 1.2 µm although the stated lower limit computes to 1.68 µm.
- A-05: the Supporting Videos were not available.
- B-01 (note): the main peak is at about 2.17–2.19 eV in Fig. 2b and 2.21 eV in Fig. 2c.
- B-06: no test that the angular background subtraction spares weakly dispersive resonances.
- C-05, E-09: the full-wave cross-checks show no comparison, convergence or benchmark; the extended RCWA basis is small.
- D-04: the roles of hole size and direct contact are argued, not tested.
- D-05: using the single-layer reciprocal vectors gives a gap factor of about 0.49, not 0.6.
- E-05: rotation about a point off a symmetry centre changes registry even without runout, and then repeats every 360°; some alignments one turn apart in Fig. S16 correlate at 0.75–0.84, others at 0.34–0.52.
- E-06: the moiré period exceeds the 20 µm spot for |θ| < 1°, but the imaged overlap (about 60–75 µm) only below about 0.35°.
- E-07: the symmetry that protects a Γ-point dark state from normal-incidence radiation is in-plane; the text points to the mirror Mz [C-006].
- E-08: the SI passage on dielectric asymmetry is missing.
- F-02: ref. 27 demonstrates MEMS twisting of 2D materials, not of photonic crystal slabs [C-004].
- F-05: fixing the bilayer at a chosen angle is not demonstrated.
- F-06: the Zenodo record with the paper's title held only a PDF of the text on the review date [C-008].
- References 48–53 are not cited in the text. A related preprint with discrete re-twisting, arXiv:2608.12128, is not cited [C-009].

## 6. References

Refs. 9 (abstract only), 8, 30 and 44 support their use. Ref. 27 supports its sentence in part (2D materials, not photonic crystals). Ref. 7 does not fit the page 4 sentence on static snapshots [C-014]. Refs. 12 and 43 support in part. No notices were found. Most background references were not checked.

## 7. Methods

Sound: eccentricity correction relative to the spot size, polarization series, numerical-aperture series by two methods, 1080° repeat, twelve alignments, AFM thickness. Gaps: no angle-zero procedure or uncertainty; processing not labelled per figure; theory-guided period extraction; an SI description of the momentum sampling that the maps do not follow; no convergence data; one device for spectra; no data in the deposit.

## 8. What would settle the open questions

1. Offset sweep at θ = 0 with tracked resonance position and linewidth (I-3).
2. NA-averaged, cross-polarized model or converged full-wave maps overlaid on the data, with branch assignments (I-1, I-2).
3. Deposit of raw spectra and code, and a second device.
4. Angle zero read from the sample, then re-made difference maps.

No Critical findings were made; items 1 and 2 address all Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: continuous in situ twist platform | established |
| B-02: rich twist-dependent resonance landscape | established |
| C-01: folding model links landscape to dispersion | established in part |
| C-04: moiré lattice as tunable momentum coupler | established |
| D-01: contributions of multiple shells identified | established in part |
| E-03: response strongly registry-dependent | established in part |
| E-04: consistent with displacement-activated quasi-BICs | established in part |
| F-04: practical experimental degree of freedom | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | continuous in situ twist platform | 2 | Supported |  | High |
| A-02 | radial deviation below 2 µm | 1 | Partially Supported | Minor | High |
| A-03 | thickness about 300 nm | 1 | Supported |  | High |
| A-04 | moiré period follows the geometric relation | 1 | Partially Supported | Minor | High |
| A-05 | free rotation, no angular locking | 1 | Cannot Evaluate | Minor | Medium |
| A-06 | lower acceptance limit for the period | 1 | Contradicted | Minor | Medium |
| B-01 | bilayer differs from single slab | 1 | Supported |  | High |
| B-02 | rich twist-dependent landscape | 2 | Supported |  | High |
| B-03 | 60° recurrence | 1 | Supported |  | High |
| B-04 | robust over rotation cycles | 1 | Supported |  | High |
| B-05 | numerical aperture affects large-angle features | 1 | Supported |  | Medium |
| B-06 | background fit leaves moiré resonances unaffected | 1 | Unsupported | Minor | Medium |
| C-01 | model links landscape to dispersion | 2 | Partially Supported | Major | Medium |
| C-02 | Fig. 3d reproduces principal features | 2 | Partially Supported | Minor | Medium |
| C-03 | radial approximation | 2 | Unsupported | Minor | Medium |
| C-04 | tunable momentum coupler | 2 | Supported |  | High |
| C-05 | full-wave cross-check | 1 | Unsupported | Minor | Medium |
| D-01 | contributions from multiple shells identified | 2 | Partially Supported | Major | Medium |
| D-02 | 30° manifold from second shell | 2 | Unsupported | Major | Medium |
| D-03 | second Fourier amplitude about 80% | 1 | Supported |  | High |
| D-04 | visibility favoured by geometry and contact | 2 | Unsupported | Minor | Medium |
| D-05 | gap attenuation factor 0.6 | 1 | Partially Supported | Minor | Medium |
| E-01 | dense pattern at alignment, every 60° | 2 | Supported |  | High |
| E-02 | difference map shows the variation | 1 | Partially Supported | Minor | Medium |
| E-03 | response strongly registry-dependent | 2 | Partially Supported | Major | Medium |
| E-04 | consistent with displacement-activated quasi-BICs | 2 | Partially Supported | Major | Medium |
| E-05 | incommensurate runout gives a new registry | 2 | Unsupported | Minor | Medium |
| E-06 | moiré period exceeds the interface | 1 | Partially Supported | Minor | Medium |
| E-07 | dark BIC to quasi-BIC on registry breaking | 2 | Partially Supported | Minor | Medium |
| E-08 | dielectric asymmetry weakly lifts protection | 1 | Cannot Evaluate | Minor | High |
| E-09 | RCWA agrees with COMSOL | 1 | Cannot Evaluate | Minor | High |
| F-01 | experiments mostly static | 1 | Supported |  | Medium |
| F-02 | MEMS twisted PhC platform (ref. 27) | 1 | Partially Supported | Minor | Medium |
| F-03 | not previously combined with optics | 2 | Supported |  | Low |
| F-04 | practical experimental degree of freedom | 2 | Supported |  | Medium |
| F-05 | map then fix | 2 | Unsupported | Minor | High |
| F-06 | data and code available | 1 | Contradicted | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lou et al. 2021 (ref. 9) | abstract | confirmed |
| C-002 | Tang et al. 2023 (ref. 8), preprint | full_text | confirmed |
| C-003 | Yang et al. 2020 (ref. 30), preprint | full_text | confirmed |
| C-004 | Tang et al. 2024 (ref. 27), preprint | full_text | confirmed |
| C-005 | Tang et al. 2021 (ref. 12), preprint | full_text | confirmed |
| C-006 | Overvig et al. 2020 | full_text | confirmed |
| C-007 | Saadi et al. 2024 (ref. 43), preprint | full_text | confirmed |
| C-008 | Zenodo record 22871072 | full_text | confirmed |
| C-009 | Quard et al., arXiv:2608.12128 | full_text | confirmed |
| C-011 | Ni et al. 2024 (ref. 44), preprint | full_text | confirmed |
| C-012 | JCGM 100:2008 (GUM) | full_text | confirmed |
| C-013 | Wilkinson et al. 2016 (FAIR principles) | abstract | confirmed |
| C-014 | Lou et al. 2022 (ref. 7) | full_text | confirmed |

## Appendix C: Limits of this review

- Supporting Videos S1–S5 were not available.
- Ref. 9 was read only as an abstract; refs. 8, 12, 27, 30, 43, 44 were read as preprints, in relevant passages.
- Numerical values from maps were digitized from embedded figure images, with colour-scale clipping; the correlations are indicative.
- The momentum-sampling check and overlays use an empty-lattice model written for this review and the embedded figure images, not the authors' code.
- C-012 was read in the relevant clause and C-013 only as an abstract.
- No raw data were available. No person has checked this review.
