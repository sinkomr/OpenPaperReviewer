# Review of "Nodal nematic superconductivity in moiré graphene"

| | |
|---|---|
| Paper | arXiv:2610.20605, v1 (14 Oct 2026) |
| Notices on the paper | none found (arXiv landing page checked 2026-12-13) |
| Review | standard; 2026-12-13 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures, in one magic-angle twisted trilayer graphene (MATTG) device, how the zero-bias tunneling conductance depends on the direction of an in-plane magnetic field. It finds a two-fold anisotropy of up to about 13% that exists only in the superconducting state and whose axis changes with carrier density, including a jump of roughly 80–100°. These observations are well supported (B-01, C-01, D-03). The paper concludes that the superconducting state is an intrinsic, multi-component nodal nematic state that spontaneously breaks six-fold symmetry (F-01, F-02). That conclusion holds only in a narrower form. The arguments that the anisotropy is not inherited from an anisotropic normal state (C-05) and not caused by heterostrain (D-06, D-08, D-09) do not exclude those alternatives. The single most important reason: the probe used cannot see normal-state nematicity, and a source the paper cites (ref. 47) shows that fixed strain can rotate an anisotropy axis by ~90° with filling. The further inference of a triplet state with in-plane d-vector (F-05) assumes mirror symmetry, which a single-gated device does not have at finite density (E-03).

**In plain language.** The authors turn a magnetic field around within the plane of a special graphene sandwich. They find that the superconductor lets electrons tunnel in slightly more easily along one direction than the perpendicular one, and that this preferred direction changes as they add electrons. That is a real and interesting effect. They interpret it as the superconductor itself choosing a direction on its own. But the same effect could arise if the material were already slightly stretched or lopsided before it became superconducting, and the paper's tests do not rule that out.

## 2. What the paper establishes

- **A working simultaneous transport–tunneling device.** The gapped region in tunneling coincides with zero resistance (A-01, A-02). The spectrum shows a ~0.1 meV V-shaped gap inside a ~1 meV pseudogap-like feature (A-03, A-05), reproducing ref. 36 [C-001]. The low-energy gap fades with SC (A-04, in part).
- **A two-fold in-plane-field anisotropy of the zero-bias conductance in the SC state (B-01).** It is clearly above the ±1% scatter of the zero-field null in Fig. 2d. Its axis is fixed as field magnitude changes (B-04) and its magnitude peaks near 0.7 T (B-03, B-05). The paper's own data exclude a tilt artefact: η stays at 9–12% with 30–120 mT of B⊥ applied (Fig. 3c,d), and the axis moves with doping (B-01; Methods Topic 2).
- **The anisotropy is tied to superconductivity.** It falls as T or B⊥ rises and nearly vanishes near Tonset = 0.84 K (C-01, C-02, C-04, C-06). This excludes probe and normal-state magnetoresistance artefacts.
- **A doping-dependent axis.** θN changes by up to ~80–100° across the dome, with a jump near VBG = −3.5 V, and the overall trend is seen with two contact pairs (D-01, D-02, D-03, D-05, D-07).
- **A sound symmetry framework under its premises.** No in-plane vortex orbital coupling (E-02); spin-Zeeman direction sensitivity needs a triplet component (E-04); the model reproduces the two-fold symmetry and low-field rise of η qualitatively (E-09).
- **Methods done well.** Tunneling and transport are measured on the same region, so the link to SC is direct. Raw G(V=0) is shown alongside normalized curves. The 300 mK choice for the doping series is disclosed with its reason. The final discussion (p. 15) states the mirror-symmetry and SOC conditions of the triplet conclusion.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails outright; each stands in a narrower form.

### 3.2 Major

