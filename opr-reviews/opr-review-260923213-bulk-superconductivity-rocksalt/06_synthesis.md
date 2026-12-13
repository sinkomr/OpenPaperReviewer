# Review of "Bulk Superconductivity in Rocksalt LaN1−x"

| | |
|---|---|
| Paper | arXiv:2609.23213, v1 (19 Sep 2026) |
| Notices on the paper | none found (arXiv landing page checked 2026-12-13) |
| Review | standard; 2026-12-13 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports polycrystalline LaN made by melting La under high-pressure N2 in a laser floating-zone furnace, a neutron-refined composition LaN0.94, DFT phonons in which stoichiometric rocksalt LaN is unstable and a N-deficient cell is stable, and superconductivity near 5.9 K, claimed to be the first bulk superconductivity in a rare-earth mononitride. The rocksalt structure, metallic transport, and a superconducting transition seen in resistance, ZFC shielding and heat capacity are established (B-01, D-01, D-03). That the superconductivity is bulk and belongs to LaN is established only in part. The heat-capacity anomaly is not quantified and, with the paper's own normal-state fit, the data fail an entropy balance (E-01). The ZFC shielding is not corrected for demagnetisation and the field-cooled data show no flux expulsion (E-05). The paper's main argument that La metal is excluded, an Hc2 "an order of magnitude" above type-I FCC La, is contradicted by a source showing La metal to be type-II with Hc2(0) ≈ 0.8 T at Tc ≈ 5.85 K (F-02). The single most important gap is the missing quantitative bulk test: an entropy-balanced specific-heat jump on a sample whose La-metal content is bounded.

**In plain language.** The authors made lanthanum nitride in a new way and found that it loses all electrical resistance and expels magnetic field below about 6 K. The measurements convincingly show superconductivity in their samples. What is less certain is whether the whole sample superconducts and whether the effect could partly come from small amounts of lanthanum metal, which superconducts at almost the same temperature. One argument the paper uses to rule out lanthanum metal does not hold, because lanthanum metal can also withstand magnetic fields of about this size.

## 2. What the paper establishes

- **Synthesis route (A-02, A-01).** A clearly described, repeatable route produces LaN directly from La metal under 3000 psi N2; the power figures are self-consistent.
- **Rocksalt structure (B-01, B-06).** Synchrotron and neutron patterns to high Q are fully indexed and fitted with flat residuals; a = 5.2990(2) Å. The neutron data are well suited to the question: the all-odd reflections of rocksalt LaN are nearly extinct, so an FCC-La admixture would be conspicuous, and none is visible (B-05, in a qualitative form).
- **Metallic normal state (D-01).** ρ(T) decreases monotonically from ~270 to ~115 µΩ cm.
- **Superconductivity in the samples (D-03).** Three probes agree on an onset near 5.9 K: zero resistance on a linear scale, near-complete ZFC shielding at 10 Oe, and a Cp anomaly. The transition shifts systematically with field (Fig. 5a).
- **Type-II behaviour and Hc2 (D-04, D-05).** Hc2(0) ≈ 1.15 T (GL fit of a stated zero-resistance criterion; ~1–1.6 T depending on model). With the paper's γe, the BCS thermodynamic field is ≈ 0.06 T, so κ is well above 1/√2.
- **DFT (C-01, C-03).** PBE band structures and an SQS phonon spectrum free of imaginary modes, with convergence tests in cutoff, k-mesh and supercell reported.
- **Comparisons with La compounds (F-03, F-05, F-06).** Hexagonal-La, LaO and La-chalcogenide Tc values are correctly quoted against opened sources.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails outright; each stands in a narrower form.

### 3.2 Major

**(a) The "bulk" superconductivity is not quantitatively demonstrated (E-01, E-05, G-03).** Fig. 4b shows an anomaly, but no jump size, entropy balance, sample mass or addenda is given. Read from the figure, Cp/T stays about 3.5–4 mJ mol⁻¹ K⁻² above the paper's own normal-state line (γe = 3.86, β = 0.29) from Tc down to 2.8 K; the excess entropy over that interval is about as large as the entire electronic entropy below 2.8 K, so entropy cannot balance unless the fitted normal state is wrong or a further contribution is present. The ZFC 4πχ ≈ −1.15 is uncorrected for demagnetisation [C-011] and measures shielding, which a connected minority phase can also give; the FC curve shows no expulsion. Resolution: Cp at µ0H ≥ 1.5 T to fix the normal state, an equal-entropy ΔC/γTc on an air-free sample, and demagnetisation-corrected shielding on a powdered portion of the same piece.

