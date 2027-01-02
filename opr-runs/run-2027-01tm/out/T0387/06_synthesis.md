# Review of "Conventional superconductivity in single-crystalline BiPt"

| | |
|---|---|
| Paper | arXiv:2511.15944v2 (journal reference Phys. Rev. B 113, 094522; published version not opened) |
| Notices on the paper | none found on the arXiv listing or the Crossref record; publisher page not opened |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that BiPt is a 1.2 K, weakly type-II, dirty-limit, conventional s-wave superconductor that keeps time-reversal symmetry. Those central statements hold: magnetization, resistivity, heat capacity and µSR agree on superconductivity and a full gap. Several derived numbers do not hold together. The lower critical field, and so the magnetization-derived λ and κ, is larger than the paper's own specific heat and upper critical field allow. The anisotropy called "pronounced" is about 12-20% in the critical fields and λ, and nothing measured shows an anisotropic or multiband gap. Smaller errors need correction: Fig. 3c implies γn near 3.4 mJ/mol K² and a jump near 1.25, not the quoted 2.76 and 1.12, and resistivity values are assigned to opposite directions in the figure and the text. The main weakness is the quantitative analysis, not the identification of the superconducting state.

**In plain language.** The authors show that crystals of bismuth-platinum become superconducting very close to absolute zero, and behave like an ordinary superconductor. That part is convincing. Several of the numbers they compute to describe it disagree with each other or with their own graphs, and should be redone before anyone uses them.

## 2. What the paper establishes

- A bulk superconducting transition near 1.2 K seen by four probes (B-01, C-01).
- Type-II behaviour with a small κ (B-03) and a dirty-limit sample (D-09).
- A full, nodeless gap consistent with conventional s-wave pairing (C-05, E-01, G-02).
- No detectable spontaneous field below Tc, for muon polarization along c (F-01).
- Structure, composition and single-grain character of the crystal (A-01 to A-04).
- Calculated topological triviality, taken from earlier work (G-04).

Done well: a bulk (neutron) check of single-crystallinity, a sphere-shaped magnetization sample, heat capacity to 50 mK with an in-field reference, and µSR penetration depths that agree with an independent estimate from resistivity.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Hc1, and λ and κ derived from it, exceed what the thermodynamics allow (B-04, B-07, E-04)

Integrating the paper's own electronic specific heat gives a thermodynamic field µ0Hc ≈ 10 mT; the BCS relation with γn = 2.76-3.4 gives 9.4-10.4 mT. With Hc2 = 36 mT this means κ ≈ 2.4-2.7 and, by Brandt's relation [C-007], µ0Hc1 ≈ 4.4-5.2 mT, against 7.78 mT reported. The reported λ = 178.6 nm and ξ = 95.6 nm imply µ0Hc = 13.6 mT. A barrier or pinning delaying flux entry would raise an apparent Hc1; the paper states no criterion and does not test this. The µSR λ (265-298 nm) is consistent with µ0Hc if ξ is taken from Hc2, though not with the ξ implied by the µSR κ. The dirty-limit estimate from resistivity [C-009] gives 299 or 175 nm depending on which direction label is right (D-01, Section 4), so it does not decide. The paper attributes the 50-70% difference in λ to Meissner versus vortex state without a test. Remanent magnetization for first flux entry, and µSR extrapolated to zero field, would settle it. (Assumes a single isotropic gap and GL relations.)

#### I-2: Anisotropy and gap structure are stated more strongly than shown (G-01, G-03)

Hc1, Hc2 and λ differ by 1.15, 1.19 and 1.11 between directions, which is modest and not "pronounced". Sec. IX calls the gap "anisotropic" and "likely" multiband, while p. 5 reads the specific heat as consistent with an isotropic gap; µSR used H ∥ c only, and the fitted gaps differ within errors. Nodeless and weak-coupling stand. Two-gap fits and TF-µSR with H ⊥ c would test it.

## 4. Minor and cosmetic points

Three of these are errors that need correcting although no conclusion depends on them.

**Specific-heat normalization (C-02, C-04).** In Fig. 3c the normal-state line has a slope of 3.4 mJ/mol K², and entropy balance under the superconducting-state curve gives the same. The text gives γn = 2.76 ± 0.51 (Table I: 2.67). The jump is about 1.25 against the figure's own line and 1.6-1.8 with 2.76; neither is 1.12. The in-field inset follows 2.76 above 1.2 K, so the two panels also disagree. m*, vF, λL and ξ0 inherit γn. "Jump below BCS", the gap fit and the dirty limit survive with 3.4.

![Electronic specific heat with s-wave curve](figures/fig3c.png)

*Compare the slope of the normal-state line above the jump (about 3.4 mJ/mol K²) with the quoted γn = 2.76, and with the inset. From Fig. 3c of Sharma et al., arXiv:2511.15944v2; cropped.*

**Resistivity directions (D-01).** Fig. 3a,b give ρ0 = 3.34 µΩ cm (RRR ≈ 10) for I ∥ c and 9.75 µΩ cm (RRR ≈ 4) for I ⊥ c. The text (p. 5) says the reverse, and Table I puts 3.34 in the ab plane. The anisotropy and the dirty limit hold either way.

