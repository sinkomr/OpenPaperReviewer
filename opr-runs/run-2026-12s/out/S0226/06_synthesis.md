# Review of "Nodal nematic superconductivity in moiré graphene"

| | |
|---|---|
| Paper | arXiv:2610.20605v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial (one source, Wu et al., could not be opened) |
| Human check | none |

Citation verification: partial

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The file reviewed has no Methods section and no Extended Data, although the text relies on both.

## 1. Summary

The paper reports that the zero-bias tunnelling conductance of magic-angle twisted trilayer graphene changes two-fold as an in-plane field is rotated, and reads this as an intrinsic, spontaneous, nodal nematic superconducting state with an in-plane-d triplet component. The observation is strong: at −3.8 V and 105 mK the modulation reaches 13 %, with maxima at 30° and 210°, and values recomputed from the figures agree with the text. The interpretation goes further than the data. About 3.5 % anisotropy on the same axis remains at perpendicular fields where transport superconductivity is destroyed; no angular sweep was taken above the onset temperature; the two contact pairs disagree by about 67° at the gate voltage carrying the headline rotation; and the model assumes a mirror symmetry that the single-gate device is unlikely to have. The most important gap is a clean null at the working doping: the only near-normal angular sweep is at 0.8 K, where heating alone would erase low-energy structure.

**In plain language.** The authors found that how easily electrons tunnel into this superconductor depends on the direction of a magnetic field, with a preferred axis. That part looks real. Whether the superconductor itself chooses that axis, or something else in the device does, has not been settled.

## 2. What the paper establishes

- The tunnelling gap and zero resistance occupy the same gate range; two gap scales coexist (A-01, A-02, A-03).
- A large two-fold zero-bias anisotropy at −3.8 V, axis fixed near 30° as the field grows, with η peaking at 0.7 T (B-01, B-04, B-05, B-06, B-09).
- The anisotropy weakens on entering the edge of the dome and at −4.1 V is not resolved, a useful null (D-01).
- A large shift of the axis at −3.475 V in one contact pair (D-02).
- A spin-Zeeman model with an in-plane-d nematic gap reproduces a two-fold pattern and the low-field rise qualitatively (F-04, F-05, F-07, F-08).

## 3. Main problems

### 3.2 Major

#### I-1: No clean null for the superconducting origin (C-01, C-03, E-03)

Temperature suppresses η from 13.3 % to 0.4 % at 0.8 K (Fig. 3b), where Rxx is already about 95 % of normal. That favours the paper, but kBT = 69 µeV there would also smear out low-energy anisotropy of any origin, and no sweep at or above Tonset = 0.84 K is shown. In perpendicular field η levels off at 3.4–3.5 % at 0.3–0.4 T, on the zero-field axis, where Rxx is 8.6–8.9 kΩ and nearly saturated (Fig. 3c,d). The Fig. 3 caption reports this and suggests superconducting puddles, but no spectrum at 0.4 T shows them, and the text still concludes that order is seen only inside the superconducting state. Angular sweeps above 1 K and in high B⊥ would resolve this.

#### I-2: Critical in-plane field and the link to superconductivity (B-07)

Bc,∥ is not defined. At 1 T, Rxx ≈ 0.5 kΩ, 6–8 % of normal (Fig. 2e, Fig. 3), while η has already halved. Superconductivity in MATTG elsewhere survives to far higher fields [C-002] [C-001]. The peak does not by itself tie η to superconductivity.

#### I-3: Thermal dependence does not single out nodal quasiparticles (C-02)

Thermal smearing (kBT 12 → 26 µeV from 0.14 to 0.3 K) would suppress any low-energy angular structure.

#### I-4: Rotation, strain and contact pairs (D-04, D-05, E-01, E-04)

The headline near-90° jump is one gate voltage: pair 1 gives 135° and pair 2 gives 68° there (Fig. 4r). Pair differences average about 21° over nine matched voltages, contrary to the stated independence of contacts. A rotation at intermediate filling is seen in both, more coarsely. Strain is acknowledged to be present, and no test separates a filling-dependent response to strain from spontaneous order. Repeats with uncertainties, a second device or thermal cycling would help.

#### I-5: Mirror symmetry and the pairing analysis (F-03, F-06)

A two-fold response needs broken six-fold symmetry whichever way the field couples. That nodes are needed is calculated only for spin-Zeeman coupling. The device has one bottom gate; estimated D/ε0 ≈ 0.37–0.43 V/nm at −3.8 V (assumes twist 1.5–1.6°, not stated, and little field from the grounded probe). A gate field breaks the protecting symmetry and permits orbital in-plane coupling [C-004] [C-005], as the earlier related device's report also notes [C-001]. Such coupling is reduced, not absent: MATTG stays superconducting to 10 T at these D [C-002]. The paper states that its triplet argument assumes mirror symmetry (p. 14–15), but not that the need for nodes has been checked without it. The triplet, in-plane-d result (F-06) therefore holds only conditionally, with spin–orbit pinning assumed. Stating D and repeating the calculation with the orbital term would resolve this.

