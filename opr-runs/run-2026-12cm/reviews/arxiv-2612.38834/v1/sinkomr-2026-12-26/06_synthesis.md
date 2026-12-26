# Review of "Signature of coexistent fast and slow spin dynamics in a mixed 4f/5d iridate double perovskite PrSrMgIrO6"

| | |
|---|---|
| Paper | arXiv:2612.38834v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports susceptibility, specific heat and µSR on polycrystalline PrSrMgIrO6 and proposes a gapless quantum spin liquid. The data establish that there is no detected static order or freezing down to about 0.05 K and that the muon relaxation stays dynamic. They do not establish a spin liquid, gapless spinons or a Dirac state. The main reason is that ordinary explanations for a Pr3+ compound are not addressed: crystal-field singlet levels and Pr/Sr mixing on the A site, both of which appear in the authors' own earlier study of this compound [C-001]. In addition, the two specific-heat panels disagree at high field, and the muon time-field collapse is not visible in the plotted data.

**In plain language.** The material's tiny magnets do not freeze, even very close to absolute zero. That is interesting, but several ordinary effects can do the same. The measurements shown cannot tell these apart from the exotic "quantum spin liquid" the paper proposes.

## 2. What the paper establishes

- No static order or freezing down to about 0.05 K, from four probes (E-01, B-01, B-04, C-01, D-01). This extends the earlier 2 K limit [C-001] by more than a decade in temperature.
- Muon relaxation that remains at 5 kOe at 0.1 K, so the internal fields fluctuate (D-09).
- Relaxation rates that level off below about 5 K (D-04).
- A broad, nearly field-independent specific-heat maximum (C-02), no visible ferromagnetic component (B-09) and EDX stoichiometry consistent with 1:1:1:1 (A-02).

The zero-field and longitudinal-field µSR series down to 50 mK is a sound basis for the statement of dynamic, unordered magnetism.

## 3. Main problems

### 3.1 Critical

#### I-1: The specific-heat fits do not identify spinons, gapless or Dirac (C-05, C-06, C-04)

The T-linear and T² terms come from fits in a Pr3+ compound below a crystal-field-scale maximum, with no lattice analogue and no parameters quoted. With both γT and DT(−log T) in the low-T form, γ depends on the temperature unit inside the logarithm. A T² law from Dirac points belongs to two dimensions [C-007]; on a three-dimensional lattice point nodes give T³. A spinon Fermi surface (γT) and a Dirac state are different proposals. Figs. 2(a) and 2(b) also disagree: at 90 kOe, about 0.60 J/mol K at 3.7 K in (b) against about 0.37 near 4 K in the inset of (a). Resolution: consistent data, a La analogue, nuclear and crystal-field terms separated, and a direct probe of excitations.

![Specific heat panels](figures/fig2_specific_heat.png)

*The 90 kOe points in (b) near 3.7 K sit well above all curves in the upper inset of (a) near 4 K. From Fig. 2 of Bandyopadhyay et al., arXiv:2612.38834v1; CC BY-NC-SA 4.0; downsampled.*

#### I-2: A spin liquid and its mechanism are not separated from ordinary explanations (E-05, E-03, E-04, A-01)

Absence of order and persistent relaxation are consistent with a spin liquid and also with a weak Ir5+ moment beside singlet-ground-state Pr3+, or with disorder. The earlier study of this compound puts Pr and Sr on one A position and states that Pr3+ only adds paramagnetic moment [C-001]; the paper says no site disorder is detected and discusses only Mg/Ir. A Pr compound once proposed as a spin liquid has been reread as a Van Vleck paramagnet [C-005]. The claim that frustration plus Pr dilution prevent order is asserted; Sr also changes Ir from 4+ to 5+. The earlier study suggests geometric frustration, "possibly", and finds similar Ir triangles in all three compositions, including x = 0, which orders [C-001]. The x = 0 and 0.5 compounds do order both sublattices [C-002], so an induced Pr moment is possible and needs to be measured rather than assumed either way. Resolution: Ir-only and Pr-only references, crystal-field spectroscopy, A-site occupancies.

### 3.2 Major

#### I-3: The strength of the exchange and the frustration index rest on a crystal-field-affected Weiss temperature (B-03, B-07)

ΘW ≈ −45 K comes from 200-300 K, while the paper attributes the deviation below 200 K to the crystal field. A Pr3+-only compound gives −44 K from a comparable fit and −8.9 K at low temperature [C-006]. An antiferromagnetic sign is reasonable, given also the ordering of the sister compounds (p.2), but "strong" exchange and f ≈ 900 do not follow. Resolution: subtract a measured or modelled Pr contribution.

#### I-4: Time-field scaling is not shown (D-11, D-12)

