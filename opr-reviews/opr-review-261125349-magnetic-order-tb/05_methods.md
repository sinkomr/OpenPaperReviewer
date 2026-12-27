# Phase 5: Methods deep-dive

## Topic 1: Sample synthesis, phase purity and composition

**What the paper does.** Sol-gel synthesis following [24] (no temperatures or times given in this paper), then a ~500 °C, ~70 bar O2, 36 h anneal with ~5 h cooling (Sec. 2.1). Phase content from PXRD (Fig. 1, 2) and, for Tb and Dy, from NPD (Fig. 5). One sample per composition; the NPD Tb and Dy samples are from other batches than the VSM samples (Sec. 2.4). No measured cation or oxygen composition; oxygen content estimated from other studies (p. 15).

**What standard practice requires.** Report the growth conditions in the paper itself, measure the composition including oxygen, state which batch each measurement used and show the characterisation for that batch (P-49, P-51, P-52, P-53). For a claim of order in a doped phase, homogeneity of the dopant also matters; this is a matter of logic and needs no outside source.

**Assessment.** Gap. Phase identification is sound and is backed by two diffraction techniques for Tb and Dy. Missing: composition and oxygen measurements, the χ(T) of the NPD batches, and replicate samples. These gaps bear directly on whether the order is intrinsic (C-09), on what the anneal changed (E-05, E-06, E-09), and on the Ln fractions (A-04).

**Claims affected.** A-04, A-07, C-03, C-09, E-05, E-06, E-09.

**What would close it.** EDS mapping of the Tb and Dy samples; TGA of each sample before and after annealing; χ(T) of the NPD batches.

## Topic 2: Neutron powder diffraction

**What the paper does.** Echidna (2.0468 Å) refinements at 30 K with NiO as the only impurity; Wombat (2.4153 Å) patterns at ~3 and ~30 K showing extra peaks; Gaussian fits of a doublet near 30° with fixed widths; 8 T field difference patterns at 8 and 15 K (Figs. 5, 6, S4).

**What standard practice requires.** Magnetic origin shown by temperature and field dependence (done); a propagation vector and symmetry analysis (C-004); an ordered moment normalised to nuclear peaks; peak widths compared with the instrumental resolution to support "long-range"; stated detection limits for impurity phases (P-24, P-32–P-36).

**Assessment.** Sound in establishing a magnetic origin: the extra scattering appears on cooling, is suppressed by field, and is seen at the same d-spacings on two instruments (recomputed: 4.67 Å and 2.97 Å, at 25.3° and 40.3° on Echidna, matching the field-suppressed dips in Fig. 6 and Fig. S4). Gap: no k-vector, no moment, no resolution comparison, no detection limit, and the temperature dependence is coarsely sampled (no Dy points between 13 and 30 K). Dy is a strong neutron absorber; no absorption correction is mentioned (P-35), which affects intensities but not peak positions.

**Claims affected.** C-03, C-04, C-06, C-09.

**What would close it.** A k-search and a model refinement, even a constrained one, giving an ordered moment per Ln; the instrumental FWHM at 30° on Wombat; temperature scans in 1–2 K steps through 10–25 K.

## Topic 3: Magnetization and its analysis

**What the paper does.** VSM χ(T) (ZFC/FC said to be measured; ZFC shown for Tb, Dy) and m(H) to 7 T; fixed χ0 = 0.001 emu/mol/Oe subtracted for all samples, taken from other samples; Curie–Weiss fits over stated ranges (Table S1); molecular-field spin-flop analysis with free-ion J (Eqs. 1–3).

**What standard practice requires.** Stated sample masses and holder background, definition of transition temperatures, fit ranges and robustness to them, caution with θCW for crystal-field-split rare earths (C-003); ac susceptibility to test for glassiness (C-005) (P-37–P-40).

**Assessment.** Sound for the observations: anomalies, field dependence and µeff are clear and consistent. Gap: χ0 is borrowed rather than fitted; no uncertainties; θCW used as a sign of exchange despite crystal-field contributions (B-10); spin-flop model with free-ion parameters used to infer weak anisotropy (B-12); no ac χ or FC data shown for the Tb/Dy anomalies (B-07).

