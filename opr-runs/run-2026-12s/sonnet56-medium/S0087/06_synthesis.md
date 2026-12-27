# Review of "Emergent magnetism, heavy electrons and pressure-induced reentrant superconductivity in the iron substituted 4d transition-metal sulfides"

| | |
|---|---|
| Paper | arXiv:2609.12351, v1 |
| Notices on the paper | none found (arXiv listing and Crossref record of doi:10.1002/advs.77431; publisher page not reachable) |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

The supporting file used here is the one attached to the published version (Advanced Science), obtained from Europe PMC. The arXiv posting does not include it.

## 1. Summary

The paper reports weak ferromagnetism in Rh17S15, spin-glass behaviour on Fe substitution, a Sommerfeld coefficient γ rising to 312 mJ/mol K² at x = 0.67, superconductivity under high pressure, and likely spin-fluctuation pairing. The transport and magnetization measurements themselves (resistive Tc suppression, glassy freezing, pressure-induced zero resistance) largely stand. The headline heavy-electron number does not: the fit that gives 312 uses 8–15 K only, and the measured C/T in the same supplementary panel is about 140 mJ/mol K² or less at 2 K. The room-temperature ferromagnetism is shown neither to be intrinsic (its size matches about 1–2 ppm of metallic Fe) nor to weaken with Fe doping (the absolute 300 K signals in several doped crystals are larger than in the parent). No measurement links spin fluctuations to the pairing.

**In plain language.** The authors say that adding a little iron to a rare superconducting mineral compound makes its electrons behave as if very heavy. Their own low-temperature data do not show the record value they quote. A weak magnetism they call intrinsic could come from tiny amounts of iron contamination. The high-pressure superconductivity is seen, but why it happens is not shown.

## 2. What the paper establishes

- The crystals have the Rh17S15 structure as the majority phase (A-01, A-05).
- Resistive Tc falls from 5.3 K to 1.85 K between x = 0 and 0.48, with none down to 0.4 K at x = 0.67 (B-01, B-02); heat-capacity jumps confirm bulk superconductivity for x = 0 and 0.10 (C-01).
- Electron-dominated Hall response and near-linear resistivity below about 10 K at high x (B-03, B-05).
- γ = 113 for the parent agrees with earlier work (C-02); the fit at x = 0.27 describes data to 2 K, giving about 0.2 J/mol K² (C-03).
- Glass-like freezing in the Fe-doped crystals: ZFC/FC splitting, frequency dependence at x = 0.67, coercivity (D-01 to D-04).
- A hysteresis loop at 300 K in parent crystals (D-07).
- Zero-resistance superconductivity above about 80 GPa in x = 0.27 and above about 86 GPa in x = 0.67, with a clear pressure series (E-02, E-05).
- No structural transition in the parent up to 87 GPa (E-03).

## 3. Main problems

### 3.1 Critical

#### I-1: γ = 312 mJ/mol K² and the heavy-fermion ranking (C-06, C-07, C-05, F-03)

Supplementary Fig. S14g fits C = γT + βT³ + δT⁵ over 8–15 K. Below about 7 K the data lie well under the fit: C ≈ 0.28 J/mol K at 2 K (C/T ≈ 0.14 J/mol K²) and ≈ 1.25 at 5 K (≈ 0.25). The window starts just above the glass temperature (7 K), where spin glasses can carry a broad magnetic contribution [C-007], so the intercept is not a Sommerfeld coefficient. The ranking "second only to LiV2O4" also compares per mole of formula unit: with 17 transition metals per formula unit, 312 is about 18 per metal atom, against about 210 per V in LiV2O4 [C-003] and 255 per Ru in Ca2-xSrxRuO4 [C-004]. For x = 0.27–0.48 the linear term does roughly double relative to the parent, but it may be partly magnetic, and the electron mass hardly changes up to x = 0.34. Resolution: heat capacity to 0.4 K in field with magnetic terms separated, and per-atom comparison.

#### I-2: Intrinsic ferromagnetism and its evolution with Fe (D-09, D-10, D-13, F-01, A-03)

