# Review of "Phase equilibria in MnSb2Te4 – GeSb2Te4 system and magnetic properties of Mn1-xGexSb2Te4 solid solutions"

| | |
|---|---|
| Paper | arXiv:2607.18925v1 (journal layout: J. Magn. Magn. Mater. 645, 173969) |
| Notices on the paper | Corrigendum to the journal article: https://doi.org/10.1016/j.jmmm.2026.174281. **Its text could not be obtained**, so its reason and content are unknown |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

**Read first:** the journal version of this paper has a published corrigendum that this review could not read. Any finding below may already be corrected there. The review judges arXiv v1 as posted; whether v1 already includes the corrections is unknown.

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a Mn1-xGexSb2Te4 polycrystalline series, its T–x section and its magnetization. The synthesis of a 124-type series with a smoothly expanding c axis, the overall melting behaviour and the raw trends in susceptibility and moment are supported. The magnetic interpretation largely is not. The most important reason: the abstract says the samples go from paramagnetic to ferrimagnetic and then, on further cooling, to ferromagnetic, yet the paper's own explanation of the 5 K moment needs antiparallel (ferrimagnetic) sublattices, and the source it cites finds that the antisite moments order antiparallel *below* the second temperature. Antiferromagnetic-like features appear at intermediate Ge content, but a progressive strengthening of intralayer antiferromagnetic interaction is not shown, the negative magnetization has an untested instrumental explanation, and the quoted spin-flop fields disagree with Fig. 9.

**In plain language.** The authors made a family of materials by swapping germanium for manganese, a magnetic element. The materials were made and their melting behaviour mapped reasonably well. Several explanations of their magnetism go further than the measurements, and one runs the wrong way round. Some unusual signals could come from the instrument and were not checked.

## 2. What the paper establishes

- A rhombohedral 124-type series across the range, with c and cell volume rising smoothly with Ge content while a barely changes (A-03, A-04). The dominant phase is clear; purity is not (A-01).
- The section melts peritectically; the three-phase field is monovariant and closes correctly at both ends (B-01, B-02, B-03). DTA calibration is stated.
- μeff and magnetization per formula unit fall with Ge (C-03), and the upper ordering temperature falls from about 24 to 7 K (C-07).
- Recorded observations: cusps at x=0.32 and 0.55 (C-09), negative ZFC signals at x=0 and 0.12 (D-01, cause open), narrow loops (D-09), paramagnetic behaviour at x=0.94 (D-12), Weiss temperatures all negative (C-12).
- The reduced saturation moment is consistent with antisite compensation established for the parent compound (D-11).
- The section diagram is useful for planning crystal growth (E-02).

One result the paper does not draw out: divided by the measured Mn content, the saturation moment **rises** with Ge, from about 1.6 to 3.3 μB per Mn (calculation from Table 1 and the quoted moments, some of which rest on unsupplied figures).

## 3. Main problems

### 3.1 Critical

#### I-1: The low-temperature transition is assigned the wrong way round (C-05, Critical; C-06, Major)

The stated sequence on cooling is PM → ferrimagnetic → ferromagnetic. On p. 7 the 5 K saturation moment (1.99 against 5 μB) is explained by antiferromagnetic coupling between Mn on Sb sites and on Mn sites, which is ferrimagnetism at 5 K, below the quoted second temperatures (except x=0.75, 3.3 K). Neutron diffraction on the parent compound finds ferrimagnetism at 5 K [C-001]. The paper's ref. 37 finds, by NMR and μSR, antiparallel sublattices below T* and a paramagnetic-like antisite sublattice between T* and Tm [C-002]; for MnSb2Te4, T* is about 11 K, near the paper's 9.4 K, although that study saw no second transition in bulk magnetization. At x=0.32 and 0.55 the susceptibility falls on cooling near the second temperature, which is not how ferromagnetism sets in. Freezing of the antisite moments is therefore a plausible origin of the feature in the parent compound, as the results section says with "may involve"; the conclusion states it as established, adds "disappearance", and no site-sensitive measurement on these samples shows it. *Would resolve it:* neutron diffraction, NMR or μSR on this series above and below T*.

#### I-2: Negative magnetization is attributed to pinning and exchange bias without excluding the magnet (D-03, D-04)