**Claims affected.** B-07, B-10, B-12.

**What would close it.** ac χ at several frequencies; Curie–Weiss fits with χ0 free and over several windows; heat capacity for entropy and crystal-field information.

## Topic 4: X-ray diffraction and structural comparisons

**What the paper does.** Cu Kα PXRD, Rietveld (FullProf); lattice parameters (Fig. 2(b)); phase fractions with a representative I4/mmm model (Fig. 2(d)); Table 1 compares low-temperature NPD structures of Tb and Dy with La3Ni2O7 values attributed to [14].

**What standard practice requires.** Agreement indices and plausibility checks of refined models; angle calibration for small lattice changes; quantitative phase analysis with stated accuracy; a reference compound refined the same way (P-41–P-45, P-54).

**Assessment.** Gap. No R-factors are given for any refinement. No La3Ni2O7 sample was made, and the La3Ni2O7 column of Table 1 could not be traced to [14] (C-001); its in-plane Ni–O bonds (2.006, 2.042 Å) are geometrically unusual and differ from the 1.917/1.938 Å recomputed from [24]'s La2.7Pr0.3Ni2O7 coordinates (C-002). The volume change implied by Table 1 (1.5–1.7%) is inconsistent with the ~0.2% stated from PXRD. The bond-angle comparison is sound because an independent La3Ni2O7 value (168.5(3)°, C-007) agrees with the baseline used.

**Claims affected.** A-02, D-01, D-04, D-05.

**What would close it.** The source of the La3Ni2O7 column, or a La3Ni2O7 refinement from the same NPD set-up; agreement indices for all refinements.

## Topic 5: Electrical transport

**What the paper does.** Four-probe AC resistance on pellets, ~10 µA (Sec. 2.3); R shown normalized to 300 K; TDW from the midpoint of the dR/dT downturn (Fig. 7).

**What standard practice requires.** Geometry and conversion to resistivity when magnitudes are compared; a consistent TDW criterion when comparing with literature; checks of contact linearity (P-46–P-48).

**Assessment.** Sound for comparing temperature dependences and for the before/after-anneal change in each sample (E-03, E-04). Gap where magnitudes or literature values are compared: "higher electrical resistivity" (D-06) cannot be read from normalized data, and the TDW suppression relative to La3Ni2O7 (E-02) mixes criteria.

**Claims affected.** D-06, E-02.

**What would close it.** Absolute resistivity with dimensions; TDW of a La3Ni2O7 reference with the same criterion.

## Topic 6: Controls and the logic of the annealing experiment

**What the paper does.** Every composition is measured before and after the same anneal, and compositions with paramagnetic Ln act as controls for the Tb/Dy magnetism (E-07). No unsubstituted control; no anneal variant that separates oxygen uptake from phase formation.

**What standard practice requires.** A control in which the claimed effect should be absent and variables changed one at a time (P-6, P-8).

**Assessment.** Sound in using the other Ln samples as a within-paper control for the magnetic changes. Gap: the anneal changes oxygen content and phase content at once, so E-09 cannot be decided; [34] (C-008) reports that fast cooling avoids the secondary phase, which offers a direct control.

**Claims affected.** E-05, E-09, F-05.

**What would close it.** A fast-cooled anneal of the Tb sample, with oxygen content measured.

## Topic 7: Uncertainties and data availability

**What the paper does.** Uncertainties are given for Table 1 and the fixed NPD peak widths; none for TN, TN′, HSF, TCW, µeff, TDW, weight fractions or lattice parameters in the text. Data are said to be stored at an OSF link (title page).

**What standard practice requires.** An uncertainty on every headline quantity (P-3, P-4); a repository with the data behind the main figures (P-1).

**Assessment.** Gap for uncertainties; the main conclusions are qualitative, so this mostly limits comparisons (E-02, D-04). Data availability: a repository is named, which is good practice; its contents were not opened in this review.

**Claims affected.** B-05, E-02, E-04, D-04.

