# Review of "Interplay of Chemical Disorder, Vortex Pinning, and Electron Correlations in the Mechanically Robust Medium-Entropy Alloy Superconductor Nb0.45Ta0.25Ti0.15Hf0.15"

| | |
|---|---|
| Paper | arXiv:2610.32449v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports an arc-melted BCC Nb-Ta-Ti-Hf alloy, its magnetization, resistivity, specific heat and photoemission, and SQS density-functional calculations. The structural and basic superconducting results hold: one BCC phase by XRD, bulk type-II superconductivity near 7.8 K, a large specific-heat jump and metallic behaviour. Several of the striking claims do not. Above all, the reported Jc of 0.48 MA/cm² does not follow from the paper's own magnetization loop, formula and sample dimensions, which give values 4 to 7 times smaller (at most about 0.12 MA/cm² even from the largest flux jump). The record claim falls with it. The Kadowaki-Woods argument for strong electron correlations rests on a T² coefficient that the data do not isolate, and the link from lattice distortion to pinning is asserted, not tested.

**In plain language.** The alloy does superconduct at about 8 kelvin. The paper says it can carry a record amount of current, but its own measurement curve points to several times less. It also says the electrons interact unusually strongly and that atomic disorder explains the current capacity; neither is shown.

## 2. What the paper establishes

- A single BCC phase at laboratory-XRD sensitivity, with a lattice constant near the Vegard estimate and micrometre-scale uniform elements (A-01, A-02).
- Metallic behaviour from photoemission and resistivity with a low RRR (A-05, B-02).
- Bulk type-II superconductivity near 7.8 K, seen in resistivity, magnetization and specific heat (B-01), limited mainly by orbital pair breaking (B-06), with irreversibility showing flux pinning (B-09).
- Specific-heat coefficients and a density of states that recompute and pass an entropy-balance check (C-01, C-04).
- A computed BCC cell with no imaginary phonons, Ti and Ta states at EF and pair-resolved bond distortions (F-01, F-03, F-08).
- A trend with VEC consistent with other BCC alloys, and a hedged, reasonable remark that the A/γ² value may come from disorder and electron-phonon scattering (E-04, E-05).

## 3. Main problems

### 3.1 Critical

#### I-1: The critical current density does not follow from the data shown (D-01, D-02, D-03)

Eq. 19 is Bean's slab formula in SI units. With the stated a = 1 mm and b = 2 mm and the molar volume from a = 3.3257 Å (11.08 cm³/mol), it becomes Jc [A/cm²] = 21.7 × ΔM [emu/mol].

| µ0H (T) | ΔM, Fig. 6a (10³ emu/mol) | Jc from ΔM (10⁴ A/cm²) | Jc, Fig. 6b (10⁴ A/cm²) | ratio |
|---|---|---|---|---|
| 0 | 3.23 | 7.0 | 48 | 6.9 |
| 1 | 2.82 | 6.1 | 23 | 3.8 |
| 1.5 | 2.14 | 4.6 | 16.5 | 3.6 |
| 2 | 1.54 | 3.3 | 12 | 3.6 |

Reading uncertainty is a few percent. The plotted loop also has large flux jumps below about 1 T, where the critical-state formula does not apply, but Fig. 6b is smooth there. Consequently the value 0.48 MA/cm², the statement that it exceeds 10⁵ A/cm², and the record among as-cast alloys are not supported. The record also conflicts with the paper's own statement that NbScTiZr exceeds 10⁶ A/cm² (confirmed for the as-cast state, [C-004]); p.10 sets that alloy aside as not "pure-phase", a qualifier the conclusion drops. A different third dimension or a = 0.28 mm could change the number; the paper states neither. A normalization error in the magnetization is unlikely to rescue it, since the susceptibility is already 3.6 times ideal. **Resolve with:** the raw moment in emu, all three dimensions, field direction, the script, or a transport Jc.

