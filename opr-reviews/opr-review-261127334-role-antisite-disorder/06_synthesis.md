# Review of "Role of antisite disorder in dictating the Ising anisotropy and ferromagnetic ground state of NdGaSi"

| | |
|---|---|
| Paper | arXiv:2611.27334, v1 (20 Nov 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-12; only v1, no ancillary files) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper argues that random Ga/Si occupation in NdGaSi gives Nd an average D2d site, which removes the m = ±2 crystal-field terms present at the C2v site of Al/Si-ordered NdAlSi, yielding a ~97% pure |±7/2⟩ ground doublet whose rigidity selects k = 0 ferromagnetism instead of NdAlSi's incommensurate ferrimagnetism. The experimental part holds: NdGaSi orders as a collinear k = 0 ferromagnet along c at ≈ 11 K with strong Ising anisotropy, and its average structure is centrosymmetric with a D2d Nd site. The crystal-field part does not: the reported parameters do not reproduce the susceptibility curves plotted as their fit, and the ground state they give carries 2.46 µB, while the paper measures 2.9–3.03 µB, more than any ≥ 97% |±7/2⟩ doublet can carry. The causal step from ground-state purity to the choice of ferromagnetism is argued, not modelled, and the paper's own cited sources give exchange-based explanations it does not exclude. The most important reason: the headline ground-state composition is inconsistent with the paper's own moment data (E-04).

**In plain language.** The authors compare two nearly identical magnetic compounds, one with an orderly arrangement of non-magnetic atoms and one where those atoms are randomly mixed. They show convincingly that the mixed one is a simple ferromagnet with moments locked along one axis. Their explanation, a very "pure" quantum state of the neodymium ion that makes the moment rigid, rests on a model fit whose numbers do not match the paper's own measurements of how large the moment is. Whether disorder really chooses the magnetic order through this route, or through changes in the magnetic interactions between ions, is not yet shown.

## 2. What the paper establishes

- **Average structure and site symmetry.** NdGaSi is I41/amd with complete Ga/Si mixing (A-01, from [46], C-004), so the average Nd site is D2d and the average CEF Hamiltonian has no m = ±2 terms (A-03, A-04, A-05). NdAlSi needed neutron diffraction plus SHG to establish I41md (A-07).
- **Magnetic order.** A bulk transition at ≈ 11 K seen in Cp, χ and neutrons (B-01, C-04); k = 0, commensurate, collinear FM with moments along c (C-03, C-09), with the k = 0 FM model chosen by symmetry analysis (Table I). Ordered moment ≈ 3 µB (C-06, narrower form), consistent with the 2.9 µB magnetization (B-02, C-08).
- **Anisotropy.** Strong Ising anisotropy along c from M(B), χ and neutrons (B-06); NdAlSi's metamagnetic steps match [20] (B-05, C-002).
- **XAS.** Same Nd valence in both compounds (D-01); much weaker EXAFS in NdGaSi (D-02) and distinct Nd–Al/Nd–Si distances in NdAlSi (D-04).
- **Internal arithmetic of the CEF section.** Tables IV and V agree; the moments and g ratios (E-10), the perturbative coupling numbers and Fig. 6 (F-03, F-04), the transcription of the NdAlSi parameters from [50] (F-02, C-001), the charge-cloud shapes (E-12), the agreement with Cm and the entropy (E-05, E-06) were all reproduced by the reviewer's recalculation (05_methods.md).
- **Methods done well.** The paper measures both compounds side by side (M(B), XAS), uses symmetry analysis for the magnetic structure, combines thermodynamic and microscopic probes for the transition, and states its fixed parameters (B6m = 0) and the AI-assisted origin of its code.

## 3. Main problems

### 3.1 Critical