Where Fig. 4 curves overlap they differ by about 2 units of asymmetry, 15-20% of the value (25 to 500 Oe at abscissa 0.5 to 0.9); agreement at small abscissa follows from the common starting value. The range is 3.2 decades, not 4. Scaling with exponent 0.5 needs λ to fall by 2.45 between 25 and 150 Oe, and Fig. 3(e) has it nearly constant. The paper's Redfield fits also assume one timescale per component.

![Scaling plot](figures/fig4_scaling.png)

*The 25, 50, 75 and 150 Oe curves separate on the right. From Fig. 4 of Bandyopadhyay et al., arXiv:2612.38834v1; CC BY-NC-SA 4.0; cropped and downsampled.*

#### I-5: Two relaxation components are not two identified sublattices (D-02, D-03, D-05, D-08)

The paper's own fits give nearly the same fluctuation frequency for both (34 and 31 MHz), so "fast and slow" describes muon relaxation rates rather than the spin dynamics. A1/(A1+A2) goes from about 0.82 to 0.34 on cooling and from 0.37 to 0.6 between 50 and 150 Oe, which fixed sublattice fractions cannot do. β near 2.5 at high temperature is compressed relaxation and does not indicate inhomogeneity. Resolution: global fits with alternative models and a reference compound with one magnetic ion.

#### I-6: "Strong quantum" fluctuations go beyond persistent dynamics (E-02)

The rate plateau and LF data show dynamics; nothing tests a quantum origin against disorder or nuclear contributions [C-005].

#### I-7: Specific-heat arguments for frustration and criticality (C-03, C-08)

The 25 K maximum is what a Pr3+ crystal field gives. Above 1 K, zero-field Cm/T is flat or rising, so the claimed negative logarithm is only one unquantified term of a four-term fit and does not show quantum criticality.

#### I-8: Arguments against impurities and random singlets (B-10, E-06)

The χ and M exponents (0.185 and 0.13) do not exclude disorder-induced moments [C-003]. The missing data collapse that is said to reject a random-singlet state is shown only in the unsupplied supplement.

## 4. Minor and cosmetic points

- B-06: the ac χ is in arbitrary units and varies far less than DC χ; its saturation is not evidence of low-energy excitations. C-07: unreleased entropy is expected from Pr3+ crystal-field levels. Neither conclusion depends on these, given the LF-µSR.
- A-03: Ir5+/Pr3+ spectra are in the supplement. A-04: the earlier study calls the triangles isosceles [C-001]. A-05: a smaller branching ratio does not fix the SOC strength [C-008].
- B-02: −45 K in text, −46 K in Fig. 1(a); window dependent. B-05: a visible frequency offset, no peak shift. B-08: power laws over under half a decade.
- D-06: β ≈ 1 alone does not exclude freezing. D-07: the inset shows about 0.35, not 0.4. D-10: the standard Redfield expression gives about 24 and 67 Oe, not 36 and 100 Oe; without its factor 2 the quoted values are roughly recovered, and the formula used is in the supplement. D-13: data not supplied.
- E-07: speculative. E-08: the cited preprint gives about 6 K, not 7.5 K, for x = 0.5 [C-002].
- The text does not say that χ(T) of this compound, with no order to 2 K, was published before [C-001].
- Lowest specific-heat temperature is given as 100 mK, 125 mK and 0.15 K. Fig. 4 text writes µ0Ht^γ where the plot uses t/(µ0H)^0.5. Ref. [10] has HTML markup in its title.

## 6. References

The deep-dives support the paper's use of [C-001], [C-003], [C-006] and [C-008]; [C-002] supports the ordering but not the 7.5 K value; [C-004] and [C-007] support narrower statements (the T² law is a 2D result). [C-005] is not cited by the paper and offers an alternative it should address. Other references were checked only as records or not at all.

## 7. Methods

Sound: ZF and LF µSR to 50 mK; multi-field specific heat; several independent probes of ordering. Gaps: no A-site occupancy statement, uncalibrated ac data, no lattice or non-4f reference, inconsistent specific-heat panels, fit parameters and formulae absent from the main text, supplement not supplied.

## 8. What would settle the open questions

Smallest set for the Critical findings:

1. LaSrMgIrO6 (same lattice, no 4f) for susceptibility, specific heat and µSR.
2. Inelastic neutron scattering for Pr crystal-field levels and any low-energy continuum.
3. A-site and B-site occupancies; reconciled Fig. 2 data with fit parameters.

