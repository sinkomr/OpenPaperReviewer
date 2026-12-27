# Review of "Anisotropy of Ultrafast Strain in V2O3 Thin Films: Out-of-Equilibrium Phase Transitions under Interfacial Clamping"

| | |
|---|---|
| Paper | arXiv:2609.11419, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper uses azimuth-resolved X-ray diffraction to show that the (110)H spacing of granular V2O3 films depends on direction relative to the sapphire substrate, statically, across the PM-AFI transition and after photoexcitation. These observations hold up well. The photoinduced metallic component reaches, in every sector, the spacing of the same film's static metal; the paper's own figures show this and it is the clearest support for a constraint that persists out of equilibrium. What is not established is narrower: that the azimuth isolates grain families of given orientation (only Phi=0 does), that a colder substrate is what causes the transient anisotropy, and that clamping selects an ultrafast switching pathway. The most important reason is that lateral confinement between connected grains under a wide pump spot, and ordinary heating into a constrained metal, could give the same data, and neither is tested.

**In plain language.** The film is stuck to a crystal underneath, which limits how its atoms can move in some directions. The X-ray data show this clearly. They do not show that this changes how fast or by what route the material switches from insulator to metal.

## 2. What the paper establishes

- A V2O3 film on sapphire has a direction-dependent in-plane lattice spacing, present at two thicknesses (A-05, B-01) and weak or absent in the Cr-doped film.
- The azimuthal profile inverts across the thermal transition and the spacing jump halves between Phi=0 and 60 degrees (B-02, B-03, B-04, B-05).
- Transient anisotropy at room temperature and in the pumped AFI phase (D-01, D-02, E-01, E-02, E-04).
- A two-component analysis separates converted fraction, which follows fluence, from PM-component position, which depends on direction (E-03, E-05, E-07, E-09, E-11); single and double fits agree (E-06).
- The PM component at 80 K matches the static 170 K film spacing within 0.0015 1/A at 0, 20, 40 and 60 degrees; relative to the dark AFI its shift is 0.0215 to 0.0120 1/A against a bulk jump of 0.0224 (E-08). This comparison is the review's, from Figs. 3b, 4c and S4.
- Azimuth dependence recurs on Si/SiO2 and in NiS2 (F-01, F-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Cause of the transient anisotropy is not isolated (D-05, F-04)

The pump spot (1.2 x 0.3 mm) is far wider than any film thickness, so a laterally connected film cannot relax sideways for tens of nanoseconds (lateral sound speed of order 8 km/s, assumed), whatever the substrate temperature [C-001]; out-of-plane-weighted strain is then expected from geometry. The authors can reply that the films are granular (Fig. 1a) and that substrate-attached grains are partly clamped by the substrate, as the FePt work they cite and [C-001] describe. That makes their mechanism plausible, but grain connectivity is not characterised, no unconstrained control exists, and the Si/SiO2 and NiS2 films are also supported films. Narrower statement: supported films pumped over wide spots respond anisotropically. Resolve with a lifted-off or island sample, or a one-dimensional thermoelastic model compared with the data.

#### I-2: A constrained end state is shown, not a selected ultrafast pathway (E-10)

X-ray pulses are about 100 ps; positions and fractions against Phi are analysed at 500 ps, where each sector's PM spacing equals the film's static metal spacing. Heating above the transition followed by an ordinary constrained metal gives the same data. The paper's reply is that clamping selects the structural metric reached (p. 2) without different dynamics (p. 8), which the data support (E-09); but it also claims a selected pathway (pp. 2, 9) and a role in ultrafast switching (p. 10). No transient temperature is given for the 80 K series. Resolve with ps-resolved azimuthal data on the sapphire sample and a temperature estimate.

## 4. Minor and cosmetic points

- Azimuth does not isolate grain families except at Phi=0: for q at angle Phi the basal-plane tilt beta obeys cos(beta) = cos(chi) sin(Phi), so the 60-degree sector mixes tilts of 30 to 90 degrees. Sector values are averages; the paper's "mainly probe" (pp. 3-4) partly says so, and the sector comparisons stand (A-03).
- LaB6 check stated at 15 cm, data at 120 mm (A-01).
- For Phi near 90 degrees the basal plane is not necessarily parallel to the substrate (A-04, contradicted by geometry).
- Fig. S6 gives a 0-to-60-degree ratio near 3, not 2, and a shift of opposite sign to V2O3 (F-02).
- Static anisotropy of the Cr film is marginal (B-01).
- The thermal-mismatch calculation is not reproducible and predicts about 1.7 times the measured anisotropy (C-01).
- Shift ratio between films (about 6) exceeds the coefficient ratio (2.3) (D-03).
- dT of 600 K is given without inputs; the measured 0.64% strain suggests a few hundred kelvin (D-04).
- The transport implication is untested (E-12).
- Fig. 3d legend reads (V0.05Cr0.95)2O3 instead of 5% Cr (methods topic 6).
- No error bars in Figs. 2-4 and S2-S4; main-film thickness, replicate number and data availability are not stated (methods topics 3, 5, 6).

## 6. References

Ref. 6 supports the strain-wave statement; refs. 7-9 support the lattice's role in part. Ref. 28 supports constrained transient response in granular films, with a geometric mechanism. Refs. 10 and 11 support substrate effects on the transition. The values taken from refs. 20 and 22 could not be checked (abstracts only). The diffraction stress-analysis literature [C-012] is not cited.

## 7. Methods

Sound: two fit models agree, line cuts are shown, a Cr-doped film serves as an internal null, and two further films are measured. Gaps: orientation interpretation (topic 1), calibration distance (topic 2), uncertainties (topic 3), lateral confinement and temperature (topic 4), sample description and controls (topic 5), labels and data availability (topic 6).

## 8. What would settle the open questions

1. Free-standing or patterned-island film at matched absorbed energy (I-1).
2. ps-resolved azimuthal diffraction of the AFI film on sapphire, with a temperature estimate (I-2).
3. Pole figure and tensor analysis (A-03).
4. Static line shapes per sector in the AFI phase; fit uncertainties.
5. Calibrant at 120 mm; elastic model for Fig. 3d.

No Critical finding requires resolving.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: Curvature inversion | established |
| B-03: Evidence for partial clamping | established |
| B-05: Order-parameter jump depends on Phi | established |
| E-08: Full versus reduced contraction | established |
| E-09: Fraction versus maximum distortion | established |
| E-10: Selector of ultrafast switching | established in part |
| F-03: Other substrate and material | established |
| F-04: Interfacial constraint as general cause | established in part |
| F-05: General route | established |

## Citation verification

Partial. Thirteen of the fourteen outside sources in the table were opened at abstract or full-text level; one (C-013) was confirmed by record only. Values that the paper takes from refs. 20 and 22 were not checked. One citation was corrected: [C-012] had been cited for the averaging over grain orientations, which its abstract does not state; that point now rests on geometry. Ref. 28 has a published erratum (doi:10.1063/5.0022340) that was not read. No verdict of Contradicted rests on an outside source.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | LaB6 azimuthal check | 1 | Partially Supported | Minor | Medium |
| A-02 | Sector to orientation mapping | 1 | Supported | none | High |
| A-03 | Azimuth isolates grain families | 2 | Partially Supported | Minor | High |
| A-04 | Basal plane at Phi=90 | 1 | Contradicted | Minor | High |
| A-05 | Thickness dependence | 1 | Supported | none | High |
| B-01 | Static anisotropy in both compounds | 1 | Partially Supported | Minor | Medium |
| B-02 | Curvature inversion | 2 | Supported | none | High |
| B-03 | Evidence for partial clamping | 2 | Supported | none | Medium |
| B-04 | Transition jump versus Phi | 1 | Supported | none | High |
| B-05 | Order-parameter jump depends on Phi | 2 | Supported | none | Medium |
| C-01 | Thermal-mismatch estimate | 2 | Partially Supported | Minor | Medium |
| C-02 | Weaker effect expected for Cr film | 1 | Supported | none | Medium |
| D-01 | Room-temperature photoresponse | 1 | Supported | none | High |
| D-02 | Transient curvature inversion | 1 | Supported | none | High |
| D-03 | Shift size versus expansion coefficient | 1 | Partially Supported | Minor | Medium |
| D-04 | Temperature rise of 600 K | 2 | Unsupported | Minor | Medium |
| D-05 | Cause of transient anisotropy | 2 | Partially Supported | Major | Medium |
| E-01 | Low-temperature shift | 1 | Supported | none | High |
| E-02 | Similar time evolution | 1 | Supported | none | High |
| E-03 | PM fraction independent of Phi | 2 | Supported | none | Medium |
| E-04 | Displacement versus Phi | 1 | Supported | none | High |
| E-05 | PM-component position | 2 | Supported | none | High |
| E-06 | Single versus double fit | 1 | Supported | none | High |
| E-07 | Equal averages, different fractions | 1 | Supported | none | High |
| E-08 | Full versus reduced contraction | 2 | Supported | none | Medium |
| E-09 | Fraction versus maximum distortion | 2 | Supported | none | Medium |
| E-10 | Selector of ultrafast switching | 2 | Partially Supported | Major | Medium |
| E-11 | No universal photoinduced state | 2 | Supported | none | High |
| E-12 | Implication for transport | 2 | Unsupported | Minor | Medium |
| F-01 | Si/SiO2 ratio | 2 | Supported | none | High |
| F-02 | NiS2 ratio | 2 | Contradicted | Minor | High |
| F-03 | Other substrate and material | 2 | Supported | none | Medium |
| F-04 | Interfacial constraint as general cause | 2 | Partially Supported | Major | Medium |
| F-05 | General route | 2 | Supported | none | Medium |
| F-06 | Cited strain-wave mechanism | 1 | Supported | none | Medium |
| F-07 | Novelty framing | 1 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Mattern and co-authors, doi:10.1016/j.pacs.2023.100503 | full_text | confirmed |
| C-002 | Dernier and co-authors, doi:10.1103/PhysRevB.2.3771 | abstract | confirmed |
| C-003 | McWhan and co-authors, doi:10.1103/PhysRevB.2.3734 | abstract | confirmed |
| C-004 | von Reppert and co-authors, doi:10.1063/1.5050234 | abstract | confirmed |
| C-005 | Amano and co-authors, doi:10.1038/s41567-024-02628-4 | abstract | confirmed |
| C-006 | Lantz and co-authors, doi:10.1038/ncomms13917 | abstract | confirmed |
| C-007 | Singer and co-authors, doi:10.1103/PhysRevLett.120.207601 | abstract | confirmed |
| C-008 | Ronchi and co-authors, doi:10.1103/PhysRevB.100.075111 | abstract | confirmed |
| C-009 | Sakai and co-authors, doi:10.1063/1.4937456 | abstract | confirmed |
| C-010 | Barazani and co-authors, doi:10.1002/adfm.202211801 | abstract | confirmed |
| C-011 | Eckert and co-authors, doi:10.1063/1.1662787 | abstract | confirmed |
| C-012 | Welzel and co-authors, doi:10.1107/S0021889804029516 | abstract | corrected |
| C-013 | Schuler and co-authors, doi:10.1016/S0040-6090(96)09399-6 | metadata | unverified |
| C-014 | Taha Sultan and co-authors, doi:10.1063/5.0245429 | abstract | confirmed |

## Appendix C: Limits of this review

No raw data or code. Values read from 300-600 dpi figure crops carry about 0.0003 1/A uncertainty. Most sources were read at abstract level. The sound speed used in I-1 and the sapphire-mismatch estimate are approximate. Supplementary material was in the same PDF and was read.