**(a) The ~97% |±7/2⟩ ground state is inconsistent with the measured moment, and the reported fit does not reproduce the susceptibilities (E-04, E-02; also G-02, E-08).** A doublet that is ≥ 97% |±7/2⟩ carries at most ≈ 2.55 µB; the paper's own value is 2.46 µB (Sec. IV.B). The measured moments are 2.9 µB (Fig. 1a, 2 K) and 3.031 µB (Table II, 5 K). With the paper's own CEF and molecular-field model, a c-axis field cannot raise the moment of this doublet appreciably (2.50 µB at 9 T, 2 K; 05_methods.md). The paper calls the difference "slightly smaller" and attributes it to the point-charge model, but its CEF parameters are free fit parameters and exchange is included (E-08). In addition, the Table IV parameters do not reproduce the susceptibility curves plotted as the fit in Fig. 4b (E-02): they give nearly parallel 1/χ lines above 150 K (300 K: 1.73 and 1.87 ×10² mol Oe/emu), whereas the figure shows 1.33 and 2.03, an anisotropy no level scheme confined below ~90 K can produce. The sixth-order terms were fixed to zero and uniqueness is deferred to the missing SI (E-01). *Resolve by:* INS on NdGaSi; the parameter set actually used for Fig. 4b with χ0 values; a refit with B60, B64 free and with the ordered moment as a constraint.

**(b) The mechanism "purity → rigid moment → k = 0 FM" is not shown (F-09, G-01; with F-06).** No exchange for NdGaSi is measured or computed; the paper itself states that whether NdGaSi's exchange keeps the finite-q tendency "is not resolved by the present experiments" (p. 12). A rigid Ising doublet does not penalise collinear k ≠ 0 Ising structures: NdAlSi's own low-temperature state is a collinear Ising up-down-down structure with full moment on every site [20] (C-002). The paper's cited theory [15] finds that a 50/50 Al/Si alloy shifts J(q) toward ferromagnetism even without single-ion anisotropy (C-003), and the authors' earlier work [46] attributes NdGaSi's FM to weaker 4f–4p hybridization favouring RKKY (C-004). These exchange-based alternatives are not discussed. *Resolve by:* exchange constants for NdGaSi (INS spin waves or DFT J(q)) and a CEF + exchange calculation comparing FM and modulated states for both compounds.

### 3.2 Major

- **Average vs local symmetry (A-06, E-11).** D2d is the average Nd site symmetry; each Nd sees a random Ga/Si arrangement (Ga and Si are not isoelectronic), so local m = ±2 and odd-m terms are expected. The fit imposed the D2d form, so it cannot "confirm" it (E-11).
- **Not a single-variable comparison (A-08).** Ga vs Al differ in size and p-orbital hybridization ([46], C-004), and lattice distances differ (Table III).
- **NdAlSi mechanism (F-05, F-06).** NdAlSi's modulated order is predominantly Ising along c with an in-plane component of 0.14(5) µB [20]; transverse CEF mixing is not what accommodates it.
- **EXAFS as evidence of a D2d local environment (D-05).** The mixed Ga/Si path model averages the two scatterers, returns two distances ≈ 5σ apart and is not compared with a D2d-constrained fit; it supports a disordered average structure, not a D2d local site.
- **Uniqueness of the fit (E-01)** — in the missing SI; Cannot Evaluate.
- **Explanation of the moment deficit (E-08)** — does not apply to the method used.
- **Conclusion sentence (G-02)** — the GS does not account for the measured moment; the FOMT is not modelled.

## 4. Minor and cosmetic points

