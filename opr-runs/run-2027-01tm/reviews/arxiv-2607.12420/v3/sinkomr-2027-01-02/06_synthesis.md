# Review of "Quantized Photocurrents in Gapless Topological Matter"

| | |
|---|---|
| Paper | arXiv:2607.12420v3 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports helicity-odd terahertz emission from Rh0.95Ni0.05Si pumped from 1.6 to 6.5 μm and reads it as a quantized circular photogalvanic effect (CPGE) with a plateau near the monopole charge C = 2. The emission window is supported by the data: a rise to 2000 nm, a flat theory-scaled spectrum to 5300 nm and no signal at 6000 nm. Quantization is not established. The most important reason is that the measurement gives only Tr[β]τ, and the paper fixes τ by matching the calculation, so the plateau height in units of β0 is an input. The comparison value is also in question: with spin counted the Γ node should give 4β0, as the cited RhSi studies and the paper's own statement of a Chern number +4 indicate. Separately, the quarter-wave-plate scan needs correction: its angle axis appears to be wrong by a factor of two.

**In plain language.** The authors shine twisted (circularly polarized) infrared light on a crystal and detect the radio-like pulse it gives off. The pattern across colours is interesting and fits the expected energy window. But the key number that is said to show "quantization" was scaled using the theory it is meant to test. One supporting plot also has what looks like a mislabelled axis, which as printed says the opposite of the text.

## 2. What the paper establishes

- Ni substitution moves the Γ-point multifold node below the Fermi level (B-01), by roughly 0.2–0.24 eV.
- The traces for right and left circular pump are opposite in sign from 1600 to 5300 nm (C-01), and the raw peak field changes little from 2000 to 5300 nm (C-04).
- The fitted quarter-wave-plate coefficients are dominated by the CPGE term, once the angle axis is corrected (C-02, established in part).
- The calibrated product Tr[β]τ is consistent with a constant from 2000 to 5300 nm: 16 points, χ² = 13.0 against their mean (D-04, established in part).
- The rigid-shift calculation shows how electron doping removes the sign reversal of the undoped compound (F-05), and the integrand in the window is centred on Γ (F-04). Chemical tuning is a sensible route to isolating nodes (G-05).
- Methods done well: dense wavelength sampling across the window, a terahertz reference measured in the same geometry, independent FTIR optical constants and bulk-sensitive soft X-ray ARPES.
- The background statements checked are supported by their sources (A-01, A-02, A-03, B-03).

## 3. Main problems

### 3.1 Critical

#### I-1: The absolute scale comes from the calculation, so quantization is not tested (D-02, D-03, E-02, G-01, E-03, G-02)

The Results state that the emitted field is proportional to Tr[β]τ and that τ is fixed "by requiring the calculated CPGE magnitude to reproduce the measured one". Multiplying the calculated β by any factor would rescale τ inversely and every data point with it. The average 2.39, its closeness to 2, the statement that no other mechanism "pins" the magnitude, the analogy with the quantum Hall effect and the claim of a contact-free charge measurement all rest on that height. τ is not stated and Supplementary Note 3 was not available. The cited CoSi study also fits τ and qualifies its value accordingly [C-004]. The quantum Hall analogy has a further limit: the cited work by Avdoshkin et al. concludes that CPGE quantization is not protected against interactions [C-009].

**Resolution:** an independent τ(ħω), or a direct measurement of the injection rate.

#### I-2: The expected value is 4β0, not 2β0 (E-01, F-03)

The paper says the Γ node becomes a fourfold fermion with Chern number +4, with a splitting of tens of meV, far below the photon energies. It then tests against C = 2. Ni et al. on RhSi state that with spin degeneracy the response "is expected to be quantized to a Chern number of four" [C-003]; Rees et al. and Chang et al. give 4 [C-002, C-001]; Ni et al. on CoSi agree [C-004], and an ab initio study and a review by the same group find a plateau near 4β0 for RhSi at the fourfold point [C-010, C-007]. Eq. (M2) carries no spin factor and the plotted bands show no spin-orbit splitting, which would explain a calculated 2.17, but the paper does not state the spin treatment. One source disagrees: the supplement of Cochran et al. reports a +2 plateau for this composition from the same formula, without stating its spin treatment [C-008]. The claim would fall if the authors show that their β0 or β is defined per spin; then the data (also scaled per spin) would need restating.

**Resolution:** a spin-orbit-coupled calculation with the normalization written out.

### 3.2 Major

#### I-3: The plateau is shown for βτ, not for β (D-04)

