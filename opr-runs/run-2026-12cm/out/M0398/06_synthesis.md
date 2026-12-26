# Review of "Large area exciton funneling in suspended monolayer WSe2"

| | |
|---|---|
| Paper | arXiv:2611.36114, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper suspends monolayer WSe2 over 10 µm through-holes in SiN and reports a bright, red-shifted annulus that it calls a record ~42 µm² exciton funnelling region. The annulus, its red shift and a narrow trion-rich ring at the rim are observed. That the brightness is funnelling is not established. The maps are taken with excitation and collection scanned together, and with the paper's own model parameters an exciton drifts only about 0.04–0.2 µm in its lifetime (about 0.4 µm at the steepest value on the AFM colour scale), far less than the width of the annulus. Similar dim-centre rings appear on smaller holes that the paper says do not funnel appreciably. The record claim and the air-pressure mechanism do not stand as written.

**In plain language.** The authors see a glowing ring in a one-atom-thick sheet stretched over a small hole. They say the glow is there because energy packets slide along the strained sheet and collect. The measurement cannot show that movement, and a simple estimate suggests the packets move much less than needed. The ring is real; its explanation is open.

## 2. What the paper establishes

- The one 10 µm through-hole membrane has a rim trench and raised interior, unlike the bowl over a 10 µm pit (A-02).
- Its PL shows a bright, red-shifted annulus around a dim centre; a narrow ring at the rim has a higher fitted trion weight (C-06).
- The pit shows little PL-derived strain gradient, so little transport is expected there (C-02, D-01).
- The PL gauge factor used agrees with an independent measurement (D-06).
- Useful practice shown: a size series of holes and pits, a laser-power series (Fig. S7), raw as well as filtered AFM strain maps (Fig. S6g,h), and three strain probes compared openly.
- Funnelling has proposed uses (F-06).

## 3. Main problems

### 3.1 Critical

#### I-1: Transport is not shown, so neither is the funnelling area or the record (C-05, C-07, F-01)

- Excitation and collection are scanned together (pp. 10–11). A pixel reports emission from excitons created at that pixel.
- Calculation: with D = 0.3 cm²/s, τ = 1.1 ns, µ = D/kT ≈ 11.6 cm²/(V s) and 49 meV/%, the drift length is about 40 nm for the PL gradient, 120 nm for the Raman gradient and 190 nm for 3 %/µm. The spot is 700 nm and the annulus 1–2 µm wide; even the end of the AFM colour scale (6.5 %/µm) gives only about 0.4 µm. The length scales with Dτ, so a several-fold larger Dτ would be needed to change this.
- Excitons drift towards the strain maximum, but the brightest region lies inside it, where the AFM map shows essentially no gradient (Fig. 2e, S11c). The paper's reply, that point m has the largest gradient (p. 25) and that one line cut spans 2.4 µm (Fig. S6b), does not change the drift estimate: the PL value at m is about 0.45 %/µm, and the S6b gradient alternates in sign.
- The 5 and 3 µm holes show the same dim-centre ring at 12 µW (Fig. S7e,g,h).
- The senior author's earlier studies cited here are relevant to the physics: refs. 9 and 10 found room-temperature funnelling weak in monolayer WS2 [C-001, C-002] (preprint versions).
- Untested alternatives: strain-dependent quantum yield [C-005 reports reduced intervalley scattering under strain, though with only a modest rise in peak height], an unusually dim centre (dimmer than the SiN-supported flake, Fig. 3d; dark SEM patches, Fig. S2b), and height or interference effects.
- The 41.7 µm² is the area passing chosen PL thresholds. It is not a measured transport area, and the comparison with a 3 µm² previous best rests on a figure the cited paper's main text does not state (F-02).

What would resolve it: excite at one fixed point in region m and image where the light is emitted, on the 10 µm and a 5 µm hole; or time-resolved emission profiles.

#### I-2: The air-pressure mechanism (A-05, A-04)

A through-hole has the same pressure on both faces, as the paper itself says (p. 2, Fig. 1d), so there is no net r² gas force to lift the larger membrane (A-04). No pressure is varied, and the second step, from strain gradient to funnelling, is not established (A-05). Elastic recovery from stamping, sidewall shape, wrinkles and the torn sector of this hole (Fig. S2b) are untested. Height profiles of several holes and pits in vacuum and in air would test it.

### 3.2 Major

#### I-3: Strain and gradient values (B-01, B-04, B-05)

Eqs. 3–4 compute strain from slope alone and omit in-plane displacement (B-01). The claim that the hole's gradient reaches further towards the centre holds for the line cut S6b, but not for the cited map (Fig. 2e) or the cut S11c, which place it at the rim and outside (B-04). The quoted 1–2 % and 2–3 %/µm leave out the lower PL values (B-05). A membrane-mechanics fit and azimuthally averaged profiles would settle these.

#### I-4: Raman gauge factor (D-03)