The claim that room-temperature ferromagnetism weakens with x rests on curves normalized to M at 2000 Oe. The absolute data give about 5e-4 emu/g for x = 0 (S4h), about 0.04 for x = 0.10 (S6h), 0.008 for x = 0.27 (S8c), 0.0015–0.003 for x = 0.34 and 0.48 (S11c, S13c), and no resolved loop at 0.67 (S15c). The intrinsic-origin argument depends on that trend. The parent signal is at most about 1e-5 µB per Rh, equal to about 1–2 ppm by mass of metallic Fe; the quoted 0.16 µB/Rh is a paramagnetic moment and a different quantity. Ref. 19 reports four crystals from different batches and an unsuppressed Tc, which do not exclude ppm-level inclusions. XRD and EDX cannot exclude such traces, and contamination and handling are known sources of signals this small [C-006]. The Curie–Weiss tail is also consistent with about 0.1% Fe-like spins. Ferromagnetism in Rh17S15 was reported before [C-001], so it is not new. This does not show the signal is extrinsic; it shows intrinsic origin is not established. Resolution: trace analysis, several batches, saturation moment against x, XMCD.

#### I-3: Unconventional, spin-fluctuation-mediated pairing (F-02, E-07, E-06)

No measurement in the paper probes spin fluctuations or gap symmetry. For the parent compound, cited gap-structure work disagrees: penetration depth reports nodes [C-010], thermal conductivity reports multigap nodeless pairing [C-011] (abstracts only); neither concerns spin fluctuations. The indirect arguments are each weak: the Uemura placement uses single-band masses and densities; the excess of Hc2 over the Pauli limit comes from a Ginzburg–Landau extrapolation of data taken only to 6 T (the initial slope gives about 7.7 T, below the 8.3 T limit; WHH formula applied from memory [C-009], unverified); bulk superconductivity under pressure is inferred from transport alone. Resolution: NMR; gap-structure measurements on the doped crystals; Hc2 to below 0.5 K; magnetic screening in the pressure cell.

### 3.2 Major

#### I-4: Exclusion of other scattering mechanisms and a 7 K coherence temperature (B-07, B-08)

Disorder and spin-glass alternatives to Kondo scattering are argued from a logarithmic segment at 12–30 K with a 1.8% rise, not tested by competing fits. A resistivity maximum at 7 K in a crystal with 1.6% random Fe on Rh sites and freezing at 2.7 K is not evidence of Kondo-lattice coherence. An earlier study of substituted Rh17S15 attributed similar minima (in non-Fe substitutions) to disorder [C-002]. Resolution: competing fits, a non-magnetic substituent at matched disorder, and the dependence of the maximum on x.

#### I-5: Effective mass and its attribution to flat topological bands (C-04, D-11)

m* = 28 m0 comes from a single-band formula with a Hall density in a multiband material whose Hall sign changes with temperature. γ is about three times the DFT value before removing electron–phonon renormalization; no analysis ties the excess to a particular flat band.

#### I-6: Correlation origin of the moments (D-12)

The DFT+U value U = 6 eV is chosen to reproduce the target moment, so the result cannot confirm that correlations create it.

#### I-7: Z2 indices incompatible with cubic symmetry (A-07)

Pm-3m requires ν1 = ν2 = ν3 because a threefold axis permutes the three momentum directions. The reported (1;011) cannot be right. The calculation should be redone and the band filling and gap stated [C-008].

#### I-8: Scope of the pressure results (E-01)

The x = 0.67 superconductivity is pressure-induced, not reentrant, and the pristine data come from earlier work [C-001]. What this paper shows is reentrance in x = 0.27 and pressure-induced superconductivity in x = 0.67. Resolution: word the claim that way, or add pristine data.

## 4. Minor and cosmetic points