#### I-6: Headline identification: intrinsic, spontaneous, nodal (F-10, F-11, F-12, F-13)

A two-fold response identifies a spontaneous nematic superconducting state only if strain, junction and other extrinsic sources are excluded; the paper's discussion says strain is likely present. Six-fold symmetry is broken in the measured response; spontaneity is not shown. Nodality rests on prior work [C-001] and Extended Data not in the file; the anisotropy allows deep gap minima. One device. The supportable statement is a two-fold superconducting-state response consistent with a nodal nematic state among other explanations.

## 4. Minor and cosmetic points

- A-04, B-02, F-09: evidence is in Methods or Extended Data not supplied.
- F-01: a two-fold response implies nematic superconductivity only if it is intrinsic (the condition is stated on p. 12).
- F-02: mirror symmetry only partly suppresses orbital coupling at this D; the paper notes the condition (p. 14–15).
- A-05: a V shape is consistent with, not proof of, nodes.
- A-06: simultaneous transport and tunnelling in MATTG was already reported [C-001].
- B-03: "away from zero bias" is shown only to ±70 µV.
- B-08: saturation is clear only near the major axis.
- C-04: fine-structure match rests on one or two points at noise level.
- D-03: "pronounced anisotropy across the entire doping range" includes points with η ≈ 1–2 % not separated from noise.
- D-06: contact pairs share only a coarse trend.
- D-08: the cuprate source could not be opened.
- E-02: the inhomogeneity argument cites a resistance-peak paper [C-006].
- G-02: transport work probed below Tc before [C-003].
- G-03: the valley "magnetization as observed" is a model in the source [C-003].
- Reference record: ref 38 gives Russian-edition pages (457) under the English journal name (JETP Lett. 58, 469) [C-010].

## 6. References

Ref 36 supports the gap and nodal statements for another device. Ref 40 supports the rotation statement; it does not observe a valley magnetization. Ref 46 concerns a resistance peak; only its abstract was read. Ref 6 was not opened. Ref 31 shows much higher in-plane critical fields in MATTG. Ref 47 has a published correction to two expressions that its authors say leaves conclusions unchanged [C-011]. Two relevant theory papers on displacement field and in-plane field in MATTG are not cited [C-004] [C-005]. 52 references matched Crossref or arXiv records.

## 7. Methods

- Tunnelling and gap–transport correspondence: sound; no full-bias or clean normal-state angular control.
- Field alignment: calibration not supplied.
- Controls: the B⊥ data do not give a null; the 0.8 K null is confounded by thermal smearing.
- Noise and replication: no uncertainties, one device; the 13 % signal is well above the ≈1 % floor, small values are not.
- Processing: recomputed η values agree with the text.
- Model: omits couplings the device geometry allows.
- Availability: no data or code statement.

## 8. What would settle the open questions

Smallest set that would resolve the Major findings on the headline (there are no Critical findings):

1. Angular sweeps at −3.8 V and −3.475 V at T ≥ 1 K and at B⊥ ≥ 0.4 T, with full spectra.
2. Stated D and twist angle, and a model with orbital coupling at that D.
3. Repeated sweeps with uncertainties for both contact pairs.