The paper uses 0.95 cm⁻¹/% from ref. 36. The arXiv version of that reference plots −0.5 cm⁻¹/% for the WSe2 2LA mode under uniaxial strain (532 nm) [C-003]. The published version was not opened. If 0.5 applies, the Raman strain is about 3.4 %, not 1.81 %. Separately, p. 23 gives 1.9 cm⁻¹ as 1.6 % strain, but 1.9/0.95 = 2.0 %.

#### I-5: The numerical model (E-01, E-02)

The text gives ~34 µm² inside the hole. Pixel counting of Fig. 5b gives 22.7 µm² inside the yellow circle (about 27 µm² if the printed scale bar is used instead of the 10 µm diameter); 30–36 µm² is reached only with the red area on SiN (E-01). The quantity λ is a local drift share, not an efficiency or a PL map, and uses a WS2 diffusion coefficient (E-02). It shows a higher drift ratio for the hole than the pit, no more.

![Fig. 5b with the red pixels inside the circle recoloured blue](figures/fig5b_area.png)

*Blue: the λ ≥ 50 % pixels inside the hole, 22.7 µm² for a 10 µm circle. Red: pixels outside, which the caption says are not counted. From Fig. 5b of Basu et al., arXiv:2611.36114v1; CC BY 4.0; cropped and recoloured.*

#### I-6: Adhesion control (A-06)

The text says flake adhesion to both substrates was measured and found similar. SI section III measures AFM-tip pull-off on bare surfaces, with no flake. Adhesion is therefore not excluded as a cause of the pit–hole difference. A flake adhesion measurement would settle it.

#### I-7: The previous best area (F-02)

The paper gives ~3 µm² from ref. 18 as the previous largest funnelling area, the basis of its order-of-magnitude comparison. The main text of ref. 18 gives funnelling lengths (up to about 2.9 µm), not an area or a record [C-004]. The derivation of 3 µm² would settle it.

#### I-8: Unified framework and trion suppression (F-03, F-04)

The trion-rich ring sits at the strain maximum and the bright region inside it. The model has no trion term, so it does not treat both effects together (F-03). No matched geometry is compared, so suppression of conversion by this geometry is not tested (F-04).

## 4. Minor and cosmetic points

- A-01: no image of the ~1 mm flake.
- A-03: smaller-hole profiles are described as U-shaped, upward-curved and flat in different places.
- B-03: the control pit's gradient is quoted as at most 0.6 %/µm on a scale reaching −1.2, and a second pit is drawn on a strain scale up to 2.3 %; line cuts and PL still show a low pit gradient.
- F-05: refs. 9 and 10 found drift weak against diffusion at room temperature [C-001, C-002]; the paper notes this limit only generally (pp. 1–2).
- A-07: forces are 0.75 and 1.43 µN in Fig. S4, not 75 and 143 µN.
- B-02, B-06: peak strain depends on filtering; uniaxiality rests on a noisy shoulder.
- C-01: the pit-centre redshift holds against one edge point; the map trend is opposite.
- C-03: pit brightening is not separated from quenching, doping or interference.
- C-04: Fig. 3d shows about 21 meV (labelled ~26) and about 25 times the centre (10 times the SiN flake).
- C-08: criterion (iii) has the wrong sense and calls the centre "region q".
- C-09: region n is drawn with radius about 2.5 µm, not 3.2 µm.
- D-02, D-04, D-05: ±0.02 %/µm is unexplained; the PL–Raman factor of two is not tested; "Raman closer to AFM" holds for gradient more than strain.
- E-03: the estimated exciton density (about 4×10¹² cm⁻² at 120 µW without Auger loss, or about 1.6×10¹¹ cm⁻² with it, assuming 5 % absorption) makes Auger recombination large either way; the stated n0 is 10⁸ cm⁻².
- p. 6 contains "Error! Reference source not found."

## 6. References

Ref. 36: the open preprint does not support the gauge value used. Ref. 18: does not state the area attributed to it. Refs. 9, 10: support in part. Ref. 32: supports in part. Ref. 35: supports in part (read in passages). Ref. 38: could not be read; the value is supported independently by Aslan et al. Other references were checked as records only. Refs. 9, 10 and 36 were read as preprints.

## 7. Methods

PL mapping without offset detection cannot show transport. Controls exist but rest on one 10 µm hole. Strain methods disagree and the AFM route omits in-plane displacement. Filter, fit and threshold choices are not tested. The model uses the usual equations with borrowed parameters and drops Auger. Data and code are on request only. The power series and raw AFM maps are sound additions.

## 8. What would settle the open questions

The first two form the smallest set that addresses the Critical findings.