- B-03: "first-order" for the 7.9 T step is not demonstrated (no up/down sweeps); B-04: Bc "directly measures" the anisotropy barrier is not shown.
- C-05: agreement factors for alternative magnetic models not reported; C-06: mc = 3.031 µB has no uncertainty, GoF 6.27, wR 22.5%; C-07: ma = mb = 0 is imposed by the I41/am′d′ model, not refined.
- D-03, D-06 (and D-05, Major, §3.2): EXAFS fit statistics (R range, S0², R-factor, N_idp vs variables) missing; Ga and Si fitted as one scatterer; room temperature only; the fit returns Ga/Si1 and Ga/Si2 distances ≈ 5σ apart; "restoration of the inversion center" refers to the crystal, not the Nd site (which is D2d).
- E-07: at 15 K the B ∥ c calculation lies ≈ 7% below the data at 9 T, and the reviewer's recalculation with Table IV gives a lower value still (1.98 µB vs plotted ≈ 2.28).
- E-09: Sample 2 (same batch) in SI only.
- F-01: [50] fitted nine parameters to two resolved INS peaks plus Cm and χ; "determined" overstates it.
- F-07: "Dij = 0" overstated; the uniform DMI is absent.
- F-08: the "order of magnitude" DMI/SX ratio was not found in the version of [15] read; F-11: [15] finds PrAlSi's FM from exchange even without anisotropy.
- F-10: EXAFS does not identify the C2v site symmetry; it is consistent with it.
- G-03: generalisation to other families is untested speculation.
- Phonon subtraction with unscaled LaGaSi; LaGaSi exceeds NdGaSi at ≈ 100–250 K (Fig. 4a).
- Incomplete references: [15] lacks article number L201108; [24], [29], [39] lack article numbers; [30] lacks volume/article number; [45] "gdgasi" capitalisation.
- The SI [58] is cited for several results but is not on arXiv.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- [50] Yang et al. (C-001, full text via arXiv): supports in part. The NdAlSi parameters and 76% |±9/2⟩ GS are transcribed correctly; "determined all nine" overstates how two INS peaks constrain nine parameters.
- [20] Gaudet et al. (C-002, arXiv v1 full text; published version abstract only): supports the NdAlSi structure and phases as cited; its finding that NdAlSi's order is locally Ising d-u-u undercuts the paper's mechanism.
- [15] Bouaziz et al. (C-003, arXiv v1 full text): supports in part. SX origin and weak DMI as cited; the alloy calculation favouring FM is an alternative the paper does not discuss.
- [46] Saraswati et al. (C-004, arXiv full text): supports the structure, TC, easy axis and AHC; its hybridization/RKKY explanation of FM is a second unaddressed alternative.
- [36] Darone et al. (C-005): could not access (metadata only; closed access).

## 7. Methods

- CEF determination (Topic 1): gap — bulk-only fit, B6m fixed, no uncertainties, parameters inconsistent with Fig. 4b.
- Moment consistency (Topic 2): SCND and M(B) agree with each other (sound); both exceed the CEF ground-state maximum (gap).
- Neutron diffraction (Topic 3): sound for the qualitative k = 0 FM structure; gaps in model comparison and moment uncertainty.
- EXAFS (Topic 4): qualitative difference clear; quantitative fit under-documented.
- Magnetometry and Cp (Topic 5): transition well established; normalisation, demag and phonon-subtraction details missing.
- Samples and disorder (Topic 6): average structure established; local disorder not characterised.
- Availability (Topic 7): no data or code; SI not public.

## 8. What would settle the open questions