- Earlier Fe-substitution work is not cited: polycrystalline FeRh16S15 showed spin-glass signatures, no superconductivity to 1.5 K and γ = 223 mJ/mol K² from a high-temperature fit [C-002], so the "not evident from previous studies" statement needs correcting (F-06).
- The logarithmic upturn is compatible with Kondo scattering, but its range is too narrow to be "clear-cut" (B-06).
- The Uemura placement leaves unconventional pairing possible, not shown; parent gap measurements disagree [C-010, C-011] (B-10).
- The competing-exchange mechanism for the glass is asserted without Curie–Weiss or neutron analysis of doped samples (D-05).
- The "insulating" window is a 10–20% resistance rise to a finite value (E-04).
- Composition values, lattice parameters and the claimed XRD shift are not tabulated (A-02, A-04); the enforced-semimetal analysis is not shown (A-08).
- Fig. 2h: m* at x = 0.48 reads about 37 m0; the paper's own inputs give about 31 (C-08).
- "x ≤ 0.67" in the Uemura statement includes a non-superconducting sample (B-09); the carrier density is a single-band value (B-04).
- ΘD trend depends on differing fit windows (C-09); MOKE shows a surface signal only (D-08); two characteristic pressures are unclear in the Hall slope (E-08).
- XRD under pressure covers only pristine material to 87 GPa, so it says nothing about the doped samples.
- Cubic symmetry does not exclude frustration (F-04); hole doping contradicts no measurement directly but the Hall trend points the other way (F-05); the factor-three γ comparison includes phonons (A-06).
- Cosmetic: the local-moment discussion cites "Fig. S17" where S18 is meant; S4e prints RH units as cm Ω T^-1; S3 names "CeCoIn6"; Fig. 3 caption letters d and f are swapped; "0.09" and "0.47" appear for 0.10 and 0.48; refs 43 and 56 have garbled author names; synthesis temperatures are blank in the supporting file.

## 6. References

Ref. 19 supports what it is cited for, and shows the ferromagnetism was already reported; its impurity test relies on XRD/EDX, a moment-per-impurity estimate, four crystals from different batches, unsuppressed Tc and Fe-doping data that are not shown. The two gap-structure papers on the parent (abstracts read) disagree on nodes. Ref. 46 was not opened itself; the LiV2O4 value is confirmed by a later paper of the same group. Other references were checked for bibliographic records only.

## 7. Methods

Sound: parent heat capacity and jumps; holder subtraction in magnetometry and MOKE at three temperatures; a dense DAC pressure series with zero resistance and I–V data. Gaps: high-temperature extrapolation for γ; normalization that hides absolute moments; no trace Fe analysis; single-band Hall analysis; no bulk probe or doped-sample XRD under pressure; symmetry-inconsistent topological indices; data only on request and no supporting file on arXiv.

## 8. What would settle the open questions

Smallest set for the Critical findings (items 1–3).