Further: a second or dual-gated device (D = 0); thermal cycling; Rxx to the full in-plane critical field; Methods and Extended Data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: two-fold zero-bias anisotropy | established |
| C-01: suppressed with T and B⊥ together with superconductivity | established in part |
| D-04: axis rotates by up to 90° | established in part |
| F-06: triplet, in-plane d favoured | established in part |
| F-10: nodal superconducting state | established in part |
| F-11: spontaneous six-fold breaking | established in part |
| F-12: intrinsic, tunable symmetry | established in part |
| F-13: intrinsic multi-component nodal nematic state | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Gap tracks zero resistance | 2 | Supported | none | High |
| A-02 | Two coexisting gaps | 1 | Supported | none | High |
| A-03 | T dependence of the two gaps | 1 | Supported | none | Medium |
| A-04 | Earlier nodal signatures reproduced | 2 | Cannot Evaluate | Minor | High |
| A-05 | V shape shows a nodal gap | 3 | Partially Supported | Minor | Medium |
| A-06 | New integrated platform | 2 | Partially Supported | Minor | High |
| B-01 | Two-fold anisotropy at zero bias | 2 | Supported | none | High |
| B-02 | Field-alignment compensation | 2 | Cannot Evaluate | Minor | High |
| B-03 | Insensitivity away from zero bias | 1 | Partially Supported | Minor | Medium |
| B-04 | 13.3 % and 30° axis | 2 | Supported | none | High |
| B-05 | Axis fixed versus field strength | 2 | Supported | none | High |
| B-06 | η rises then falls with field | 2 | Supported | none | High |
| B-07 | Peak and decline tie η to superconductivity | 2 | Unsupported | Major | Medium |
| B-08 | Shape of ZBC versus field | 1 | Partially Supported | Minor | High |
| B-09 | Field slope is two-fold | 1 | Supported | none | High |
| C-01 | Suppressed with temperature | 2 | Partially Supported | Major | High |
| C-02 | η drops while Rxx is zero | 3 | Unsupported | Major | Medium |
| C-03 | Vanishes only at Tonset | 3 | Unsupported | Major | High |
| C-04 | Fine structure in B⊥ matches Rxx | 2 | Unsupported | Minor | Medium |
| D-01 | η grows on entering the dome | 2 | Supported | none | High |
| D-02 | Abrupt shift at −3.475 V | 2 | Supported | none | Medium |
| D-03 | Anisotropy across the entire range | 2 | Partially Supported | Minor | High |
| D-04 | Axis rotates by up to 90° | 3 | Partially Supported | Major | Medium |
| D-05 | Contact-pair independence | 2 | Contradicted | Major | High |
| D-06 | Trend independent of contacts | 2 | Partially Supported | Minor | High |
| D-07 | Rotation also seen in MATBG | 1 | Supported | none | High |
| D-08 | Rotation in cuprate films | 1 | Cannot Evaluate | Minor | High |
| E-01 | Rotation excludes strain | 3 | Unsupported | Major | Medium |
| E-02 | Inhomogeneity ruled out | 2 | Unsupported | Minor | Medium |
| E-03 | Order only inside the superconducting state | 3 | Unsupported | Major | High |
| E-04 | Doping dependence reflects a nematic ground state | 3 | Partially Supported | Major | Medium |
| F-01 | Two-fold anisotropy requires nematic state | 3 | Partially Supported | Minor | Medium |
| F-02 | Orbital coupling suppressed by mirror symmetry | 3 | Partially Supported | Minor | Medium |
| F-03 | Independence from mechanism | 3 | Partially Supported | Major | Medium |
| F-04 | Zeeman response requires SOC | 2 | Supported | none | Medium |
| F-05 | E2u in-plane-d state | 2 | Supported | none | Medium |
| F-06 | Favoured state is nematic triplet, in-plane d | 3 | Partially Supported | Major | Medium |
| F-07 | Model shows two-fold anisotropy | 2 | Supported | none | Medium |
| F-08 | Model matches low-field rise of η | 2 | Supported | none | Medium |
| F-09 | Gapped states give negligible anisotropy | 2 | Cannot Evaluate | Minor | High |
| F-10 | Implies a nodal state | 3 | Partially Supported | Major | Medium |
| F-11 | Spontaneous six-fold breaking | 3 | Partially Supported | Major | Medium |
| F-12 | Intrinsic, tunable symmetry | 3 | Partially Supported | Major | Medium |
| F-13 | Intrinsic multi-component nodal nematic state | 3 | Partially Supported | Major | Medium |
| G-01 | Intrinsic nematic SC evidence scarce | 1 | Supported | none | Low |
| G-02 | No direct access deep in the state before | 2 | Partially Supported | Minor | Medium |
| G-03 | Valley orbital magnetization observed | 2 | Partially Supported | Minor | Medium |
| G-04 | Platform as a powerful method | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Park et al., arXiv:2503.16410 (ref 36) | full_text | confirmed |
| C-002 | Cao et al., arXiv:2103.12083 (ref 31) | full_text | corrected |
| C-003 | Cao et al., arXiv:2004.04148 (ref 40) | full_text | confirmed |
| C-004 | Qin and MacDonald, arXiv:2104.14026 | full_text | confirmed |
| C-005 | Lake and Senthil, arXiv:2104.13920 | full_text | corrected |
| C-006 | Vaglio et al. (ref 46) | abstract | confirmed |
| C-007 | Moler et al. (ref 39) | abstract | confirmed |
| C-008 | Wu et al. (ref 6) | metadata | unverified |
| C-009 | Zhang et al., arXiv:2503.15767 (ref 41) | abstract | confirmed |
| C-010 | Kopnin and Volovik, arXiv:cond-mat/9610077 | full_text | corrected |
| C-011 | PNAS correction to ref 47 | full_text | confirmed |

## Appendix C: Limits of this review

- Methods and Extended Data Figs. 1–5 were not available (not in the arXiv file; no ancillary files; no published version found).
- Values were digitized from the PDF's vector graphics (Figs. 2d, 3, 4) or read from rendered panels (Figs. 2e, 4r); the radial calibration of Figs. 3 and 4 was inferred from tick labels and checked against η values stated in the paper.
- Preprint versions of refs 31, 36 and 40 were read, not the published ones.
- No raw data or code.
- The D-field value is an estimate with an assumed twist angle.