The ZFC field (100 Oe) is below the coercivity (200 Oe), the magnet is used to ±7 T, and no demagnetization or residual-field measurement is reported. In a hard polycrystalline magnet this combination was shown to produce negative ZFC magnetization from a trapped field of a few oersted [C-004] (abstract). The signal here is about −0.11 μB/f.u. (x=0); an order-of-magnitude estimate from the FC susceptibility gives a cooling field of order −20 Oe. This does not show that the signal is an artefact, only that it has not been excluded. The positive ZFC signals at x=0.32 and 0.55 do not exclude it, since those samples show little or no hysteresis. The "detectable exchange bias" is attributed to Fig. 9, whose ZFC loops look centred; no shift is quoted, and the cited flake study used asymmetric field sweeps [C-009]. *Would resolve it:* ZFC after degaussing with the trapped field measured; field-cooled loops with both cooling-field signs.

### 3.2 Major

#### I-3: Stronger antiferromagnetic interaction is shown only in part (C-11)

What the data support: a χ(T) cusp and a field-induced step appear at x=0.32 and 0.55 and not at x=0 or 0.12, so antiferromagnetic correlations compete with ferromagnetic-like order at intermediate Ge content. What they do not support: a *progressive* enhancement, or one of the *intralayer* coupling. The Weiss temperature, the only interaction scale measured, goes from −18.3 K to between −1.8 and −5.6 K for x ≥ 0.55 (Fig. 8), the paper itself calls x=0.55 the weakest antiferromagnet, and the cusp is gone at x=0.75. *Would resolve it:* exchange constants from neutron scattering or single-crystal magnetometry.

#### I-4: Spin-flop transitions: count and cause (D-05, D-08, Major); quoted fields (D-06, D-07, Minor)

dM/dH in Fig. 9 has, for x=0.32 and 0.55, a maximum at zero and one on each side: one finite-field step, not two. The maxima are near 2.8 and 3.5 kOe. The text gives 1.2 and 3.5 kOe, and 1.4 and 3.0 kOe; there is no maximum at 1.2 or 1.4 kOe, and the 3.5/3.0 values appear exchanged. The statement that the transitions shift non-monotonically (D-07, Minor) follows from these numbers and does not hold. A step does show competing interactions; the dilution/canting mechanism is untested.

![dM/dH for x=0.32 and 0.55 with the quoted fields marked](figures/spin_flop_fields.png)

*What to look at: the dashed green lines mark the fields quoted in the text (1.2 and 3.5 kOe left; 1.4 and 3.0 kOe right) against the red derivative. From Fig. 9 of Safarov et al., arXiv:2607.18925v1; cropped to two panels, dashed lines added.*

#### I-5: Single-phase samples and site occupancy are asserted more firmly than shown (A-01, A-06)

Fig. 3 has a shoulder near 27.8° (clearest at x=1.05) that the reported R-3m cell does not index, with weaker ones near 38.5° and 42°. No refinement residuals, occupancies or secondary-phase fit are given, and EDS homogeneity is shown for one composition at three spots. The lattice trend supports incorporation into the 124 phase, not specifically on the Mn site, given the known cation mixing [C-001].

#### I-6: Order at high x and the dome (C-02, C-08)

At x=0.75 there is no hysteresis at 5 K although TC is put at 6.9 K; only a small ZFC/FC split appears below 5 K. Spin freezing or short-range order is not excluded. The "dome" traces a low-temperature χ(T) feature that is a cusp at x=0.32 and 0.55 and not visible by eye in the x=0 FC curve; that it is one transition is not shown.

#### I-7: "Strengthens paramagnetism" (C-01)

Susceptibility falls and 1/χ rises with Ge, which is a weaker paramagnetic response. What the data show is a lower ordering temperature.

## 4. Minor and cosmetic points

- A-02: the sample called pristine is Mn-rich. Table 1, which the paper prints, gives Mn1.22Sb1.97Te3.81 for x=0; the substituted samples are near nominal. Comparisons that call x=0 MnSb2Te4 should carry this composition, or it should be re-measured against standards [C-007].
- D-06 (with D-07): the quoted transition fields need correcting (I-4). The abstract and conclusion quote no field values, so their statements do not depend on them.
- A-05: the text says Ge2+ is larger than Mn2+; tabulated six-coordinate radii are 0.73 and 0.83 Å [C-005]. The lattice expansion is real, but this does not explain it.
- C-10: a shrinking ZFC/FC split does not isolate intralayer coupling.
- C-13: 5.42 μB per formula unit is 4.91 μB per Mn, against 5.84 in the cited work [C-001].
- C-14, D-10: Curie–Weiss fits and saturation extrapolations are only in unsupplied figures. The quoted 12% drop in saturation from x=0 to 0.12 recomputes as 11%.
- D-02: "never reported" could not be verified.
- E-01: the new exchange paths are a hypothesis.
- E-03: a linear 300 K response would not exclude antiferromagnetic or low-TC impurities, and the data are not shown.
- Cu Kα wavelength is 1.54184 Å in the text and 1.54060 on Fig. 3.

