# Review of "Ultrafast Hole Transport and Electron Localization in Superatomic Re6Se8Cl2"

| | |
|---|---|
| Paper | arXiv:2611.13363, v1 (submitted 9 Nov 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-21) |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification is `all`: in Phase 7, done in a fresh context, all 18 outside sources the review relies on were confirmed (8 read in full text, 10 as abstracts), each with a supporting quotation (Appendix B, `07_verification.md`). Three of the paper's references central to its argument ([5], [6], [18]) were reachable only as abstracts, which limits what could be checked against them (Appendix C).

## 1. Summary

**What the paper reports.** Transient XUV reflection spectra of Re6Se8Cl2 at the Re O2 and Se M4,5 edges after 3.1 eV excitation, interpreted with DFT and an excited-state BSE state-filling model.

**What it claims.**
- Holes thermalize while electrons barely do, implying flat conduction bands and "electron localization".
- Hot holes transfer from Re to Se ("hole transport").
- A 270 fs (3.6 THz) cluster-twisting phonon is launched by hole-mediated displacive excitation.

**What holds.**
- The spectra are clear, and hole cooling on ≈ 1 ps is resolved at both edges, with the line-shape signature the BSE predicts (B-06, C-04).
- The basic observations and the spin–orbit and VB/CB assignments are sound.

**What does not hold as written.**
- The electron-side and cross-edge conclusions rest on per-edge state-filling fits that need incompatible electron cutoffs: 2.0 eV at Re against 3.1 eV at Se for the same delays. They also need incompatible hole cutoffs at 0.07 ps. One carrier distribution cannot give both.
- The "Re→Se hole transfer" is, by the paper's own model, what hole cooling in energy alone produces.
- The phonon analysis is internally inconsistent: the sine fit drawn in Fig. 4a has a ≈ 0.56 ps period, not 270 fs. Its phase and its hole mediation are not measured.

**The single most important reason.** Every headline beyond hole cooling depends on comparing two independently fitted edges, and those fits are not mutually consistent.

**In plain language.** The authors shine a short laser flash on a crystal built from rhenium–selenium clusters and watch, with very short X-ray-like flashes, how the energy of the excited charges changes around each kind of atom. They clearly see the positive charges ("holes") lose their excess energy within about a picosecond. Their further claims depend on a model fitted separately to each atom's signal: that the negative charges stay put, that holes move from rhenium to selenium, and that holes set off a particular vibration. The separate fits disagree with each other, and the vibration's period in the figure does not match the one in the text.

## 2. What the paper establishes

- **Observations at the Re edge.** The ~45 eV positive signal blueshifts and weakens (B-01). The ~47.8 eV bleach neither shifts nor decays (B-02). The 44–46.5 eV increase is hole-induced in the BSE (B-03).
- **Observations at the Se edge.** Four features at 56.5, 57.5, 58.1 and 59.3 eV evolve as described (C-01), with a consistent spin–orbit and VB/CB assignment (C-02), and electrons appear at both sites (D-01). The 57–58 eV sign change is real (D-03).
- **Hole cooling at both edges.**
  - At Re, the deep-hole (≈ 44 eV) absorption is lost while the near-VBM absorption is kept, exactly the BSE hole-cooling signature (B-06).
  - At Se, the hole feature moves up in energy, with opposite kinetics at the two spin–orbit replicas, as a shift should give (C-04).
  - This is the paper's best-supported physical result.
- **Band structure.** The VBM is at Γ and the CBM at T, in agreement with independent DFT (A-04; [C-003]). The CBs are Re-dominated and the VBs Re/Se-mixed (A-05). The BSE ground state matches at the Re edge (A-10, in part).
- **Methods done well.**
  - A single HHG continuum covers both edges (F-02).
  - The excited-state BSE is first-principles and includes the core hole, and its hole spectra carry a specific signature the data confirm.
  - Raw ΔOD maps are shown for both edges (Figs. 2a, 3a), so the main features can be seen without processing.
- **Background citations.** The quasi-ballistic exciton transport citation is accurate (F-07; [C-004]), as is the general XUV capability statement (A-08).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The two edges' state-filling fits are mutually inconsistent, so electron and site-resolved inferences do not follow (B-07, C-05, C-06, D-02, D-07, D-08)

