# Review of "Epitaxial Magnon Junctions with Y3Fe5O12/Gd3Ga5O12/Pt-nanoparticles/Y3Fe5O12"

| | |
|---|---|
| Paper | arXiv:2610.39841, version v1 (29 Oct 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-18) |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows YIG(40)/GGG/Pt(1 nm)/YIG(30) stacks on GGG, anneals them so that the Pt becomes nanoparticles, and reports that the particles give the top YIG layer a higher coercivity, so that an antiparallel (AP) state can be set. Spin Seebeck (SSE) devices on three spacer thicknesses (5, 6, 7 nm GGG) show a voltage that depends on the relative orientation of the two layers, with a "magnon junction ratio" (MJR) of 43% at best; the top layer, measured on single-layer stand-ins, has Gilbert damping of 2.4×10⁻³, 22.5 times lower than on NiO. The structure, the AP state, the SSE origin and the damping values are supported by the data shown. Three conclusions are stated more strongly than the evidence allows: the 43% is the maximum over temperature of one device, without uncertainty or repeat (300 K values are 21-29%); the claim that interlayer coupling enhances the MJR rests on a correlation in one device and one point of another, with no measurement of coupling; and the Conclusion's "reducing magnon current loss" relative to NiO junctions is not measured. No finding makes a headline claim fail in every form.

**In plain language.** The authors built a sandwich of two magnetic crystals separated by a thin spacer and showed that a heat-driven electrical signal changes when the two magnets point in opposite directions rather than the same way. The new spacer keeps the top crystal in good order, which they show by a magnetic-resonance test on simplified samples. The biggest signal reported is a 43% change, found once at one temperature; at room temperature it is about half that. The suggestion that coupling between the magnets boosts the effect is a plausible idea but is based on a pattern in two samples, not a test.

## 2. What the paper establishes

- The Pt layer breaks up into nanoparticles on annealing (A-03), the film remains insulating (A-02), and atomic-resolution images show T-YIG lattice-continuous with the garnet below in the fields imaged (A-04, in one sample). EELS shows Y and Fe in the spacer band (A-05).
- With 1 nm Pt the VSM loops show two switchings, and the magnetization in the window between them is near the value expected for an AP state (B-01, B-02). Without Pt, films with 8-16 nm GGG switch in one step (B-04).
- Gilbert damping of GGG(5)/Pt(1)/YIG(30) is (2.4 ± 0.7)×10⁻³, comparable to plain YIG(30) on GGG and 16-29 times lower than for YIG(30) on NiO(8), in single-layer films annealed together (C-01, C-02). The values reproduce from the plotted slopes.
- The SSE signal of the devices is parabolic in heating current and has the expected angular dependence (D-02, D-03), and it changes with the relative orientation of the two YIG layers in all three devices (D-01), by about 21-29% of saturation at 300 K (Fig. 6b).
- The top-layer switching field is non-monotonic in temperature in the 5 and 6 nm devices and monotonic in the 7 nm device (E-01, E-06); the AP state persists to 50 K only in the 7 nm device (Fig. 5).
- The near-100% prediction the abstract quotes is in [16] (F-02), in a one-dimensional model whose spacer is an antiferromagnetic insulator.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The claim that interlayer coupling enhances the MJR rests on a correlation and no coupling measurement (E-02, E-03)