1. Fixed excitation with imaged or offset-detected emission on the 10 µm and a 5 µm hole.
2. Shape, strain and that transport signal on several 10 µm holes, in vacuum and in air.
3. Time-resolved PL and absorption across the membrane, to separate quantum yield.
4. Membrane-mechanics fit to the AFM height; a 633 nm calibration of the 2LA gauge.
5. Area versus thresholds, and a simulated PL map from the model.
6. Deposit of the spectral maps and code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: air pressure creates the gradient behind funnelling | not established |
| C-05: enhancement is due to funnelling | not established |
| C-06: trion conversion confined to a small area | established |
| C-07: funnelling area of 41.7 µm² | not established |
| F-01: record by more than ten times | not established |
| F-03: strain and gradient explained in one framework | established in part |
| F-04: geometry suppresses trion conversion | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Millimetre-scale monolayers | 1 | Unsupported | Minor | High |
| A-02 | Inverted-U profile over the 10 µm hole | 2 | Supported | none | Medium |
| A-03 | Smaller holes are regular U-shaped | 1 | Partially Supported | Minor | Medium |
| A-04 | Pressure-versus-adhesion scaling explains the shape | 2 | Unsupported | Major | High |
| A-05 | Air pressure creates the SG behind the funnelling | 2 | Unsupported | Critical | High |
| A-06 | Flake adhesion measured and similar | 1 | Contradicted | Major | High |
| A-07 | Quoted adhesion forces | 1 | Contradicted | Minor | High |
| B-01 | Strain from topography | 2 | Unsupported | Major | Medium |
| B-02 | Maximum AFM strain of the hole | 2 | Partially Supported | Minor | Medium |
| B-03 | Pit SG is uniform, ≤0.6 %/µm | 2 | Partially Supported | Minor | Medium |
| B-04 | Hole SG reaches further toward the centre than in the pit | 2 | Partially Supported | Major | Medium |
| B-05 | Strain 1–2 % and SG 2–3 %/µm | 2 | Partially Supported | Major | High |
| B-06 | Strain is uniaxial | 2 | Unsupported | Minor | Medium |
| C-01 | Pit centre redshifted by ~5 meV | 1 | Partially Supported | Minor | High |
| C-02 | Pit funnelling is negligible | 1 | Supported | none | Medium |
| C-03 | Pit brightening is from refractive index | 2 | Unsupported | Minor | Medium |
| C-04 | ~26 meV shift and ~10-fold enhancement | 1 | Contradicted | Minor | High |
| C-05 | Enhancement is due to funnelling | 3 | Unsupported | Critical | High |
| C-06 | Exciton-to-trion conversion confined to a small area | 2 | Supported | none | Medium |
| C-07 | Funnelling area of 41.7 µm² | 3 | Unsupported | Critical | High |
| C-08 | Trion-ratio exclusion criterion | 1 | Contradicted | Minor | High |
| C-09 | Region dimensions | 1 | Partially Supported | Minor | Medium |
| D-01 | Pit PL SG below 0.25 %/µm | 1 | Supported | none | Medium |
| D-02 | PL SG of 0.62 ± 0.02 %/µm | 2 | Partially Supported | Minor | Medium |
| D-03 | Raman strain 1.81 % and SG 1.9 %/µm | 2 | Partially Supported | Major | Medium |
| D-04 | Why PL reads half the Raman strain | 2 | Unsupported | Minor | Medium |
| D-05 | Raman agrees better with AFM | 1 | Partially Supported | Minor | Medium |
| D-06 | PL gauge factor | 1 | Supported | none | Medium |
| E-01 | Model funnelling area ~34 µm² | 2 | Contradicted | Major | High |
| E-02 | Model confirms hole funnelling | 2 | Partially Supported | Major | Medium |
| E-03 | Auger term neglected | 1 | Unsupported | Minor | Medium |
| F-01 | Record by more than a factor of ten | 3 | Unsupported | Critical | High |
| F-02 | Previous largest area ~3 µm² | 2 | Unsupported | Major | Medium |
| F-03 | One framework for strain and gradient | 2 | Partially Supported | Major | High |
| F-04 | Geometry suppresses trion conversion | 2 | Partially Supported | Major | Medium |
| F-05 | SG drives drift rather than diffusion | 1 | Partially Supported | Minor | High |
| F-06 | Exciton funnelling is useful for devices | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Harats et al. 2020 | full_text | confirmed |
| C-002 | Harats and Bolotin 2021 | full_text | confirmed |
| C-003 | Dadgar et al. 2018 | full_text | confirmed |
| C-004 | Kim et al. 2024 | full_text | confirmed |
| C-005 | Aslan et al. 2018 | full_text | confirmed |
| C-006 | Kulig et al. 2018 | full_text | confirmed |
| C-007 | Niehues et al. 2018 | metadata | unverified |
| C-008 | Grimberg et al. 2026 | full_text | confirmed |
| C-009 | Lee et al. 2022 | full_text | confirmed |
| C-010 | Moon et al. 2020 | full_text | confirmed |

## Appendix C: Limits of this review

- Preprints were read for C-001, C-002, C-003, C-006, C-008, C-009, C-010, and an accepted manuscript for C-005. C-009 and C-010 were read in searched passages only.
- The published version of ref. 36 was not opened (publisher refused; repository copy unreachable). D-03 rests on its preprint.
- Ref. 38 was not read. The supplement of ref. 18 was not opened.
- Areas, energies and peak heights were read from embedded figure images; reading uncertainties are about 10 % for areas and 2–3 meV for energies.
- No raw data or code was available. The density estimate assumes 5 % absorption.
- No search beyond those listed was made for larger funnelling areas in the literature.