**What is wrong.**
- In the paper's model, the cutoffs Ee and Eh define which band states are occupied (Eqs. S1–S2, SI p. 19). The occupation belongs to the band states, whichever core level probes them.
- Yet the Re edge is fitted with Ee = 2.0 eV and the Se edge with Ee = 3.1 eV at matching delays (pp. 6, 8). At 0.07 ps, Eh is 3.1 eV at Re and 2.5 eV at Se.
- With Ee = 3.1 eV the Re-edge electron-only model falls below −8 × 10⁻⁴ near 40.5 eV and stays at ≈ −2 to −7 × 10⁻⁴ over 41–43 eV, where the hole spectra are near zero (Fig. 2c, S4b). No such signal is observed.
- The paper calls the cutoffs "phenomenological" parameters of the modelled spectral sensitivity, not carrier energies (p. 6; SI p. 19). Read that way, the per-edge values need not agree, but then they cannot carry the carrier-energy inferences below. Either reading leaves those inferences unsupported.
- The paper's explanation, that the Se edge probes "higher energy electrons … due to the element-specific nature of the core-level probe" (SI p. 19), restates the discrepancy (C-06).
- The same applies to the "0.6 eV higher hole cutoff on Re" offered as evidence that hot holes sit on Re (D-02). The band projections already carry the site character, and Se-rich states lie deep in the hole manifold too (Fig. 1c).

**Consequences.**
- "Minimal electron thermalization" (B-07, C-05) narrows to "no change in electron line shape is resolved after 70 fs".
  - At Re, the model already excludes hot electrons at the first delay. So it cannot tell "never hot" from "cooled within the ≈ 0.1 ps rise".
  - At Se, the paper's own Fig. 3d gives an electron "thermalization time constant of 0.8 ± 0.4" (no unit) and a ≈ 40 % decrease in the 59.3 eV bleach.
- The flat-CB inference (D-07) and "electron localization" (D-08) then rest on DFT alone.
  - Relatively flat bands and heavier electrons (m*e = 1.26 against m*h = 0.61 m0) were already reported by DFT [C-003].
  - The paper's own Fig. 1c shows band-edge CB and VB widths of comparable size (≈ 0.25–0.5 against ≈ 0.35–0.4 eV).
  - No localization is measured.
- Untested alternatives for the ~1 ps kinetics at the stated density (≈ 1.6 e–h pairs per cluster, A-02) include Auger recombination [C-008] and heating of the phonon bath by ≈ 470–610 K (group B calculation).

**What would resolve it.** A joint fit of both edges with one Ee(t), Eh(t) per delay, with continuous cutoffs, residuals and uncertainties. Delays inside the rise. A fluence series.

#### I-2: "Hole transfer" and "hole transport" re-describe hole cooling (D-04, D-06)

**What is wrong.**
- The evidence offered is hole cooling at both edges, comparable ~1 ps time constants, the Se 57–58 eV crossing, and a VBM at Γ with more Se weight (Fig. 1c).
- But the paper's own Se hole spectra (Fig. 3c top) show that lowering Eh moves the hole absorption from ≈ 55.4 to ≈ 56.7 and 57.5 eV and shrinks it. So cooling in energy alone produces the crossing. No transfer beyond the change in orbital character that cooling toward the VBM implies is needed or shown.
- A transfer would require Re- and Se-projected hole populations against delay, which are not shown.
- The paper itself words the result as "equivalent to" transfer (p. 9).
- "Transport" in the title implies spatial motion. No displacement, mobility or diffusion is measured, and the "hole diffusion at Se sites" argument (D-05) is untestable as stated.

**What stands.** Ultrafast (≈ 1 ps) hole cooling toward a VBM of mixed, more Se-weighted character.

**What would resolve it.** Projected hole populations from a joint fit (I-1), compared with the DFT projected DOS against energy.

#### I-3: The coherent-phonon frequency, significance, phase, assignment and hole mediation are not established (E-01, E-02, E-03, E-04, E-05, E-06)

