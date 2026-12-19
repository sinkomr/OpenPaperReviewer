# Phase 5: Methods deep-dive

## Topic 1: Growth and composition

**What the paper does.** Bi-flux growth with a full temperature profile, purities, crucible and atmosphere (Methods p. 2). ICP-OES on dissolved crystal pieces, up to three runs per crystal, with stated exclusion criteria (Tables S1–S3); SEM-EDX on surfaces and cross-sections; a Bi inclusion analysed (Fig. S2, Table S4).

**What standard practice requires.** Composition measured on the crystals whose properties are reported, with digestion completeness, blanks, emission lines and reference materials stated, and a check of homogeneity and flux residues (composition-analysis and crystal-growth cards).

**Assessment.** Sound for the central purpose: (Mn+Cr):Sn is measured on each crystal and is within ~1 % of 3:1, and the per-run data are given so that the means can be recomputed (they agree). Gaps: no blanks, lines or certified reference material; exclusions decided after seeing the data (including one run of the undoped crystal at 103 %); x = 0.15 rests on one accepted run out of two; EDX for x = 0.04 disagrees with ICP (A-03); Table S1 and S3 both say "2σ" for different statistics (standard error vs standard deviation); Table I's "refined x" comes from the ICP+EDX mean though its caption says it follows from the ICP Cr content. No XRD phase-purity check is shown; the only structural check is the 473 K neutron refinement of x = 0.08. Whether the ICP, magnetometry and transport were done on the same piece of each crystal is not stated (P-30).

**Claims affected.** A-01, A-03, B-04.

**What would close it.** Blanks and a reference material for ICP; the specimen used for each measurement; powder XRD of each composition.

## Topic 2: SQUID magnetometry

**What the paper does.** MPMS-XL in DC mode; χ(T) at 1000 Oe ZFC/FC; M(H) to ±5 T at three temperatures and two orientations (Figs. 2, S3–S5).

**What standard practice requires.** Sample mass and orientation, holder background, normalisation, demagnetisation for FM-like signals, and field resolution near zero adequate for coercivity claims (magnetometry card; remanent field: C-007).

**Assessment.** Sound for the phase classification: the suppression of the 290 K step (B-03) and the FM-like rise (B-05) are far larger than any plausible background. Gap: masses, which in-plane direction H⊥c is, and holder backgrounds are not given; no demagnetisation correction for the x ≥ 0.08 FM component; M(H) near zero sampled in ~500 Oe steps, which prevents the comparison of magnetisation and AHE coercivities (C-15) and leaves the 5 K remanence unresolved (B-06); the field at which the moments in D-07, D-08 are taken is not stated.

**Claims affected.** B-06, C-15, D-07, D-08.

**What would close it.** Fine-step M(H) loops near zero field after a stated field history; sample masses and orientation.

## Topic 3: Hall transport and field at the sample

**What the paper does.** PPMS Dynacool, I∥c, B∥[01-10], silver-epoxy contacts on bulk crystals, "van der Pauw" geometry with two transverse probes; antisymmetrisation of ±7 T field-cooled data for the zero-field AHE (Methods p. 3, Note 3, Fig. S6).

**What standard practice requires.** Geometry and conversion formula, thickness, excitation and contact checks (transport card); ρxx for σxy and scaling analysis (C-008); measured or corrected remanent field for coercive fields of tens of Oe (C-007).

**Assessment.** Gap. The geometry described is not a van der Pauw lamella, and no thickness or formula is given, so the absolute ρH scale is uncertain (C-04). ρxx is not reported, so σxy cannot be formed and the Berry-curvature attributions are not tested (C-02, C-14). Field resolution, sweep range, sweep rate and remanent-field handling are not stated; this matters for the 20 Oe value (C-05) because a trapped field of tens of Oe narrows the apparent loop (C-007), and for the 10 K loop offset (C-10). Table S5 values do not match Fig. 3(b) as read (C-09). Sound: the T dependence of Bc for x = 0.08 (factor 2) is far larger than these effects (C-08); the zero-field protocol for Fig. 3(a) is stated clearly.

**Claims affected.** C-02, C-04, C-05, C-06, C-09, C-10, C-14.

**What would close it.** Sample dimensions and formula; ρxx(T); remanent field measured with a reference under the same field history; field step and sweep rate.

## Topic 4: Neutron diffraction and magnetic-structure refinement