1. C/T to 0.4 K in several fields for x = 0.67 and 0.48, with a magnetic-term analysis.
2. ICP-MS Fe content and absolute saturation moment at 300 K for several batches at every x; XMCD on Rh.
3. A probe that ties spin fluctuations to pairing (NMR), and gap-structure measurements on the compositions studied.
4. Hc2 to low temperature and a magnetic screening measurement under pressure.
5. Corrected Z2 calculation; two-band Hall or quantum-oscillation masses.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: novel ferromagnetism in Rh17S15 | established in part |
| D-10: ferromagnetism is intrinsic | not established |
| D-11: γ from flat band and correlations | established in part |
| D-09: ferromagnetism tuned (weakened) by Fe | contradicted |
| D-04: spin-glass ground state | established |
| C-05: γ and masses enhanced by Fe | established in part |
| C-06: γ = 312 mJ/mol K² | contradicted |
| C-07: second only to LiV2O4 | contradicted |
| E-01: reentrant superconductivity under pressure | established in part |
| F-03: heavy-fermion features, frustration-free | established in part |
| F-02: spin-fluctuation-mediated pairing | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Rh17S15 crystallizes in a cubic structure with the space group | 1 | Supported | none | High |
| A-02 | The results show a consistent doping level with EDX and homogeneous elemental di… | 1 | Partially Supported | Minor | Medium |
| A-03 | These results indicate that the crystal structure of Rh17-xFexS15 is essentially… | 2 | Partially Supported | Major | High |
| A-04 | The diffraction peaks of Rh17-xFexS15 (x = 0.67) are marginally shifted to lower… | 1 | Unsupported | Minor | High |
| A-05 | Atom-resolved analysis reveals that Rh atoms occupying the 24m Wyckoff position … | 1 | Supported | none | Medium |
| A-06 | the experimental specific coefficient is 3 times larger than the calculated valu… | 2 | Partially Supported | Minor | Medium |
| A-07 | Our calculations reveal that the system is in a strong topological phase charact… | 2 | Contradicted | Major | High |
| A-08 | conclusively identifies Rh17S15 as an enforced semimetal wherein the Fermi-level… | 2 | Cannot Evaluate | Minor | Medium |
| B-01 | is progressively suppressed by Fe doping, decreasing from 5.3 K for (x = 0) to 1… | 1 | Supported | none | High |
| B-02 | For x = 0.67, no superconductivity is observed down to 0.4 K. | 1 | Supported | none | High |
| B-03 | for all samples exhibit a negative slope and are quasi-linear in field, indicati… | 1 | Supported | none | High |
| B-04 | whereas the carrier density ne initially increases with doping and then plateaus… | 2 | Partially Supported | Minor | High |
| B-05 | where the resistivity exhibits a nearly linear-in-T dependence at low temperatur… | 1 | Supported | none | High |
| B-06 | revealing a clear-cut logarithmic increase in resistivity with decreasing temper… | 2 | Partially Supported | Minor | Medium |
| B-07 | these mechanisms are unlikely to be the dominant origin for the present upturn b… | 2 | Unsupported | Major | Medium |
| B-08 | We therefore identify 𝑇 ∗ = 7 K as the coherence temperature for x = 0.27 sample | 3 | Unsupported | Major | Medium |
| B-09 | it is found that Rh17-xFexS15 samples with x ≤ 0.67 fall well within the unconve… | 2 | Partially Supported | Minor | High |
| B-10 | suggesting that the superconductivity in this system may be unconventional. | 3 | Partially Supported | Minor | Medium |
| B-11 | As x increases, λe-p decreases gradually, mirroring the suppression trend of Tc | 2 | Supported | none | High |
| C-01 | A characteristic jump associated with the superconducting transition at Tc is ob… | 1 | Supported | none | High |
| C-02 | The fitting yields γ = 113 mJ mol−1 K−2 for Rh17S15 | 1 | Supported | none | High |
| C-03 | For x = 0.27, a moderately high γ of 200 mJ mol−1 K−2 is obtained. | 2 | Supported | none | Medium |
| C-04 | For Rh17S15, the calculated m* reaches 28 m0 | 2 | Partially Supported | Major | High |
| C-05 | Fe doping results in a further enhancement of both the γ and electron effective … | 2 | Partially Supported | Major | High |
| C-06 | At a doping level of x = 0.67 in Rh17-xFexS15, γ reaches 312 mJ mol-1K-2 | 3 | Contradicted | Critical | High |
| C-07 | second only to the well-documented d-electron heavy-fermion material LiV2O4. | 3 | Contradicted | Critical | High |
| C-08 | The extracted values of γ and m* for Rh17-xFexS15 are summarized in Fig. 2h. | 1 | Contradicted | Minor | High |
| C-09 | ΘD remains nearly constant up to x = 0.34 and then decreases abruptly to 420 K a… | 1 | Partially Supported | Minor | Medium |
| D-01 | the ZFC and FC branches bifurcate at a finite temperature, and a peak emerges at… | 2 | Supported | none | High |
| D-02 | As the frequency increases, the peak shifts toward higher temperatures and its m… | 2 | Supported | none | Medium |
| D-03 | For x ≥ 0.27, all curves exhibit hysteresis. | 1 | Supported | none | High |
| D-04 | leading to a spin glass ground state | 2 | Supported | none | Medium |
| D-05 | induced by the competing ferromagnetic and antiferromagnetic exchange interactio… | 2 | Unsupported | Minor | Medium |
| D-07 | A clear hysteresis loop is seen for Rh17S15 at 300 K, with Hc = 75 Oe | 1 | Supported | none | High |
| D-08 | The presence of WFM is further corroborated by the magneto-optical Kerr effect (… | 2 | Partially Supported | Minor | Medium |
| D-09 | With increasing x, the room-temperature WFM gradually weakens and eventually dis… | 2 | Contradicted | Critical | High |
| D-10 | This observation also confirms that the WFM in Rh17S15 is intrinsic rather than … | 3 | Unsupported | Critical | High |
| D-11 | characterized by an enhanced Sommerfeld coefficient γ arising from the flat topo… | 2 | Partially Supported | Major | Medium |
| D-12 | This finding strongly supports the notion that the local magnetic moments in Rh1… | 2 | Unsupported | Major | High |
| D-13 | the pronounced Curie-Weiss-like increase in susceptibility with decreasing tempe… | 2 | Partially Supported | Major | High |
| E-01 | under high pressures, however, we observe the reentrant superconductivity in bot… | 2 | Partially Supported | Major | High |
| E-02 | Above 80 GPa, resistivity drops sharply and superconductivity reemerges, with Tc… | 2 | Supported | none | High |
| E-03 | a structural transition as the origin of high-pressure superconducting phase can… | 2 | Supported | none | Medium |
| E-04 | Between P1 and P2, the curves switch to insulating behavior | 2 | Partially Supported | Minor | High |
| E-05 | At higher pressures, zero-resistance superconductivity is observed, with the sup… | 2 | Supported | none | High |
| E-06 | The bulk nature of the observed superconductivity for x = 0.67 was confirmed by … | 2 | Unsupported | Major | High |
| E-07 | This value is marginally higher than the weak-coupling Pauli paramagnetic limit … | 3 | Unsupported | Major | High |
| E-08 | where two characteristic pressures P1 and P2 are clearly manifested in both para… | 2 | Partially Supported | Minor | Medium |
| F-01 | Here we report the emergence of novel ferromagnetism in the d-electron rhodium s… | 3 | Partially Supported | Major | High |
| F-02 | suggest that the superconductivity in this system is likely mediated by the intr… | 3 | Unsupported | Critical | High |
| F-03 | demonstrate the unusual magnetic states and possible heavy-fermion features in t… | 3 | Partially Supported | Major | High |
| F-04 | Rh17S15 possesses a highly symmetric cubic structure, disfavoring any geometric … | 2 | Unsupported | Minor | High |
| F-05 | Fe doping can introduce holes and push the system toward half-filling. | 2 | Unsupported | Minor | Medium |
| F-06 | What is not evident from previous studies is whether the weak ferromagnetism and… | 2 | Contradicted | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Xu et al., ref. 19 (arXiv:2502.12416) | full_text | confirmed |
| C-002 | Naren et al., arXiv:1011.4746 | full_text | confirmed |
| C-003 | Johnston et al., arXiv:cond-mat/9811411 | full_text | confirmed |
| C-004 | Friedt et al., arXiv:cond-mat/0311652 | full_text | confirmed |
| C-005 | Naren et al., arXiv:1011.4809 | full_text | confirmed |
| C-006 | Garcia et al., arXiv:0811.1127 | full_text | confirmed |
| C-007 | Tahriri et al., arXiv:2512.19818 | full_text | confirmed |
| C-008 | Fu, Kane, Mele, arXiv:cond-mat/0607699 | full_text | confirmed |
| C-009 | Werthamer, Helfand, Hohenberg, Phys. Rev. 147, 295 | metadata | unverified |
| C-010 | Kim et al., ref. 17 (arXiv:2306.00261) | abstract | confirmed |
| C-011 | Nie et al., ref. 45 (arXiv:2405.08633) | abstract | confirmed |
| C-012 | Kondo et al., ref. 46 | metadata | unverified |
| C-013 | Kisan et al., ref. 63 | metadata | unverified |
| C-014 | Uemura et al., ref. 49 | metadata | unverified |
| C-015 | Vergniory et al., ref. 29 | metadata | unverified |
| C-016 | Crispino et al., ref. 64 | metadata | unverified |

## Appendix C: Limits of this review

- The supporting file is from the published version; it may differ from what accompanied arXiv v1. The publisher page was not reachable.
- "Full text" for sources means the text was retrieved and the relevant passages read, not every page.
- Values read from figures have the reading uncertainty of the plots; no raw data were available.
- Ref. 46 and most other references were not opened; C-010 and C-011 were read as abstracts only. Remarks on refs 29, 49, 63 and 64 rest on bibliographic records. The WHH formula (C-009) was applied from memory.
- The Fe-ppm, per-atom γ, m* and Hc2-slope numbers are the reviewer's calculations.
- No experiment or calculation was repeated.