**M1. "Intrinsic" and "not inherited from a normal-state nematic phase" are not shown (C-05; affects F-01, F-02, F-03, B-07, D-12).** The only evidence is that η vanishes at Tonset (Fig. 3b). But the quantity measured, the field-direction dependence of the zero-bias conductance, is not expected to be sensitive to a nematic normal state. Ref. 40 found exactly this in MATBG: inside a nematic normal-state region "we could not measure significant anisotropic response to the in-plane field" [C-002]. Ref. 41 reports a normal-state nematic axis in MATTG tied to the SC anisotropy [C-003]. The statement "we observe nematic order only inside the superconducting state" (p. 11) describes the probe, not the sample. What would resolve it: normal-state transport anisotropy (transverse or angle-resolved resistance) in the same device and densities, above Tonset.

**M2. Strain is not excluded (D-06, D-08, D-09; affects F-01, F-02, D-12).** The paper gives two reasons. (a) Abrupt axis rotation is incompatible with strain. Yet ref. 47, cited by the paper for heterostrain, predicts "a marked rotation of the electrical transport principal axes as a function of filling even for fixed strain and for rigid bands", including rotation "to the perpendicular direction" [C-004]. That is normal-state transport in TBG, but it removes the premise. (b) Agreement between contact pairs. Tunneling is confined to one circular region (Fig. 1 caption), so both pairs probe the same strain. The paper also states that strain is likely present and strongly influences the axis (p. 12), and twist angle and strain are not reported. What would resolve it: the anisotropy in a second device or tunneling region with independently characterized strain of different orientation, or a calculation of a strained, non-nematic MATTG's in-plane-field response.

**M3. Mirror symmetry, on which the triplet inference rests, is not shown and is likely broken (E-03, E-06, F-05).** The device has only a bottom gate (Fig. 1b), so the displacement field is non-zero at finite density. The reviewer's order-of-magnitude estimate is D/ε0 ≈ 0.4 V nm⁻¹ at VBG = −3.8 V, assuming θ ≈ 1.55°. Ref. 27 shows that "Finite D lifts the mirror symmetry and hybridizes the flat and Dirac bands" [C-005]. Ref. 36 noted for a similar asymmetric stack that mirror symmetry "is likely broken" and in-plane orbital effects "may not be negligible" [C-001]. The paper's p. 15 caveat acknowledges the route, but the p. 3 summary and E-06 present the triplet with in-plane d-vector as the main candidate without stating D. What would resolve it: D at each gate voltage, and the anisotropy versus D in a dual-gated device.

**M4. The nodal inference from the anisotropy rests on missing material (E-07, F-04).** That the anisotropy is negligible for a gapped state and sizable for a nodal one is shown only in Extended Data Fig. 4 and the Methods, not supplied. The nodal character otherwise rests on the V shape and on ref. 36's √B⊥ behaviour (A-06; A-07 not assessable). What would resolve it: Extended Data Figs. 1, 2, 4 and the model parameters.

**M5. "Associated with superconductivity" is stated as "intrinsically associated" (B-07).** Fig. 2e and Fig. 3b tie the anisotropy to SC. Separating gap anisotropy from normal-state anisotropy needs the measurement in M1.

## 4. Minor and cosmetic points

