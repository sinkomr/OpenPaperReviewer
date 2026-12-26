# Review of "Probing three-dimensional magnetic configurations in a chiral nanostructure with scanning probe microscopy"

| | |
|---|---|
| Paper | arXiv:2612.07218, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper images free-standing cobalt double helices with magnetic force microscopy (MFM) and scanning NV magnetometry, and follows a localised multidomain state under applied fields. The scanning works on this delicate geometry, the single-domain contrast reverses with the initialising field, and a strong localised feature disappears at a much lower field when the field opposes its assumed core direction. The naming of the states is less secure than the observations: the MFM argument uses only the wall-core direction and leaves out the net charge of head-to-head and tail-to-tail walls, no stray field of any wall state is computed, and the signal after the low-field switch is several times weaker than unlocked walls at the same place would be expected to give. Reversible switching is stated without data. The NV field values also conflict with the stated 1 mT bias, though no conclusion rests on their size.

**In plain language.** The authors show that two table-top microscopes can read magnetic patterns on a tiny twisted wire without breaking it. They also show that a particular magnetic feature is easier to erase with a field in one direction than in others. What exactly the feature is, and what it turns into, has not been pinned down by the evidence shown.

## 2. What the paper establishes

- The helices are grown, and survive repeated scanning (A-01, A-02); the Co nanotip gives narrower topography than the commercial tip (A-04).
- In the parallel states the MFM contrast alternates along the helix and inverts when the state is inverted (B-01, B-03). Tip-differential subtraction, an established method, is used to remove electrostatic terms (B-02). The pattern is consistent with surface charges that simulations place on twisted wires and not straight ones (B-04, B-05, C-01, C-04).
- A localised state prepared by transverse saturation gives bright, dark and two-lobed images at three azimuths, a dipole-like pattern (D-02, D-06).
- That feature survives a few mT in all directions (E-02), holds to about 10 mT for two transverse directions (E-06), is lost near 4.5 mT for the opposing direction (E-03), and between 7.2 and 9.2 mT for a longitudinal field (E-08). In the series shown the response is strongly anisotropic (E-10).
- Scanning probe microscopy is shown to be a usable lab-based route for this kind of structure (F-01). The statements about flux textures are correctly attributed to earlier work (D-07), and the outlook claims are modest (F-02, F-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The wall states are named without a model of what MFM should see (D-03, E-04)

Locked walls are identified from the sign of the contrast using a picture of two core dipoles (Fig. 3e). A head-to-head or tail-to-tail wall also carries net charge ±2 Ms A. In Fig. 3f that charge alone would predict dark contrast; bright is seen, so the core term must win. A rough estimate for a pole-like nanorod tip (R = 55 nm, assumed wall length 120 nm, distance 200 nm) puts the core-to-charge ratio near 0.9, with 0.45 to 1.8 spanned by a factor of two in either assumption. The argument as given does not fix the sign.

The same superposition gives a check on the switched state. For walls at the same positions, the two terms partly cancel when locked and add when unlocked, so, with position and width unchanged, the unlocked signal would be expected to be the larger one. The data show the opposite: at least +1° at 0 and 3.5 mT, about −0.3° at 5.5 and 9.8 mT, comparable with the single-domain contrast. Fig. 3g, which has cores along the tip as the proposed unlocked state would, is saturated at −1° even with the net charge opposing. Walls that broadened, moved away or annihilated could explain the weak signal. What stands: a localised texture that follows the initialising field, and its loss near 4.5 mT into an unidentified weaker pattern. Resolution: forward-simulated MFM images of each candidate state on the measured geometry, and a wider field of view after switching. Thick cylindrical wires can also favour vortex-type walls [C-002], which the same simulations would address.

![Phase images from the field series with the field opposing the wall cores](figures/fig4c_crop.png)

*Compare the saturated bright feature at 0 and +3.5 mT with the weak dark centre at +5.5 and +9.8 mT, all on one ±1° scale. From Fig. 4c of Morales-Fernández et al., arXiv:2612.07218v1; CC BY 4.0; cropped.*

#### I-2: The field series do not confirm coupling (E-12)

The abstract says field experiments confirm the coupled nature of the walls. The series show a signal disappearing at direction-dependent fields; pinned but uncoupled textures could do that too, and there is no uncoupled reference. The better argument for coupling is that locked cores oppose the initialising field, but that rests on D-03. What stands: the response is consistent with a bound pair. Resolution: an uncoupled control, and images of a longer section showing where the walls go under a longitudinal field.

#### I-3: Reversible switching is not shown (E-11)

Every field series increases from zero; none returns or reverses. The paper gives reasons to expect re-locking (the unlocked state is held by the applied field), but the Conclusions state reversible switching with no data behind it. It is a single closing statement outside the abstract, so it is rated Major rather than as a headline failure. Resolution: cycle the field and recover the locked contrast.

## 4. Minor and cosmetic points

- The NV values do not fit the stated bias (B-06, B-08). The Methods say the stray field was kept below about 1 mT; the line profile reaches 2.0 mT and the map is scaled to ±3 mT, with about 4% of its pixels below −1 mT on inversion through the colour bar. A signed value below minus the bias cannot come from the resonance splitting as described. The bias, processing or statement needs correcting; the alternating pattern, which the conclusions use, stands.
- Wall motion under the longitudinal field is not imaged; "torn apart" into a single domain is the expected outcome and is compatible with the weak residual contrast (E-09).
- The Fig. 3f,g caption sentences on tip and wall directions are swapped (D-04).
- The unlocked window is given as up to 8.7 mT; Figs. 4c,d show it at 9.8 mT (E-05).
- Fig. 4e is described as four measured orientations; series are shown for three, the fourth point repeats the perpendicular value, and Fig. 5d likewise plots an unshown negative longitudinal value (E-07).
- Wire radius is 100 nm on p. 5 and 55 nm from the Methods (A-03).
- "Comparable spatial resolution" of NV and MFM is not shown by a common ~900 nm period (B-07).
- The simulated helices are not a scaled copy of the sample (C-02); the geometry is said to favour locking without a calculation, and its ratios lie outside the cited locked example (D-01).
- The bipolar image in Fig. 3h does not by itself show flux closure or locking (D-05).
- Volume charges (C-03) and the tip switching field (E-01) rest on the missing supplement.
- Field-direction icons in Fig. 4b,c disagree with their labels and schematics; the Fig. 4c caption says "perpendicular" for the antiparallel case; Fig. 1 caption letters do not match its panels; "pair-to-pair" should read head-to-head; reference [55] is a search-result title; [22]/[51] and [20]/[38] are duplicates.
- Ref. [46] concerns flat 10 nm strips, not cylindrical wires.

## 6. References

[22] supports its uses, and its geometry comparison is relevant to D-01. [40] supports the subtraction method and states the condition on the sample. [43] supports the straight-wire statement and also shows that diameter modulation produces periodic contrast. [46] supports only in part. [36] was read as abstract and supports. [23] was read as abstract only: coupled-wall dynamics are supported; its use for field-driven wall motion was not checked.

## 7. Methods

MFM detects the states and their changes well; naming them needs forward modelling. Tip-differential processing is appropriate, with its protocol in the missing supplement. The NV analysis is under-described and its values conflict with its stated condition. Field series have good zero-field references but one trial per direction, no calibration statement and no return path. Simulations show the effect of twist qualitatively and do not cover wall states. Data, code and supplement were not available.

## 8. What would settle the open questions

Most decisive first; items 1–3 address the Major findings.

1. Micromagnetics of the measured geometry with simulated lifted MFM images for locked, unlocked, single-wall and single-domain states, and the field series.
2. Field cycling with return to zero, repeated, on a wider field of view.
3. An uncoupled or straight FEBID control grown and measured the same way.
4. Raw NV resonances with bias vector, axis and extraction code.
5. Both signs for the perpendicular and longitudinal directions.
6. The supplementary sections and the data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: alternating contrast reverses between parallel states | established |
| B-04: contrast arises from the 3D geometry (as "suggests") | established |
| B-05: helical surface charges identify single-domain states | established |
| D-03: locked walls identified | established in part |
| D-06: dipole-like stray field | established |
| E-03: lower threshold for the opposing field | established |
| E-04: opposing field reverses the walls to unlocked | established in part |
| E-10: highly anisotropic response | established |
| E-12: fields confirm the coupled nature | established in part |
| F-01: scanning probe is a feasible lab-based approach | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | FEBID growth with a support leg | 1 | Supported | none | High |
| A-02 | Structure survives scanning | 1 | Supported | none | Medium |
| A-03 | Apparent radii against the SEM radius | 1 | Partially Supported | Minor | Medium |
| A-04 | Co nanotip chosen for its resolution | 1 | Supported | none | High |
| B-01 | Remanent parallel states | 1 | Supported | none | Medium |
| B-02 | Tip-differential isolation of the magnetic signal | 1 | Supported | none | Medium |
| B-03 | Alternating contrast that reverses with state | 2 | Supported | none | High |
| B-04 | Contrast attributed to 3D geometry | 2 | Supported | none | Medium |
| B-05 | Surface charges identify single-domain states | 2 | Supported | none | Medium |
| B-06 | NV map of the stray field | 2 | Partially Supported | Minor | Medium |
| B-07 | Comparable NV and MFM resolution | 1 | Unsupported | Minor | Medium |
| B-08 | Stray field smaller than the NV bias | 1 | Contradicted | Minor | Medium |
| C-01 | Twisting creates surface charge | 1 | Supported | none | Medium |
| C-02 | Simulated structures called a scaled version | 1 | Contradicted | Minor | High |
| C-03 | Volume charges negligible | 1 | Cannot Evaluate | Minor | High |
| C-04 | Torsion enhances the charges | 1 | Supported | none | Medium |
| D-01 | Geometry said to favour locking | 2 | Unsupported | Minor | Medium |
| D-02 | Three equivalent states by rotating the initialising field | 1 | Supported | none | Medium |
| D-03 | Locked walls identified from contrast polarity | 2 | Partially Supported | Major | Medium |
| D-04 | Caption: bright for tip parallel to the walls | 1 | Contradicted | Minor | High |
| D-05 | Bipolar contrast from flux closure | 2 | Partially Supported | Minor | Medium |
| D-06 | Dipole-like three-dimensional stray field | 2 | Supported | none | Medium |
| D-07 | Flux channelling and topological textures | 1 | Supported | none | High |
| E-01 | Tip moment unchanged during field series | 1 | Cannot Evaluate | Minor | High |
| E-02 | Locked signal persists at low field | 1 | Supported | none | High |
| E-03 | Lower threshold for the opposing field | 2 | Supported | none | Medium |
| E-04 | Reversal to the unlocked state | 2 | Partially Supported | Major | Medium |
| E-05 | Field window of the unlocked state | 1 | Contradicted | Minor | High |
| E-06 | Higher thresholds for the other transverse directions | 1 | Supported | none | High |
| E-07 | Four measured orientations | 1 | Unsupported | Minor | Medium |
| E-08 | Longitudinal field changes the state | 1 | Supported | none | High |
| E-09 | Walls torn apart into a single domain | 2 | Partially Supported | Minor | Medium |
| E-10 | Highly anisotropic response in three dimensions | 2 | Supported | none | Medium |
| E-11 | Reversible switching | 2 | Unsupported | Major | High |
| E-12 | Coupled nature confirmed by fields | 2 | Partially Supported | Major | Medium |
| F-01 | SPM is a feasible lab-based approach | 1 | Supported | none | High |
| F-02 | Field stability not previously explored | 1 | Supported | none | Low |
| F-03 | Directional stability can be reconfigured | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Donnelly et al. 2022 [22] | full_text | confirmed |
| C-002 | Berganza et al. 2016 [43] (arXiv) | full_text | confirmed |
| C-003 | Angeloni et al. 2016 [40] | full_text | confirmed |
| C-004 | Gartside et al. 2016 [46] (arXiv) | full_text | confirmed |
| C-005 | Morales-Fernández et al. 2026 [23] | abstract | confirmed |
| C-006 | Belova et al. 2012 [36] | abstract | confirmed |
| C-007 | Rondin et al., NV magnetometry review (arXiv) | full_text | corrected (year) |
| C-008 | Erratum to ref. [27], Phys. Rev. Lett. 96, 179904 | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary sections 1–6 were not available (not in the arXiv files).
- [23] could not be read beyond its abstract.
- The erratum to the paper's ref. [27] was confirmed as a record only; no finding rests on it.
- Most background references were checked for their record only.
- Phase values and NV pixel values were obtained by inverting published colour bars from the embedded images; they are approximate (about ±0.1° and ±0.3 mT).
- The wall-charge estimate is the review's own, with assumed wall length and tip distance; it is not a simulation.
- No raw data or code were available.