One τ is assumed for all photon energies. Rees et al. note that τ may depend on photon energy [C-002]. The flatness of βτ stands; the photon-energy independence of β needs τ(ħω).

#### I-4: The window is not by itself a mark of quantization (C-05, E-05)

Undoped RhSi already showed a sharp collapse without quantization [C-002]. The long edge is bracketed only between 5300 and 6000 nm, with no noise floor or fluence reported and no undoped control in this setup. The cutoff is consistent with Pauli blocking; the magnitude is not a second independent observable.

#### I-5: The calculation matches the window only roughly at its edges (F-02)

Read from Fig. 3: at 1800 nm the data are 1.22 ± 0.17 against about 1.7 on the steep calculated curve; at 1900 nm 1.52 ± 0.11 against 2.27; at 6000 nm zero against about 0.95. The onset offset, 25–45 meV, may lie within thermal and pump-bandwidth smearing, neither of which is stated. The long edge is harder to explain: from the spacing of the curves in Extended Data Fig. 3, a 0.24 eV node would still leave roughly 0.5 at 6000 nm (an estimate). "Excellent agreement" should read as agreement in the position of the window.

**Resolution:** the calculation convolved with the pump spectrum, and data between 5300 and 6000 nm.

## 4. Minor and cosmetic points

- C-02: as printed, Extended Data Fig. 2a crosses zero at the circular-polarization settings (45°, 135°), the signature of a linear-polarization response. Its fit curve and all four bars of panel b match Eq. (1) exactly if the angle is twice the plotted value, and Fig. 2b requires that reading. The axis should be corrected and the raw scan shown.

![Extended Data Fig. 2 of the paper](figures/ed_fig2.png)

*What to look at: the field crosses zero at the marked circular-polarization settings, and panel b nevertheless assigns the signal to the circular term A1. From Extended Data Fig. 2 of Kim et al., arXiv:2607.12420v3; unchanged crop of the embedded image.*

- E-04: no calculation with and without spin-orbit coupling supports the spin-orbit explanation of the excess over 2.
- B-02: the node depth appears as about 200 meV (text), 220 meV (ED Fig. 3 caption), 240 meV (earlier ARPES [C-008]); Fig. 1e places the two samples' Fermi levels 0.4 eV apart on its two energy scales without saying how they are aligned. The dashed curve of Fig. 3 follows the −230 meV shift.
- F-01: "parameter free" holds for the β calculation only; mesh, broadening, temperature and spin treatment are unstated.
- C-03: s-polarized data are not shown (Cannot Evaluate).
- D-01: calibration is in a Supplementary Note that was not supplied (Cannot Evaluate).
- G-03, G-04: surface insensitivity and growth with spin-orbit strength are asserted without support.
- Reference 34 lacks venue and identifier.
- Methods give a pump range of 1.6–15 μm; Extended Data Fig. 1 says 1600–7000 nm.
- Error bars in Fig. 3 are not defined.

## 6. References

Deep-dives ([10], [18], [22], [30], [31], [32], [33], [36], [47], all read as arXiv versions) found each supports what it is cited for. The finding is in what was not carried over: [30], [31], [36], [47] and [32] give a Γ-node charge of 4. An uncited ab initio study (arXiv:2005.12220) gives the same [C-010]. References [28] and [37] and the background references were not read.

## 7. Methods

Sound: same-geometry terahertz reference, FTIR optics, SX-ARPES, dense sampling, scatter in keeping with the error bars. Gaps: τ from theory; calibration budget absent; polarization-scan axis apparently wrong; no fitted node energy; spin treatment and numerical settings of the calculation unstated; data only on request.

## 8. What would settle the open questions

The first three form the smallest set that would resolve the Critical findings.

