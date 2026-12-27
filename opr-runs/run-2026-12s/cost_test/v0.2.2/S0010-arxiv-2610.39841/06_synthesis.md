# Review of "Epitaxial Magnon Junctions with Y3Fe5O12/Gd3Ga5O12/Pt-nanoparticles/Y3Fe5O12"

| | |
|---|---|
| Paper | arXiv:2610.39841, version v1 (29 Oct 2026) |
| Notices on the paper | none found (arXiv listing opened 2026-12-18; no correction, concern or retraction) |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review; the intake question was not asked because the run was automated) |
| Method | OpenPaperReviewer 0.2.2 (commit a12d43e), unmodified |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.352 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows YIG(40)/GGG(5-7 nm)/Pt(1 nm)/YIG(30) stacks, anneals them at 800 °C so that the Pt breaks up into nanoparticles, and reports that (i) the stack stays epitaxial, (ii) the nanoparticles give the top YIG a higher coercive field than the bottom one, so that an antiparallel (AP) state can be set, (iii) a 30 nm YIG film on the spacer has a Gilbert damping similar to plain YIG and about 22 times lower than YIG on NiO, (iv) the spin Seebeck voltage of on-chip-heated devices depends on the P/AP state ("magnon junction effect") with a magnon junction ratio (MJR) of 43% at 225 K, and (v) interlayer coupling "enhances the MJR". What holds: the structure is epitaxial in the imaged region, a two-step reversal appears at 1 nm Pt, the FMR damping of the spacer-grown film is close to plain YIG, the SSE signal has the right I² and angular behaviour, and the SSE voltage depends on the layers' relative orientation. What does not hold as written: that the effect is a magnon transmission through GGG (the Pt particles and the missing controls are not excluded and the MJR does not fall with GGG thickness), that 43% is a precisely determined MJR (no uncertainty is given, the reading field moves it by about 20 points per 0.3 mT and the lower marker of the same loop gives 40%; this is a caveat on the number and not a failure of the claim, see section 4), that the crystalline quality is superior and the magnon loss reduced relative to NiO junctions (single films were compared, and the film's inhomogeneous linewidth is 11 times that of plain YIG), and that coupling enhances the MJR (coupling is not measured). The most important single reason is that the central quantity, the MJR, is read off continuous SSE loops that have no AP plateau, from one device per condition, and is then interpreted without the controls that would identify what carries the signal.

**In plain language.** The authors built a small stack of two magnetic insulating layers separated by a thin spacer and showed that a heat-driven voltage changes when the two layers point the same way or oppositely. That effect is real in their data. What they have not shown is what carries the signal across the spacer, that their 43% figure is a reliable number, that their film is better than the earlier nickel-oxide design in the way the abstract says, or that coupling between the layers makes the effect stronger.

## 2. What the paper establishes

- **Structure** (A-02, A-03, A-06): the annealed Pt layer breaks into nanoparticles (Fig. 1b, c), and in the imaged cross-section the lattice fringes of T-YIG, GGG and B-YIG are continuous (Fig. 1d, e), consistent with a published precedent for YIG over annealed Pt on GGG [C-009]. The film is insulating macroscopically (A-01).
- **Two coercivities** (B-01, B-02, B-04): Fig. 2a shows a second, higher-field reversal at t_Pt = 1 nm and not at 0.5-0.7 nm; stacks without Pt at 8-16 nm GGG reverse in a single step (Fig. S3); two-step loops are found at 5, 6 and 7 nm.
- **FMR** (C-01, C-02, C-03, C-05): the Gilbert damping of GGG(5)/Pt(1)/YIG(30) is (2.4 ± 0.7)e-3, equal within errors to (2.0 ± 0.2)e-3 for plain YIG(30); reported numbers reproduce from the plotted fits. The damping of the NiO(8)/YIG(30) film is about 15-30 times higher (C-04, in the narrow form).
- **SSE** (D-01, D-02): the SSE voltage has the expected I² and angular dependences (Fig. 4c, d) and is lower in the AP window than in the P state (Fig. 4b); the 43% value at 225 K reproduces from the upper plotted marker under the paper's stated rule (E-01; the lower marker gives 40%).
- **Methods done well**: lattice-resolved STEM in cross-section with EELS, a no-Pt control series (Fig. S3, 0.5-0.9 nm Pt in Fig. 2a), a full SSE signature check and the full temperature series (Fig. 5) shown with raw loops next to derivatives, and a supplement that includes the standalone film controls (Fig. S4).
- **Premises** (F-01, F-04, F-06): the NiO spacer of [8] broke epitaxy of the top YIG [C-002]; the GGG/YIG mismatch of 0.057% follows from the standard lattice parameters; [16] simulates a near-100% MJR for an FMI/AFMI/FMI junction [C-001].

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in all forms: each Major issue below leaves a narrower statement standing.