**What is wrong.**
- Frequency (E-01): the text gives 270 fs (3.6 THz). The sine fit drawn in Fig. 4a has maxima at ≈ 0.05, 0.61, 1.16 and 1.73 ps, a period of 0.56 ± 0.02 ps (≈ 1.8 THz). The FFT maximum (≈ 3.5 THz) is one ≈ 0.5 THz bin, with peaks at 5.1 and 6.1 THz at 77–85 % of its height and no noise floor. The delay step (≈ 71 fs) puts Nyquist at ≈ 7 THz.
- Significance (E-02): the modulation in the single trace shown is about 2–3× the pre-t0 scatter.
- Phase (E-04): no phase, t0 or IRF is reported. ±35 fs in t0 is ≈ ±45° at 3.6 THz, so cosine against sine is not resolved. The cited Raman theory treats displacive generation as a limit of stimulated Raman scattering, not as an alternative to it [C-011].
- Mode assignment (E-03): the cited range 1.69–5.25 THz does not discriminate. DFT puts the cluster-twisting modes at ≈ 1.5–2.5 THz [C-003]. The cited experimental source [C-002] could be read only as an abstract.
- Hole mediation (E-05): "only present in the positive absorption signal" is not shown. The averaging window (45.9–46.3 eV) sits next to the feature the paper labels BGR, where a phonon-modulated edge would also appear. Where an oscillation appears identifies probe sensitivity, not the driving carriers. The Te precedent [C-006] established its hole-driven mechanism with a measured phase and an independent t0.
- Energy transfer (E-06): the claimed transfer between clusters is not measured.

**What stands.** One averaged trace shows a modulation consistent with a coherent phonon.

**What would resolve it.** An energy-resolved oscillation map at both edges after removing the population kinetics. A damped-cosine fit with frequency, phase and uncertainty against an independently measured t0. An FFT noise floor. A DFT phonon comparison.

#### I-4: The abstract's summary claims outrun the results (F-01, F-03)

**What is wrong.**
- "Photodynamics … dominated by charge transfer between metallic sites which drives phonon coupling" (F-01) rests on I-2 and I-3. No partition of the signal or causal test is given.
- What is established is that the Re-edge signal is dominated by hole dynamics, mainly hole cooling (SVD component 1 is ~10× the rest).
- The claimed "decomposition … into electron, hole, band gap, and phonon dynamics … around Re and Se atoms" (F-03) is achieved for holes at both edges only:
  - electrons: I-1;
  - band gap: SVD components assigned without a physical model, at Re only (B-09, B-10);
  - phonons: I-3, at Re only.

**What would resolve it.** The joint, physically constrained decomposition described under I-1, with BGR, heating and phonon terms.

## 4. Minor and cosmetic points

- **A-02.** The carrier density ~4.1 × 10²¹ cm⁻³ is not derived; the optical constants and spot size are not given. It implies ≈ 1.6 e–h pairs per cluster, ~2,000–9,000× the polaron-saturation density in this material [C-004]. The regime is not discussed and no fluence series is shown.
- **A-03.** The PBE gap (1.2 eV) is 0.3–0.4 eV below the measured 1.48–1.58 eV [C-001]; "similar" overstates the agreement. The cutoffs are referenced to the DFT band edges.
- **A-06.** Re valence states are labelled "Re 6d"; they are 5d (Cosmetic).
- **A-07.** The DFT cell "a = b = c = 6.67 Å" conflicts with the measured c ≈ 8.8 Å [C-009]. The band edges nonetheless agree with DFT at the real lattice.
- **A-09.** At 80° from normal, reflectivity mixes Δn and Δk. Equating a reflectivity decrease with an absorption increase is assumed, and the transient BSE is not shown converted to reflectivity [C-007].
- **A-10.** The ground-state BSE misses the Se spectrum above 57 eV, where the CB features lie.
- **B-04.** Fig. 2d is a fixed-energy amplitude decay. The ~0.4 eV shift and its 0.8 ps timescale are not shown directly, and the fit function, IRF and meaning of ± are unstated.
- **B-05.** "Agrees well" at 0.07 ps is qualitative: the theory has a dip at ≈ 44.9 eV where the data peak.
- **B-08.** The 1.7 ps hole cutoff is 1.5 eV in the Fig. 2b caption and 2.0 eV in the text.
- **B-09, B-10.** SVD components are assigned to holes, electrons and BGR without a physical model. A rank-one component cannot carry the hole blueshift attributed to component 1. "BGR" is an untested label for a weak derivative-like residue.
- **C-03.** Ref. 36 (Ir/Re L-edge XAS) does not contain the Se 3d spin–orbit spacing it is cited for (Cosmetic).
- **C-07.** The Se time constants are of order 1 ps. The 3d3/2 rise is only ~2× the point scatter, and the fit procedure is unstated.
- **D-05.** "Slows down overall hole diffusion at Se sites" is untestable as written.
- **F-04.** The conclusion says phonon and band-gap dynamics are separated "at both Re and Se sites"; by the paper's own statements they are reported only at Re.
- **F-05.** "Enhanced thermal transport properties": no thermal transport is studied, and two of the three citations report ultralow thermal conductivity [C-016, C-017].
- **F-06.** Ref. 16 predicts thermoelectric performance computationally rather than demonstrating it [C-014] (Cosmetic).
- **F-08.** Refs. 22 and 23 concern nanoclusters and phonon–phonon scattering, not electron–phonon coupling in superatomic crystals [C-018, C-015] (Cosmetic).
- **Q-17.** The Fig. 3d caption gives "0.8 ± 0.4" with no unit.
- **Q-16.** Refs. 40 and 41 are listed but not cited.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- **Support their use:** Shih & Berkelbach [24] (band edges), Zeiger et al. [37] (DECP phase prediction), Klein et al. [33] (method), Kim et al. [6] (background), Telford et al. [9] (background), Tulyagankhodjaev et al. [17] (exciton transport).
- **Support in part:**
  - Zhong et al. [5]: the measured gap is ~25 % larger than the DFT value called "similar".
  - Stevens et al. [38]: frames DECP as a limit of the Raman mechanism, not "rather than ISRS".
  - Adelman et al. [39]: a VB-depopulation displacive phonon in Te, established by a measured phase.
  - Rossi et al. [35]: core-exciton screening rather than band gap reduction.