- **B-02** (Minor): The data show near-complete screening; field-cooled expulsion is about 10%.
- **B-05** (Minor): Data and fits are shown, but the measurement is not named and the data reach above the quoted Tc.
- **B-06** (Minor): The arithmetic reproduces, but the direction labels are field directions, not coherence lengths along those axes.
- **D-02** (Minor): RRR of 4-10 is moderate, and the paper concludes the dirty limit.
- **D-04** (Minor): A T² fit works over a window, but so does T⁵, as the paper says.
- **D-05** (Minor): No Hall data, method or temperature is given, nor support for 'hole-like carriers'.
- **D-06** (Minor): The mean-free-path scale holds, but inputs and direction labels are inconsistent.
- **D-07** (Minor): The paper's own Eq. 9 (impurity scattering) already accounts for the difference; multiband effects are not shown.
- **D-08** (Minor): No derivation is given; the values do not follow from the paper's inputs.
- **E-02** (Minor): The fitted κ are not explained and clash with ξ from Hc2.
- **E-03** (Minor): λ is larger at the higher of two fields, as [28] found in vanadium, but two fields show no trend shape and [28] states no single-band expectation.
- **E-05** (Minor): The two ratios agree within uncertainty, so they indicate nothing about bands.
- **E-06** (Minor): The table's own Δ0 and Tc give 1.89 at 4.2 mT, not 1.32.
- **G-05** (Minor): The sources support a superconductor (singlet) and a predicted non-trivial band structure, not an established topological superconductor.
- **G-06** (Cosmetic): [4], cited for α-Bi2Pd, is a study of BiPd.
- **G-07** (Cosmetic): [11] shows Dirac states in a superconductor but does not test the pairing symmetry.
- **G-08** (Minor): The preprint of [15] does not report this and its published version was not opened.
- **G-09** (Minor): Neither source could be read; no earlier detailed study was found in one index search.
- **G-11** (Minor): The link is a run-selection page with no run numbers; other data are on request.
- Wording and typography: "coherence plength"; the Hc1 relation on p. 3 prints 2πλ² where 4πλ² is meant; ξ formula lacks the square; "334(2)" µΩ cm for 3.34; Fig. 5 caption swaps the panel names; the pole figure is cited as Fig. 1(d); the BCS gap ratio appears as 1.73 and 1.76; field given as 9.2 and 9.8 mT; λ as 198.4 and 199.4 nm.
- Reference [19]: the registered DOI is 10.1016/S0921-4526(02)01618-6; check the link in the PDF, which is truncated.

## 6. References

[15] [C-004] supports the calculated triviality of BiPt; the Dirac binding-energy statement was not in the preprint read. [20] [C-007] and [32] [C-008] support their use. [28] [C-006] supports a rise of fitted λ with field in a conventional superconductor, not a stated "single-band" expectation. [4] [C-001] is on BiPd, not Bi2Pd. [5] [C-002] reports surface states, not triple points (the sentence is ambiguous on which it is cited for). [11] [C-003] and [14] [C-005] (abstract only) support in part. [7] [C-011] and [8] [C-010] support their use. [16] and [17] could not be read.

## 7. Methods

Characterization is sound (refinement statistics missing). Magnetization uses a well-defined geometry but states no field criteria. Heat capacity covers a good range but its normalization is inconsistent. Transport labels conflict and Hall data are absent. TF-µSR temperature dependence is solid; fit constraints are unreported. ZF-µSR is sound but gives no bound and one orientation. Table I needs reconciling, and the data link has no run numbers.

## 8. What would settle the open questions

No Critical findings. For the Major ones, then the corrections:

