# Review of "Coexistence of long- and short-range orders in the spin-5/2 triangular-lattice antiferromagnet Ba3MnTa2O9"

| | |
|---|---|
| Paper | arXiv:2612.29931, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports neutron powder diffraction, muon spin spectroscopy (muSR), magnetization and heat capacity on one batch of Ba3MnTa2O9. It establishes that the batch has substantial Mn/Ta site disorder, that antiferromagnetic Bragg reflections with k = (1/3,1/3,1/2) appear near 3 K, and that they sit on a broad short-range maximum. It does not establish that the large muon relaxation rate measures spin fluctuations: the only longitudinal-field test shown was made at 8 K, above the ordering temperature, and the ordered-state spectra can also come from static, broadly spread fields. That is the most important problem. The detailed 120-degree structure on both sites and the link between disorder and ordering are also weaker than stated. No finding is rated Critical.

**In plain language.** The material has its magnetic atoms partly swapped with non-magnetic ones. Neutrons show that some magnetism orders below about 3 degrees above absolute zero while some stays short-ranged. The paper also says the magnetic spins keep fluctuating unusually strongly, but its measurements cannot yet tell fluctuating magnetism apart from frozen, disordered magnetism.

## 2. What the paper establishes

- The crystal structure and a large Mn/Ta mixing (A-01, A-02), measured with a probe well suited to it.
- Antiferromagnetic order with k = (1/3,1/3,1/2), antiparallel along c (C-01, C-02); the indexing was recomputed and agrees.
- Short-range correlations that persist with the Bragg order (C-06).
- ZF-muSR spectra without oscillations at any temperature, and a fast rate that saturates near 40-50 us^-1 below 1.5 K (D-01, D-02, D-04).
- An empirical low-temperature heat capacity close to T^2 (B-08), and a site occupancy above the triangular percolation threshold (E-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Spin fluctuations in the ordered state are not separated from static disorder (D-06, D-07, D-08, E-01, E-02)

The fast rate lambda_f (48 us^-1 at 0.3 K) is read as persistent fluctuations, larger than in other frustrated magnets. A static spread of internal fields with half width about 56 mT (48/851.6 T) would give the same fast decay and no oscillation, and moments of about 1 muB produce fields of that order. The paper also quotes a 66 percent static volume fraction. In the authors' favour, A_f about 3 A_s exceeds the 2:1 of a fully static powder (and 66 percent static volume would give only about 0.44 of the signal as static fast decay), and no Kubo-Toyabe dip is visible. But the temperature of the 66 percent is not stated, a spread of widths can remove the dip, and no static fit is shown. The standard discriminator is a longitudinal field [C-005]; the 0.8 T spectrum shown is at 8 K, where lambda_f is about 1 us^-1. What survives is some dynamics down to 0.3 K (lambda_s about 0.6 us^-1) and a large field spread of unresolved origin. The "largest value among the known frustrated systems" rests on ten tabulated compounds (BMTO included) with different spin sizes. Disorder remains a reasonable cause of the missing oscillations. A longitudinal-field scan at 0.3 K would decide this.

#### I-2: The 120-degree structure on both sites is not uniquely determined (C-03, C-04)

Four magnetic reflections are fitted, on a diffuse background fixed beforehand, with RF = 20.6. The preferred model 4 forces equal moments on Mn1 and Mn2. Only its R factor is shown, although model 5 (independent moments) includes model 4 as a special case and so should not fit worse. The models may well be ranked by an R factor other than the refined quantity, or the supplement may resolve this; it was not available. The propagation vector and stacking stand. R factors and moments for all five models would close it.

#### I-3: The role of disorder is inferred without varying it (E-05, E-06)

One batch is compared with other laboratories' samples studied by other probes. The sample reported as not ordering [C-001] used XRD, not neutrons, and its heat capacity, entropy and high-field magnetization look much like those here. The paper also cites a sample with 77 percent occupancy that orders near 2.6 K [55], which would support a trend; that source could not be opened (unverified, C-006). So the data do not show that more mixing induces order, or that mixing determines the family's magnetism. Batches with measured, different mixing studied with the same probes would.

## 4. Minor and cosmetic points

- A-05: "quasi-two-dimensional triangular sublattice" needs a caveat. The paper's occupancies put 37 percent of the Mn (0.34 of 0.92 per formula unit) on the 2d site, 4.12 A from Mn1, closer than the 5.82 A in-plane spacing; Sec. IV itself notes this interlayer Mn-O-Mn path.
- A-03: Table I gives 42 and 17 percent (text: 40 and 15) and 0.92 Mn per formula unit, while mu_eff = 6.2 muB implies about 1.10 Mn2+.
- B-03: the effective moment exceeds the spin-only value by 5 percent, or 9 percent per refined Mn.
- B-04: J uses six neighbours despite 42 percent dilution of the layer.
- B-01, B-02, B-05: rounded maxima in chi and Cm are read as a sharp transition; M(H) and lack of spontaneous magnetization do not show antiferromagnetism. The NPD data carry the order.
- B-07: no 5-6 K anomaly is visible in Fig. 2(a).
- A-04, B-06, C-07, D-09, E-03: could not be evaluated (reference or supplement not available).
- C-05: state whether 0.715 muB is per Mn ion or per site, with an uncertainty.
- D-03, D-05: the rates have no clear feature at 3 K; "almost two orders of magnitude" holds at best below about 1.5 K (ratios about 60-95). T_N appears as 2.5 K, about 3 K and (Fig. 4 arrow) 3.3 K.
- D-10: Table III lists Na2IrO3 with f infinite, but it orders at about 15 K with f about 8 [C-002, C-003]; Ba2La2NiW2O12 is a ferromagnet with theta/Tc about 1.2 in the preprint of the cited work [C-004].
- E-07 (cosmetic): atom labels in Fig. 5 reuse the site names Mn1 and Mn2.

## 6. References

Refs. [54], [12], [87] and [90] were read as arXiv versions. [54] supports what it is cited for. [12] and [87] contradict the Table III entry for Na2IrO3; [90] does not support its Table III entry. [55] could not be opened, so its ordering temperature, occupancy and exchange values are unverified. The other references were not opened.

## 7. Methods

Neutrons are a good choice for Mn/Ta mixing, the muSR temperature coverage is wide, and two phonon subtractions are disclosed. The gaps are: no low-temperature longitudinal-field test; model comparison not shown; no composition analysis; a single batch for a claim about a variable; no data statement; supplement not supplied.

## 8. What would settle the open questions

The first three resolve the Major findings.

1. Longitudinal-field muSR at base temperature, 0.05-1 T.
2. A table of chi^2, RF and moments for magnetic models 1-5.
3. Neutron and muSR data on batches with different, measured mixing.
4. ICP composition of the batch.
5. Inelastic neutron scattering for the exchange constants.
6. Correction of Table III.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: sizable Mn/Ta mixing | established |
| C-01: antiferromagnetic order below about 3 K | established |
| C-02: k = (1/3,1/3,1/2) | established |
| C-03: 120-degree order on both sites | established in part |
| C-06: long- and short-range coexistence | established |
| D-01: no coherent oscillation | established |
| D-06: persistent fluctuations larger than most | established in part |
| E-01: disorder might account for both effects | established in part |
| E-06: crucial role of mixing in the family | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Space group and lattice | 1 | Supported | none | High |
| A-02 | Anti-site mixing present | 2 | Supported | none | Medium |
| A-03 | Occupancies and stoichiometry | 2 | Partially Supported | Minor | High |
| A-04 | Occupancy in earlier samples | 1 | Cannot Evaluate | Minor | Medium |
| A-05 | Quasi-2D triangular sublattice | 2 | Partially Supported | Minor | Medium |
| B-01 | Transition in susceptibility | 1 | Partially Supported | Minor | High |
| B-02 | AFM from magnetization | 1 | Unsupported | Minor | High |
| B-03 | Effective moment | 1 | Partially Supported | Minor | High |
| B-04 | Exchange coupling | 1 | Partially Supported | Minor | High |
| B-05 | Heat-capacity peak | 2 | Unsupported | Minor | High |
| B-06 | Magnetic entropy | 1 | Cannot Evaluate | Minor | High |
| B-07 | 5-6 K anomaly | 1 | Unsupported | Minor | Medium |
| B-08 | Power-law exponent | 1 | Supported | none | Medium |
| C-01 | Long-range AFM order | 2 | Supported | none | High |
| C-02 | Propagation vector | 1 | Supported | none | High |
| C-03 | 120-degree order on both sites | 2 | Partially Supported | Major | Medium |
| C-04 | Model selection | 2 | Cannot Evaluate | Major | Medium |
| C-05 | Reduced ordered moment | 2 | Partially Supported | Minor | Medium |
| C-06 | Coexisting long and short range | 2 | Supported | none | Medium |
| C-07 | Reverse Monte Carlo | 1 | Cannot Evaluate | Minor | High |
| D-01 | No oscillation | 1 | Supported | none | High |
| D-02 | Field not too large | 1 | Supported | none | Medium |
| D-03 | Onset and upturn of rates | 1 | Partially Supported | Minor | Medium |
| D-04 | Low-temperature plateau | 1 | Supported | none | High |
| D-05 | Ratio of rates | 1 | Contradicted | Minor | High |
| D-06 | Persistent spin fluctuations | 3 | Partially Supported | Major | Medium |
| D-07 | Largest rate | 3 | Unsupported | Major | Medium |
| D-08 | LF robustness | 2 | Partially Supported | Major | High |
| D-09 | Static volume fraction | 2 | Cannot Evaluate | Minor | High |
| D-10 | Frustration ratio comparison | 1 | Contradicted | Minor | High |
| E-01 | Disorder as explanation | 2 | Partially Supported | Major | Medium |
| E-02 | Cause of the plateau | 2 | Unsupported | Major | Medium |
| E-03 | Monte Carlo ground state | 1 | Cannot Evaluate | Minor | Medium |
| E-04 | Percolation | 1 | Supported | none | High |
| E-05 | Mixing induces order | 3 | Unsupported | Major | Medium |
| E-06 | Crucial role of anti-site mixing | 2 | Partially Supported | Major | Medium |
| E-07 | Exchange pathways | 1 | Partially Supported | Cosmetic | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Mondal et al. 2025 (arXiv:2510.14370) | full_text | confirmed |
| C-002 | Singh et al. 2012 (read as arXiv:1106.0429) | full_text | confirmed |
| C-003 | Choi et al. 2012 (read as arXiv:1202.1268) | full_text | confirmed |
| C-004 | Yu et al. 2023 (read as arXiv:2307.04116) | full_text | confirmed |
| C-005 | Blundell 1999 (read as arXiv:cond-mat/0207699) | full_text | confirmed |
| C-006 | Patra et al. 2026 | none | unverified |

## Appendix C: Limits of this review

- The supplement (Figs. S1-S12, Tables S1-S2) was not supplied; the arXiv listing has no ancillary files and the reference gives a placeholder URL.
- Ref. [55] was not reached (publisher HTTP 403; no open copy found).
- Refs. [12], [54], [87], [90] were read only as preprints.
- Most other references, including most Table III entries, were not checked.
- No raw data were available. Values read from plots carry the reading uncertainties given in the extraction.
- The dipole-field, static-width and powder-equivalence arguments are the review's own order-of-magnitude reasoning.