1. **INS on NdGaSi** to measure the CEF levels and ground-state composition directly (resolves 3.1(a); also A-06, E-01, E-11). *Part of the smallest set for the Critical findings.*
2. **The parameter set and χ0 values actually used for Fig. 4b**, with the CEF curves regenerated from Table IV (E-02). *Part of the smallest set.*
3. **Exchange constants for NdGaSi** (INS spin waves, or DFT J(q) for NdGaSi) plus a CEF + exchange calculation comparing FM and modulated states for both compounds (resolves 3.1(b); F-06, F-09, G-01). *Part of the smallest set.*
4. A controlled disorder series (NdAl(1−x)GaxSi, or annealed vs quenched crystals) (A-08, G-01).
5. Magnetic refinement table for all Table I models with uncertainties on mc (C-05–C-07).
6. Full EXAFS fit statistics, separate Ga/Si paths, low-temperature data (D-03–D-06).
7. The SI: 300 K structural comparison, uniqueness analysis, Sample 2 (A-02, E-01, E-09).
8. Up/down M(B) sweeps through 7.9 T (B-03).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: NdGaSi is I41/amd with complete Ga/Si disorder | established |
| A-03: Nd at 4b with D2d site symmetry | established |
| A-04: D2d forbids all m = ±2 Stevens operators | established |
| A-05: disorder stabilises the centrosymmetric structure | established |
| A-06: disorder raises the Nd site symmetry to D2d (for the CEF) | established in part |
| B-01: transition at TC ≈ 11 K | established |
| B-06: Ising anisotropy along c | established |
| C-03: no superlattice reflections, k = 0 | established |
| C-09: commensurate collinear uniaxial FM along c | established |
| D-04: NdAlSi EXAFS bond-length spread ≈ 0.22 Å | established |
| D-05: NdGaSi narrow 0.045 Å spread reflects D2d | established in part |
| E-02: CEF fit reproduces χ along both axes and Cm | contradicted |
| E-04: GS doublet ~97% pure \|±7/2⟩ | contradicted |
| F-02: NdAlSi GS strongly mixed (≈ 76% \|±9/2⟩) | established |
| F-09: GS purity makes the moment rigid, selecting k = 0 FM over INC FIM | not established |
| G-01: antisite disorder selects between magnetic ground states via CEF purity | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | I41/amd with complete Ga/Si mixing | 1 | Supported | none | Medium |
| A-02 | 300 K SCND prefers disordered model (SI) | 2 | Cannot Evaluate | Minor | Low |
| A-03 | Nd at 4b, D2d | 1 | Supported | none | High |
| A-04 | S4 forbids m = ±2 operators | 1 | Supported | none | High |
| A-05 | Disorder stabilises I41/amd | 2 | Supported | none | Medium |
| A-06 | Disorder raises Nd site symmetry to D2d | 2 | Partially Supported | Major | Medium |
| A-07 | NdAlSi structure from SCND + SHG | 1 | Supported | none | High |
| A-08 | Pair is a clean test of disorder | 2 | Partially Supported | Major | Medium |
| B-01 | Transition at 11 K | 1 | Supported | none | High |
| B-02 | Easy-axis saturation 2.9 µB | 1 | Supported | none | High |
| B-03 | First-order transition at 7.9 T, B ∥ a | 1 | Partially Supported | Minor | Medium |
| B-04 | Bc directly measures anisotropy barrier | 2 | Partially Supported | Minor | Medium |
| B-05 | NdAlSi MMTs at 0.1 and ~5 T | 1 | Supported | none | High |
| B-06 | Ising anisotropy along c | 1 | Supported | none | High |
| B-07 | NdGaSi FM, AHC ≈ 1730; NdAlSi INC FIM | 1 | Supported | none | High |
| C-01 | 300 K reflections indexed in I41/amd | 1 | Supported | none | Medium |
| C-02 | Magnetic intensity on nuclear positions | 1 | Supported | none | High |
| C-03 | No satellites, k = 0 | 2 | Supported | none | Medium |
| C-04 | Long-range order | 1 | Supported | none | High |
| C-05 | I41/am′d′ best agreement | 2 | Partially Supported | Minor | Medium |
| C-06 | mc = 3.031 µB | 2 | Partially Supported | Minor | Medium |
| C-07 | No in-plane canting | 2 | Partially Supported | Minor | Medium |
| C-08 | SCND moment agrees with Msat | 1 | Supported | none | Medium |
| C-09 | Commensurate collinear uniaxial FM | 2 | Supported | none | High |
| D-01 | Nd3+ in both compounds | 1 | Supported | none | Medium |
| D-02 | Weaker EXAFS in NdGaSi | 1 | Supported | none | High |
| D-03 | Weaker EXAFS from static disorder | 2 | Partially Supported | Minor | Medium |
| D-04 | NdAlSi bond spread 0.22 Å | 2 | Supported | none | Medium |
| D-05 | NdGaSi 0.045 Å spread reflects D2d | 2 | Partially Supported | Major | Medium |
| D-06 | Larger σ² from static disorder | 2 | Partially Supported | Minor | Medium |
| E-01 | Fit uniqueness (SI) | 2 | Cannot Evaluate | Major | Low |
| E-02 | Fit reproduces χ along both axes | 2 | Contradicted | Critical | Medium |
| E-03 | B20 agrees with Eq. 5 estimate | 1 | Supported | none | Medium |
| E-04 | GS ~97% \|±7/2⟩ | 2 | Contradicted | Critical | Medium |
| E-05 | Levels agree with Cm | 2 | Supported | none | Medium |
| E-06 | Entropy R ln 2 and R ln 10 | 1 | Supported | none | Medium |
| E-07 | M(B) at 15 K validates scheme | 2 | Partially Supported | Minor | Medium |
| E-08 | Moment deficit is a point-charge limitation | 2 | Unsupported | Major | High |
| E-09 | Sample 2 reproduces parameters (SI) | 1 | Cannot Evaluate | Minor | Low |
| E-10 | mc 2.46, ma 0.13 µB, gc/gab ≈ 19 | 1 | Supported | none | High |
| E-11 | Fit confirms effective D2d CEF | 2 | Unsupported | Major | High |
| E-12 | Charge-cloud shapes | 1 | Supported | none | Medium |
| F-01 | INS determined all nine NdAlSi parameters | 2 | Partially Supported | Minor | High |
| F-02 | NdAlSi GS ≈ 76% \|±9/2⟩ | 2 | Supported | none | High |
| F-03 | Perturbative coupling numbers | 1 | Supported | none | High |
| F-04 | Mixing connectivity decisive | 2 | Supported | none | High |
| F-05 | C2v mixing lets NdAlSi moments cant | 2 | Partially Supported | Major | Medium |
| F-06 | CEF purity penalises canting and modulation | 3 | Unsupported | Major | Medium |
| F-07 | No DMI in NdGaSi | 1 | Partially Supported | Minor | Medium |
| F-08 | DMI ≥ 10× smaller, irrelevant to q | 2 | Partially Supported | Minor | Medium |
| F-09 | GS purity selects k = 0 FM | 3 | Unsupported | Critical | Medium |
| F-10 | EXAFS identifies C2v origin | 2 | Partially Supported | Minor | High |
| F-11 | [15]: CEF decides FM vs helical | 1 | Partially Supported | Minor | High |
| G-01 | Disorder selects magnetic GS via CEF purity | 3 | Unsupported | Critical | Medium |
| G-02 | GS accounts for moment and FOMT | 2 | Contradicted | Major | Medium |
| G-03 | Principle may apply to other families | 3 | Unsupported | Minor | High |