![Reported Jc against Jc recomputed from the paper's loop](figures/jc_check.png)

*The squares lie 3.6 to 7 times below the circles. Redrawn by this review from values read off Fig. 6a and 6b of Chourasia et al., arXiv:2610.32449v1; recomputed with their Eq. 19.*

#### I-2: Strong electron correlations are not established (E-01, E-02, E-03)

The T² term is smaller than the resistivity scatter below about 40 K, no fit window is given, and a phonon (Bloch-Grüneisen) curve without any T² term describes the same data. A wider window, to about 60–70 K, would fix A numerically but in a range where phonons contribute as much. A/γ² = 45.5 µΩ cm mol² K² J⁻² recomputes, but it lies above the heavy-fermion value of 10, not close to that regime from below, while γ = 4.2 mJ mol⁻¹ K⁻² is that of an ordinary metal. A raw A/γ² depends on carrier density and dimensionality [C-005]. Fig. 7a itself shows conventional and high-entropy alloys with similar or larger values, and the text says the large value likely comes from disorder and electron-phonon interaction. **Resolve with:** low-noise low-temperature resistivity in a field above Hc2, and γ compared with the DFT density of states.

#### I-3: The pinning mechanism and its link to lattice distortion (D-07, D-06, D-05)

The text says point pinning; the only curve in Fig. 6 is the surface (grain-boundary) form h^0.5(1−h)^2, and the data peak near h = 0.2 as that form does [C-003]. The curve misses the data above h ≈ 0.4, uses Hc2(0) instead of the irreversibility field at 2 K, and no grain structure is shown. No measurement connects the computed 0.09 Å displacements to pinning; they are far smaller than the 6.8 nm coherence length. The "point pinning" sentence is a text error to correct (Minor). The grain-boundary reading survives as a suggestion (Major); the distortion basis is a hypothesis (Critical, since the abstract states it). **Resolve with:** Fp scaling at several temperatures with microscopy, and alloys differing in distortion at matched grain structure.

### 3.2 Major

#### I-4: Hc2(0) carries a model uncertainty far larger than quoted (B-04)

7.14 ± 0.08 T comes from an empirical GL interpolation of data down to t ≈ 0.33. WHH curves in the same paper give 5.6 and 6.4 T, and the orbital estimate from the quoted slope is 5.9 T.

#### I-5: The isotropic gap and λ = 1.07 are stated more firmly than shown (C-02, C-03)

A single s-wave gap with Δ/kBTc ≈ 2 is consistent with Fig. 5b, but no other gap structure is tried, and the model curve jumps near 6.8 K although Tc = 7.7 K is quoted. λ = 1.07 depends on ωln = 115 K inferred from the jump itself; McMillan's formula with the measured ΘD = 249 K gives about 0.80 (this review's calculation).

#### I-6: The distortion is computed but not shown to be pronounced (F-06)

In the paper's own Fig. 8b, several refractory alloys have about twice the 0.086 Å found here. Eq. 21 as printed is not a mean displacement.

#### I-7: Mechanical robustness is imported from a differently processed material (G-01, G-02)

No mechanical measurement is made on this sample. The cited study rolled and annealed its ingot (about 270 µm grains). Its toughness of at least 253 MPa·m^1/2 holds at room temperature only; at 1073 and 1223 K it is about 67 and 52, and at 77 K about 86 (steady state 146) [C-001]. The source's abstract can be read the paper's way; its results do not bear that out. The missing tests are Major; the misquoted range is Minor, since no conclusion uses it.

#### I-8: The closing generalization (G-03)

One composition and one processing state cannot show that disorder "induces" correlations or delivers the three properties together. That a disordered BCC alloy superconducts and pins flux does stand.

## 4. Minor and cosmetic points