The abstract's last result sentence, "The interlayer coupling between the two ferrimagnetic insulators is found to enhance the MJR", is based on Fig. 6b. In the 6 nm device the MJR falls from 29% (300 K) to 17% (225 K) and rises to 34% (150 K) while the switching field of the top layer falls from 1.75 to 1.05 mT; in the 5 nm device the MJR is 20-23% from 325 to 250 K and 43% at 225 K, with no value below because the AP state is gone; the 7 nm device shows neither. The coupling itself is inferred from the same observations (the switching field dips and the AP window closes), not measured: no minor loops, no loop shift, no resonance splitting. A rigid-coupling estimate from the paper's own films gives about 3 mT for the combined switching field at 50 K ((30 × 6.8 + 40 × 0.16)/70, Fig. S4), against about 0.8 mT in the 5 nm device and 4.5 mT in the 7 nm device, which does not support the paper's statement that the layers "switch together" without a sample difference (E-02; flag only, since the films differ). The paper gives no mechanism for coupling to raise the ratio. Ordinary alternatives are not tested: temperature dependence of the layers' own SSE contributions and spacer transport, which [8] (C-001) states will affect its ratio, and the transport length in GGG, which the abstracts of C-003 and C-005 report as 7 nm at room temperature and micrometres at 5 K; V_AP read at the collapse of the AP window, where the state is mixed; and device-to-device differences, with one device per spacer thickness. What stands: the MJR of the 6 nm device (and one step of the 5 nm device) rises where the top-layer switching field falls. What would resolve it: an independent coupling measurement at each temperature, repeat devices, and single-layer SSE controls with the same spacer.

#### I-2: The comparison with NiO junctions rests on single-layer stand-ins, and reduced magnon loss is not measured (C-03, F-03)

The abstract states that "the coercivity-tuned top YIG layer in our structure exhibits superior crystalline quality and much lower magnetic damping" than in NiO-based junctions, and the Conclusion adds "thereby reducing magnon current loss". The damping was measured on three single-layer films on bare GGG, none with the bottom YIG under the spacer (Fig. 3), so it is not the top layer of a junction; there is no FMR of a full stack. Crystalline quality is characterised for the Pt-nanoparticle sample only; the NiO film has none. The NiO comparison is with the authors' own NiO(8)/YIG(30) film, not with a NiO junction. The only junction number is the MJR, which in the superposition model of [8] (C-001) is the ratio of the bottom to the top layer's contribution, not a transmission fraction (D-06); [8] reports VAP/VP from about +65% to about −97% for NiO junctions (its Fig. 6c, read from an enlarged panel), equal to an MJR from about 21% to more than 100% in this paper's metric (about 25-49% at 300 K), so 43% (VAP/VP = 0.40) lies inside the range already reported and the 21-29% of this paper at 300 K at its lower end. What stands: a YIG film on a GGG/Pt-nanoparticle spacer on bare GGG has damping about 16-29 times lower than a YIG film on 8 nm NiO prepared alongside it, and similar to plain YIG. What would resolve it: FMR on the full stack, XRD of both compared films, and an NiO junction made by the same protocol and measured with the same SSE device.

#### I-3: The 43% MJR is a maximum without uncertainty, from one device (D-05)

The value is read from Fig. 6a (5 nm device, 225 K): V_P ≈ 13.8 µV and V_AP ≈ +5.7 and −6.0 µV (±0.5 µV) give 39-42%, inside the reading uncertainty of about ±3 points around 43%. The text on p. 15 introduces it as the maximum ("Among all fabricated samples, the MJR reaches a maximum value of 43% at 225 K"), which the abstract and Conclusion do not repeat: the neighbouring point at 250 K is about 23%, there is no point below 225 K, and at 300 K the three devices give about 21%, 29% and 26%. V_AP is read at the minimum of dV/dH between two overlapping peaks, where dV/dH is still 0.5-0.6 of the peak value, so the layers are not in a plateau state. The abstract and Conclusion give no temperature, no uncertainty and no number of devices. What stands: MJR about 40% at 225 K for one device and 21-29% at 300 K. What would resolve it: repeat devices, an uncertainty from the voltage noise and the V_AP choice, and values at fixed temperatures.

## 4. Minor and cosmetic points