- **Do not support their use** (abstract or full text read):
  - Clancy et al. [36]: no Se 3d data.
  - Li et al. [16]: computational, not a demonstration.
  - Du et al. [23]: phonon–phonon scattering, not electron–phonon.
  - Xiong et al. [26] and Zeng et al. [25]: ultralow, not enhanced, thermal transport.
- **Could not access for the use made:** Lee et al. [18]. The abstract confirms twisting coherent phonons in Re6Se8Cl2 but gives no frequencies or mechanism.
- **Record checks:** 44 of the 45 references looked up match their records; ref. 11's lookup failed in the script but its record was found by search. Ref. 19 carries a Crossref correction record. Refs. 40 and 41 are uncited.

## 7. Methods

- **Transient XUV reflection.** Sound broadband two-edge coverage and source-noise referencing. The reflectivity-to-absorption mapping at 80° from normal is unaddressed. The probe samples only a few nm (estimate, assumption-laden) against a ~30 nm pump depth.
- **Excitation regime.** A single, very high fluence: ≈ 1.6 pairs per cluster, with phonon-bath heating of ≈ 500 K estimated. No fluence series, no Auger or thermal check.
- **Time resolution.** IRF and t0 are unstated, with a ≈ 71 fs delay step. This limits the phase and electron-cooling claims.
- **BSE state filling.**
  - Sound: a first-principles hole and electron response with a specific, confirmed hole-cooling signature.
  - Gaps: per-edge free cutoffs on a coarse grid with no metric, and inconsistent across edges. Number and energy of carriers are conflated. No BGR, thermal or screening terms.
- **SVD and fitting.** Components are unrotated and unconstrained, and the fit functions and uncertainty definitions are unstated.
- **Coherent phonons.** The period is inconsistent with the drawn fit. There is no phase, no noise floor and no energy map.
- **DFT.** The stated cell conflicts with the measured lattice, and the PBE gap underestimate is called "similar". Band-edge results nonetheless agree with independent DFT.
- **Availability.** No data or code statement; the number of crystals and scans is not stated.

## 8. What would settle the open questions

None of the findings is Critical. The smallest set that would resolve the Major findings is items 1–3.

