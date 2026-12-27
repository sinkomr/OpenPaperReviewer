# Review of "Time-Reversal Symmetry Breaking in the Centrosymmetric Nonsymmorphic Superconductor RuB2"

| | |
|---|---|
| Paper | arXiv:2610.26264v2 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports µSR on polycrystalline RuB2 with DFT and symmetry arguments, and claims spontaneous fields below Tc (time-reversal symmetry breaking, TRSB), a full gap, a Z2 topological normal state and a nonunitary triplet candidate. The zero-field data show a real rise in static relaxation inside the superconducting state, but most of it sets in only below about 1 K (1.25 K on the second spectrometer); a weak elevation reaches about 1.3 K, and an onset at Tc ≈ 1.5 K is not demonstrated or discussed. The transverse-field gap analysis assumes a vortex state in a material reported to be type-I, and the paper's own spectra do not establish one. Both headline results survive only as suggestive, and the pairing state built on them is a candidate by analogy. No finding is rated Critical.

**In plain language.** The paper says that this superconductor produces tiny magnetic fields of its own when it becomes superconducting. Extra signal does appear on cooling, but most of it starts well below the temperature where superconductivity begins, so its cause is not settled. The second main result depends on an assumption about how a magnetic field enters the material that has not been checked.

## 2. What the paper establishes

- Superconductivity near 1.5 K seen in resistivity and heat capacity, in a sample that indexes as RuB2 (A-01, A-02).
- A clear, field-decouplable increase of zero-field relaxation at low temperature on two spectrometers, with no oscillation (C-01, C-07, C-08). This is a well-chosen pair of checks.
- A clear positive field shift and broadened field distribution below about 1.05 K at 60 G (B-05, B-07), and that s and s+s forms describe the width equally well, stated with appropriate caution (B-10).
- A multiband metal with Ru-4d and B-2p states at the Fermi level in DFT (D-01, D-02).
- Group-theory statements: single D2h irreps cannot break TRS at one transition; nonsymmorphicity adds no multicomponent zero-momentum order parameter (E-01, E-03, E-08).

Verdicts over 44 claims: 18 Supported, 12 Partially Supported, 6 Unsupported, 6 Contradicted, 2 Cannot Evaluate.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The zero-field onset is not shown to be at Tc, and the TRSB attribution is not secured (C-02, C-03, C-10)

Most of the rise in Fig. 2b is below the fit's kink near 0.95 K; Fig. S2b kinks near 1.25 K; Fig. S1 gives Tc ≈ 1.5 K. In the authors' favour, the fixed-Λ points are slightly raised at 1.0–1.2 K (≈ 0.013 µs⁻¹, about an eighth of the rise) and the undiscussed PCA scores (Fig. 2c) change up to ≈ 1.4 K. That weak part depends on the analysis (≈ 0.007 µs⁻¹ with Λ free) and no onset temperature is fitted. In reference cases the onset coincides with Tc [C-001, C-002]. The two instruments also differ in size near 0.27 K (≈ 0.19 against ≈ 0.16–0.17 µs⁻¹). The LF test shows the fields are quasi-static but cannot exclude dilute or nuclear magnetism (C-10). The field is also 3–15 times that of cited systems (C-06, Minor in itself). A second transition inside the superconducting state is a possible explanation that would preserve TRSB, but no thermodynamic sign of one is reported. Resolve with a dense scan, Tc measured on the same pellet, susceptibility and a second batch.

#### I-2: The gap analysis assumes a vortex state that is not established (B-04, B-08, B-09)

Eq. 2 needs σsc ∝ λ⁻². RuB2 is reported type-I [C-007]. Here the field shift is positive (≈ 0.9 mT at 60 G), about 22 % of the asymmetry is lost and weight extends to ≈ 120 G, which are intermediate-state features [C-005]; against that, there is no separate peak at Hc, and tunnelling suggests a mixed state on some grains [C-008]. A bulk equilibrium intermediate state would, however, lose about 70 % of the signal and put the rest near 120 G, so neither picture explains the spectra. In an intermediate state the width follows Hc(T) − Happ, whose shape is close to the measured σsc(T). The ratio 1.63 uses the 60 G transition (≈ 1.07 K), a usual choice that the text does not state; with 1.5 K it is 1.16, and two different gap values are printed (0.15(3) and 0.16 ± 0.003 meV). A nodeless gap remains plausible from earlier heat capacity [C-007]. A field scan would decide.

#### I-3: The Z2 index is stated without its evidence (D-06)

No Wannier-centre flow or parity table is shown, so the index (0;010) cannot be checked. Parity eigenvalues at the eight TRIM would settle it.

#### I-4: The pairing candidate is by analogy, and the headline conclusion inherits I-1 and I-2 (E-06, E-07, F-03)