**(b) The Hc2 argument against La metal fails (F-01, F-02).** The paper compares LaN's Hc2 with FCC La's thermodynamic critical field (≈0.11 T [36], C-003) and calls FCC La type-I. An opened source reports that La is type-II, with µ0Hc2(0) = 0.8 T, κ(Tc) = 4.4 and Tc = 5.85 K for nominally pure (mixed α/β) La [C-001, Table 1], and dhcp La has κ ≈ 2.4 [C-002]. An Hc2 of 1.15 T therefore does not distinguish LaN from La inclusions, while FCC La's Tc (~5.5–6.0 K) is essentially that of LaN (F-04). The other evidence against La metal is qualitative: no FCC-La intensity in the neutron pattern (B-05) and an Ar-melted control that is not shown (A-04). The XRD specimen does contain ≈1 wt.% hexagonal La (B-03). A point in the paper's favour that it does not make: if intrinsic, the Cp anomaly is far larger than ≤1–2% of La metal could produce (E-01). Resolution: upper limits on La phases from two-phase refinements of the same specimens used for ρ, Cp and χ, plus Hc2 of the La control with the same criterion.

**(c) Stoichiometry and phase purity are stated more firmly than shown (B-02, B-03, B-05).** N occupancy 0.943(2) comes from a refinement whose correlations, absorption treatment and constraints are not reported; La is fixed at full occupancy; no chemical N/O analysis is given; Table I and Fig. 2 give different χ² for the same refinement; and the powders refined are not stated to be the pieces measured. "Phase-pure" holds for the neutron powder only. Resolution: the full refinement report and a gas-fusion N/O analysis on the measured batch.

**(d) The vacancy-stabilisation argument is suggestive, not established (C-02, C-04).** The imaginary polar TO mode in stoichiometric LaN (Fig. 3c) is computed without stated smearing and with Born charges for a semimetal; the stabilised case is one SQS cell (x ≈ 0.037), with no same-cell stoichiometric control and no concentration series. Resolution: phonons of La27N27 with identical settings, and smearing/functional tests.

## 4. Minor and cosmetic points

- D-02: transport and γ cannot "confirm" a semimetal (§I); the abstract says "metallic".
- A-03, G-04: comparisons with prior synthesis routes and a "threshold of phase stability" are asserted without comparator data.
- A-04, E-04, E-08: Ar-melted La control, repeated Cp runs and the exposure dependence of the PME are described but not shown; the M(H) data and the FCC-La XRD refinement (B-04) are also not shown.
- E-02, E-03: γe and β parameterise only 6–10 K data; the "small" jump is never quantified, and its suggested causes are untested.
- E-06, E-07: the positive FC signal is not tested against magnet remanence; the Fig. 4 caption's "Meissner state" is not what the FC data show.
- F-04: the FCC-La Tc range has no citation; an opened source gives ~6.0 K [C-001].
- G-01, G-02: the La-sublattice phonon mechanism is a hypothesis; the cited bulk-LaO paper argues that LaO is not a conventional phonon-mediated superconductor [C-008].
- Tc is quoted as 5.95 K (inset, abstract), 5.9 K (Fig. 4 caption) and 5.71 K (GL fit) without criteria.
- χ² = 3.27 (Table I) vs 3.35 (Fig. 2 caption) for the neutron refinement.
- Cosmetic: Methods lettering broken (no "C."; diffraction methods after "D."); "FZ" for field-cooled; "Ginzburg-Landua"; "La (HCP)" legend vs dhcp text; "1.000" La occupancy shown without noting it was fixed; Ref. [14] edition/year (Toth, 1971 monograph cited as Elsevier 2014).

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- [36] Johnson & Finnemore (abstract read): its critical fields come from free-energy differences, i.e. thermodynamic Hc; the abstract does not say FCC La is type-I. Supports in part.
- [40] Wang et al., bulk LaO (full text of the preprint): supports Tc ≈ 6 K, but argues against conventional BCS pairing in LaO. Supports in part.
- [38] Somenkov et al. (abstract): supports the ΘD values and enhanced anharmonicity of FCC La as cited.
- [39] Kaminaga et al. (abstract): supports LaO film SC (onset ~5 K) and the La-chalcogenide Tc values.
- [21] Veyssié et al. and [37] Smith & Luo: only records reached; could not be read. [42] and [44] likewise.
- Outside sources opened in this run: Soto et al. 2015 (full text) and Pan et al. 1980 (abstract) on La being type-II [C-001, C-002]; Prozorov & Kogan on demagnetisation [C-011].
- All 45 reference records were checked; none carries a notice; [14] and [25] have no identifier.

## 7. Methods