- The maxima at 30°/210° that set η and the Fig. 2 axis are single-angle spikes. In Fig. 2a those angles appear as brighter rows across the whole ±0.07 mV window, so the finite-bias conductance is not θB-independent there (B-01, B-02). The spikes are not discussed, and η by max–min overstates the broad modulation somewhat.
- Bc,∥ is not defined. At 0.7 T Rxx is just leaving zero, far below the normal-state value (B-06).
- "Fine features" of η(B⊥) matching Rxx(B⊥) rest on single points without error bars (C-08).
- η stays at ~3% at B⊥ = 0.4 T where Rxx is near its high-field value, in tension with "vanishes only after superconductivity is fully suppressed" (C-07).
- "Pronounced anisotropy across the entire doping range" (Fig. 4r caption) conflicts with η ≈ 1–2% at the dome edges (D-04).
- The abrupt ~135° point rests on one gate voltage of one contact pair; no θN uncertainties are given (D-02).
- The abstract's "field-tunable" symmetry is not shown: the axis is field-independent (Fig. 2c,d; F-03).
- "We develop a novel platform" (p. 3): the simultaneous transport–tunneling platform was introduced in ref. 36 (F-07) [C-001].
- The SOC scale needed to lock the d-vector against a ~0.08 meV Zeeman energy at 0.7 T is not estimated (E-05).
- Inhomogeneity is excluded only for the local-Tc-distribution mechanism (D-10) [C-006].
- The model's smooth ellipse (Fig. 5B) does not match the measured spiked shape (E-08).
- Cosmetic: Fig. 5 panels are labelled A–C but cited as 5a–c; ref. 46's entry is split across a page; no data-availability statement.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- Ref. 36 [C-001] (full text of preprint): supports in part. It supports the V-shaped gap and nodal-consistent behaviour, and it shows that the platform predates this paper. It also contains the authors' earlier caution that an asymmetric stack likely breaks mirror symmetry.
- Ref. 40 [C-002] (full text of preprint): supports its citations. It also documents a nematic normal state with no significant in-plane-field response, which undercuts C-05.
- Ref. 41 [C-003] (full text): supports; reports normal-state nematicity in MATTG.
- Ref. 47 [C-004] (full text of preprint; the published version carries a correction, doi:10.1073/pnas.2507349122, whose content was not read): supports the sentence it is cited for, and shows strain-driven axis rotation with filling.
- Ref. 27 [C-005] (full text of preprint): supports; finite D breaks mirror symmetry.
- Ref. 46 [C-006] (abstract): supports in part (transport near Tc only).
- Refs. 18, 19 [C-007, C-008] (abstracts): support CuxBi2Se3 as the main earlier candidate.
- All 54 references with identifiers matched their bibliographic records; refs. 3 and 38 were not checked.

## 7. Methods

- Tunneling plus transport on the same region: sound in design. Excitation, modulation and noise floor are not disclosed (Topic 1).
- Tilt compensation: not described in the main text, but the paper's own B⊥ data exclude a tilt artefact (Topic 2).
- Device characterization: twist angle, strain and displacement field are not reported. This is the gap behind M2 and M3 (Topic 3).
- Processing: η from extreme points including single-angle spikes; no uncertainties on η or θN; ellipse function unstated (Topic 4).
- Replication: one device, one tunneling region, two contact pairs; no error bars (Topic 5).
- Cross-technique consistency: largely sound. Bc,∥ is undefined, and the B⊥ and T suppression differ (Topic 6).
- Model: standard symmetry logic, with two premises doubtful for the device; key comparison missing (Topic 7).
- Availability: Methods, Extended Data and data not available (Topic 8).

## 8. What would settle the open questions

Most decisive first. Items 1 and 2 are the smallest set that would resolve M1 and M2, the findings behind every Major verdict on the headline claims.