No Ginzburg–Landau functional appears, although the abstract attributes the suggestion to a GL analysis. The INT state is taken from LaNiGa2 work [C-006, C-012]. No quasiparticle spectrum is computed. The full gap is generic for |q| < 1, but the state's TRS breaking assumes weak spin–orbit coupling [C-006], which is not stated for it although the paper calls the coupling appreciable. "Weakly correlated" is not examined.

## 4. Minor and cosmetic points

- B-03: up to ≈ 22 % missing asymmetry is not negligible. B-11: type-1.5 is speculative.
- C-04: abstract says Tc 1.6 K, at most the transition onset; elsewhere 1.5 K. C-05: field value lacks uncertainty and depends on convention (0.10–0.20 mT). C-06: "comparable" to Sr2RuO4 and pnictides is 3–15 times larger. C-09: ΛZF peaks at 0.7 K, not around Tc. C-11: Λ is called dynamic but is removed by 20 mT.
- D-03, D-04: no pocket at Y in the plotted bands; "six sheets" counts three Kramers pairs twice. D-05: direct gap shown only along lines. D-07, D-08: surface states' topology and proximity use not demonstrated.
- E-02: the listed states have line, not necessarily point, nodes. E-04, E-05: frustration and interorbital arguments have no calculation behind them.
- F-01: κ ∼ 1 and upward Hc curvature are OsB2 properties in the cited work, not RuB2.
- Cosmetic: "Fig. ??(c)"; SM's "0.7 K" against 0.01 K; Fig. 2a legend colours against caption; refs [30]=[42] and [39]=[68]; γµ quoted as γµ/2π; Fig. 2c undiscussed with unlabelled right axis; no data statement.

## 6. References

[43], [60], [40], [41] support their use. [30]/[42] supports Tc, type-I and two gaps but not κ ∼ 1 or upward curvature for RuB2. [6] and [59] support their use in part. [44] and [45] do not support "comparable in magnitude". Other references were checked at record level at most.

## 7. Methods

Sound: two µSR instruments, LF decoupling, free and fixed Λ, resistive and thermodynamic characterisation, stated DFT cutoffs and mesh, caveats on the type-I question in the TF section. Gaps: onset against Tc, single TF field, no magnetisation, missing topology evidence, unpresented GL analysis, no data deposit.

## 8. What would settle the open questions

