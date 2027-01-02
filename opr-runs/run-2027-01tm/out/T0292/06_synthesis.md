# Review of "Nodal-Surface and Flat-Band Driven Large Anomalous Nernst Effect in Epitaxial Ferromagnetic Weyl Metal Fe5Si3"

| | |
|---|---|
| Paper | arXiv:2602.09460v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports Nernst measurements on 50 nm epitaxial Fe5Si3 films and first-principles band calculations. A sizeable anomalous Nernst effect (about 1.4-1.5 uV/K at 300 K) is shown, as is a Nernst-to-Seebeck ratio of about 0.55 at 175 K. The calculated bands contain a symmetry-protected nodal surface without spin-orbit coupling. The main weakness is the step from these to the title: nothing in the paper shows that the nodal surface or flat bands produce the Nernst response (D-08). The agreement with theory is approximate, and the topological Nernst signal rests on a thinly documented subtraction.

**In plain language.** The film turns a temperature difference into a sideways voltage fairly well, and that measurement looks real. The paper then says special features of the electrons' energy levels cause it, but does not show that link. It also says tiny magnetic swirls add an extra signal, without observing any. Some headline numbers need their temperature stated correctly.

## 2. What the paper establishes

- A field-odd, saturating anomalous Nernst signal that grows with temperature, of about 1.4-1.5 uV/K at room temperature (B-03, B-05 in narrowed form), linear in the applied gradient with a flat zero-gradient sweep.
- A transverse thermoelectric conductivity that does not scale with magnetization (C-03) and follows -ln T from about 150 to 300 K (C-07).
- A Nernst-to-Seebeck ratio that recomputes to 0.55 at 175 K and 0.24 at 300 K (C-12).
- A magnitude above the ordinary ferromagnet magnetization scaling, by less than a factor of two over its upper edge (C-15).
- A standard, sound symmetry argument for a nodal surface at kz = pi without spin-orbit coupling, gapped when it is included (D-01, D-02), and a calculated alpha near the Fermi level of the measured order (D-05).
- Patterned-device Hall data consistent with the group's earlier films (A-02).

## 3. Main problems

### 3.1 Critical

#### I-1: The attribution to nodal surfaces and flat bands is not demonstrated (D-08)

The title and conclusion say nodal surfaces and nearly flat bands generate the Berry curvature that controls the Nernst response. The paper shows that these features exist in the calculated bands (Fig. 4) and shows a total alpha(E) (Fig. 2a,b), but nothing links the two: no Berry-curvature map, no k- or band-resolved alpha, no density of states. The flat segments lie 0.05-0.15 eV below E_F. The body text itself says only "likely responsible". Resolution: decompose alpha into contributions from the kz = pi plane, the flat segments and the rest.

### 3.2 Major

#### I-2: Gapped-nodal-surface mechanism asserted without a calculation (D-04)

The statement that gapped nodal surfaces and lines enhance the Berry curvature and likely cause the large ANE has no supporting figure. The authors could point to the gapped crossings (Fig. S3c) and to the sharp Berry-curvature peak near L, on the kz = pi plane, in ref. 16 [C-001]; neither shows what that plane contributes to alpha. Resolution: as I-1.

#### I-3: Theory-experiment agreement and 'primary origin' are overstated (D-06, D-07)

At +0.015 eV the calculation matches at 150 K (1.57 against 1.52 A/mK) but is 1.3 against 0.29 at 75 K; at 0 eV it is 1.02 against 1.52 at 150 K. At 300 K theory is about 0.70 against 0.87. No single chemical potential reproduces alpha(T). The earlier Hall paper [C-001] gives the film normal as (11-21) and computes with magnetization along [010]; this paper does not show that alpha_zx is the component measured. The order of magnitude does agree.

#### I-4: The topological Nernst signal and its spin-texture reading are not established (E-01, E-04)

A hump-shaped residual remains after subtracting ordinary and magnetization-proportional terms (up to 0.43 uV/K at 325 K). The split is stated (p.13) and shown at 300 K (Fig. S2), but the scaling factor, ordinary slope, fit range and M(H) at other temperatures are not given; the "SI section 2" pointed to holds none of this (E-05). Out of plane is the magnetically hard direction with multistep loops [C-001], and non-textured multi-component responses can produce the same shape [C-002]. No texture was imaged. Spin textures remain possible.

#### I-5: Headline Nernst value and angle need their temperature and spread (B-05, C-11)

At 300 K the paper gives 1.36 uV/K (Fig. 1f) and 1.5 (Figs. S1, S2), so 'exceeding 1.50' is not shown. The abstract attaches the 0.56 angle to room temperature; it is the 175 K maximum, and the room-temperature value is 0.24. The 175 K value itself recomputes correctly.

#### I-6: Alpha(T) and alpha/sigma do not isolate a mechanism (C-04, C-10)

alpha does not scale with magnetization, and the calculated intrinsic alpha(T) also rises and falls, so a Berry-curvature part is plausible. It is not shown to be distinct or dominant: no term is separated in the data, and a ratio below k_B/e does not exclude extrinsic terms.