Further: muon-site analysis and global µSR fits; a quantitative collapse test; calibrated ac χ.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: single phase, no disorder | established in part |
| B-03: strong AFM exchange | established in part |
| C-05: gapless spinons | not established |
| C-06: Dirac QSL from T² | not established |
| D-01: no static order (ZF) | established |
| D-02: fast and slow dynamics | established in part |
| E-01: no static order | established |
| E-02: strong quantum fluctuations | established in part |
| E-03: frustration and dilution cause | not established |
| E-04: spin-liquid-like state | established in part |
| E-05: gapless QSL | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | single phase, no disorder | 2 | Partially Supported | Major | Medium |
| A-02 | EDX stoichiometry | 1 | Supported |  | High |
| A-03 | Pr3+ and Ir5+ | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | near-equilateral Ir triangles | 1 | Partially Supported | Minor | Medium |
| A-05 | moderate Ir SOC | 2 | Partially Supported | Minor | Medium |
| B-01 | no ZFC/FC splitting | 1 | Supported |  | High |
| B-02 | µeff and ΘW | 1 | Partially Supported | Minor | High |
| B-03 | strong AFM exchange | 2 | Partially Supported | Major | Medium |
| B-04 | no ac cusp | 1 | Supported |  | High |
| B-05 | no frequency dispersion | 1 | Partially Supported | Minor | High |
| B-06 | saturation shows fluctuations | 2 | Unsupported | Minor | Medium |
| B-07 | frustration index 900 | 2 | Unsupported | Major | Medium |
| B-08 | power-law χ(T) | 2 | Partially Supported | Minor | High |
| B-09 | no ferromagnetic part | 1 | Supported |  | High |
| B-10 | power laws exclude impurities | 2 | Unsupported | Major | Medium |
| C-01 | no Cm anomaly | 1 | Supported |  | High |
| C-02 | broad maximum | 1 | Supported |  | High |
| C-03 | maximum shows frustration | 2 | Unsupported | Major | High |
| C-04 | γT+αT² 2-10 K | 2 | Partially Supported | Major | Medium |
| C-05 | gapless spinons | 3 | Unsupported | Critical | High |
| C-06 | Dirac QSL from T² | 3 | Unsupported | Critical | High |
| C-07 | entropy shows fluctuations | 2 | Unsupported | Minor | High |
| C-08 | −log T, quantum criticality | 3 | Unsupported | Major | Medium |
| D-01 | no static order (ZF) | 2 | Supported |  | High |
| D-02 | fast and slow dynamics | 2 | Partially Supported | Major | Medium |
| D-03 | Ir slow, Pr fast | 2 | Unsupported | Major | High |
| D-04 | plateau rates | 2 | Supported |  | High |
| D-05 | sublattice quantum fluctuations | 3 | Partially Supported | Major | Medium |
| D-06 | β≈1 excludes freezing | 2 | Partially Supported | Minor | Medium |
| D-07 | fraction 0.4 (0.6) | 1 | Partially Supported | Minor | High |
| D-08 | inhomogeneous crossover phase | 3 | Unsupported | Major | Medium |
| D-09 | dynamic moments (LF) | 2 | Supported |  | High |
| D-10 | Redfield Hloc, ν | 2 | Partially Supported | Minor | Medium |
| D-11 | time-field collapse | 2 | Contradicted | Major | Medium |
| D-12 | cooperative broad timescales | 2 | Unsupported | Major | High |
| D-13 | 1 and 10 K LF | 2 | Cannot Evaluate | Minor | High |
| E-01 | no static order | 2 | Supported |  | High |
| E-02 | strong quantum fluctuations | 2 | Partially Supported | Major | Medium |
| E-03 | frustration and dilution cause | 3 | Unsupported | Critical | Medium |
| E-04 | spin-liquid-like state | 3 | Partially Supported | Major | Medium |
| E-05 | gapless QSL | 3 | Unsupported | Critical | High |
| E-06 | collapse absence rejects random singlet | 3 | Cannot Evaluate | Major | Medium |
| E-07 | exchange-induced Pr dynamics | 2 | Unsupported | Minor | Medium |
| E-08 | TN of x=0, 0.5 | 1 | Contradicted | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | A. Bandyopadhyay (doi:10.1103/PhysRevB.100.064416) | full_text | corrected |
| C-002 | A. Bandyopadhyay (arXiv:2603.21604) | full_text | confirmed |
| C-003 | I. Kimchi (doi:10.1038/s41467-018-06800-2) | full_text | confirmed |
| C-004 | Y. Li et al. (doi:10.1103/PhysRevLett.117.097201) | full_text | confirmed |
| C-005 | A. Zorko (arXiv:0912.4648) | full_text | corrected |
| C-006 | H. Bu et al. (doi:10.1103/PhysRevB.106.134428) | full_text | confirmed |
| C-007 | R. Bag et al. (doi:10.1103/PhysRevLett.133.266703) | full_text | confirmed |
| C-008 | J. P. Clancy et al. (doi:10.1103/PhysRevB.86.195131) | full_text | confirmed |

## Appendix C: Limits of this review

- The supplementary material was not supplied and there are no ancillary files. A-03, D-13 and E-06 cannot be evaluated; Fig. S3, S5 and the Redfield formula were not seen.
- Published versions of the cited works were not opened; arXiv copies were read.
- Values read from plots carry about ±5% uncertainty.
- Most paper references were not opened.
- Data are not available, so no fit was repeated.