1. Zero-field µSR on a dense grid from 0.8 to 1.8 K with Tc measured on the same pellet (I-1).
2. TF-µSR field scan at base temperature with intermediate-state fits, plus magnetisation (I-2). Items 1 and 2 are the smallest set for the main findings.
3. Susceptibility to low T and a second batch (I-1).
4. Parity or Wannier-centre data (I-3); GL functional and BdG spectrum (I-4).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-02: spontaneous fields below Tc | established in part |
| C-03: direct evidence for TRSB | established in part |
| B-08: gap near BCS weak coupling | established in part |
| B-09: fully gapped state from TF-µSR | established in part |
| D-06: multiband Z2 topological metal | not established (index evidence not shown; multiband part established) |
| E-06: INT state a promising candidate | established in part |
| E-07: consistent with TRSB and full gap | established in part |
| F-03: TRSB with full gap in this material | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | single phase by XRD | 1 | Supported | none | Medium |
| A-02 | superconductivity near 1.5 K | 1 | Supported | none | High |
| B-01 | intermediate-state field window | 1 | Supported | none | High |
| B-02 | no distinct peak near 120 G | 1 | Supported | none | Medium |
| B-03 | how large the Meissner fraction can be | 2 | Partially Supported | Minor | Medium |
| B-04 | type-II-like behaviour | 3 | Unsupported | Major | Medium |
| B-05 | positive shift below Tc | 2 | Supported | none | High |
| B-06 | shifts reported elsewhere | 1 | Supported | none | High |
| B-07 | s and s+s fit equally well | 1 | Supported | none | High |
| B-08 | gap magnitude and its ratio to kBTc | 2 | Partially Supported | Major | Medium |
| B-09 | fully gapped state from TF-µSR | 2 | Partially Supported | Major | Medium |
| B-10 | consistency with multigap work | 1 | Supported | none | High |
| B-11 | type-1.5 candidacy | 3 | Unsupported | Minor | Medium |
| C-01 | KT × exponential describes ZF data | 1 | Supported | none | High |
| C-02 | onset of the spontaneous fields | 2 | Partially Supported | Major | Medium |
| C-03 | direct evidence for TRSB | 3 | Partially Supported | Major | Medium |
| C-04 | value of Tc in the abstract | 1 | Partially Supported | Minor | High |
| C-05 | size of the spontaneous field | 2 | Partially Supported | Minor | High |
| C-06 | comparison with other TRSB superconductors | 1 | Contradicted | Minor | High |
| C-07 | no long-range order | 1 | Supported | none | High |
| C-08 | LF decoupling shows static fields | 1 | Supported | none | High |
| C-09 | hump in ΛZF 'around Tc' | 1 | Contradicted | Minor | High |
| C-10 | LF test excludes impurities | 2 | Unsupported | Major | Medium |
| C-11 | Λ as dynamic electronic relaxation | 1 | Contradicted | Minor | Medium |
| D-01 | bands crossing EF | 1 | Supported | none | Medium |
| D-02 | orbital character | 1 | Supported | none | High |
| D-03 | three sheets at X and Y | 1 | Contradicted | Minor | Medium |
| D-04 | six distinct sheets | 1 | Contradicted | Minor | High |
| D-05 | continuous direct gap over the whole zone | 1 | Cannot Evaluate | Minor | Medium |
| D-06 | Z2 topological metal | 2 | Cannot Evaluate | Major | Medium |
| D-07 | topological surface states | 2 | Partially Supported | Minor | Medium |
| D-08 | platform for proximity topological superconductivity | 3 | Unsupported | Minor | Medium |
| E-01 | 1D irreps in D2h | 1 | Supported | none | High |
| E-02 | point nodes of the four states | 2 | Partially Supported | Minor | Medium |
| E-03 | nonsymmorphicity gives no multicomponent order parameter | 2 | Supported | none | Medium |
| E-04 | phase frustration route | 2 | Unsupported | Minor | Medium |
| E-05 | closely spaced sheets favour interorbital pairing | 2 | Unsupported | Minor | Medium |
| E-06 | INT state as candidate | 2 | Partially Supported | Major | Medium |
| E-07 | candidate consistent with TRSB and full gap | 2 | Partially Supported | Major | Medium |
| E-08 | INT can generate internal fields | 1 | Supported | none | Medium |
| F-01 | properties attributed to both borides | 1 | Contradicted | Minor | High |
| F-02 | ground state largely unexplored | 1 | Supported | none | Medium |
| F-03 | TRSB with full gap in this material | 3 | Partially Supported | Major | Medium |
| F-04 | TRSB beyond correlated or noncentrosymmetric systems | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | G. M. Luke et al., Time-reversal symmetry-breaking superconductivity in Sr2RuO4, Nature 394, 558 (1998) | full_text | confirmed |
| C-002 | A. D. Hillier et al., Nonunitary triplet pairing in the centrosymmetric superconductor LaNiGa2, Phys. Rev. Lett. 109, 097001 (2012) | full_text | confirmed |
| C-003 | V. Grinenko et al., Unsplit superconducting and time reversal symmetry breaking transitions in Sr2RuO4 under hydrostatic pressure and disorder, Nat. Commun. 12, 3920 (2021) | full_text | confirmed |
| C-004 | V. Grinenko et al., Superconductivity with broken time-reversal symmetry inside a superconducting s-wave state, Nat. Phys. 16, 789 (2020) | full_text | confirmed |
| C-005 | J. Beare et al., muSR and magnetometry study of the type-I superconductor BeAu, Phys. Rev. B 99, 134510 (2019) | full_text | confirmed |
| C-006 | Z. F. Weng et al., Two-gap superconductivity in LaNiGa2 with nonunitary triplet pairing and even parity gap symmetry, Phys. Rev. Lett. 117, 027001 (2016) | abstract | confirmed |
| C-007 | J. Singh et al., Possible multigap type-I superconductivity in the layered boride RuB2, Phys. Rev. B 97, 054506 (2018) | full_text | confirmed |
| C-008 | S. Datta et al., Spectroscopic signature of two superconducting gaps and their unusual field dependence in RuB2, J. Phys. Condens. Matter 32, 315701 (2020) | full_text | confirmed |
| C-009 | S. Sumita and Y. Yanase, Unconventional superconducting gap structure protected by space group symmetry, Phys. Rev. B 97, 134512 (2018) | full_text | confirmed |
| C-010 | J. Graham et al., Microscopic probing of the superconducting and normal state properties of Ta2V3.1Si0.9 by muon spin rotation, Commun. Mater. 5, 225 (2024) | full_text | confirmed |
| C-011 | D. Das et al., Time-reversal invariant and fully gapped unconventional superconducting state in the bulk of the topological compound Nb0.25Bi2Se3, Phys. Rev. B 102, 134514 (2020) | full_text | confirmed |
| C-012 | S. K. Ghosh et al., Quantitative theory of triplet pairing in the unconventional superconductor LaNiGa2, Phys. Rev. B 101, 100506 (2020) | abstract | confirmed |

## Appendix C: Limits of this review

No raw µSR data or analysis files; no DFT inputs; values from figures are read by eye (uncertainties given in the extraction). [6] and the other preprint copies were read as arXiv versions, not the journal versions; C-012 only as an abstract, and C-006 (arXiv version) in part. References [46]–[48], [55], [56] were not read. No calculation was rerun.