#### I-7: Device suitability is not shown (F-04)

No thermal conductivity, power factor, figure of merit or zero-field value is reported.

## 4. Minor and cosmetic points

- **A-01** (Minor): D8_8 (No. 193) compounds are P6_3/mcm, not P6_3/mmc (No. 194).
- **A-03** (Minor): The printed formula divides by a gradient and also by a length ratio, so its units are wrong.
- **B-01** (Minor): Negative and 5.63 uV/K at 300 K, but not monotonic (dips at 75-140 and 300 K).
- **B-02** (Minor): A small, non-monotonic Seebeck coefficient does not exclude electron-hole compensation, which the DFT shows.
- **B-04** (Minor): Fig. 1f peaks near 250 K (1.49) and falls to 1.36 uV/K at 300 K.
- **B-06** (Minor): Holds against Fe (0.3) but is only 2.5-3 times FePt or MnGe on the paper's own plot.
- **C-01** (Minor): Fig. 2c peaks at about 1.6 A/mK at 140 and 160 K, with a dip at 150 K.
- **C-02** (Minor): By the paper's own Mott relation alpha must rise from zero at low temperature; the blanket statement is not shown.
- **C-05** (Minor): S_I follows the rise but peaks earlier and is 0.96 against 1.36 uV/K at 300 K.
- **C-06** (Minor): S_II rises steadily to about 0.4 of 1.36 uV/K, so it is the smaller term but neither negligible nor uncorrelated.
- **C-08** (Minor): A factor of two in T, near T_C and with falling M, does not show a broad Berry-curvature distribution; no abstract or conclusion statement rests on it.
- **C-09** (Minor): No predicted slope is given, so there is nothing for 1.03 to agree with.
- **C-13** (Minor): The Nernst-to-Seebeck ratio is large mainly because |S_xx| is only 2.4 uV/K at 175 K, and the Hall angle is about 5 %; the ratio is not by itself evidence of dominant Berry curvature.
- **C-14** (Minor): The plotted comparison values carry no references.
- **C-16** (Minor): Ref. [16] contains no Nernst data at all.
- **D-03** (Minor): The flat segments lie below E_F along M-K; crossings happen in dispersive parts.
- **D-09** (Minor): The peak in Fig. 2a is at -0.95 eV, not +0.95 eV.
- **E-02** (Minor): Six temperatures are shown; 160, 175 and 275 K, measured elsewhere, are absent without reason.
- **E-05** (Minor): SI section 2, cited for the extraction of the topological term, describes devices and measurements only.
- **F-01** (Minor): An exclusivity statement with no survey behind it.
- **F-03** (Minor): By their titles, refs. 11, 13 and 14 are not A5B3 compounds; only ref. 15 (Mn5Si3) is.

## 6. References

The earlier Hall paper (ref. 16) supports the growth, magnetization and Hall statements, and supplies the film orientation and hard-axis facts used above. It contains no Nernst data, although the Fig. 2 caption cites it for the data of panels f and g (C-16). Refs. 25 and 5 support narrower statements than the paper draws from them. Ref. 2 supports its use. Of the A5B3 precedents cited, only ref. 15 is isostructural by its title (F-03). References 9 and 30 are incomplete, and several works are listed twice. Refs. 10 and 28 carry published corrections that no claim here depends on.

## 7. Methods

Linear gradient scans, a zero-gradient null and consistent alpha arithmetic are sound. Gaps: no thermometer calibration or uncertainty budget; no antisymmetrization statement; two different 300 K values; a thinly documented topological-term extraction; no magnetization direction, convergence information or geometry projection for the computed alpha; scaling analyses over a narrow window; number of films and devices not stated; no data or code statement.

## 8. What would settle the open questions