**What the paper does.** ZEBRA, λ = 1.179 Å (1.178 Å in Table II caption), rocking curves for chosen reflections, Gaussian integration, Lorentz and absorption corrections, Mag2Pol refinement with three domains at fixed equal fractions; models Cmc′m′ and C2′/c′; data at 473, 300, 120, 10 K (Methods p. 2; Table II; Fig. 5a).

**What standard practice requires.** Symmetry analysis with all allowed magnetic space groups refined against the same data and compared by a stated criterion; number of reflections; extinction; temperature dependence of a magnetic reflection to locate a transition (neutron-scattering card items 1–3; model-fitting items 4–6).

**Assessment.** Sound at 473 and 300 K: the paramagnetic and Cmc′m′ assignments agree with established Mn3Sn, and the ordered moment (2.2–2.7 µB) is reasonable. Gap at 120 K: the paper itself says Cmc′m′ fits as well as C2′/c′; χ²r for Cmc′m′ at 120 K is not given; µc is undetermined; the measurements are in zero field while the canting is said to be field-induced; there is no temperature scan, so no transition temperature is obtained from neutrons. The symmetry reduction in the abstract (D-04) therefore has no diffraction basis beyond compatibility. Number of reflections, extinction treatment and the effect of fixing domain fractions are not stated.

**Claims affected.** D-03, D-04, D-05.

**What would close it.** χ²r for both groups at each temperature with the same reflections; in-field diffraction; a temperature scan of a µc-sensitive reflection.

## Topic 5: Replication and sample-to-sample variation

**What the paper does.** Eight crystals grown; magnetometry on all (crystals C, D in SI only); transport on four compositions, one crystal each; neutron on one crystal.

**What standard practice requires.** Number of samples per result, best vs typical, spread related to measured properties (reproducibility card).

**Assessment.** Sound for B-03: four independently grown crystals (B–E) with 4.4–4.7 % Cr show the same χ(T). Gap for transport: x = 0.04 and 0.05, almost the same composition, differ in Bc by a factor ~4 and in ρH by 40 %, so the sample-to-sample spread of Bc is at least as large as the effect attributed to doping between them; the "record" rests on one loop of one crystal. The comparison with other laboratories (Fig. 3c) gives no uncertainties or measurement conditions for the literature values.

**Claims affected.** C-05, C-06, E-02.

**What would close it.** AHE loops on crystals C and D (same composition as E) and on the undoped crystal A.

## Topic 6: Consistency of reported values across sections

**What the paper does.** Reports transition temperatures, Bc and moments in the abstract, text, figures, tables and SI.

**What standard practice requires.** One value per quantity throughout (consistency card).

**Assessment.** Gap. x = 0.08 transition: 170 K (Abstract), 250 K and 180 K (Results), 180 K (Conclusion). Nakatsuji Bc: 80 Oe (text) vs ~450 Oe (Fig. 3c, same work cited as [14]). Growth route of [14]: Czochralski (p. 2) vs Sn-flux (Fig. 3c). Bc of x = 0.08 at 300 K: 504 Oe (Table S5) vs ~710 Oe (Fig. 3b) vs ~590 Oe (Fig. 4b). Reduction: "order of magnitude" (Abstract) vs "at least two-thirds" (Results). λ: 1.179 vs 1.178 Å. Undoped transition: "290 K" vs ~284 K in Fig. 2 (cosmetic). Duplicate reference [1] = [14].

**Claims affected.** C-06, C-07, C-09, D-04, A-05.

**What would close it.** A single defined value for each quantity.

## Topic 7: Data and code availability

**What the paper does.** No data or code statement; reduction with "pyzebra online suite" (reference "To be published") and Mag2Pol.

**What standard practice requires.** Data for the main results in a repository, or a reason (availability card).

**Assessment.** Gap: raw loops, χ(T), ICP raw data and neutron integrated intensities are not available; this is what prevents checking C-09 and the field resolution directly.

**Claims affected.** none directly.