**What would close it.** Uncertainties on the transition temperatures and fields; a description of the OSF contents.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | complies | Topic 7 |
| P-2 | Analysis repeatable | not enough detail to tell | Topics 2, 3 |
| P-3 | Uncertainties stated | departs | Topic 7; B-05, E-02 |
| P-4 | Uncertainties propagated | departs | B-11 |
| P-5 | Calibration described | departs | Topic 4 |
| P-6 | Control comparison | departs | Topic 6; A-02, E-02 |
| P-7 | Protection against expectation | not enough detail to tell | not stated; not expected in this field |
| P-8 | Alternatives tested | departs | B-07, B-12, E-09 |
| P-9 | Processing steps described | complies | χ0, Gaussian fits, dR/dT stated |
| P-10 | Unprocessed data shown | departs | C-05; FC curves for Tb/Dy not shown |
| P-11 | Robustness to processing | departs | B-09, C-06, E-02 |
| P-12 | Evidence proportional to claim | departs | C-03 |
| P-13 | Independent lines of evidence | complies | C-03 (χ, m(H), NPD) |
| P-14 | Conclusions match results | departs | C-03 ("long-range"), F-05 |
| P-15 | Values beyond limits | complies | B-09 (µeff at free-ion values) |
| P-16 | Same quantity same value | departs | A-02 vs Table 1 volume |
| P-17 | Derived numbers recomputable | departs | A-04 (assumption); B-11, F-02 recomputed fine |
| P-18 | Figures match text | departs | D-06; Fig. 7 caption panel labels |
| P-19 | Separate measurements distinct | complies | Figs. 3, 4, 8 panels show distinct data |
| P-20 | Sample size, replication unit | departs | one sample per composition |
| P-21 | Effect sizes with uncertainties | departs | D-04, E-02 |
| P-22 | Analysis choices disclosed | complies | peak window and fixed widths stated (C-06) |
| P-23 | Scatter fits measurement | not enough detail to tell | C-06 (error bars hidden by symbols) |
| P-24 | Long-range vs short-range | departs | C-03 |
| P-25 | Order in main phase | departs | C-09 |
| P-26 | Disorder mimicking order | not enough detail to tell | C-09 (Ln homogeneity not measured) |
| P-27 | Density wave shown directly | departs | E-01 (transport only; acceptable given literature) |
| P-28 | Order parameter couples | complies | C-06 (NPD intensity) |
| P-29 | Transition vs crossover | not enough detail to tell | C-06 (gradual Tb onset) |
| P-30 | Bulk thermodynamic signature | departs | no heat capacity; C-03 |
| P-31 | Broadened transitions | not enough detail to tell | C-06 |
| P-32 | Magnetic origin shown | complies | C-02, C-07 |
| P-33 | Magnetic structure model | departs | C-04 |
| P-34 | Ordered moment | departs | C-09 |
| P-35 | Absorption | not enough detail to tell | Topic 2 (Dy) |
| P-36 | Spurious scattering | complies | temperature and field dependence (C-02) |
| P-37 | Moment from signal; mounting | not enough detail to tell | Topic 3 |
| P-38 | Holder background | not enough detail to tell | Topic 3 (signals large) |
| P-39 | Normalisation and units | complies | emu/mol, per formula unit; µeff per Ln |
| P-40 | χ(T)-derived quantities | departs | B-05, B-10 (definition of TN; CEF) |
| P-41 | Phase identification | complies | A-01, A-05 (A-07 identity open) |
| P-42 | Detection limit | departs | B-08, C-09 |
| P-43 | Angle calibration | departs | A-02 |
| P-44 | Refinement quality | departs | C-01, D-05 (no R-factors) |
| P-45 | Phase-fraction accuracy | departs | A-04, A-06 |
| P-46 | Contacts | not enough detail to tell | E-03 |
| P-47 | Geometry to resistivity | departs | D-06 |
| P-48 | Excitation and heating | complies | 10 µA stated |
| P-49 | Growth conditions | departs | Topic 1 (sol-gel details only by reference) |
| P-50 | Reaction completeness | complies | A-01 (trace NiO only) |
| P-51 | Measured composition | departs | E-06, Topic 1 |
| P-52 | Which sample per measurement | departs | NPD vs VSM batches; C-03 |
| P-53 | Replicates | departs | Topic 1 |
| P-54 | Comparison with other labs | departs | D-01, D-05, E-02 |

## Effect on verdicts

No verdict changed.