Totals: 27 Supported, 17 Partially Supported, 6 Unsupported, 3 Contradicted, 3 Cannot Evaluate (56 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Yang et al., PRB 112, 054439 (2025) [50], arXiv:2508.10675 | full_text | confirmed |
| C-002 | Gaudet et al., Nat. Mater. 20, 1650 (2021) [20], arXiv:2012.12970v1 | full_text | confirmed |
| C-003 | Bouaziz et al., PRB 109, L201108 (2024) [15], arXiv:2311.07256v1 | full_text | confirmed |
| C-004 | Saraswati et al., PRM 10, L031202 (2026) [46], arXiv:2504.12784v2 | full_text | confirmed |
| C-005 | Darone et al., JSSC 201, 191 (2013) [36] | metadata | unverified |
| C-006 | Walter, JPCS 45, 401 (1984) [86] (Phase 1 benchmark for P-45) | metadata | unverified |

## Appendix C: Limits of this review

- The Supplementary Information [58] was not supplied and is not on arXiv; A-02, E-01 and E-09 are Cannot Evaluate, and parts of B-01 and E-02 (χ0 values, Fig. S2) could not be seen.
- [20] and [15] were read as arXiv preprints; the published versions (Nat. Mater., PRB Letter) were reached only as abstract (Nature) or not opened, and may differ in wording.
- [36] and [86] were reached only as bibliographic records.
- References [37], [38], [59], [89] and others cited in passing were not opened; verdicts that mention them (B-04, E-08) rest on the paper's own text.
- No raw data were available; values from Fig. 4b and 4d were read from the rendered figures (±0.05 in the plotted units), which is sufficient for the differences reported but not for fine comparison.
- The reviewer's CEF recalculation uses standard Stevens-operator conventions; a different convention for O44 or for the molecular field would change E-07's numbers but not the conclusions of E-02 and E-04, which follow from the level energies and the J = 9/2 matrix elements.
- The run had no tool for spawning sub-agents; all phases, including Phase 7, were done by one agent (see 07_verification.md).