1. Measure first flux entry by remanent magnetization, state the criteria, and recompute λ and κ (I-1).
2. TF-µSR at more fields and with H ⊥ c; fits with ξ reported; two-gap comparison (I-1, I-2).
3. Show C/T vs T² and the subtraction used for Fig. 3c, and give one γn and jump.
4. State the contact geometry per resistivity trace.
5. Show Hall data and name the Hc2 probe.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: bulk transition at 1.2 K | established |
| B-03: weak type-II | established |
| D-09: dirty limit | established |
| F-01: time-reversal symmetry preserved | established |
| G-01: pronounced anisotropy | established in part |
| G-02: conventional s-wave | established |
| G-03: nodeless anisotropic multiband gap | established in part |
| G-04: topologically trivial (by calculation, cited) | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystal growth | 1 | Supported | none | Medium |
| A-02 | Structure and phase | 1 | Supported | none | Medium |
| A-03 | Single crystal | 1 | Supported | none | Medium |
| A-04 | Composition | 1 | Supported | none | Medium |
| B-01 | Superconducting transition | 2 | Supported | none | High |
| B-02 | Flux expulsion | 2 | Partially Supported | Minor | High |
| B-03 | Weak type-II | 2 | Supported | none | Medium |
| B-04 | Lower critical field | 2 | Unsupported | Major | Medium |
| B-05 | Upper critical fields | 1 | Partially Supported | Minor | High |
| B-06 | Coherence lengths | 1 | Partially Supported | Minor | High |
| B-07 | λ and κ from magnetization | 2 | Unsupported | Major | Medium |
| C-01 | Bulk specific-heat anomaly | 1 | Supported | none | High |
| C-02 | Sommerfeld coefficient | 2 | Partially Supported | Minor | Medium |
| C-03 | Debye temperature and coupling | 1 | Supported | none | High |
| C-04 | Specific-heat jump | 2 | Contradicted | Minor | Medium |
| C-05 | Gap from specific heat | 2 | Supported | none | Medium |
| D-01 | Resistivity anisotropy by direction | 2 | Contradicted | Minor | High |
| D-02 | Low disorder | 1 | Partially Supported | Minor | Medium |
| D-03 | Temperature dependence of resistivity | 1 | Supported | none | Medium |
| D-04 | Fermi-liquid exponent | 1 | Partially Supported | Minor | High |
| D-05 | Carrier density | 2 | Unsupported | Minor | High |
| D-06 | Mean free paths and effective mass | 1 | Partially Supported | Minor | High |
| D-07 | London depth discrepancy | 2 | Unsupported | Minor | Medium |
| D-08 | BCS coherence lengths | 1 | Unsupported | Minor | High |
| D-09 | Dirty limit | 2 | Supported | none | Medium |
| E-01 | µSR penetration depth and its temperature dependence | 2 | Supported | none | High |
| E-02 | Field dependence of κ | 1 | Unsupported | Minor | High |
| E-03 | Field dependence of λ and its source | 2 | Partially Supported | Minor | Medium |
| E-04 | µSR versus magnetization depth | 2 | Unsupported | Major | Medium |
| E-05 | Dirty-limit gaps and their field change | 2 | Unsupported | Minor | High |
| E-06 | Clean-limit gap table entry | 1 | Contradicted | Minor | High |
| F-01 | Time-reversal symmetry | 2 | Supported | none | Medium |
| G-01 | Pronounced anisotropy | 2 | Partially Supported | Major | Medium |
| G-02 | Conventional s-wave | 2 | Supported | none | Medium |
| G-03 | Nodeless anisotropic multiband gap | 2 | Partially Supported | Major | High |
| G-04 | Topologically trivial | 2 | Supported | none | Medium |
| G-05 | γ-BiPd as topological superconductor | 1 | Partially Supported | Minor | Medium |
| G-06 | Sources for surface states | 1 | Contradicted | Cosmetic | High |
| G-07 | α-Bi2Pd s-wave | 1 | Partially Supported | Cosmetic | High |
| G-08 | Dirac-state energy in BiPt | 1 | Cannot Evaluate | Minor | Medium |
| G-09 | Prior work | 1 | Cannot Evaluate | Minor | Low |
| G-10 | Reference system | 1 | Supported | none | Medium |
| G-11 | Data availability | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | H. M. Benia et al. (doi:10.1103/PhysRevB.94.121407) | full_text | confirmed |
| C-002 | M. Sakano et al. (doi:10.1038/ncomms9595) | full_text | confirmed |
| C-003 | K. Dimitri et al. (doi:10.1103/PhysRevB.97.144514) | full_text | confirmed |
| C-004 | S. Sharma et al. (doi:10.1103/PhysRevB.109.224509) | full_text | confirmed |
| C-005 | C. C. Chiang et al. (doi:10.1103/PhysRevLett.131.236003) | abstract | confirmed |
| C-006 | M. Laulajainen et al. (doi:10.1103/PhysRevB.74.054511) | full_text | confirmed |
| C-007 | E. H. Brandt (doi:10.1103/PhysRevB.68.054506) | full_text | confirmed |
| C-008 | G. M. Luke et al. (doi:10.1038/29038) | full_text | confirmed |
| C-009 | V. G. Kogan (doi:10.1103/PhysRevB.87.220507) | full_text | confirmed |
| C-010 | S. Schimmel et al. (doi:10.1038/s41467-024-54389-6) | full_text | confirmed |
| C-011 | W. Gao et al. (doi:10.1038/s41467-018-05730-3) | full_text | confirmed |

## Appendix C: Limits of this review

- The published version and the publisher page were not opened; corrections there would not be seen.
- Most sources were read as arXiv preprints; [14] by abstract only; [16], [17] not read (host for [17] unreachable). Other background references were checked as records only.
- The µSR data link could not be reached (host not allowed), and no raw data were analysed.
- Values from figures were read by eye from 300 dpi crops, including the entropy integral (about ±3%).
- The condensation-energy estimate of Hc assumes the electronic specific heat as plotted; if the main panel's subtraction is wrong, that integral changes (the BCS value with γn = 2.76 still gives 9.4 mT).
- The standard relations used for estimates (BCS condensation energy, anisotropic GL, ξ0 = 0.18ħvF/kBTc) were recalled, not checked against an opened source, except [C-007] and [C-009].