1. **A joint two-edge fit:** one carrier distribution per delay applied to both the Re O2 and Se M4,5 spectra, with continuous Eh and Ee, residuals and uncertainties, and with the calculated transient spectra converted to reflectivity at 80°. This settles I-1, the projected-hole part of I-2, and F-03.
2. **A fluence series**, three to five fluences over ~10×. It separates density-dependent Auger and heating from intraband cooling (A-02, B-04, B-06, C-05).
3. **An energy-resolved coherent-phonon analysis at both edges:** residual map, damped-cosine fit with frequency and phase against an independently measured t0 and IRF, FFT noise floor, and a DFT phonon comparison. This settles I-3.
4. Re- and Se-projected hole populations against delay from item 1, compared with the DFT projected DOS against energy (I-2).
5. A thermal (heated-ground-state) BSE spectrum, and a model of BGR, for comparison with the SVD residue (B-09, B-10).
6. Disclosures: the derivation of n, the DFT cell, fit functions, uncertainty definitions, the number of crystals and scans, and data and code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-06: holes thermalize at the Re edge | established |
| C-04: holes thermalize at the Se edge | established |
| B-07: minimal electron thermalization at the Re edge | established in part |
| C-05: little to no electron thermalization at the Se edge | established in part |
| D-04: hot-hole transfer from Re to Se | established in part |
| D-06: "Ultrafast Hole Transport" (title) | established in part |
| D-07: flat conduction bands inferred from the data | established in part |
| D-08: VBs much more dispersive; "Electron Localization" | established in part |
| E-02: phonon oscillations observed | established in part |
| E-05: oscillations driven by hole-mediated displacive excitation | established in part |
| F-01: photodynamics dominated by inter-site charge transfer driving phonon coupling | established in part |
| F-03: decomposition into electron, hole, band-gap, phonon contributions at Re and Se | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Single crystals by CVT | 1 | Supported | none | Medium |
| A-02 | Carrier density ~4.1 × 10²¹ cm⁻³ | 2 | Partially Supported | Minor | Medium |
| A-03 | PBE gap "similar to measured" | 1 | Partially Supported | Minor | High |
| A-04 | VBM at Γ, CBM at T | 1 | Supported | none | High |
| A-05 | CBs Re, VBs Re/Se mixed | 1 | Supported | none | High |
| A-06 | Re valence labelled "6d" | 1 | Contradicted | Cosmetic | High |
| A-07 | DFT cell a = b = c = 6.67 Å | 1 | Contradicted | Minor | Medium |
| A-08 | XUV separates e and h dynamics | 1 | Supported | none | Medium |
| A-09 | Reflectivity decrease = absorption increase | 2 | Partially Supported | Minor | Medium |
| A-10 | BSE ground state "agrees well" | 1 | Partially Supported | Minor | High |
| B-01 | ~45 eV feature blueshifts and weakens | 1 | Supported | none | High |
| B-02 | ~47.8 eV bleach fixed | 1 | Supported | none | Medium |
| B-03 | 44–46.5 eV increase from holes | 2 | Supported | none | Medium |
| B-04 | 0.8 ± 0.2 ps, ~0.4 eV shift | 2 | Partially Supported | Minor | Medium |
| B-05 | BSE "agrees well" at 0.07 ps | 2 | Partially Supported | Minor | Medium |
| B-06 | Holes thermalize at Re | 2 | Supported | none | Medium |
| B-07 | Minimal electron thermalization at Re | 2 | Partially Supported | Major | Medium |
| B-08 | 1.7 ps hole cutoff value | 1 | Contradicted | Minor | High |
| B-09 | SVD components = holes, BGR, electrons | 2 | Unsupported | Minor | Medium |
| B-10 | BGR observed at ~46.5 eV | 2 | Unsupported | Minor | Medium |
| C-01 | Se features and evolution | 1 | Supported | none | High |
| C-02 | Spin–orbit and VB/CB assignment | 2 | Supported | none | Medium |
| C-03 | Se 3d spacing ~1 eV [36] | 1 | Partially Supported | Cosmetic | High |
| C-04 | Holes thermalize at Se | 2 | Supported | none | Medium |
| C-05 | Little/no electron thermalization at Se | 2 | Partially Supported | Major | Medium |
| C-06 | Se edge probes different CBs | 2 | Unsupported | Major | Medium |
| C-07 | Se time constants | 2 | Partially Supported | Minor | Medium |
| D-01 | Electrons on Re and Se | 1 | Supported | none | High |
| D-02 | Hot holes on Re; 0.6 eV cutoff difference | 2 | Unsupported | Major | Medium |
| D-03 | Spectral crossing at 57–58 eV | 1 | Supported | none | High |
| D-04 | Hot-hole transfer Re → Se | 2 | Partially Supported | Major | Medium |
| D-05 | Transfer slows hole diffusion at Se | 2 | Unsupported | Minor | High |
| D-06 | "Ultrafast Hole Transport" | 2 | Partially Supported | Major | High |
| D-07 | Flat CBs inferred | 2 | Partially Supported | Major | Medium |
| D-08 | VBs much more dispersive; electron localization | 2 | Partially Supported | Major | Medium |
| E-01 | Period 270 fs (3.6 THz) | 2 | Contradicted | Major | Medium |
| E-02 | Phonon oscillations observed | 2 | Partially Supported | Major | Medium |
| E-03 | Cluster-twisting assignment | 2 | Unsupported | Major | Low |
| E-04 | Cosine phase → DECP not ISRS | 2 | Unsupported | Major | Medium |
| E-05 | Hole-mediated displacive excitation | 2 | Partially Supported | Major | Medium |
| E-06 | Hole transport excites phonons, energy transfer | 3 | Unsupported | Major | High |
| F-01 | Dominated by inter-site charge transfer | 3 | Partially Supported | Major | Medium |
| F-02 | One continuum probes both edges | 1 | Supported | none | Medium |
| F-03 | Four-way decomposition at both edges | 2 | Partially Supported | Major | Medium |
| F-04 | All dynamics separated at both sites | 2 | Contradicted | Minor | High |
| F-05 | Insight into enhanced thermal transport | 2 | Unsupported | Minor | Medium |
| F-06 | Thermoelectric performance "demonstrated" [16] | 1 | Partially Supported | Cosmetic | Medium |
| F-07 | Quasi-ballistic exciton transport > Si [17] | 1 | Supported | none | High |
| F-08 | Strong e–ph interactions [22, 23] | 1 | Partially Supported | Cosmetic | Medium |