- Table I: Ω = 78.03 does not follow from the table's own ΔS and ΔH (about 8.5); ΔSmix is 1.275 R and VEC 4.70 for the nominal composition (A-04). Ti is 20 % low by EDS (A-03).
- Table II gives 7.14 T as the WHH value (B-07). WHH 6.43 T exceeds the orbital limit for the quoted slope; αM is 0.59 in text and 0.66 in Fig. 4c (B-05).
- ZFC susceptibility is 3.6 times ideal diamagnetism with no demagnetization treatment, which affects Hc1 and λ (B-08).
- Disorder, not phonons, dominates the total resistivity (B-03).
- "Spectral weight 0.71" is undefined (A-06). The Ti 2p1/2 position is outside the plotted window (A-07). Fig. 2 caption mentions spectra that are not drawn and He II instead of 40 eV.
- The computed lattice parameter is never given (F-02). DOS normalization is unclear and Ta does not exceed Nb (F-04). Supercell bands do not establish pockets (F-05).
- Fig. 8b is not a linear relation (F-07); Fig. 8e,f disagree with Fig. 8d (F-09).
- The ~10⁵ A/cm² attributed via [20] to two BCC alloys holds for processed forms; the first gives about 10⁴ as cast (D-04).
- The text says point pinning while the figure and abstract indicate grain-boundary pinning (D-05).
- The toughness of 253 MPa·m^1/2 quoted for 77–1473 K is a room-temperature value (G-02).

## 6. References

[25] supports the kink-band mechanism and 596 MPa, but not 253 MPa·m^1/2 from 77 to 1473 K. [20] supports ~10⁵ A/cm² for processed forms of two BCC alloys, not for the first one as cast (preprint version read). [19] and [22] support their quoted values. [18] supports Hc2 = 12.9 T; its Jc was not found in the preprint. Other references were not opened; [75] was seen only in search listings [C-007].

## 7. Methods

Sound: XRD and EDS characterization, a sharp entropy-consistent specific-heat jump, field-dependent resistive transitions, and an SQS treatment of disorder with relaxation and phonons. Gaps: one as-cast sample; no grain size; incomplete sample geometry; no demagnetization, criteria or fit windows; no uncertainty on Jc; no data statement; single-model readings for pinning and T² behaviour. No item of the topics changed a verdict.

## 8. What would settle the open questions

Smallest set for the Critical findings: (1) raw M(H) in emu with dimensions and analysis, or transport Jc; (2) low-temperature resistivity with a stated window, or γ against band γ; (3) Fp scaling at several temperatures with microscopy.