1. **Normal-state anisotropy in the same device** (transverse or angle-resolved resistance, above Tonset, across the dome), compared with θN(n). If the normal state is isotropic where the SC anisotropy is large, M1 is resolved.
2. **A second device or tunneling region with characterized strain of a different orientation**, showing whether θN(n) follows the strain or not (M2).
3. **The displacement field at each gate voltage**, and the anisotropy versus D in a dual-gated device (M3).
4. **The Methods and Extended Data Figs. 1–5**, with model parameters and the gapped-versus-nodal comparison (M4, A-07, A-08).
5. Uncertainties on η and θN from repeated sweeps; η from a harmonic fit; discussion of the 30°/210° spikes and of Fig. 2a at larger bias.
6. A definition of Bc,∥; Rxx(B⊥) to saturation.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: pronounced two-fold zero-bias anisotropy deep in the SC state | established |
| C-01: anisotropy suppressed with SC as T or B⊥ increase | established |
| D-03: major axis rotates by up to 90° across the dome | established |
| F-01: intrinsic multi-component nodal nematic SC state realized | established in part |
| F-02: nodal SC state that spontaneously breaks six-fold symmetry | established in part |
| F-03: intrinsic, field- and density-tunable symmetry | established in part |
| F-04: zero-bias anisotropy implies nodal nematic pairing | established in part |
| F-06: moiré graphene established as platform for nodal nematic SC | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Gapped region coincides with zero resistance | 1 | Supported | none | High |
| A-02 | Tunneling gap tied to SC | 1 | Supported | none | High |
| A-03 | Coexisting ~0.1 and ~1 meV gaps | 1 | Supported | none | High |
| A-04 | Low-energy gap disappears near Tonset | 1 | Partially Supported | Minor | Medium |
| A-05 | High-energy gap persists to 8 K | 1 | Supported | none | Medium |
| A-06 | V-shaped spectrum is a nodal gap | 2 | Partially Supported | Minor | Medium |
| A-07 | Linear-T and Volovik reproduced | 2 | Cannot Evaluate | Minor | Low |
| A-08 | Tilt residual < 1 mT | 2 | Cannot Evaluate | Minor | Low |
| B-01 | Two-fold zero-bias anisotropy | 2 | Supported | none | High |
| B-02 | Finite bias nearly θB-independent | 1 | Partially Supported | Minor | Medium |
| B-03 | η ≈ 13.3% at 0.7 T | 1 | Supported | none | High |
| B-04 | Axis fixed with field magnitude | 1 | Supported | none | High |
| B-05 | η peaks near 0.7 T | 1 | Supported | none | High |
| B-06 | η peak close to Bc,∥ | 1 | Partially Supported | Minor | Medium |
| B-07 | Anisotropy intrinsically associated with SC | 2 | Partially Supported | Major | Medium |
| B-08 | Slope anisotropy same axis | 1 | Supported | none | High |
| C-01 | Suppressed with SC by T and B⊥ | 2 | Supported | none | High |
| C-02 | η drops while Rxx zero | 1 | Supported | none | High |
| C-03 | Related to nodal quasiparticles | 2 | Partially Supported | Minor | Medium |
| C-04 | η ≈ 0 near Tonset = 0.84 K | 1 | Supported | none | High |
| C-05 | Intrinsic, not inherited from nematic normal state | 3 | Unsupported | Major | High |
| C-06 | η decreases with B⊥ | 1 | Supported | none | High |
| C-07 | Anisotropy persists out of zero resistance; puddles | 1 | Partially Supported | Minor | Medium |
| C-08 | Fine features of η and Rxx match | 1 | Unsupported | Minor | Medium |
| D-01 | η from ~1% to ~7% entering the dome | 1 | Supported | none | High |
| D-02 | θN 55° → 135° abruptly, η ≈ 11% | 2 | Supported | none | Medium |
| D-03 | Axis rotates by up to 90° | 2 | Supported | none | Medium |
| D-04 | Pronounced anisotropy across entire range | 1 | Partially Supported | Minor | High |
| D-05 | Axis not confined to one direction | 2 | Supported | none | Medium |
| D-06 | Abrupt rotation implies not strain | 3 | Unsupported | Major | High |
| D-07 | Trend independent of contact pair | 1 | Supported | none | Medium |
| D-08 | Contact independence argues against strain | 2 | Unsupported | Minor | Medium |
| D-09 | Heterostrain ruled out | 3 | Unsupported | Major | High |
| D-10 | Inhomogeneity ruled out | 2 | Partially Supported | Minor | Medium |
| D-11 | Some strain needed to select a domain | 1 | Supported | none | Medium |
| D-12 | Nematic SC ground state with two-fold pairing | 3 | Partially Supported | Major | Medium |
| E-01 | Two-fold anisotropy requires nematic SC | 2 | Partially Supported | Major | High |
| E-02 | No in-plane vortex coupling; Zeeman only | 1 | Supported | none | Medium |
| E-03 | Mirror symmetry suppresses orbital Zeeman | 2 | Partially Supported | Major | Medium |
| E-04 | Spin-Zeeman direction sensitivity needs triplet | 2 | Supported | none | Medium |
| E-05 | Small non-zero SOC locks d-vector | 2 | Partially Supported | Minor | Medium |
| E-06 | Leaves nematic triplet with in-plane d∥ | 2 | Partially Supported | Major | Medium |
| E-07 | Anisotropy negligible if gapped, sizable if nodal | 2 | Cannot Evaluate | Major | Low |
| E-08 | Model polar plot matches Fig. 2b | 1 | Partially Supported | Minor | Medium |
| E-09 | Model low-field η rise matches Fig. 2e | 1 | Supported | none | Medium |
| F-01 | Intrinsic multi-component nodal nematic SC | 3 | Partially Supported | Major | High |
| F-02 | Nodal SC spontaneously breaking six-fold symmetry | 3 | Partially Supported | Major | High |
| F-03 | Intrinsic, field- and density-tunable symmetry | 2 | Partially Supported | Major | High |
| F-04 | Implies nodal nematic pairing | 2 | Partially Supported | Major | Medium |
| F-05 | With mirror symmetry, nematic triplet in-plane d | 2 | Partially Supported | Major | Medium |
| F-06 | Moiré graphene platform for nodal nematic SC | 2 | Partially Supported | Major | Medium |
| F-07 | "Novel platform" | 1 | Partially Supported | Minor | High |
| F-08 | Multi-component nematic SC rare; CuxBi2Se3 | 1 | Supported | none | Medium |