Synthesis is clearly described (Topic 1) but the specimen-to-measurement mapping and number of melts are not. Diffraction uses two complementary probes with full fits (Topic 2) but lacks detection limits and refinement details. Heat capacity is the weakest element (Topic 3): no mass, addenda, jump or entropy analysis, and a normal state that does not balance entropy. Magnetization (Topic 4) lacks volume, shape and remanence information. Transport (Topic 5) shows a clean transition and field dependence, with contact and Tc-criterion details missing. DFT (Topic 6) reports convergence tests but omits smearing and a same-cell control. The exclusion of La metal (Topic 7) relies on an Hc2 comparison that fails. No data are available (Topic 8).

## 8. What would settle the open questions

1. **Cp in a field above Hc2 (≥1.5 T) down to 2 K, on an air-free mounted piece of stated mass, with an equal-entropy ΔC/γTc** (settles E-01, E-02, E-03 and most of G-03).
2. **Quantified upper limits on FCC and dhcp La from two-phase refinements of the same pieces used for ρ, Cp and χ** (settles B-03, B-05, F-02 together with item 1).
3. Demagnetisation-corrected ZFC shielding, with sample dimensions, on the bulk piece and on a powdered portion (E-05).
4. Hc2 of the Ar-melted La control measured with the same contacts and criterion (F-02).
5. Refinement report with parameter correlations, and a gas-fusion N/O analysis (B-02).
6. Phonons of stoichiometric La27N27 with identical settings; smearing and functional tests (C-02, C-04).
7. FC curves at several fields after a magnet reset (E-06, E-08); Hall effect (D-02).

No finding is Critical; items 1 and 2 are the smallest set that would resolve the Major findings on the headline.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: synthesis by direct reaction in a high-pressure laser floating-zone furnace | established |
| B-01: rocksalt structure | established |
| B-02: stoichiometry LaN0.94 | established in part |
| B-03: phase-pure LaN (neutron); ≈1% hexagonal La (XRD) | established in part |
| C-02: stoichiometric rocksalt LaN dynamically unstable | established in part |
| C-04: dilute N deficiency stabilises rocksalt LaN | established in part |
| D-01: metallic | established |
| D-03: superconducting below Tc = 5.95 K | established |
| D-05: type-II superconducting ground state | established |
| E-01: heat capacity shows bulk SC | established in part |
| E-05: full superconducting volume fraction (ZFC) | established in part |
| G-03: first bulk superconducting rare-earth mononitride | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | La melts at <12% of LaN power | 1 | Supported | | High |
| A-02 | Synthesis in HP laser floating zone | 1 | Supported | | High |
| A-03 | Melt route more uniform than sintering | 2 | Unsupported | Minor | High |
| A-04 | Ar-melted La: dhcp, Tc ≈ 4.9 K | 1 | Unsupported | Minor | Medium |
| A-05 | LaN decomposes in air | 1 | Supported | | High |
| B-01 | Rocksalt structure | 1 | Supported | | High |
| B-02 | Stoichiometry LaN0.94 | 2 | Partially Supported | Major | Medium |
| B-03 | Phase-pure (neutron); 1% hex La (XRD) | 2 | Partially Supported | Major | High |
| B-04 | Nitride fits XRD better than FCC La | 1 | Supported | | Medium |
| B-05 | No FCC La in neutron data or trial runs | 2 | Partially Supported | Major | Medium |
| B-06 | a = 5.2990(2) Å | 1 | Supported | | High |
| C-01 | PBE: LaN and FCC La semimetals | 1 | Supported | | High |
| C-02 | Stoichiometric LaN dynamically unstable | 2 | Partially Supported | Major | Medium |
| C-03 | La27N26 SQS has no imaginary modes | 2 | Supported | | Medium |
| C-04 | N deficiency stabilises rocksalt | 2 | Partially Supported | Major | Medium |
| C-05 | [44] supports instability, P1 | 1 | Cannot Evaluate | Minor | Low |
| D-01 | Metallic transport | 1 | Supported | | High |
| D-02 | Measurements confirm semimetal | 2 | Unsupported | Minor | High |
| D-03 | SC below Tc = 5.95 K | 2 | Supported | | High |
| D-04 | Hc2(0) = 1.15 T, fit Tc 5.71 K | 1 | Supported | | Medium |
| D-05 | Type-II SC | 2 | Supported | | Medium |
| E-01 | Cp shows bulk SC | 2 | Partially Supported | Major | Medium |
| E-02 | γe = 3.86, β = 0.29 | 1 | Partially Supported | Minor | Medium |
| E-03 | Small jump: unconventional or degradation | 2 | Unsupported | Minor | Medium |
| E-04 | Multiple samples, identical jumps | 1 | Unsupported | Minor | High |
| E-05 | Full SC volume fraction (ZFC) | 2 | Partially Supported | Major | High |
| E-06 | Paramagnetic Meissner effect in FC | 1 | Partially Supported | Minor | Medium |
| E-07 | Meissner state; onsets consistent | 1 | Partially Supported | Minor | High |
| E-08 | PME from surface contamination | 2 | Unsupported | Minor | High |
| F-01 | Hc2 ≫ Hc of "type-I" FCC La | 1 | Partially Supported | Minor | Medium |
| F-02 | Hc2 distinguishes LaN from FCC La | 2 | Contradicted | Major | Medium |
| F-03 | Hex La Tc 4.8 K, lower than LaN | 1 | Supported | | Medium |
| F-04 | FCC La Tc 5.5–5.8 K | 1 | Partially Supported | Minor | Medium |
| F-05 | LaO Tc ≈ 6 K, similar La network | 1 | Supported | | Medium |
| F-06 | LaS/LaSe/LaTe Tc 0.8–1.5 K | 1 | Supported | | Medium |
| F-07 | Earlier LaN: no SC or filamentary | 1 | Cannot Evaluate | Minor | Low |
| G-01 | FCC-La sublattice mode drives pairing | 2 | Unsupported | Minor | Medium |
| G-02 | Shared La phonons, conventional BCS | 2 | Contradicted | Minor | Medium |
| G-03 | First bulk SC rare-earth mononitride | 2 | Partially Supported | Major | Medium |
| G-04 | LaN0.94 near stability threshold | 2 | Unsupported | Minor | Medium |