Further: specific heat below 1 K with competing gap models; Hc2 to lower temperature; computed α²F or ωln; mechanical tests on the as-cast ingot; computed lattice parameter, q-mesh and corrected Eq. 21.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Type-II, Tc onset 7.8 K | established |
| B-04: Hc2(0) = 7.14 T | established in part |
| C-02: Large isotropic s-wave gap | established in part |
| C-03: λ = 1.07 | established in part |
| D-01: Jc = 0.48 MA/cm² | contradicted |
| D-02: Record Jc among as-cast alloys | contradicted |
| D-06: Grain-boundary pinning | established in part |
| D-07: Distortion underlies pinning | not established |
| E-02: Large KWR, near heavy fermions | contradicted |
| E-03: Enhanced correlations | not established |
| F-01: Dynamically stable BCC (computed) | established |
| F-03: Ti and Ta states at EF | established |
| F-06: Pronounced distortion 0.086 Å | established in part |
| G-01: Mechanically robust | established in part |
| G-03: Disorder delivers superconductivity, pinning, correlations | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | single-phase BCC | 1 | Supported | none | High |
| A-02 | Vegard estimate | 1 | Supported | none | Medium |
| A-03 | homogeneity and stoichiometry | 1 | Partially Supported | Minor | High |
| A-04 | Table I parameters | 1 | Contradicted | Minor | High |
| A-05 | metallicity | 1 | Supported | none | High |
| A-06 | spectral weight 0.71 | 1 | Unsupported | Minor | High |
| A-07 | Ti 2p1/2 suppression | 1 | Unsupported | Minor | Medium |
| B-01 | Tc and type-II | 1 | Supported | none | High |
| B-02 | disorder scattering | 1 | Supported | none | High |
| B-03 | electron-phonon dominates transport | 1 | Partially Supported | Minor | High |
| B-04 | Hc2(0) = 7.14 T | 1 | Partially Supported | Major | High |
| B-05 | WHH fit values | 1 | Contradicted | Minor | Medium |
| B-06 | orbital limiting | 1 | Supported | none | High |
| B-07 | Table II WHH entry | 1 | Contradicted | Minor | High |
| B-08 | Hc1(0) and demagnetization | 1 | Partially Supported | Minor | High |
| B-09 | irreversibility | 1 | Supported | none | Medium |
| C-01 | specific-heat coefficients | 1 | Supported | none | High |
| C-02 | isotropic s-wave gap | 2 | Partially Supported | Major | Medium |
| C-03 | λ = 1.07 | 2 | Partially Supported | Major | High |
| C-04 | D(EF) | 1 | Supported | none | High |
| D-01 | Jc = 0.48 MA/cm² | 2 | Contradicted | Critical | High |
| D-02 | record among as-cast alloys | 3 | Contradicted | Critical | High |
| D-03 | exceeds 10⁵ A/cm² | 2 | Contradicted | Major | High |
| D-04 | comparison values from [20] | 1 | Partially Supported | Minor | Medium |
| D-05 | point pinning | 2 | Contradicted | Minor | High |
| D-06 | grain-boundary pinning | 2 | Partially Supported | Major | High |
| D-07 | distortion underlies pinning | 3 | Unsupported | Critical | High |
| E-01 | T² fit | 2 | Unsupported | Critical | High |
| E-02 | KWR near heavy-fermion regime | 3 | Contradicted | Critical | High |
| E-03 | enhanced correlations | 3 | Unsupported | Critical | High |
| E-04 | KWR origin | 2 | Supported | none | Medium |
| E-05 | VEC trend | 1 | Supported | none | Medium |
| F-01 | dynamical stability | 1 | Supported | none | Medium |
| F-02 | lattice parameter agreement | 1 | Unsupported | Minor | High |
| F-03 | Ti, Ta states at EF | 1 | Supported | none | Medium |
| F-04 | Ti and Ta dominate | 1 | Partially Supported | Minor | Medium |
| F-05 | multiband pockets | 1 | Partially Supported | Minor | Medium |
| F-06 | pronounced distortion 0.086 Å | 2 | Partially Supported | Major | Medium |
| F-07 | linear δ–Δd | 1 | Contradicted | Minor | High |
| F-08 | pair distortions | 1 | Supported | none | Medium |
| F-09 | bond lengths in Fig. 8e,f | 1 | Contradicted | Minor | High |
| G-01 | mechanically robust | 2 | Partially Supported | Major | High |
| G-02 | toughness 253 over 77–1473 K | 2 | Contradicted | Minor | High |
| G-03 | disorder delivers all three | 3 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Cook et al., Science (2024) | full_text | confirmed |
| C-002 | Sharma et al., arXiv:2508.19584 | full_text | confirmed |
| C-003 | Kitagawa et al., arXiv:2504.06454 | full_text | confirmed |
| C-004 | Seki et al., arXiv:2311.00195 | full_text | confirmed |
| C-005 | Jacko et al., arXiv:0805.4275 | full_text | confirmed |
| C-006 | Jangid et al., arXiv:2501.01887 | full_text | confirmed |
| C-007 | Cook et al., Nature (2026), ref. [75] | metadata | unverified |
| C-008 | Recalled handbook values (lattice constants, melting points, Ti 2p splitting) | none | unverified |

## Appendix C: Limits of this review

- Sources C-001 to C-006 were read as accepted manuscript or preprint, not as published. D-04 rests on the preprint of [20].
- Most of the paper's 75 references were not opened or record-checked. Verification is partial: ref. [75] was not opened, and a few handbook values are recalled (C-008; they bear on A-02, A-04, A-07 only). The ideal susceptibility −1/4π (Gaussian units) is a definition.
- No raw data exist in the paper; figure values were read from rendered pages.
- No supplementary material. The DFT was not rerun.