Counts: 23 Supported, 22 Partially Supported, 5 Unsupported, 0 Contradicted, 3 Cannot Evaluate (53 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Park et al., Science 391, 79 (2026); arXiv:2503.16410 | full_text | confirmed |
| C-002 | Cao et al., Science 372, 264 (2021); arXiv:2004.04148 | full_text | confirmed |
| C-003 | Zhang et al., arXiv:2503.15767 (2025) | full_text | confirmed |
| C-004 | Wang et al., PNAS 120, e2307151120 (2023); arXiv:2209.08204 | full_text | confirmed |
| C-005 | Park et al., Nature 590, 249 (2021); arXiv:2012.01434 | full_text | confirmed |
| C-006 | Vaglio et al., Phys. Rev. B 47, 15302 (1993) | abstract | confirmed |
| C-007 | Matano et al., Nat. Phys. 12, 852 (2016) | abstract | confirmed |
| C-008 | Yonezawa et al., Nat. Phys. 13, 123 (2017) | abstract | confirmed |
| C-009 | Sigrist & Ueda, Rev. Mod. Phys. 63, 239 (1991) | metadata | unverified |

## Appendix C: Limits of this review

- The Methods section and Extended Data Figs. 1–5 are cited but were not in the arXiv v1 PDF, and arXiv lists no ancillary files. A-07, A-08 and E-07 are Cannot Evaluate for this reason. Definitions of Bc,∥, the ellipse function, the field calibration and all model parameters were unavailable.
- Published versions of refs. 27, 36, 40 and 47 were read as arXiv preprints; ref. 47's published correction could not be opened (pnas.org unreachable). Ref. 46 was read as an abstract only (APS site unreachable).
- Sigrist & Ueda (C-009), used as the benchmark for ad hoc checklist items and for E-04, was not opened; statements resting on it are marked unverified.
- Values read from figures are approximate. The displacement-field estimate in E-03 is the reviewer's order-of-magnitude calculation from Fig. 1d with an assumed twist angle, since the paper states neither D nor θ.
- The review was run in a single agent without sub-agents, so Phase 7 was not done in a fresh context (see `07_verification.md`).
- No raw data were available.
