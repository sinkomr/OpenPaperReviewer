# Review of "Surface structures on Te(0001) observed by STM"

| | |
|---|---|
| Paper | arXiv:2612.35842v1 |
| Notices on the paper | none found (arXiv listing opened 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports 77 K STM and STS on cut, polished and vacuum-cleaned Te(0001) crystals: a 2×2-like patch, a rectangular superstructure labelled 4×3, a stripe phase with apparent 1 Å steps, rows on a second crystal with row-localized spectral features, and no 2×1 reconstruction. The observations are mostly shown directly. The interpretation of the stripe phase as a compressed 6×2 built from rotated Te columns is not established. The main reasons: the paper rejects an ordinary five-row period (19.3 Å against 20.8 Å measured, 7.8%) with no lateral uncertainty, although the same stripe images read a known period 4% and 10% high; and the proposed model, as stated, has a 3.19 Å inter-column contact where it requires 3.49 Å. The spectral features are localized on the rows, but their position inside the Te band gap is not shown.

**In plain language.** The microscope pictures show several patterns on the surface of tellurium. The paper explains one striped pattern by twisting some of the atomic chains in the crystal. The measurements are not precise enough to require that explanation, and the twisted arrangement as described puts some atoms closer together than the paper itself requires.

## 2. What the paper establishes

- Two crystals were studied (A-01). Both kept disordered regions, though "amorphous" is not demonstrated (A-04).
- A hexagonal superstructure of about 7.4 Å on one small terrace, consistent with 2×2 (B-01).
- A rectangular periodicity of about 15.5 × 13.1 Å with near-right-angle steps in more than one area (B-02, B-04, B-06).
- Stripes at about 21 × 9 Å (C-01), with apparent step heights of about 1 Å next to one of about 2 Å in the same scan (C-02).
- Rows 5.5–6.5 nm apart with irregular structure between them, and step heights matching multiples of c/3 there (E-01, E-03).
- No clear 2×1 period in the areas imaged (E-05).
- Spectral weight localized on the rows (part of F-03).

Methods done well: the z scale and tip were checked on Ag(111), the tip doubling and creep in the spectroscopy are stated, a filtered image is shown beside the unfiltered one (Fig. 10), and the single observation of the 2×2 patch is reported as such.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The measurements do not securely require a compressed 6×2 (A-03, C-04, C-05)

In the two stripe images the nominal 8.92 Å period reads 9.3 Å (Fig. 5b) and 9.8 Å (Fig. 7c), 4% and 10% high. The 5×2 value on the unmodified lattice, 19.3 Å, is 7.8% below the measured 20.8 Å. Scaling each image by its own short period gives 19.9 Å and 19.0 Å for the long one (calculation). The authors can answer that the long period reproduces (20.8 and 20.9 Å) and that other images read lattice periods within about 2% (Figs. 3c, 9), which favours their reading. Errors can also differ between scan directions. So 5×2 is disfavoured but not excluded, and no lateral uncertainty is given. 6×2 on the bulk lattice (23.2 Å) stays excluded. A calibration and drift study at the 2% level on the stripe phase would resolve this.

#### I-2: The 1 Å steps are not yet shown to be geometric (C-03)

For one termination of an ideal (0001) surface, geometric steps are multiples of 1.97 Å, so the arithmetic in the paper holds. The repeated steps with identical stripes and a 2 Å step in the same scan (Figs. 5c, F.23) make a simple electronic or termination effect less likely. The evidence is still topography at a single bias (−3.0 V), on a surface whose composition and orientation were not checked after sublimation. Bias-dependent height, a different surface layer or another surface orientation are not tested (hypotheses; none is shown to be the cause). Images of the same steps at several biases of both signs, and diffraction of that surface, would settle it.

#### I-3: The rotated-column model is inconsistent and untested (D-01, D-02, D-03)

Using the paper's a = 4.46 Å, c = 5.92 Å, column radius 1.17 Å and rigid helices, a column rotated by 60° at 4.20 Å separation reaches 3.50 Å to one compressed neighbour direction and 3.19 Å to the other. No vertical offset removes the short contact, although criterion 2 of App. E requires at least 3.49 Å. The regular lattice computed the same way gives 3.50 Å. App. E suggests a slight column rotation as a refinement; rotations up to 20° give only about 3.30 Å for a pair of columns, and only a larger reorientation approaches 3.49 Å (about 3.44 Å). Separately, the six-row period comes from the continuously rotated, inclined stack, which the paper replaces by a flat surface said to give 2×1; the further reconstruction that would restore six rows is not specified. A relaxed DFT model with simulated images would test both.

#### I-4: Row states are shown, "in-gap" relative to Te is not (F-03)

Fig. 12 shows a peak near 0.5 V on a row and none between rows, so the state lies where the surrounding surface shows no measurable conductance. That window is about 1.5 V wide, against a Te gap of 0.32 eV (Nakayama et al., arXiv:1703.01136). The sample band edges are therefore not located, and tip-induced band bending shifts the voltage scale on semiconductors (Feenstra, Dong et al., doi:10.1088/0957-4484/18/4/044015, abstract; Münnich et al., arXiv:1312.3129). Variable-height or variable-setpoint spectroscopy with a band-edge reference would settle it.

## 4. Minor and cosmetic points

- The z check on Ag(111) is asserted without data and does not cover x, y (A-02).
- "4×3" denotes a rectangular (3 × 2√3) cell; say so (B-04).
- The expected 4×3 value is 13.4 Å, not 13.1 Å (B-03).
- The tip-artifact argument excludes a fixed multiple tip, not every tip effect (B-05).
- arctan(Δz/a60) is 13.2°; 15.2° follows from the row spacing 3.64 Å (30°), and 15.5° from 3.56 Å (D-04).
- Table E.1 uses 9.1 Å, which appears in no figure.
- The 40–70 kbar phase of Te is no longer unsolved: Aoki et al. (1980) report a monoclinic layer structure (abstract), with later revisions (D-06).
- "13 to 17 Te lattice constants" matches row distances; in lattice constants it is about 12–15 (E-02).
- The Fig. 13 area is "similar to Fig. 9" in the text and "shown in Fig. 8" in the caption.
- Registry of the between-row atoms is shown along one direction only (E-04).
- The LEED-beam explanation and the 2×1 precursor idea are untested (E-06, E-07).
- Gap width depends on settings; attribution to a Te tip is untested (F-01, F-02).
- Row modulation does not exclude single-atom states; the 2D-state outlook is a conjecture (F-04, F-05).
- The ARPES and several theory citations concern bulk Te, not the (0001) surface (G-01).
- Ref. [15] author is "El Azab"; the arXiv abstract contains a stray "\hl{}".

## 6. References

[2], [3], [4] do not concern the (0001) surface. [20] states the high-pressure phase was unsolved in 1965. [7] and [8] support the film orientation statement. The LEED study [12], on which the 2×1 expectation rests, could not be read.

## 7. Methods

Lateral calibration and drift are not quantified; step heights have an internal reference but one bias; surface composition is unmeasured; spectroscopy processing is described but band bending and setpoint are not addressed; models are geometric only; no data or code statement.

## 8. What would settle the open questions

No Critical findings. For the Major ones, in order:

1. Calibrated, drift-checked periods of the stripe phase (I-1).
2. Bias-dependent images of the 1 Å steps (I-2).
3. XPS or Auger and LEED on the same preparation (I-2, I-1).
4. DFT relaxation and simulated images of the model, or surface X-ray diffraction (I-3).
5. Variable-setpoint STS with a band-edge reference (I-4).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: 2×2 patch | established |
| B-04: predominant 4×3 | established |
| C-02: apparent 1 Å steps | established |
| C-03: steps not feasible in the known structure | established in part |
| C-05: compressed 6×2 | established in part |
| D-01: model accommodating 1 Å steps | established in part |
| E-01: rows with disorder between | established |
| E-05: no 2×1 seen | established |
| F-03: in-gap states on rows | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | two (0001) pieces | 1 | Supported | none | Medium |
| A-02 | scanner calibration on Ag(111) | 2 | Partially Supported | Minor | Medium |
| A-03 | artifacts excluded | 2 | Partially Supported | Major | Medium |
| A-04 | disordered regions remain | 1 | Partially Supported | Minor | High |
| B-01 | 2×2 on one small terrace | 2 | Supported | none | Medium |
| B-02 | FFT distances | 2 | Supported | none | High |
| B-03 | expected 4×3 values | 1 | Contradicted | Cosmetic | High |
| B-04 | 4×3 is predominant | 2 | Supported | none | Medium |
| B-05 | tip artifact excluded | 1 | Partially Supported | Minor | Medium |
| B-06 | right-angle step edges | 2 | Supported | none | Medium |
| C-01 | stripe periods | 2 | Supported | none | High |
| C-02 | 1 Å steps | 3 | Supported | none | Medium |
| C-03 | 1 Å steps impossible in the bulk structure | 3 | Partially Supported | Major | Medium |
| C-04 | 5×2 and 6×2 deviations too large | 2 | Partially Supported | Major | Medium |
| C-05 | a compressed 6×2 | 3 | Partially Supported | Major | Medium |
| D-01 | rotated-column model accommodates 1 Å steps | 3 | Partially Supported | Major | Medium |
| D-02 | nearest distance kept at 3.49 Å | 2 | Contradicted | Major | High |
| D-03 | six rows on the flat surface | 3 | Unsupported | Major | High |
| D-04 | incline of 15.2° | 1 | Contradicted | Minor | High |
| D-05 | 7.8% compression | 2 | Supported | none | High |
| D-06 | unsolved high-pressure phase | 2 | Contradicted | Minor | Medium |
| E-01 | rows with disorder between | 2 | Supported | none | High |
| E-02 | row spacing 13–17 lattice constants | 1 | Partially Supported | Minor | High |
| E-03 | steps of 6 and 4 Å | 1 | Supported | none | High |
| E-04 | ad-atoms tied to lattice positions | 2 | Partially Supported | Minor | Medium |
| E-05 | no clear 2×1 seen | 2 | Supported | none | Medium |
| E-06 | LEED beam restructures the surface | 2 | Unsupported | Minor | Medium |
| E-07 | rows as 2×1 precursor | 2 | Unsupported | Minor | High |
| F-01 | 1.5 eV gap | 2 | Partially Supported | Minor | Medium |
| F-02 | gap widening due to Te on tip | 2 | Unsupported | Minor | Medium |
| F-03 | in-gap states tied to rows | 2 | Partially Supported | Major | Medium |
| F-04 | more complex than a dangling bond | 2 | Unsupported | Minor | Medium |
| F-05 | future 2D surface state | 2 | Unsupported | Minor | High |
| G-01 | predictions for the (0001) surface with ARPES support | 1 | Partially Supported | Minor | High |
| G-02 | films grow with c parallel | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Jamieson and McWhan 1965 | abstract | confirmed |
| C-002 | Aoki et al. 1980 | abstract | confirmed |
| C-003 | Andersson et al. 1968 (LEED) | metadata | unverified |
| C-004 | Hirayama et al. 2015 | abstract | confirmed |
| C-005 | Nakayama et al. 2017 | full_text | confirmed |
| C-006 | Tsirkin et al. 2018 | abstract | confirmed |
| C-007 | Chen et al. 2017 | abstract | confirmed |
| C-008 | Huang et al. 2017 | abstract | confirmed |
| C-009 | Li and Appelbaum 2018 | abstract | confirmed |
| C-010 | Feenstra, Dong et al. 2006 | abstract | corrected |
| C-011 | Münnich et al. 2013/2014 | abstract | confirmed |
| C-012 | Marini et al. 2011 | abstract | confirmed |
| C-013 | Li, Sau and Appelbaum 2017 | abstract | confirmed |
| C-014 | El Azab et al. 1975 (record of ref. [15]) | metadata | unverified |

## Appendix C: Limits of this review

- The LEED study [12] was not accessible; [9], [10], [13], [14] and the checklist benchmarks were not opened for content.
- Several sources were read as abstracts or preprints only.
- No raw data were available; values come from printed labels and figures.
- The contact-distance calculation assumes rigid ideal helices and no relaxation; the check of column reorientation covers one pair of columns only.
- Items marked "unverified judgement" in Phase 1 rest on no checked benchmark.