Counts: 15 Supported, 20 Partially Supported, 9 Unsupported, 5 Contradicted, 0 Cannot Evaluate. Severities: 0 Critical, 16 Major, 14 Minor, 4 Cosmetic.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhong et al., Nano Lett. 18, 1483 (2018) [5] | abstract | confirmed |
| C-002 | Lee et al., Adv. Mater. 31, 1903209 (2019) [18] | abstract | confirmed |
| C-003 | Shih & Berkelbach, JCP 160, 204705 (2024) [24] | full_text | confirmed |
| C-004 | Tulyagankhodjaev et al., Science 382, 438 (2023) [17] | full_text | confirmed |
| C-005 | Zeiger et al., PRB 45, 768 (1992) [37] | abstract | confirmed |
| C-006 | Adelman et al., PRB 111, 184315 (2025) [39] | full_text | confirmed |
| C-007 | Klein et al., JPCC 127, 1077 (2023) [33] | full_text | confirmed |
| C-008 | Kim et al., APL 116, 201109 (2020) [6] | abstract | confirmed |
| C-009 | Telford et al., Nano Lett. 20, 1718 (2020) [9] | full_text | confirmed |
| C-010 | Clancy et al., PRB 86, 195131 (2012) [36] | full_text | confirmed |
| C-011 | Stevens et al., PRB 65, 144304 (2002) [38] | abstract | confirmed |
| C-012 | Molesky et al., JPCC 125, 9319 (2021) [34] | full_text | confirmed |
| C-013 | Rossi et al., Commun. Mater. 6, 191 (2025) [35] | full_text | confirmed |
| C-014 | Li et al., PR Applied 18, 064067 (2022) [16] | abstract | confirmed |
| C-015 | Du et al., ACS AMI 14, 47882 (2022) [23] | abstract | confirmed |
| C-016 | Xiong et al., Adv. Sci. 12, e06807 (2025) [26] | abstract | confirmed |
| C-017 | Zeng et al., JPCL 16, 3122 (2025) [25] | abstract | confirmed |
| C-018 | Liu et al., ACS Nano 16, 18448 (2022) [22] | abstract | confirmed |

Statuses are final after Phase 7; `citations.json` holds the quotations and notes.

## Appendix C: Limits of this review

- **Full text not reachable** (publisher pages returned 403, no preprint found) for Lee et al. [18], Zhong et al. [5] and Kim et al. [6]; abstracts only. In particular, the twisting-mode frequencies of [18] could not be checked, and E-03 carries Low confidence for that reason. Arguments drawing on [6] (Auger) are qualitative.
- **Not opened:** other references beyond their bibliographic records, including the group's instrument papers (SI refs. 3–5), the OCEAN papers and the review cited for A-08 [27].
- **No raw data or code available.** Plot readings come from 300 dpi renderings, with stated reading uncertainties (Fig. 1c ±0.05 eV, Fig. 4a period ±0.02 ps, Fig. 4b peaks ±0.1 THz).
- **The probe-depth estimate** (Methods, Topic 1) uses an assumed XUV attenuation length (10–30 nm) not verified in this run.
- **The lattice-heating estimate** (group B) uses the paper's density, a Dulong–Petit heat capacity, and no heat diffusion. It is an order-of-magnitude bound.
- **Interpretation of the BSE state-filling model** (C-06, D-02) is from the paper's own description (Eqs. S1–S2, SI p. 19). The modified OCEAN code was not available.