Counts: 15 Supported, 13 Partially Supported, 8 Unsupported, 2 Contradicted, 2 Cannot Evaluate (40 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Soto et al., precursor diamagnetism in La with Pr impurities, arXiv:1506.00512 (2015) | full_text | confirmed |
| C-002 | Pan et al., Heat capacity of high-purity lanthanum, Phys. Rev. B 21, 2809 (1980) | abstract | confirmed |
| C-003 | Johnson & Finnemore, Phys. Rev. 158, 376 (1967) [paper ref 36] | abstract | confirmed |
| C-004 | Veyssié et al., Phys. Lett. 14, 261 (1965) [21] | metadata | unverified |
| C-005 | Smith & Luo, J. Phys. Chem. Solids 28, 569 (1967) [37] | metadata | unverified |
| C-006 | Somenkov et al., Phys. Met. Metallogr. 101, 159 (2006) [38] | abstract | confirmed |
| C-007 | Kaminaga et al., JACS 140, 6754 (2018) [39] | abstract | confirmed |
| C-008 | Wang et al., JACS 148, 13309 (2026) [40], read as arXiv:2602.16783 | full_text | confirmed |
| C-009 | Young & Ziegler, JACS 74, 5251 (1952) [42] | metadata | unverified |
| C-010 | Chen et al., Comput. Mater. Sci. 200, 110779 (2021) [44] | metadata | unverified |
| C-011 | Prozorov & Kogan, Phys. Rev. Applied 10, 014030 (2018), read as arXiv:1712.06037 | full_text | confirmed |
| C-012 | Ziegler, Young & Floyd, JACS 75, 1215 (1953) [22] | metadata | unverified |
| C-013 | Sears, Neutron scattering lengths and cross sections, Neutron News 3, 26 (1992) | none | unverified |

## Appendix C: Limits of this review

- No supplementary material exists; several data sets are described but not shown (Ar-melted control, repeated Cp, PME exposure series, M(H), FCC-La XRD fit, trial runs).
- References [21], [22], [37], [42], [44] were reached only as bibliographic records (publisher pages returned HTTP 403); claims resting on them (C-05, F-07) are Cannot Evaluate. [36] was read only as an abstract.
- The neutron scattering-length reasoning behind B-01/B-05 and P-42 uses recalled values; the benchmark (C-013) could not be opened (host blocked), so it is marked unverified and is not the basis of any negative verdict.
- Heat-capacity and susceptibility values were read from the figures by eye (±0.3 mJ mol⁻¹ K⁻² for Cp/T); the entropy-balance argument and the La-fraction estimate in E-01 are reviewer calculations from those readings, the latter using a recalled γ of La.
- No raw data were available; nothing could be re-fitted.
- The search for earlier bulk superconductivity in other rare-earth mononitrides (G-03) was a single web search and is not exhaustive.
- The whole review ran in a single agent; no sub-agents were available in this tool session, so the Phase 7 check was not done by a fresh agent.