1. Measure or bound τ(ħω) independently and report Tr[β] with a full uncertainty budget.
2. State the spin treatment and recompute Tr[β] with spin-orbit coupling; compare with 4β0.
3. Publish βτ in physical units and Supplementary Notes 2 and 3.
4. Correct the axis of Extended Data Fig. 2a, release the raw QWP scan and show other wavelengths.
5. Add points between 5300 and 6000 nm and an undoped RhSi control in the same setup.
6. Fit ARPES node energies for both compounds.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Ni shifts the Γ node below E_F | established |
| C-01: Helicity-odd emission | established |
| C-05: Onset and cutoff window | established in part |
| D-03: C_exp ≃ 2.39 | not established |
| D-04: Plateau flatness | established in part |
| E-01: Expected quantized value | contradicted |
| E-02: Observation of quantized CPGE | not established |
| E-05: One node, two observables | established in part |
| G-01: Analogue of the quantum Hall effect | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Proposal of CPGE as a charge probe | 1 | Supported | none | High |
| A-02 | Undoped RhSi not quantized | 1 | Supported | none | High |
| A-03 | Energy-offset nodes | 1 | Supported | none | High |
| B-01 | Ni shifts the Γ node below E_F | 2 | Supported | none | Medium |
| B-02 | Binding energy of the Γ node | 2 | Partially Supported | Minor | Medium |
| B-03 | Fourfold fermion carries +4 | 1 | Supported | none | High |
| C-01 | Helicity-odd emission | 1 | Supported | none | Medium |
| C-02 | QWP-angle dependence | 2 | Partially Supported | Minor | Medium |
| C-03 | s-polarized null | 1 | Cannot Evaluate | Minor | Medium |
| C-04 | Flat raw peak field | 1 | Supported | none | Medium |
| C-05 | Onset and cutoff window | 2 | Partially Supported | Major | Medium |
| D-01 | ZnTe calibration | 2 | Cannot Evaluate | Minor | High |
| D-02 | τ fixed from the calculation | 3 | Unsupported | Critical | High |
| D-03 | C_exp ≃ 2.39 | 3 | Unsupported | Critical | High |
| D-04 | Plateau flatness | 3 | Partially Supported | Major | Medium |
| E-01 | Expected quantized value | 3 | Contradicted | Critical | High |
| E-02 | Observation of quantized CPGE | 3 | Unsupported | Critical | High |
| E-03 | Exclusion of conventional mechanisms | 3 | Unsupported | Major | High |
| E-04 | Spin-orbit origin of the excess | 2 | Unsupported | Minor | Medium |
| E-05 | One node, two observables | 2 | Partially Supported | Major | Medium |
| F-01 | Parameter-free calculation | 2 | Partially Supported | Minor | Medium |
| F-02 | Theory–data agreement | 2 | Partially Supported | Major | Medium |
| F-03 | Calculated plateau value | 3 | Contradicted | Major | Medium |
| F-04 | Γ-localized integrand | 2 | Supported | none | Medium |
| F-05 | Effect of rigid shift | 1 | Supported | none | High |
| G-01 | Analogue of the quantum Hall effect | 3 | Unsupported | Critical | High |
| G-02 | Measurement of topological charge | 3 | Unsupported | Major | High |
| G-03 | Surface insensitivity | 2 | Unsupported | Minor | Medium |
| G-04 | Scaling with degeneracy and SOC | 2 | Unsupported | Minor | Medium |
| G-05 | Chemical tuning as a route | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Chang et al., PRL 119, 206401 (2017) | full_text (arXiv) | confirmed |
| C-002 | Rees et al., Sci. Adv. 6, eaba0509 (2020) | full_text (arXiv) | confirmed |
| C-003 | Ni et al., npj Quantum Mater. 5, 96 (2020) | full_text (arXiv) | confirmed |
| C-004 | Ni et al., Nat. Commun. 12, 154 (2021) | full_text (arXiv) | confirmed |
| C-005 | de Juan et al., Nat. Commun. 8, 15995 (2017) | full_text (arXiv) | confirmed |
| C-006 | Flicker et al., PRB 98, 155145 (2018) | full_text (arXiv) | confirmed |
| C-007 | Le and Sun, J. Phys.: Condens. Matter 33, 503003 (2021) | full_text (arXiv) | confirmed |
| C-008 | Cochran et al., PRL 130, 066402 (2023) | full_text (arXiv) | confirmed |
| C-009 | Avdoshkin et al., PRL 124, 196603 (2020) | full_text (arXiv) | confirmed |
| C-010 | Le et al., arXiv:2005.12220 (2020) | full_text (arXiv) | confirmed |
| C-011 | Wang et al., arXiv:2603.14640 (2026), record only, for ref. [34] | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Notes 1–3 and Supplementary Figure 1 were not available (the arXiv listing has no ancillary files; no published version identified). D-01 and C-03 are Cannot Evaluate partly for this reason, and the τ fit could not be examined.
- All outside sources were read as arXiv versions, not the published ones; I-1 and I-2 rest on them.
- References [28], [37] and the background references were not read or record-checked, and the record for ref. [34] (C-011) was not opened; verification is therefore marked partial.
- Core checklist benchmarks were used by card and were not re-verified in this run.
- Values from figures were read from rendered or embedded images; the QWP refit uses the digitized figure, not raw data, so the axis explanation of C-02 is an inference.
- No data or code were available.