**What would close it.** A data deposit with the loops, M(H), integrated intensities and refinement inputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 7 |
| P-2 | Analysis repeatable | not enough detail to tell | Topics 3, 4 |
| P-3 | Uncertainties stated | departs | C-05, D-07; Topic 3 |
| P-4 | Uncertainties propagated | complies | A-01; Topic 1 |
| P-5 | Instrument calibration | not enough detail to tell | Topics 1, 3 |
| P-6 | Undoped control | departs | C-06; complies for χ(T) B-03 |
| P-7 | Alternatives tested | departs | C-02, C-06, D-04 |
| P-8 | Processing steps described | complies | Methods p. 3; Topic 4 |
| P-9 | Unprocessed data | departs | Topic 7 |
| P-10 | Independent lines of evidence | complies | B-03 (χ and AHE); departs for D-04 |
| P-11 | Conclusions match results | departs | C-06, D-04, E-01 |
| P-12 | Values beyond benchmarks | departs | C-06 |
| P-13 | Same value everywhere | departs | Topic 6 |
| P-14 | Recomputable numbers | complies | A-01 (Table S1 recomputed) |
| P-15 | Figures show text | departs | C-09, B-06 |
| P-16 | Separate measurements differ | complies | C-08 |
| P-17 | Number of samples | departs | Topic 5 |
| P-18 | Exclusions disclosed | complies | Table S2 caption; Topic 1 |
| P-19 | Scatter consistent | complies | ICP runs; Fig. 3(a) curves are smooth but derived from continuous warming |
| P-20 | Composition on measured samples | complies | A-01 |
| P-21 | ICP dissolution, blanks, CRM | not enough detail to tell | Topic 1 |
| P-22 | Emission lines | not enough detail to tell | Topic 1 |
| P-23 | Standards, matrix | not enough detail to tell | Topic 1 |
| P-24 | Sampled volume, homogeneity | departs | A-03 |
| P-25 | Detection limit for <LOD | not enough detail to tell | Table I |
| P-26 | Growth route reported | complies | Methods p. 2 |
| P-27 | Competing phases checked | departs | Topic 1 |
| P-28 | Flux residues | complies | Fig. S2, Table S4 |
| P-29 | Single grain | not enough detail to tell | Topic 1 |
| P-30 | Specimen per measurement | not enough detail to tell | C-15; Topic 1 |
| P-31 | EDX quantification | not enough detail to tell | A-03 |
| P-32 | Dimensions, orientation | departs | Topic 2 |
| P-33 | Holder background | not enough detail to tell | Topic 2 |
| P-34 | Normalisation of moment | not enough detail to tell | D-07, D-08 |
| P-35 | Demagnetisation | departs | B-05; Topic 2 |
| P-36 | Transition definitions | departs | B-01, D-04 |
| P-37 | Magnetic origin of scattering | complies | D-01, D-02 (T dependence 473 vs 300 K) |
| P-38 | All allowed models refined | departs | D-02, D-04 |
| P-39 | Moment normalisation, extinction | not enough detail to tell | Topic 4 |
| P-40 | Spurious scattering | not enough detail to tell | Topic 4 |
| P-41 | Contacts | not enough detail to tell | Topic 3 |
| P-42 | Resistivity conversion | departs | C-04 |
| P-43 | Hall offsets | complies | antisymmetrisation, Methods p. 3 |
| P-44 | Carrier model tested | departs | C-12 |
| P-45 | Excitation, heating | not enough detail to tell | Topic 3 |
| P-46 | Intrinsic vs extrinsic AHE | departs | C-02, C-14 |
| P-47 | Order parameter at transition | departs | D-04 |
| P-48 | Transition vs crossover in field | departs | B-05, D-04 |
| P-49 | Order of transition | departs | B-07 |
| P-50 | Width vs composition spread | not enough detail to tell | B-05 |
| P-51 | Spin glass static/bulk | not enough detail to tell | B-02, D-06 |
| P-52 | Order from main phase | not enough detail to tell | B-05 |
| P-53 | Disorder quantified | departs | B-05 |
| P-54 | Model comparison criterion | departs | D-03, D-04, D-05 |
| P-55 | Fixed parameters | not enough detail to tell | D-03 |
| P-56 | Best vs typical | departs | C-05, C-06 |
| P-57 | Spread related to properties | departs | Topic 5 |
| P-58 | Inter-lab comparison | departs | C-06 |
| P-59 | Remanent field | departs | C-05 |
| P-60 | Field history | departs | C-10 |
| P-61 | Sweep details | departs | C-05, B-06, C-15 |
| P-62 | Instrument configuration | complies | Methods p. 2 |

## Effect on verdicts

No verdict changed.