### 3.2 Major

#### I-1: What carries the transmission through the spacer is not identified (D-05)

The P/AP dependence of the SSE voltage shows that the bottom layer contributes across the spacer (the signal is J_T ± a·J_B, as in the benchmark [C-002]). The paper reads this as modulation of a transmitted magnon current. Fig. 1c shows isolated Pt particles in the spacer (6-9 nm thick and 13-30 nm wide on the verifier's measurement, comparable to the nominal 5 nm of GGG; they touch the T-YIG and, in this lamella, lie about 3 nm above the B-YIG); a Pt particle that touches both garnet layers, or one that touches the T-YIG and receives spin from the B-YIG across a few nm of GGG, could carry spin by electron-mediated accumulation, as in the YIG/Pt/YIG valve that the paper cites as [7] and that the paper's own definition of a magnon junction excludes (p. 3). The macroscopic insulation (Fig. S1) does not exclude this, and the paper's description of the particles as "embedded nanoparticles within the GGG matrix" (p. 5), which is the authors' natural reply (together with the gaps between particles, p. 4), is not what Fig. 1c shows on the T-YIG side, where the particles reach the T-YIG. At 300 K the MJR is 21%, 29% and 26% for 5, 6 and 7 nm GGG (Fig. 6b, ±1 point), with no decrease (a flat MJR does not contradict transmission through GGG by itself, since "up to 7 nm" [C-003] is a maximum distance, not a decay length; with one device per thickness it is suggestive only). No control is shown in which the spacer cannot transmit (12-16 nm GGG with Pt particles, or a stack without B-YIG), and only one device per thickness was measured. A narrower statement stands: the bottom YIG contributes to the signal across a 5-7 nm GGG/Pt-nanoparticle spacer. What is needed: SSE on 12-16 nm GGG/Pt-particle stacks and on stacks without B-YIG, plus several devices per thickness.

#### I-2: Crystalline quality and reduced magnon loss relative to NiO junctions are not shown (C-06, C-07, F-05)

The comparison is between two single films on GGG substrates (damping ratio 22.5 ± 7, C-04), not between junctions, and not on the top layer of any measured device. The paper does not discuss the inhomogeneous linewidth of the spacer film (5.8 ± 0.3 mT against 0.53 ± 0.07 mT for plain YIG(30), a factor 11; the NiO film has 3.2 ± 1.5 mT), its effective magnetization (about 92 ± 6 mT against 132 ± 5 mT, from Fig. 3a and Eq. 1, calculation) or its coercivity (3.3 mT against about 0.01 mT, Fig. S4), of which the broadening (by the paper's own definition, film nonuniformity, p. 8) and the coercivity (ascribed by the paper to pinning centers, p. 11) are conventional signs of a less uniform film than plain YIG, although the Gilbert damping is similar; the lower effective magnetization may also reflect strain or composition. The NiO junctions of [8] [C-002] have two single-crystalline YIG layers of different orientation and an AP-state signal that cancels to zero at a critical temperature (η = 100% by the present definition), which the paper does not discuss; no measurement of magnon loss in the new spacer is made. A narrower statement stands: a YIG film on GGG/Pt-nanoparticles has Gilbert damping similar to plain YIG and 15-30 times lower than YIG on 8 nm NiO. What is needed: FMR and XRD on the top layer of actual NiO-spacer and GGG/Pt-nanoparticle junctions, and a loss measurement versus spacer thickness.

#### I-3: Coupling is inferred, not measured, and the claim that it enhances the MJR is a correlation (E-05, E-09)

No coupling field is measured. The inference rests on a non-monotonic Hc(T) of the peak attributed to the top layer in two devices, against a baseline (Fig. S4d) whose Hc is 1.6-2.4 times that of the same layer in the devices at 300 K, so the baseline is not the top layer in the device. The peak assignment at low temperature is assumed. The MJR "enhancement" rests on three points (5 nm: 43% at 225 K; 6 nm: 21.5% and 34% at 175 and 150 K) at the last temperatures before the AP window closes. Since η = a·J_B/J_T, a temperature dependence by itself is expected: the 7 nm device, taken as uncoupled, falls from 29% to 12% over 325-50 K. The authors' strongest reply is that the MJR jump occurs at different temperatures in the two devices (225 K and 150 K), each coinciding with that device's own Hc fall, which a common J_B/J_T(T) would not give, and that the paper describes a mechanism (the B-YIG, switching first, exerts a coupling field on the T-YIG, p. 13) and a second sign (the AP window closing in the same range). The first point removes only a temperature-dependent J_B/J_T common to all devices; the closing of the AP window also sets where V_AP is read, and device-to-device differences (spacer thickness, particle coverage, J_T) also differ between 5 and 6 nm, and neither is excluded; the mechanism is stated, not measured. Alternatives that are not excluded: different J_B/J_T(T) between devices, partial reversal in the narrowing AP window, spacer-thickness differences between devices. A narrower statement stands: in the 5 and 6 nm devices the extracted MJR is larger where the T-YIG switching field falls. What is needed: a coupling measurement (minor-loop shift or FMR mode splitting) as a function of temperature on the same devices, and several devices.

## 4. Minor and cosmetic points

- A-04: the main text and the Fig. S2 caption describe the interdiffusion differently (Y and Fe into GGG; "GGG spacer and the T-YIG layer"); it is not quantified.
- A-05, E-06: decoupling by GGG and "At room temperature, the coupling is weak" are asserted without a measurement; Fig. S3 shows single-step switching without Pt.
- B-03: "precisely" and "finely tuned" are based on four Pt thicknesses with a threshold at 1 nm.
- C-04: the ratio 22.5 has a 30% uncertainty and the NiO linewidth data are curved (Fig. 3d).
- C-02: |γ| differs between two samples by 1.1%, about seven quoted standard errors.
- D-03: the inner derivative peaks in Fig. 4e are small, and near the noise for 6 nm.
- D-04: the offset between VSM and SSE switching fields (about 40%) is attributed to pinning from fabrication without evidence.
- E-01: the 43% has no uncertainty and rests on one device and on a V_AP read at a point where switching is still in progress (no AP plateau in Fig. 6a); under the stated rule the upper marker gives 43% and the lower 40%; the reading field matters (about 20 points per 0.3 mT; a placement error of 0.1 mT is about 7 points); V_P is taken at saturation (14 µV) while the zero-field P value is about 12 µV (η would be 37%); the figure is the maximum over temperature and over "all fabricated samples" (the number is not stated, but the paper says so, p. 15), and the same device gives 23% at 250 K and the three devices 21-29% at 300 K. The paper's stated rule and the full set of values in Fig. 6b are what keep this a caveat. What is needed: η as a function of the reading field, a fixed rule for V_AP, and a spread over repeated sweeps and devices.
- E-02, E-04, E-07, E-10: the meaning of the MJR; the first Hc rise in the 5 nm device is within the reading error; the first MJR decrease for 5 nm is 3 points; "weak coupling" in 7 nm is inferred.
- F-02, F-03: the claim that degraded top-YIG quality limited earlier junctions is asserted; refs. [17]-[19] concern polycrystalline YIG ceramics.
- F-07: "Hopefully, this ... design will shed light on ..." is not testable.
- p. 3: "Guo et al. first proposed in 2018 ..." the preprint of [8] credits an earlier proposal of the sandwich to Cheng et al. and claims the design and the experimental realisation.
- Cosmetic: "magnontransmission" in the abstract; Eq. (1) carries μ0 together with γ in MHz/mT; "fully epitaxial magnon junction have been fabricated"; the electrode geometry of Fig. S1 is not given.

## 5. Concerns raised at intake

Not applicable: a standard review, with no concerns given.

## 6. References

Opened and supporting their use: [16] (full text of the preprint, near-100% MJR in simulation, C-001); [8] (full text of the preprint; supports in part, since it credits an earlier proposal, C-002); [25] (abstract only; room-temperature paramagnon spin transport in GGG up to 7 nm, C-003; Phase 7 could not reach more). [28] was read in full in Phase 7 (C-010) and states the 0.057% mismatch. [5] (abstract, C-012), [10] (abstract, C-020) and [22] (abstract, C-018) were read in Phase 7 for statements the review makes about them. [17] (abstract) supports only the general dependence of coercivity on microstructure in bulk ceramics (C-004); [18], [19] and [31] were not opened beyond their records (C-005, C-006, C-007), so the statements resting on them stay unverified: F-03 in part, E-03 in part. For F-04 the 0.057% is confirmed by [28] (C-010); the two lattice parameters behind the arithmetic are from recall (C-011), and the cited [23], [24] (abstracts, C-008, C-009) give none. Further sources whose contents were not opened and which the review mentions by title only: [7], [9], [20], [21], [26], [27], [30] (C-013, C-019, C-016, C-017, C-014, C-015, C-021, all unverified); general physical values from recall are C-022. All 30 references with a DOI match their records; [4] carries a correction notice that no claim rests on. [29] has no identifier.

## 7. Methods

Sound: lattice-resolved cross-sectional STEM and EELS; the VSM series with and without Pt; the FMR procedure and fits, which reproduce from the plotted lines; the SSE signature checks (I², angle); the full temperature series with raw loops. Gaps: one lamella, no XRD, no Pt-particle statistics; no layer-resolved magnetometry and no AP plateau; no FMR on the junction's own top layer; no device geometry, heating power or thermal data; one device per condition and no uncertainty on η or Hc; no data statement. See `05_methods.md` for eight topics and the checklist close-out.

## 8. What would settle the open questions

Smallest set for the Major findings, most decisive first:
1. SSE on stacks with 12-16 nm GGG plus Pt nanoparticles, and on the same stack without B-YIG, to identify what carries the transmission (I-1).
2. η as a function of the reading field and a fixed V_AP rule, with at least three devices per t_GGG and repeated sweeps (E-01, E-09).
3. A measured coupling field versus temperature (minor loops or FMR mode splitting) on the same devices, and J_B/J_T versus temperature from single-layer references (I-3).
4. FMR, XRD rocking curves and Ms − Ha on the top layer of NiO-spacer and GGG/Pt-nanoparticle junctions made in the same run, with a spacer-thickness series of transmission (I-2).
Further: quantitative EELS profiles; Hc versus t_Pt for more Pt thicknesses; a data deposit of the loops.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-06: epitaxial magnon junction, spacer maintains coherent epitaxy and allows an AP state | established |
| C-05: damping comparable to YIG grown directly on GGG | established |
| C-07: superior crystalline quality and much lower damping than NiO junctions | established in part |
| D-05: magnon junction effect, transmitted magnon current modulated by P/AP | established in part |
| E-01: MJR of 43% at 225 K | established, with the caveats in section 4 |
| E-09: interlayer coupling enhances the MJR | established in part |
| F-05: superior quality, thereby reduced magnon current loss, vs NiO | established in part |

## Appendix A: Verdict for every claim
| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | film insulating after annealing | 1 | Supported | none | Medium |
| A-02 | Pt dewets into nanoparticles | 1 | Supported | none | High |
| A-03 | Pt nanoparticles do not disrupt epitaxy | 2 | Supported | none | Medium |
| A-04 | Y and Fe diffusion into GGG, none of Gd/Ga | 1 | Partially Supported | Minor | Medium |
| A-05 | GGG decouples the YIG layers | 2 | Partially Supported | Minor | Medium |
| A-06 | epitaxial junction, coherent epitaxy, AP state (headline) | 2 | Supported | none | Medium |
| B-01 | two coercivities at t_Pt = 1 nm | 1 | Supported | none | High |
| B-02 | no AP state without Pt (8-16 nm GGG) | 1 | Supported | none | Medium |
| B-03 | Pt thickness finely tunes T-YIG coercivity | 2 | Partially Supported | Minor | Medium |
| B-04 | AP states at 5, 6, 7 nm | 1 | Supported | none | Medium |
| C-01 | FMR linewidths at 10 GHz | 1 | Supported | none | High |
| C-02 | gamma agrees with literature | 1 | Supported | none | Medium |
| C-03 | alpha of two films | 1 | Supported | none | Medium |
| C-04 | damping 22.5x lower than on NiO | 2 | Partially Supported | Minor | Medium |
| C-05 | damping comparable to YIG on GGG (headline) | 2 | Supported | none | Medium |
| C-06 | spacer preserves good crystalline quality | 2 | Partially Supported | Major | Medium |
| C-07 | superior quality and lower damping than NiO junctions (headline) | 2 | Partially Supported | Major | Medium |
| D-01 | SSE lower in AP window than in P state | 1 | Supported | none | Medium |
| D-02 | signal behaves as SSE | 1 | Supported | none | High |
| D-03 | four peaks in all three devices | 1 | Partially Supported | Minor | Medium |
| D-04 | higher device switching fields from fabrication pinning | 1 | Unsupported | Minor | Medium |
| D-05 | transmitted magnon current modulated by P/AP (headline) | 2 | Partially Supported | Major | Medium |
| E-01 | MJR 43% at 225 K (headline) | 2 | Supported | none | Medium |
| E-02 | MJR definition and meaning | 1 | Partially Supported | Minor | Medium |
| E-03 | Hc rises monotonically on cooling | 1 | Supported | none | Medium |
| E-04 | T-YIG Hc rises, falls, rises | 1 | Partially Supported | Minor | Medium |
| E-05 | anomaly means coupling grows on cooling | 2 | Unsupported | Major | Medium |
| E-06 | coupling weak at room temperature | 2 | Unsupported | Minor | Medium |
| E-07 | MJR non-monotonic in 5 and 6 nm | 1 | Partially Supported | Minor | Medium |
| E-08 | MJR rise coincides with Hc drop | 2 | Supported | none | Medium |
| E-09 | coupling enhances the MJR (headline) | 3 | Partially Supported | Major | Medium |
| E-10 | 7 nm: weak coupling, monotonic MJR | 1 | Partially Supported | Minor | Medium |
| F-01 | epitaxy disrupted in earlier junctions | 1 | Supported | none | Medium |
| F-02 | degraded top YIG limits transmission | 2 | Unsupported | Minor | Medium |
| F-03 | earlier AP states from quality-induced Hc differences | 1 | Partially Supported | Minor | Medium |
| F-04 | lattice mismatch 0.057% | 1 | Supported | none | High |
| F-05 | superior quality, reduced magnon loss vs NiO (headline) | 2 | Partially Supported | Major | Medium |
| F-06 | near-100% MJR predicted | 1 | Supported | none | High |
| F-07 | design will shed light on low-loss junctions | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [16] T. Y. Zhang, X. F. Han, PRB 108, 104421 (2023) (arXiv:2304.01930) | full text (preprint) | corrected |
| C-002 | [8] C. Y. Guo et al., PRB 98, 134426 (2018) (arXiv:1810.00380) | full text (preprint) | confirmed |
| C-003 | [25] Z. Z. Zhu et al., Adv. Phys. Res. 3, 2300073 (2023) | abstract | confirmed |
| C-004 | [17] A. E. Paladino, E. A. Maguire, J. Am. Ceram. Soc. 53, 98 (1970) | abstract | confirmed |
| C-005 | [18] N. Rodziah et al., Appl. Surf. Sci. 258, 2679 (2012) | metadata | unverified |
| C-006 | [19] R. Nazlan et al., J. Supercond. Nov. Magn. 27, 631 (2014) | metadata | unverified |
| C-007 | [31] A. Z. Arsad, N. B. Ibrahim, J. Magn. Magn. Mater. 462, 70 (2018) | metadata | unverified |
| C-008 | [23] M. C. Onbasli et al., APL Mater. 2, 106102 (2014) | abstract | confirmed |
| C-009 | [24] M. Aldosary et al., Appl. Phys. Lett. 108, 242401 (2016) | abstract | corrected |
| C-010 | [28] C. Hauser et al., Sci. Rep. 6, 20827 (2016) | full text | confirmed |
| C-011 | Lattice parameters of YIG and GGG (recalled, no source) | none | unverified |
| C-012 | [5] H. Wu et al., PRL 120, 097205 (2018) (arXiv:1801.06617) | abstract | confirmed |
| C-013 | [7] C. H. Truong et al., Korean J. Mater. Res. 34, 560 (2024) | metadata | unverified |
| C-014 | [26] J.-M. Lee, B.-I. Kim, Mater. Sci. Eng. A 449-451, 769 (2007) | metadata | unverified |
| C-015 | [27] L. Q. Ly et al., J. Phys. Chem. C 127, 24417 (2023) | metadata | unverified |
| C-016 | [20] H. Wu et al., Phys. Rev. B 93, 060403 (2016) | metadata | unverified |
| C-017 | [21] B. Bhoi et al., IEEE Trans. Magn. 54, 2801205 (2018) | metadata | unverified |
| C-018 | [22] G. Schmidt et al., phys. stat. sol. (b) 257, 1900644 (2020) | abstract | confirmed |
| C-019 | [9] C. Y. Guo et al., Nat. Electron. 3, 304 (2020) | metadata | unverified |
| C-020 | [10] W. Q. He et al., Appl. Phys. Lett. 119, 212410 (2021) | abstract | confirmed |
| C-021 | [30] J. Ding et al., IEEE Magn. Lett. 11, 5502305 (2020) | metadata | unverified |
| C-022 | General physical values recalled (free-electron gamma, bulk YIG Ms, GGG susceptibility; no source) | none | unverified |

## Appendix C: Limits of this review

- The journal (PRB) versions of [8] and [16] were not opened; the arXiv preprints were. The full text of [25] could not be reached (publisher host blocked); [18], [19] and [31] could not be opened beyond their records. The statements resting on them are marked as unverified.
- The lattice parameters behind F-04 are recalled, not read from an opened source (C-011); the 0.057% itself is confirmed in the full text of [28] (C-010). General physical values (free-electron γ, bulk YIG Ms, GGG susceptibility) are recalled (C-022).
- Values read off plots (Figs. 3a, 4b, 6a, 6b; Fig. S4) carry the reading uncertainties given in the text, about ±1 percentage point for MJR, ±0.05 mT for Hc and ±1-2 mT for resonance fields; the underlying numerical data were not available.
- The effective magnetization estimates (C-06) use single-frequency resonance fields at 10 GHz and the quoted γ; they are an estimate of the Kittel fit's output, not the fit itself.
- No author or supplier of the paper's materials was looked up; no earlier review of the paper was consulted.
- The paper's PDF contains the Supporting Information; no other supplementary file exists.
