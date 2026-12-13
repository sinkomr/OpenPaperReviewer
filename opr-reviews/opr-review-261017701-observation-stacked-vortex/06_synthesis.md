# Review of "Observation of stacked vortex structure with number controllable Majorana zero mode in Bi2Te3/FeTe heterojunction"

| | |
|---|---|
| Paper | arXiv:2610.17701, version v1 (13 Oct 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial: 11 of 12 outside sources opened and confirmed; 1 (C-012) record only |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

The Supplementary Materials and the Methods section to which the paper refers were not in the arXiv v1 PDF and no ancillary files were posted; six claims could not be evaluated for that reason (Appendix C).

## 1. Summary

The paper reports STM/STS on one-quintuple-layer Bi2Te3 islands grown on FeTe. Several of its observations are clear in the figures:

- a long-period moiré that modulates the inner superconducting gap;
- sixfold star-shaped vortices;
- in one vortex, a dispersing X-shaped set of bound states together with a zero-bias peak that does not split and has discrete side levels.

The headline interpretations go well beyond these data:

- that the vortex is "stacked", with one core in Bi2Te3 and one in a superconducting, topological FeTe layer;
- that the zero-bias peak is a Majorana zero mode, on "compelling" evidence;
- that every vortex measured hosts one;
- that the number of Majorana vortices is controlled by field and island size.

The most important reason is the evidence base. Spectra are shown for a single vortex, and nothing shown establishes that the buried FeTe superconducts. The zero-bias peak is followed in none of the usual ways: vortex statistics, tunnel coupling or temperature. The "number control" figure contains zero-bias maps only, with no spectra and no island-size series.

**In plain language.** The authors put a single atomic sheet of one material on top of another and looked at the tiny whirlpools of current (vortices) that form in a magnetic field. In one vortex they saw a signal of the kind expected from a Majorana mode, a long-sought particle-like state. But they show it in only one vortex, without the standard tests that separate it from ordinary look-alikes. Their claims that every vortex has one, that the number can be set at will, and that the vortex is built from two stacked layers are not backed by the data shown.

## 2. What the paper establishes

- **Moiré superlattice (A-05).** Topography and FFT (Fig. 1D–G) show a long-period moiré on the Bi2Te3 surface.
- **Moiré modulation of the inner gap (B-03, narrower form).** Fig. 1I shows the inner gap varying by about ±0.15 meV with the ~2.9 nm moiré period, clearly above the plotted error bars. This agrees with ref. 41 in the same heterostructure [C-003].
- **Gap energies (B-02).** The zero-field spectrum (Fig. 2I) shows two coherence peaks on each side near the quoted ±1.85 and ±2.92 meV, with a clean low-conductance gap. That spectrum is a useful zero-field control.
- **Star-shaped vortex (C-01).** Figs. 2A and 3A show a sixfold star with rays of ~40 nm.
- **Two families of vortex bound states (D-01, D-06, D-09).** In one vortex there is a quasi-continuous X-shaped branch 10–20 nm from the centre (Figs. 3B, 3F). There is also a zero-bias peak that stays unsplit across the core in two directions (Figs. 3B–E), with similar decay lengths of 10.7 and 11.3 nm along those directions (Figs. 3H–I).
- **Arithmetic and literature points.** The CdGM spacing for EF ~300 meV is unresolvable (D-03). One-QL Bi2Te3 has no gapless Dirac surface state, in line with refs. 48 and 42 [C-006, C-002] (E-03).
- **Data presentation.** The waterfall plots in Figs. 3C and 3E show the unprocessed linecut spectra behind the headline peak analysis.

## 3. Main problems

### 3.1 Critical

**Buried FeTe superconductivity and the "stacked" vortex (E-01, E-02).**

- *What is claimed.* The ZBCP branch comes from "the first FeTe layer which is also superconducting" (p. 6). The two branches form a "vertically stacked-core vortex" (p. 6, title).
- *What the evidence shows.* No measurement in the paper shows that the FeTe under the islands is superconducting. The paper's own bare-FeTe spectrum shows no coherence peaks (p. 4). The FeTe is said to become superconducting only through a Te-rich growth effect that "may" occur (p. 7, E-06). That effect is not measured.
- *The supporting source.* Ref. 56 shows superconductivity in FeTe after deliberate Te annealing [C-004]. It does not study FeTe under Bi2Te3.
- *Alternative.* One interfacial superconductor with two gaps and two families of bound states explains the data without stacking (D-10).
- *What would resolve it.* Spectra and vortices measured on FeTe exposed after the same growth; a Bi2Te3-thickness series; evidence placing each branch in a layer.

**"MZMs are observed in all measured vortices" (F-01).**

- *What the evidence shows.* No count of vortices, islands or fields is given, and spectra are shown for one vortex.
- *Comparison.* In Fe(Se,Te) the fraction of vortices with a zero-energy state is about 80% at 1 T and 40% at 3 T [C-007]. A 100% fraction would need the count behind it.
- *What would resolve it.* A table of all vortices measured, with their ZBCP status.

**Number-controllable Majorana vortices and the platform claim (F-03, F-04).**

- *What the evidence shows.* The only data are three zero-bias maps at 1.0, 1.5 and 2.0 T (Fig. 4B–D). They have no island outline and no spectra. No islands of different sizes are shown anywhere, although the text claims island-size control.
- *The platform claim (F-04).* It also rests on "stoichiometric" FeTe (A-02). Its composition is not measured, and the paper itself treats it as Fe1+yTe. It rests as well on confinement of superconductivity to islands (B-01), whose evidence is in missing Fig. S3.
- *What would resolve it.* For each configuration, spectra at every vortex, island outlines, and repeats on islands of several sizes.

### 3.2 Major

**Strength of the MZM evidence (D-08, D-07).**

- *What the evidence shows.* "Compelling spectroscopic evidence" rests on one vortex. Its ZBCP is ~0.5 meV wide, close to the stated 0.37 meV resolution. The five quoted levels give ratios of 2.3 ± 0.3. That favours integer spacing (2) over the half-odd alternative (5/3) by only about 2σ. The plotted L-2 markers in Fig. 3G sit near −2.3 to −2.5 meV, at the edge of the axis, not at the quoted −2.1 meV.
- *What the field normally adds.* Several established tests are absent: level ratios across many vortices with a trivial-vortex contrast [C-001], ZBCP fractions [C-007], and tunnel-coupling dependence [C-008].
- *Trivial alternative.* A zero-bias peak from unresolved CdGM states at small Δ/EF [C-009] is argued against by the peak not splitting, but not tested. In the closely related 1QL Bi2Te3/Fe(Te,Se), ref. 42 reported a split, NbSe2-like zero-bias peak and called the 1QL vortex trivial [C-002].
- *Narrower form that stands.* Features consistent with a vortex MZM in one vortex.

**Layer assignment of the X branch (D-02, D-10).**

- *The fit.* The BdG fit assigning the dispersive branch to Bi2Te3 is in missing Figs. S8A and S10. The quoted kF ~0.3 nm⁻¹ and EF ~300 meV imply ħvF ≈ 10 eV·Å, which is unusual. Figs. 3H–I instead use EF = 20 meV.
- *Internal tension.* The text appeals to "the large EF of the Dirac surface states" (p. 5) while also stating that 1QL Bi2Te3 has none (p. 6).
- *Origin of the second set.* The claim of "a different microscopic origin" (D-10) rests on spatial differences that a single vortex with two bands could also produce.

**Topological FeTe (E-04 to E-07).**

- The ARPES evidence (Figs. S6–S7) was not supplied.
- A Dirac-like crossing does not establish topology. First-principles work finds Dirac-cone-like bands in antiferromagnetic FeTe [C-011]; that is the reference listed as ref. 54 but not cited in the text.
- The proposed mechanism, Te-rich growth acting like Te annealing, is not measured.

**Second gap not shown modulated (B-03).** The abstract and introduction claim modulation of "two distinct superconducting gaps". Fig. 1I shows only the inner gap.

**Stoichiometry (A-02).** The constituents are non-alloyed compounds, but no composition or interstitial-Fe measurement is reported. The paper itself calls the FeTe Fe1+yTe, and its origin argument depends on the amount of interstitial Fe.

**Unevaluable foundations (A-01, B-01).** The 1QL thickness and the confinement of superconductivity to islands rest on material that was not supplied: the Methods section and Fig. S3.

## 4. Minor and cosmetic points

- A-03: the 7×√3 moiré cell (Fig. S2) differs from the √3×8 cell reported in ref. 41 for the same bilayer, and the paper does not comment [C-003].
- A-04: the step-flow growth claim rests on Fig. S3A, which was not supplied.
- C-02: the star shape is attributed to Fermi-surface anisotropy. Ref. 42 equally allows gap anisotropy [C-002].
- C-03, C-04: the non-dispersing QPI vector is not extracted (Fig. 2G), and the normal-state comparison (Fig. S8) is missing.
- D-04: the ZBCP height is about 1.4–1.7 times the conductance at ±10 mV, not "approximately twice" (Fig. 2I).
- D-05: the spacing is given as "about 0.7 meV", but the fitted spacings are 0.79–1.17 meV. Ref. 50, cited for integer CdGM states, reports half-odd levels [C-009].
- D-11: refs. 34 and 35 are cited for "consistent with Majorana zero modes". Ref. 35 concerns trivial s-wave CdGM states [C-005].
- E-08, F-05: these are statements of possibility (interface-driven topological superconductivity; braiding of Majorana edge modes) with no data behind them.
- Citation form: ref. 49 duplicates ref. 14. Ref. 54 is not called in the text, and "another group" (p. 6) is uncited.
- Fig. 3 does not state the field. Figs. 2A and 3A may or may not show the same vortex.
- How the "~0.37 meV" resolution was obtained is not stated.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Seven references were read in depth:

- **Ref. 41 [C-003]: supports.** Moiré gap modulation in the same system.
- **Ref. 51 [C-001]: supports in part.** It supports the integer criterion, but over seven vortices with a trivial contrast, which the paper does not reproduce.
- **Ref. 50 [C-009]: supports in part.** Discrete CdGM states, but half-odd levels, not integer.
- **Ref. 42 [C-002]: supports in part.** The star shape is consistent with it, but the source allows gap anisotropy and found 1QL vortices trivial.
- **Ref. 56 [C-004]: supports in part.** Te-annealed FeTe superconducts; it says nothing about FeTe under Bi2Te3.
- **Ref. 35 [C-005]: does not support** its use for MZMs.
- **Ref. 48 [C-006]: could not access** the full text. The abstract supports the 1QL thickness limit only.

Outside sources were used as benchmarks: refs. 25 [C-007] and 54 [C-011], and the uncited Zhu et al. 2020 [C-008]. Ref. 34 (Caroli et al. 1964) was reached only as a record [C-012].

## 7. Methods

1. **STM acquisition.** Setpoints and modulation are reported consistently. The resolution, setpoint and tip dependence, and temperature dependence of the ZBCP are not shown.
2. **Growth and characterisation.** The moiré is well shown. Thickness, composition and interstitial Fe are not.
3. **Fitting.** Model forms, fixed parameters (Δ = 4.4 meV, EF = 20 meV), residuals and the integer-versus-half-odd test are missing.
4. **Replication.** This is the main gap: one vortex with spectra, and no counts.
5. **Controls.** There is a good zero-field gap spectrum. Trivial-vortex, exposed-FeTe and thickness controls are absent.
6. **Consistency.** Δ, EF, kF, the level spacing and the ZBCP amplitude are each given inconsistently somewhere in the paper.
7. **Availability.** The Methods section and supplement are missing from v1, and data are available only on request.

## 8. What would settle the open questions

Most decisive first. Items 1–3 are the smallest set that would resolve the Critical findings.

1. **(Critical: F-01, F-03, F-04, D-08)** Spectra of every vortex measured, giving the number of vortices, islands and fields, the fraction with a ZBCP, and the level ratios of each, including the vortices in Fig. 4B–D with island outlines.
2. **(Critical: E-01, E-02)** A direct test of buried-FeTe superconductivity: spectra and vortices on FeTe exposed after the same Bi2Te3 growth, or a Bi2Te3-thickness series that separates the two branches by layer.
3. **(Critical: F-03, F-02)** Vortex configurations on islands of several measured sizes, at fixed field.
4. The ZBCP as a function of tunnel coupling and temperature [C-008].
5. The supplementary material and Methods: Fig. S3 (edges, thickness), S6–S7 (ARPES), S8/S10 (BdG fit), the growth parameters, and an interstitial-Fe count before and after Bi2Te3 growth.
6. Both gaps extracted along the moiré, and a consistent table of Δ, EF and kF assigned to layers.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: moiré superlattice resolved | established |
| B-01: superconductivity confined to Bi2Te3 islands | not established (evidence not supplied) |
| B-03: moiré modulates two distinct gaps | established in part (inner gap only) |
| D-01: dispersive X-shaped branch | established |
| D-02: X branch originates in the Bi2Te3 layer | not established (evidence not supplied) |
| D-06: unsplit ZBCP across the core | established |
| D-07: five levels in an integer sequence | established in part |
| D-08: compelling spectroscopic evidence for MZMs | established in part (MZM-consistent features in one vortex) |
| D-10: second set has a different microscopic origin | established in part (two distinct families of states) |
| E-01: branch from a superconducting FeTe layer | not established |
| E-02: vertically stacked-core vortex | not established |
| F-01: MZMs in all measured vortices | not established |
| F-02: number tuned by field and island size | established in part (vortex count rises with field) |
| F-03: one, two and three Majorana vortices realised | not established |
| F-04: platform for isolated and few-vortex Majorana configurations | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 20 UC FeTe + 1QL Bi2Te3 | 1 | Cannot Evaluate | Major | Medium |
| A-02 | Stoichiometric interface | 2 | Partially Supported | Major | High |
| A-03 | 7×√3 moiré | 1 | Partially Supported | Minor | Medium |
| A-04 | Step-flow islands | 1 | Cannot Evaluate | Minor | Medium |
| A-05 | Moiré resolved in topography/FFT | 1 | Supported | none | High |
| B-01 | SC confined to islands | 2 | Cannot Evaluate | Major | Medium |
| B-02 | Gaps ±1.85, ±2.92 meV; dip ±4.4 meV | 1 | Supported | none | Medium |
| B-03 | Moiré modulates two gaps | 2 | Partially Supported | Major | High |
| C-01 | Star-shaped vortex | 1 | Supported | none | High |
| C-02 | Star from Fermi-surface anisotropy | 2 | Partially Supported | Minor | Medium |
| C-03 | Common sixfold non-dispersing QPI | 1 | Partially Supported | Minor | Medium |
| C-04 | Pair-breaking QPI origin | 2 | Cannot Evaluate | Minor | Low |
| D-01 | X-shaped dispersive branch | 1 | Supported | none | High |
| D-02 | X branch from Bi2Te3 (kF, EF) | 2 | Cannot Evaluate | Major | Medium |
| D-03 | Spacing 0.03 meV below resolution | 1 | Supported | none | Medium |
| D-04 | ZBCP 0.5 meV, ~2× amplitude | 1 | Partially Supported | Minor | Medium |
| D-05 | Side peaks, spacing ~0.7 meV | 1 | Partially Supported | Minor | High |
| D-06 | Side peaks fade, ZBCP unsplit | 1 | Supported | none | Medium |
| D-07 | Five levels, integer sequence | 2 | Partially Supported | Major | Medium |
| D-08 | Compelling evidence for MZMs | 3 | Partially Supported | Major | Medium |
| D-09 | ZBCP decay length isotropic | 1 | Supported | none | Medium |
| D-10 | Different microscopic origin | 2 | Partially Supported | Major | Medium |
| D-11 | Refs. 34, 35 for MZM consistency | 1 | Unsupported | Minor | Medium |
| E-01 | Branch from superconducting FeTe | 3 | Unsupported | Critical | Medium |
| E-02 | Vertically stacked-core vortex | 3 | Unsupported | Critical | Medium |
| E-03 | 1QL Bi2Te3 cannot supply topology | 1 | Supported | none | Medium |
| E-04 | Dirac-like ARPES in Te-annealed FeTe | 2 | Cannot Evaluate | Major | Low |
| E-05 | FeTe topologically non-trivial | 3 | Unsupported | Major | Medium |
| E-06 | Te-rich growth acts as Te annealing | 2 | Unsupported | Major | High |
| E-07 | Topological FeTe is MZM origin | 3 | Unsupported | Major | Medium |
| E-08 | Interface regulation enables TSC | 2 | Unsupported | Minor | High |
| F-01 | MZMs in all measured vortices | 3 | Unsupported | Critical | High |
| F-02 | Number tuned by field and island size | 2 | Partially Supported | Major | High |
| F-03 | One, two, three Majorana vortices | 3 | Unsupported | Critical | High |
| F-04 | Platform for few-vortex Majorana configurations | 3 | Unsupported | Critical | High |
| F-05 | Tunable MEMs for braiding | 3 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kong et al., Nat. Phys. 15, 1181 (2019) | full_text | confirmed |
| C-002 | Chen et al., PRB 108, 184512 (2023) | full_text | confirmed |
| C-003 | Wang et al., Nature 652, 335 (2026) | full_text | confirmed |
| C-004 | Yan et al., Nature 652, 342 (2026) | full_text | confirmed |
| C-005 | Hayashi et al., PRL 80, 2921 (1998) | full_text | confirmed |
| C-006 | Li et al., Adv. Mater. 22, 4002 (2010) | abstract | confirmed |
| C-007 | Machida et al., Nat. Mater. 18, 811 (2019) | full_text | confirmed |
| C-008 | Zhu et al., Science 367, 189 (2020) | full_text | confirmed |
| C-009 | Chen et al., Nat. Commun. 9, 970 (2018) | full_text | confirmed |
| C-010 | Qin et al., Nano Lett. 20, 3160 (2020) | abstract | confirmed |
| C-011 | Zhao et al., J. Phys. Condens. Matter 34, 325801 (2022) | abstract | confirmed |
| C-012 | Caroli et al., Phys. Lett. 9, 307 (1964) | metadata | unverified |

## Appendix C: Limits of this review

- **Not supplied.** The Supplementary Materials (Figs. S2, S3A–F, S4A, S6, S7, S8/S8A, S10, S11 and the "alternative scenarios" discussion) and the Methods section were not in arXiv v1, and there were no ancillary files. A-01, A-04, B-01, C-04, D-02 and E-04 could not be evaluated for this reason. Other verdicts may change once the material is available.
- **Data.** The raw STM data were not available, so values were read from the figures. In particular, the ZBCP height in Fig. 2I and the L-2 marker positions in Fig. 3G were read from rendered images and are approximate.
- **References.** Ref. 48 was read as an abstract only. Ref. 34 was reached as a bibliographic record only. Refs. 43, 47, 52, 53 and 55 were not opened; no verdict rests on them.
- **Recall.** The typical Dirac velocity of Bi2Te3 surface states mentioned in D-02 is from recall and was not verified in this run. The D-02 verdict (Cannot Evaluate) does not rest on it.
- **Single agent.** The review was run by a single agent with no sub-agents, so Phase 7 was not done in a fresh context.