- A-06: the premise that GGG "decouples" the layers is contradicted in part by the paper's own temperature data for 5 and 6 nm spacers, and the spacer contains Y and Fe after annealing (A-05).
- B-03: "finely tuned" is shown only as a threshold between 0.9 and 1 nm Pt, from four values at one GGG thickness.
- D-04: the near-zero-field dV/dH peaks at 300 K (Fig. 4b) are small next to the top-layer peaks; "sharp" and "clearly" fit 225 K better.
- D-06: the MJR is bounded between 0 and 100% only for V_AP ≥ 0; it is a signal ratio.
- E-04, E-05, E-07: the non-monotonic MJR and its coincidence with the coercivity decrease are clear for the 6 nm device and rest on one point for the 5 nm device; weak coupling in the 7 nm device is inferred from AP persistence.
- F-01: the cited [17]-[19] are on bulk sintered YIG ceramics; [8] supports the NiO case but is not cited there.
- F-04: "valuable insights" is too vague to test.
- C-02: the ratio 22.5 has no uncertainty (16-29 with propagation); the Pt-nanoparticle film's linewidth and zero-frequency intercept are 6 and 11 times those of plain YIG (Fig. 3a,c). Fig. S3 is labelled in µT.
- Heating current for Figs. 4b, 4e, 5, 6, device geometry, number of devices, and a data availability statement are missing; the paper states that ChatGPT was used for language only (p. 18).

## 5. Concerns raised at intake

Not applicable (standard review; the intake question was not asked because the run is automated).

## 6. References

- [8] Guo et al. (full text of arXiv v1, C-001): supports the paper's statements about NiO junctions; also the source of the superposition picture and of the ratio range used in I-2.
- [16] Zhang and Han (full text of arXiv v1, C-002): supports the near-100% prediction and the MJR definition; the model spacer is an AFI.
- [25] Zhu et al. (abstract, C-003): supports GGG spin transport up to 7 nm.
- [17] Paladino and Maguire (abstract, C-004): supports in part (bulk YIG coercivity depends on microstructure); [18], [19] could not be accessed (metadata only, C-006, C-007), unverified. [31] could not be accessed (C-008).
- [28] Hauser et al. (abstract, C-009): method supported; scale of damping in best films.
- Uncited Oyanagi et al. (abstract, C-005): spin transport in GGG over several micrometres at 5 K, persisting to 100 K; with C-003 (7 nm at room temperature) it shows that transport lengths in GGG differ by orders of magnitude between low and room temperature.
- Records of all 30 identified references match; [23], [24], [26], [27], [30] were checked at record level only.

## 7. Methods

Sound: lattice imaging of the interfaces, the VSM AP-level check, the SSE origin checks (current and angle), and the Gilbert fit (the values reproduce from the plots). Gaps: stand-in films for FMR, no large-area structural data, no single-layer SSE controls, no uncertainty on the MJR, one device per condition, no heating current stated, no data availability statement.

## 8. What would settle the open questions

1. Repeat devices at each tGGG, with the MJR given with an uncertainty at fixed temperatures including 300 K (resolves I-3 and part of I-1).
2. An independent measurement of interlayer coupling at each temperature (minor loops, field-cooled shifts or resonance mode splitting) and single-layer SSE stacks with the same spacer (resolves I-1).
3. FMR and XRD of the full junction stack, and a NiO junction made by the same protocol and measured on the same device layout (resolves I-2).
4. Quantitative spacer composition after annealing, and particle size and coverage statistics.