1. **Smallest set for the Critical finding:** k-resolved Berry curvature and alpha decomposed into the kz = pi plane, flat segments and the rest, for the measured (11-21) geometry and a stated magnetization direction.
2. One chemical potential fixed independently (for example from sigma_xy) and alpha(T) compared over the whole range.
3. The full topological-term procedure with M(H) at every temperature; angle-dependent data, minor loops or imaging.
4. Gradient calibration and one reconciled table of S_xx, S_xy and uncertainties.
5. Films of different disorder to test intrinsic scaling; thermal conductivity for zT.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-05: Room-temperature Nernst value | established in part |
| C-11: 0.56 angle placed at room temperature | established in part |
| C-12: Angle at 175 K and 300 K | established |
| D-01: Nodal surface without SOC | established |
| D-06: Quantitative agreement of theory and experiment | established in part |
| D-07: Band topology is the primary origin | established in part |
| D-08: Nodal surface and flat bands drive the ANE | not established |
| E-01: Topological Nernst signal of 0.43 uV/K | established in part |
| E-04: Real-space Berry curvature from spin textures | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Space group | 1 | Contradicted | Minor | High |
| A-02 | Patterned and unpatterned films agree | 1 | Supported | — | Medium |
| A-03 | Nernst formula | 1 | Contradicted | Minor | High |
| B-01 | Seebeck sign and trend | 1 | Partially Supported | Minor | High |
| B-02 | No bipolar conduction | 2 | Unsupported | Minor | High |
| B-03 | Saturation field | 1 | Supported | — | High |
| B-04 | Temperature trend of Nernst coefficient | 1 | Contradicted | Minor | High |
| B-05 | Room-temperature Nernst value | 2 | Partially Supported | Major | High |
| B-06 | Five times conventional ferromagnets | 2 | Partially Supported | Minor | Medium |
| C-01 | ANC maximum | 2 | Partially Supported | Minor | High |
| C-02 | Conventional ANC behaviour | 1 | Unsupported | Minor | High |
| C-03 | ANC does not track magnetization | 2 | Supported | — | Medium |
| C-04 | A distinct Berry-curvature mechanism from alpha(T) | 3 | Partially Supported | Major | Medium |
| C-05 | S_I reproduces S_xy | 2 | Partially Supported | Minor | High |
| C-06 | Seebeck-Hall term small | 2 | Partially Supported | Minor | High |
| C-07 | alpha/T follows -ln T | 1 | Supported | — | Medium |
| C-08 | ln T implies broad Berry curvature | 3 | Unsupported | Minor | Medium |
| C-09 | Slope 1.03 agrees with intrinsic transport | 1 | Unsupported | Minor | High |
| C-10 | alpha/sigma indicates intrinsic origin | 2 | Partially Supported | Major | Medium |
| C-11 | 0.56 angle placed at room temperature | 3 | Partially Supported | Major | High |
| C-12 | Angle at 175 K and 300 K | 3 | Supported | — | High |
| C-13 | Large angle shows dominant Berry curvature | 3 | Unsupported | Minor | High |
| C-14 | Angle compared with benchmarks | 2 | Cannot Evaluate | Minor | Medium |
| C-15 | Above the magnetization scaling of ferromagnets | 2 | Supported | — | Medium |
| C-16 | Source of Fig. 2f,g data | 1 | Contradicted | Minor | High |
| D-01 | Nodal surface without SOC | 2 | Supported | — | High |
| D-02 | SOC gaps the nodal surface | 1 | Supported | — | Medium |
| D-03 | Flat bands crossing E_F | 2 | Partially Supported | Minor | High |
| D-04 | Gapped nodal surface enhances Berry curvature | 3 | Unsupported | Major | High |
| D-05 | Calculated ANC near E_F | 2 | Supported | — | Medium |
| D-06 | Quantitative agreement of theory and experiment | 2 | Partially Supported | Major | High |
| D-07 | Band topology is the primary origin | 3 | Partially Supported | Major | Medium |
| D-08 | Nodal surface and flat bands drive the ANE | 3 | Unsupported | Critical | High |
| D-09 | Peak value and its energy | 1 | Contradicted | Minor | High |
| E-01 | Topological Nernst signal of 0.43 uV/K | 2 | Partially Supported | Major | Medium |
| E-02 | Linear temperature dependence | 1 | Partially Supported | Minor | Medium |
| E-03 | THE and TNE peak near 0.3 T | 1 | Supported | — | High |
| E-04 | Real-space Berry curvature from spin textures | 3 | Partially Supported | Major | Medium |
| E-05 | Extraction described in SI section 2 | 1 | Contradicted | Minor | High |
| F-01 | Only two nodal-plane examples | 2 | Unsupported | Minor | Low |
| F-02 | First thermoelectric study | 2 | Supported | — | Medium |
| F-03 | Isostructural A5B3 precedents | 1 | Partially Supported | Minor | Medium |
| F-04 | Suitability for devices | 2 | Unsupported | Major | High |
| F-05 | Low-cost binary platform | 1 | Supported | — | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Pati et al., arXiv:2512.00340 | full_text | confirmed |
| C-002 | Kimbell et al., Commun. Mater. (2022) | full_text | confirmed |
| C-003 | Badura et al., Nat. Commun. (2025), read as arXiv:2403.12929v1 | full_text | confirmed |
| C-004 | Xu et al., Phys. Rev. B (2020), read as arXiv:2001.10264v1 | full_text | confirmed |
| C-005 | Ikhlas et al., Nat. Phys. (2017), read as arXiv:1710.00062v1 | full_text | confirmed |
| C-006 | Sakai et al., Nat. Phys. (2018), read as arXiv:1807.04761v1 | full_text | confirmed |
| C-007 | Khanh et al., Nat. Commun. (2025), read as arXiv:2403.01113v3 | full_text | confirmed |

## Appendix C: Limits of this review

- Refs. 10, 11/17, 13 and 14 were not read; F-03 rests on the titles in the paper's reference list. The host holding the open copy of ref. 17 answered with a challenge page.
- "Full text" for C-002 to C-007 means the file was opened and the relevant passages read, not every page.
- Published versions of C-001 and C-003 to C-007 were not compared with the preprints.
- Benchmark values in Figs. 2f,g and 3a,b were not checked.
- No raw data are available; plot values carry the reading uncertainties in 00_extraction.md.
- Several checklist benchmarks are judgement, marked as unverified in the checklist.
