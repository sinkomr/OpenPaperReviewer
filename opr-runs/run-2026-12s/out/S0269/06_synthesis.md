# Review of "Lattice-Strain-Induced Magnetoresistance from Decohering Quantum Geometry"

| | |
|---|---|
| Paper | arXiv:2612.10253v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports an out-of-plane magnetoresistance term in epitaxial Fe85Mn15 and Fe50Co50 films on MgO, attributes it to lattice strain coupling to the magnetization, and explains it by decoherence of a strain-generated Rashba coupling. The data showing the term are clear, and its size falls with thickness together with the plotted strain. The attribution is not established: strain was varied only through thickness, the same angular form is already described as an interface effect, and the printed equations do not produce it. The most serious problem is the quantitative test offered for the mechanism: the ratios ρε/ρD it uses are 11 and 39 times larger than the paper's own numbers give at the thickness used.

**In plain language.** The films resist current slightly differently when magnetized perpendicular to the surface, and this difference shrinks in thicker films. The experiment cannot tell whether strain or simply the nearness of the surfaces causes it. The numerical check of the proposed theory uses input values that do not match the measurements.

## 2. What the paper establishes

- Oriented epitaxial Fe85Mn15 films on MgO(001), with an out-of-plane lattice parameter that changes between 5 and 10 nm (A-01).
- A 10 nm film whose out-of-plane angle scans depart from the cubic-crystal form by 0.057 µΩ·cm, far above the scatter, equally in two Hall bars (B-01, B-02). The in-plane fit is consistent with both current directions, and the three rotation planes close on each other, which is a sound internal check on the data. The residual has the symmetry the paper states, ρ(β) = ρ(γ) with no in-plane part (B-03), although that follows from the closure and the in-plane fit.
- In both alloys the extra term and the plotted strain fall together with thickness (C-01). The two alloys have opposite signs.

## 3. Main problems

### 3.1 Critical

#### I-1: The quantitative test of the mechanism uses wrong ratios (E-03, E-04)

Page 5 uses ρε/ρD = +1.0×10⁻³ and −3.0×10⁻³. At 10 nm, the thickness implied by the quoted σdia, Fig. 3 and the quoted ρD give 0.0567/640 = 8.9×10⁻⁵ and −0.031/400 = −7.8×10⁻⁵. The quoted σoff of +0.1 and −0.4 e²/h follow from the wrong ratios; with the correct ones they are about 0.007 and 0.01 e²/h. Eq. (11) also has the wrong sign, since ρ ≈ 1/σ. The agreement with the calculation in Fig. S8, not supplied, therefore does not support the mechanism. Resolving it needs the measured film resistivity, a corrected recalculation and the model parameters.

#### I-2: A strain-generated Rashba mechanism is not shown (E-01, E-02, E-05)

Rashba-type coupling requires broken inversion symmetry [C-004]. A uniform tetragonal compression of a bcc crystal keeps inversion, so it generates none; interfaces or a strain gradient could, but the paper discusses neither. No Hamiltonian or coupling strength is given in the paper, the derivation is in a supplement that was not supplied (E-02, Cannot Evaluate), and the cited preprints assume a Rashba gas [C-006]. Whether the model gives both signs for these alloys is not shown (E-05).

#### I-3: Strain is not separated from thickness (C-03, F-02)

Strain was changed only by changing thickness. A law ρε = a + b/t fits the Fe85Mn15 series with R² = 0.93 (strain: 0.98) and the Fe50Co50 series with 0.98 (strain: 0.96), from values read off Fig. 3. Film resistivity against thickness is not reported. Interface terms of this kind are established [C-003, C-001]. Strain at fixed thickness and interfaces would decide it.

#### I-4: The claim of a new strain-induced effect is not established (F-01)

A resistivity term quadratic in the magnetization component along the film normal is reported in single-layer magnetic films and assigned to the interface [C-001], follows from a two-vector theory [C-002], and was reported in Pt/Co/Pt in 2011 [C-003]. What could be new is a strain origin, which I-3 leaves open. No systematic novelty search was made.

### 3.2 Major

#### I-5: The symmetry argument does not single out strain (D-01, D-02)

The equality ρxx(β) = ρxx(γ) of the residual and its absence in plane follow from two things: the three rotation planes share the same three states, and the cubic parameters are fitted in plane (B-03). The independent observation is that ρ(M∥z) departs from the cubic value. Eq. (6) as printed contains mz only to first power, so it gives a cos β term, not the cos 2β of Eqs. (8)–(9). An mz² term can be obtained by expanding the coefficients, as the parent theory does [C-005], a step that may be in Note S6 (not supplied). Its coefficient is then fitted, and any axis along z, including the interface normal, gives the same curves.

#### I-6: Alternatives are not excluded (B-05, B-06, B-07)

The size-effect argument relies on the sign of ρε, which holds for Fe85Mn15 only; Fe50Co50 has the size-effect sign. The field-independence data that would exclude ordinary magnetoresistance are in Note S2 (not supplied). The statement that no established mechanism explains the symmetry conflicts with published interface and two-vector results [C-001, C-002].

#### I-7: The absolute strain values are not secured (A-02)

In Fig. 4b the MgO(002) peak sits near 43.3°, against 42.9° expected for Cu Kα (wavelength assumed). Applying the same shift to the film peaks would lower the 10–40 nm strains from about 1.0–1.2 % to 0.1–0.6 %, and ρε would no longer be proportional to ε. The bulk value cites a calculation whose abstract does not list this composition [C-010].

## 4. Minor and cosmetic points