The smallest set that would resolve the Major findings is items 1-3.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: Pt nanoparticles do not disrupt the epitaxial relationship | established (in the imaged fields of one sample) |
| B-02: the spacer enables an antiparallel configuration | established |
| C-01: damping values for the three films | established |
| C-02: 22.5 times lower damping than on NiO, comparable to YIG | established (stand-in films) |
| C-03: superior crystalline quality and much lower damping than NiO-based junctions | established in part |
| D-01: a clear magnon junction effect is observed | established |
| D-05: 43% MJR | established in part |
| E-03: interlayer coupling enhances the MJR | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Anneal in air, 800 °C, 80 min | 1 | Supported | — | High |
| A-02 | Film insulating after anneal (Fig. S1) | 1 | Supported | — | Medium |
| A-03 | Pt becomes nanoparticles on annealing | 1 | Supported | — | High |
| A-04 | Pt particles do not disrupt epitaxy | 2 | Supported | — | Medium |
| A-05 | Y, Fe in GGG layer; no Gd, Ga in YIG | 1 | Supported | — | Medium |
| A-06 | GGG decouples the YIG layers | 2 | Partially Supported | Minor | Medium |
| A-07 | GGG/YIG mismatch 0.057% | 1 | Supported | — | Low |
| B-01 | Distinct coercive fields at tPt = 1 nm | 2 | Supported | — | Medium |
| B-02 | Spacer enables an AP configuration | 2 | Supported | — | Medium |
| B-03 | Hc of top layer "finely tuned" by Pt | 2 | Partially Supported | Minor | High |
| B-04 | Without Pt, no AP state (8-16 nm GGG) | 1 | Supported | — | Medium |
| C-01 | Damping values (2.4, 2.0, 54)×10⁻³ | 2 | Supported | — | Medium |
| C-02 | 22.5 times lower than on NiO; comparable to YIG | 2 | Supported | — | Medium |
| C-03 | Superior quality and lower damping than NiO junctions | 2 | Partially Supported | Major | Medium |
| C-04 | γ agrees with earlier values | 1 | Supported | — | Medium |
| D-01 | A clear magnon junction effect is observed | 2 | Supported | — | Medium |
| D-02 | SSE voltage quadratic in current | 1 | Supported | — | High |
| D-03 | Angular dependence is SSE-like | 1 | Supported | — | Medium |
| D-04 | Sharp near-zero-field peaks show the effect clearly | 2 | Partially Supported | Minor | Medium |
| D-05 | 43% MJR | 2 | Partially Supported | Major | Medium |
| D-06 | MJR non-divergent; near 100% = switching-off | 2 | Partially Supported | Minor | Medium |
| E-01 | Top-layer Hc non-monotonic (5, 6 nm) | 2 | Supported | — | Medium |
| E-02 | Hc dip shows stronger coupling at low T | 2 | Unsupported | Major | Medium |
| E-03 | Interlayer coupling enhances the MJR | 2 | Partially Supported | Major | Medium |
| E-04 | MJR non-monotonic in T (5, 6 nm) | 2 | Partially Supported | Minor | Medium |
| E-05 | MJR rise coincides with Hc decrease | 2 | Partially Supported | Minor | Medium |
| E-06 | 7 nm MJR falls monotonically on cooling | 1 | Supported | — | Medium |
| E-07 | 7 nm device weakly coupled 50-300 K | 2 | Partially Supported | Minor | Medium |
| E-08 | YIG Hc rises on cooling | 1 | Supported | — | Medium |
| F-01 | Earlier AP states from crystalline-quality contrast [17-19] | 1 | Partially Supported | Minor | Medium |
| F-02 | Near-100% MJR predicted for FI/AFI/FI | 1 | Supported | — | High |
| F-03 | Superior quality, thereby reduced magnon current loss | 2 | Unsupported | Major | Medium |
| F-04 | "Valuable insights" | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [8] Guo et al., PRB 98, 134426 (2018), read as arXiv:1810.00380v1 | full_text | corrected |
| C-002 | [16] Zhang and Han, PRB 108, 104421 (2023), read as arXiv:2304.01930v1 | full_text | confirmed |
| C-003 | [25] Zhu et al., Adv. Phys. Res. 3, 2300073 (2023) | abstract | corrected |
| C-004 | [17] Paladino and Maguire, J. Am. Ceram. Soc. 53, 98 (1970) | abstract | confirmed |
| C-005 | Oyanagi et al., arXiv:1811.11972 (not cited by the paper) | abstract | confirmed |
| C-006 | [18] Rodziah et al., Appl. Surf. Sci. 258, 2679 (2012) | metadata | unverified |
| C-007 | [19] Nazlan et al., J. Supercond. Nov. Magn. 27, 631 (2014) | metadata | unverified |
| C-008 | [31] Arsad and Ibrahim, J. Magn. Magn. Mater. 462, 70 (2018) | metadata | unverified |
| C-009 | [28] Hauser et al., Sci. Rep. 6, 20827 (2016) | abstract | confirmed |
| C-010 | [5] Wu et al., Phys. Rev. Lett. 120, 097205 (2018) | abstract | confirmed |
| C-011 | [26] Lee and Kim, Mater. Sci. Eng. A 449-451, 769 (2007) | metadata | unverified |
| C-012 | [27] Ly et al., J. Phys. Chem. C 127, 24417 (2023) | metadata | unverified |
| C-013 | [23] Onbasli et al., APL Mater. 2, 106102 (2014) | metadata | unverified |
| C-014 | [24] Aldosary et al., Appl. Phys. Lett. 108, 242401 (2016) | metadata | unverified |
| C-015 | [30] Ding et al., IEEE Magn. Lett. 11, 5502305 (2020) | metadata | unverified |
| C-016 | [20] H. Wu et al., Observation of magnon-mediated electric current drag at room tempe | metadata | unverified |
| C-017 | [21] B. Bhoi et al., Effect of Annealing on the Structural and FMR Properties of Epit | metadata | unverified |
| C-018 | [22] G. Schmidt et al., Ultra thin films of yttrium iron garnet with very low damping | metadata | unverified |
| C-019 | [6] G. L. S. Vilela et al., Thermally driven magnon valve with perpendicular magneti | metadata | unverified |
| C-020 | [7] C. H. Truong et al., Optimization of YIG/Pt/YIG Magnon Valve Structures for Magn | metadata | unverified |
| C-021 | [9] C. Y. Guo et al., A nonlocal spin Hall magnetoresistance in a platinum layer dep | metadata | unverified |
| C-022 | [10] W. Q. He et al., Magnon junction effect in Y3Fe5O12/CoO/Y3Fe5O12 insulating hete | metadata | unverified |
| C-023 | [1] F. Bloch, Zur Theorie des Ferromagnetismus, Z. Physik 61, 206 (1930) | metadata | unverified |
| C-024 | [2] T. Holstein, H. Primakoff, Field Dependence of the Intrinsic Domain Magnetizatio | metadata | unverified |
| C-025 | [3] F. J. Dyson, General Theory of Spin-Wave Interactions, Phys. Rev. 102, 1217 (195 | metadata | unverified |
| C-026 | [4] X. F. Han, H. Wu, T. Y. Zhang, Magnonics: Materials, physics, and devices, Appl. | metadata | unverified |
| C-027 | [11] A. V. Chumak, A. A. Serga, B. Hillebrands, Magnon transistor for all-magnon data | metadata | unverified |
| C-028 | [12] P. Chen et al., Complementary magnon transistors by comb-shaped gating currents, | metadata | unverified |
| C-029 | [13] Y. Z. Wang et al., Voltage-Controlled Magnon Transistor via Tuning Interfacial E | metadata | unverified |
| C-030 | [14] Q. Wang et al., Reconfigurable nanoscale spin-wave directional coupler, Sci. Adv | metadata | unverified |
| C-031 | [15] M. Krawczyk, D. Grundler, Review and prospects of magnonic crystals and devices | metadata | unverified |
| C-032 | [29] G. Woltersdorf, Ph.D. thesis, Simon Fraser University (2004) | none | unverified |

## Appendix C: Limits of this review

- References [18], [19], [31] were not readable beyond their records; [23], [24], [26], [27], [30] were checked at record level only. The statements resting on them (F-01 in part, E-08, A-07, A-03, C-04) carry that mark. No Critical severity or Contradicted verdict rests on an unverified source (there are none).
- The background references [1]-[4], [6], [7], [9]-[15] and [20]-[22] were checked at record level only (C-016 to C-031), and [29] (a thesis without identifier) not at all (C-032); no finding rests on them.
- [8] and [16] were read as arXiv v1; the published versions may differ. Their quotations and the Fig. 6c range were re-read in Phase 7 (07_verification.md).
- The paper's numeric values read from plots (Figs. 3c, 4b, 5, 6) carry reading uncertainties of about ±0.5 µV, ±1.5 percentage points on the MJR and ±0.1 mT on the switching fields.
- Lattice constants (A-07) and the free-electron γ (C-04) are recalled, not opened.
- No data or code were available to check the fits or the MJR extraction.
- The review was done by one model in one pass, with Phase 7 in a separate agent; no person checked it.