## 6. References

Ref. 45 supports the 60 T statement, including for MnSb2Te4. Ref. 22 supports antisite compensation and gives the comparison values. Ref. 37 supports a second characteristic temperature and antisite freezing below it in MnSb2Te4, but not the order of states the paper assigns. Ref. 46 supports exchange bias in thin flakes under asymmetric sweeps only. Refs. 26 and 41 support peritectic melting at abstract level; their temperatures could not be read.

## 7. Methods

Synthesis, DTA calibration and SQUID standard are described. Lattice trends are self-consistent and ZFC and FC Curie–Weiss results agree. Gaps: no EDS standards stated; no Rietveld residuals or occupancies; no DTA thermograms; no residual-field procedure; no criteria for transition temperatures or fields; no uncertainties on derived magnetic quantities; data only on request.

## 8. What would settle the open questions

The smallest set for the Critical findings is items 1 and 2.

1. Neutron diffraction, NMR or μSR at x=0 and 0.32 above and below T* (I-1).
2. ZFC repeated after degaussing with the residual field measured, plus field-cooled loops (I-2).
3. Exchange constants, or at least AC susceptibility and single-crystal data, at x=0.32 and 0.55 (I-3, I-4).
4. Full refinement report and element maps for all seven samples (I-5).
5. Standards-based composition of x=0 (A-02).
6. The supplementary figures, fit tables, and the corrigendum.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Single-phase samples over the full range | established in part |
| A-06: Ge sits on the Mn site | established in part |
| B-03: All compositions melt peritectically | established |
| C-01: Ge strengthens paramagnetism | established in part |
| C-02: Ferrimagnetic order up to x=0.75 | established in part |
| C-03: μeff and saturation fall with x | established |
| C-05: Low-temperature transition is FIM to FM | contradicted |
| C-06: Origin: Mn(Sb) moments freeze or vanish | established in part |
| C-07: TC falls with x | established |
| C-08: Dome in the second transition | established in part |
| C-11: Ge enhances intralayer AFM interactions | established in part |
| D-01: Negative ZFC magnetization recorded | established |
| D-03: Negative signal from pinned Mn(Mn) moments | not established |
| D-05: Two spin-flop transitions | established in part |
| D-08: Competing orderings behind the transitions | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Single-phase samples over the full range | 2 | Partially Supported | Major | Medium |
| A-02 | Compositions match nominal | 1 | Partially Supported | Minor | High |
| A-03 | a shows no clear trend | 1 | Supported | none | High |
| A-04 | c and V rise with x | 1 | Supported | none | High |
| A-05 | Expansion blamed on a larger Ge2+ | 1 | Contradicted | Minor | High |
| A-06 | Ge sits on the Mn site | 2 | Partially Supported | Major | Medium |
| B-01 | Peritectic reaction is monovariant | 1 | Supported | none | Medium |
| B-02 | δ forms first near GeSb2Te4 | 1 | Supported | none | Medium |
| B-03 | All compositions melt peritectically | 1 | Supported | none | Medium |
| C-01 | Ge strengthens paramagnetism | 2 | Partially Supported | Major | High |
| C-02 | Ferrimagnetic order up to x=0.75 | 2 | Partially Supported | Major | Medium |
| C-03 | μeff and saturation fall with x | 1 | Supported | none | High |
| C-05 | Low-temperature transition is FIM to FM | 3 | Contradicted | Critical | High |
| C-06 | Origin: Mn(Sb) moments freeze or vanish | 2 | Partially Supported | Major | Medium |
| C-07 | TC falls with x | 1 | Supported | none | Medium |
| C-08 | Dome in the second transition | 2 | Partially Supported | Major | Medium |
| C-09 | AFM-like cusp at x=0.32, 0.55 | 1 | Supported | none | High |
| C-10 | Smaller split means weaker intralayer FM | 2 | Unsupported | Minor | Medium |
| C-11 | Ge enhances intralayer AFM interactions | 2 | Partially Supported | Major | Medium |
| C-12 | θ negative, extremum at x=0.55 | 1 | Supported | none | Medium |
| C-13 | θ and μeff close to literature | 1 | Partially Supported | Minor | High |
| C-14 | Curie–Weiss fits are good | 1 | Cannot Evaluate | Minor | High |
| D-01 | Negative ZFC magnetization recorded | 2 | Supported | none | High |
| D-02 | Never reported for MnSb2Te4 | 2 | Cannot Evaluate | Minor | Low |
| D-03 | Negative signal from pinned Mn(Mn) moments | 3 | Unsupported | Critical | Medium |
| D-04 | Detectable exchange bias | 2 | Unsupported | Major | High |
| D-05 | Two spin-flop transitions | 2 | Partially Supported | Major | High |
| D-06 | Quoted transition fields | 1 | Contradicted | Minor | High |
| D-07 | Non-monotonic evolution of the fields | 1 | Contradicted | Minor | High |
| D-08 | Competing orderings behind the transitions | 2 | Partially Supported | Major | Medium |
| D-09 | Loops and coercivity at x=0 and 0.12 | 1 | Supported | none | Medium |
| D-10 | Saturation moment of 1.99 μB | 1 | Cannot Evaluate | Minor | High |
| D-11 | Moment reduced by antisite compensation | 1 | Supported | none | Medium |
| D-12 | x=0.94 is paramagnetic | 1 | Supported | none | High |
| E-01 | Ge opens new exchange paths | 2 | Unsupported | Minor | Medium |
| E-02 | Helps future crystal growth | 1 | Supported | none | Medium |
| E-03 | No ferromagnetic impurities | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | T. Murakami et al., Realization of interlayer ferromagnetic interaction in MnSb2Te4 toward the magnetic Weyl semimetal state, Phys. Rev. B 100, 195103 (2019) | full_text | confirmed |
| C-002 | M. Sahoo et al., Ubiquitous order-disorder transition in the Mn antisite sublattice of the (MnBi2Te4)(Bi2Te3)n magnetic topological insulators, arXiv (2024) | full_text | confirmed |
| C-003 | Y. Lai et al., Defect-driven ferrimagnetism and hidden magnetization in MnBi2Te4, Phys. Rev. B 103, 184429 (2021) | full_text | confirmed |
| C-004 | X. Xie et al., Negative Zero-Field-Cooled Magnetization in YMn0.5Cr0.5O3 due to Giant Coercivity and Trapped Field, Inorg. Chem. (2017) | abstract | confirmed |
| C-005 | pymatgen-core 2026.12.15, periodic_table.json.gz (table of Shannon ionic radii), Python Package Index | full_text | confirmed |
| C-006 | B. H. Toby, R factors in Rietveld analysis: How good is good enough?, Powder Diffraction 21, 67 (2006) | full_text | confirmed |
| C-007 | D. E. Newbury and N. W. M. Ritchie, Is scanning electron microscopy/energy dispersive X-ray spectrometry (SEM/EDS) quantitative?, Scanning 35, 141 (2013) | abstract | confirmed |
| C-008 | S. Mugiraneza and A. M. Hallas, Tutorial: a beginner's guide to interpreting magnetic susceptibility data with the Curie-Weiss law, Commun. Phys. 5, 95 (2022) | full_text | confirmed |
| C-009 | Z. Zang et al., Exchange Bias Effects in Ferromagnetic MnSb2Te4 down to a Monolayer, ACS Appl. Electron. Mater. 4, 3256 (2022) | abstract | confirmed |
| C-010 | E. Orujlu et al., Phase Equilibria of the MnTe-Sb2Te3 System and Synthesis of Novel Ternary Layered Compound MnSb4Te7, Phys. Chem. Solid State 22, 39 (2021) | abstract | confirmed |
| C-011 | E. N. Orujlu, Reinvestigation of the GeTe-Sb2Te3 pseudobinary phase diagram, Azerbaijan Chem. J. 95 (2025) | abstract | confirmed |
| C-012 | Corrigendum to the journal article, J. Magn. Magn. Mater. (doi:10.1016/j.jmmm.2026.174281) | metadata | unverified |

## Appendix C: Limits of this review

- The corrigendum (doi:10.1016/j.jmmm.2026.174281) was not read: publisher hosts refused or returned only a redirect page; OpenAlex and Semantic Scholar have no open copy or abstract; a web search found nothing.
- Supplementary Figs. S1–S10 and Tables S1–S2 were not obtained (no arXiv ancillary files; publisher unreachable).
- Refs. 26, 41, 46 and the sources C-004 and C-007 were read as abstracts only. The Critical finding I-2 rests partly on C-004 at abstract level.
- The ionic radii come from a software data table reproducing Shannon (1976); the original was not opened.
- Refs. 40, 43, 44, 57, 58 were not opened; refs. 28, 29, 32, 42, 56 have no identifier and were not checked.
- Values from figures were read from the embedded images; no numerical data were available.
- The DTA checklist item rests on unverified judgement.