- C-04: "opposite strain states" contradicts Fig. 3, which plots positive, relaxing strain for both alloys; the sentence should be removed or supported.
- D-03: the planar Hall fits involve no strain term, so they check the cubic form and do not validate the strain extension; the 1.15 scaling factor is not derived.
- B-04: the AMR and spin-MR conditions on Δρ1, Δρ2 are swapped on p. 3.
- C-02: "vanishes" above 26.8 nm rests on one point, without uncertainty.
- No temperature is given for Fig. 2 or Fig. 3; no uncertainties, device counts or data statement.
- Fig. 1b prints "ρxx(γ)" without "= 0".

## 6. References

[24] discusses the symmetries it is cited for but disputes their spin-current origin and reports the mz² term the paper presents as unexplained. [25] gives the two-vector form, with the interface normal as second vector. [22] supports the cubic forms, and its coefficient expansion is omitted here. [35]–[38] are theory preprints on decoherence; they do not treat strained ferromagnetic films. [32] was read only as an abstract.

## 7. Methods

Angle-dependent transport is clean and internally consistent. Strain determination lacks peak referencing and stated constants. The design varies only thickness. The tensor derivation as printed is incomplete. The transport estimate has untraceable inputs. Uncertainties, replication and data availability are not stated.

## 8. What would settle the open questions

Smallest set for the Critical findings:

1. Films of one thickness on buffers or piezoelectric substrates giving different strain, with identical interfaces.
2. Measured ρ(t) and a corrected recalculation of σoff with stated model parameters and the sign fixed.
3. The inversion-breaking term derived from the measured structure, with a signature distinct from interface scattering.

Then: reciprocal-space maps referenced to MgO; Notes S2, S6 and S7; a capping-layer series.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: ρ(β)=ρ(γ), ρ(α)=0 symmetry | established (as a description; not independent evidence for strain) |
| C-01: MR evolves with thickness-dependent strain | established |
| C-03: strain is the controlling parameter | not established |
| D-01: m–ε coupling gives the cos2 term | established in part |
| D-02: angular dependence determined by the coupling | established in part |
| E-01: decoherence of strain-generated Rashba coupling | not established |
| E-04: quantitative agreement supports the mechanism | contradicted |
| F-01: previously unexplored strain-induced MR | not established |
| F-02: strain as a degree of freedom for MR | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Single-crystal epitaxial films | 1 | Supported | none | High |
| A-02 | Out-of-plane strain values | 2 | Partially Supported | Major | Medium |
| B-01 | In-plane fit parameters | 1 | Supported | none | High |
| B-02 | Out-of-plane departure from cubic form | 1 | Supported | none | High |
| B-03 | Residual symmetry | 2 | Supported | none | High |
| B-04 | AMR and spin-MR conditions | 1 | Contradicted | Minor | High |
| B-05 | Size effect excluded by sign | 2 | Partially Supported | Major | Medium |
| B-06 | Field independence | 2 | Cannot Evaluate | Major | High |
| B-07 | No established mechanism | 3 | Contradicted | Major | Medium |
| C-01 | MR evolves with strain | 2 | Supported | none | High |
| C-02 | ρε vanishes on relaxation | 2 | Partially Supported | Minor | Medium |
| C-03 | Strain is the key parameter | 3 | Unsupported | Critical | High |
| C-04 | Opposite strain states | 2 | Contradicted | Minor | High |
| D-01 | m–ε coupling gives cos2 term | 2 | Partially Supported | Major | Medium |
| D-02 | Angular dependence set by coupling | 3 | Partially Supported | Major | High |
| D-03 | PHE validates extension | 2 | Unsupported | Minor | High |
| E-01 | Rashba decoherence mechanism | 3 | Unsupported | Critical | Medium |
| E-02 | Only out-of-plane exchange acts | 2 | Cannot Evaluate | Major | Medium |
| E-03 | Ratios ρε/ρD | 2 | Contradicted | Critical | High |
| E-04 | Quantitative agreement | 3 | Contradicted | Critical | High |
| E-05 | Sign from σoff | 2 | Partially Supported | Major | Medium |
| F-01 | Previously unexplored strain-induced MR | 3 | Unsupported | Critical | Medium |
| F-02 | Strain as degree of freedom | 3 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhu, Liu, Wang, arXiv:2410.23543 | full_text | confirmed |
| C-002 | Wang, Wang, Wang, Sci. Rep. 13, 309 | full_text | confirmed |
| C-003 | Kobs et al., PRL 106, 217207 | abstract | confirmed |
| C-004 | Manchon et al., arXiv:1507.02408 | full_text | confirmed |
| C-005 | Miao et al., arXiv:2312.00340 | full_text | confirmed |
| C-006 | Zhang et al., arXiv:2604.17672 | full_text | confirmed |
| C-007 | Zhang et al., arXiv:2604.26698 | abstract | confirmed |
| C-008 | Zhang et al., arXiv:2603.29690 | abstract | confirmed |
| C-009 | Zhang et al., arXiv:2604.27946 | abstract | confirmed |
| C-010 | Jing, Cao, Zhang, PRB 68, 224407 | abstract | confirmed |
| C-011 | Zou et al., PRB 93, 075309 | abstract | confirmed |
| C-012 | Chen, Marsocci, J. Appl. Phys. 43, 1554 | abstract | confirmed |

## Appendix C: Limits of this review

- Supplemental Notes S1–S7 and Fig. S8 were not supplied and are not among the arXiv files.
- Values from Figs. 2–4 were read from the figures; uncertainties are reading uncertainties.
- Of the paper's references, records were looked up where a DOI or arXiv identifier exists; several lookups failed on rate limits, and most background references were not opened.
- No systematic search for earlier strain-related magnetoresistance work was made.
- Citation verification: all. Every outside source the review relies on was opened in this run; several were read only as abstracts (Appendix B). The paper's other references were not checked beyond, at most, their records, and no finding rests on them.
