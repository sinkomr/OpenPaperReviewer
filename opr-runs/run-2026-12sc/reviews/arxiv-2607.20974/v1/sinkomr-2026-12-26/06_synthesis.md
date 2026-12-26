# Review of "Evidence for fully-gapped superconductivity in BCS superconductor NiBi3"

| | |
|---|---|
| Paper | arXiv:2607.20974v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Values read from figures were digitised or read from the images embedded in the PDF.

## 1. Summary

The paper reports magnetisation, resistivity and tunnel-diode-oscillator (TDO) penetration-depth measurements on NiBi3 crystals and concludes that NiBi3 is a type-II, fully gapped s-wave superconductor with 2∆0/kBTc ≈ 4.07, moderately strongly coupled and in the dirty limit. The transition near 4 K, type-II behaviour and Hc2 far below the Pauli limit are shown. A full gap is consistent with these data and with earlier µSR and Andreev-reflection studies. The paper's own gap values are not established, and so neither is the coupling strength. The main reason: the curves presented as BCS fits to the superfluid density do not follow from the equations the paper states. In Fig. 5a the "4.07" curve crosses the "3.53" curve, which two s-wave BCS curves cannot do. Earlier work does not settle the coupling strength either: the paper's own ref. [23] reports 3.51, the weak-coupling value.

**In plain language.** The authors measured how a superconductor made of nickel and bismuth responds to magnetic fields as it is cooled. The basic behaviour they report is there. But the graphs used to put a number on how strongly its electrons pair up do not match the formulas the paper says were used. The full gap agrees with earlier work; how strongly the electrons pair is disputed there, and the new numbers should not be relied on yet.

## 2. What the paper establishes

- A superconducting transition near 4.0 K, seen by resistivity, magnetisation and TDO, with a resistive width of about 0.2 K (A-02, A-07, D-02).
- Upper critical fields below 1 T, well under the 7.4 T Pauli estimate, with anisotropy of about a factor of two between field along and across the needle axis (B-02; B-01 in part).
- Type-II superconductivity: κ is far above 1/√2 under any of the corrections discussed here (B-08).
- The quoted µSR gap value of 4.2 agrees numerically with the quoted 4.07 (E-04); Andreev reflection (ref. [23]) gives 3.51 [C-013].
- Measuring Hc2 for two orientations and showing TDO data through the whole transition are useful parts of the data set.

## 3. Main problems

### 3.1 Critical

#### I-1: The superfluid-density fits, gap values and coupling strength do not follow from the stated analysis (C-01, E-01, E-02, E-03)

**Fig. 5a.** Equations (5) and (6) give a higher superfluid density at every temperature below Tc for a larger gap. The red curve labelled 4.07 lies above the green 3.53 curve below T/Tc ≈ 0.72 and below it above. At T/Tc = 0.8 it reads 0.34, against 0.47 from the equations for 4.07 and 0.39 for 3.53. The green curve matches this review's 3.53 calculation to about 0.03.

**The plotted points.** Eq. (11) applied to the ∆λ in the figure's own inset, with λ(0) = 181.8 nm, gives 0.07 at T/Tc = 0.875 and 0.01 at 0.95; the figure shows 0.16 and 0.06. The two agree up to about 0.75, so no single λ(0) reconciles them (about 330 and 550 nm would be needed at those two points).

![Redrawn Fig. 5a](figures/fig5a_redrawn.png)

*What to look at: the red curve crosses the BCS curves; above T/Tc ≈ 0.8 the blue squares fall well below the paper's data points (not redrawn; the red curve runs through them). Redrawn by this review from Fig. 5a of Gangwar et al., arXiv:2607.20974v1: red and green curves digitised; black curves and blue squares computed here (squares use ∆λ read from the inset; low-temperature reading uncertainty is largest).*

**Fig. 3b,d.** The curves labelled 4.12 and 4.01 lie below the 3.53 curve at T/Tc = 0.8. Fits of Eqs. (5)–(6) to the plotted points give 3.4 and 3.3. The points are also not Hc1(T)/Hc1(0) with the quoted Hc1(0): they correspond to values 7–8 % lower. With the quoted values the fits give 3.2 and 3.1.

**Consequence.** Neither 4.07 nor 4.12–4.01 is established, and the "moderately strong coupling" conclusion (E-03) is not shown. Earlier work is split: µSR reports 4.2 [C-001] and a McMillan analysis λe-ph ≈ 0.91 [C-003], but Andreev reflection in ref. [23] gives 3.51 [C-013], and ref. [20] reports a specific-heat jump of weak-coupling size [C-004].

**What would resolve it.** Release of ∆F(T), Hc1(T) and the analysis code, and refitting with the stated equations.

### 3.2 Major

#### I-2: The low-temperature data cannot carry the gap-symmetry conclusion (C-02, D-03, D-04, D-05, E-05)

The exponential fit uses T/Tc = 0.39–0.53, above the range (below about Tc/3) where the constant-gap form and power-law tests apply [C-006]. The text says λ(0) was taken from the critical fields, but the plotted 4.12 curve needs an amplitude about 1.4 times that; the 3.53 comparison uses about 0.8 times. With amplitude and a constant offset both free, this review's fits to the digitised points give R² = 0.995 for 3.53 and 0.997 for 4.12 and 4.65. A least-squares T² law gives 0.994, better than the plotted T² curve (98.03 %). The Hc1 data stop at 0.45 Tc and are well described by 1 − t². No two-gap or anisotropic model is tried. The data are consistent with a full gap, which µSR [C-001] and Andreev reflection [C-013] report, but are not strong independent evidence for it. **Resolution:** TDO data below 0.5 K, with free-exponent and multi-model fits and all parameters stated.

#### I-3: The TDO calibration is not established for this sample (D-01)

G = 2.27 is the value quoted, as 2.27 Å/Hz, for a study of 6R-SnNbSe2, which itself takes it from an earlier paper [C-010]. A TDO calibration depends on sample dimensions and demagnetisation [C-006], and none are given. The absolute scale of ∆λ, and so of the superfluid density, is uncertain. **Resolution:** derive G for the measured crystal.

#### I-4: Hc1, κ and λ(0) need to be redone (B-06, B-07)

No demagnetisation correction is described, although for field across a needle N is near 1/2 [C-008]. The H⊥b Hc1 at 1.8 K (79 Oe) lies beyond the minimum of the M(H) curve (about 70 Oe). The 10 Oe moment for H⊥b (−0.285 emu/g) exceeds the perfect-diamagnet value (−0.15 emu/g at N = 0.5) and disagrees with Fig. 3c. κ was computed as (Hc2/Hc1)^½; the Ginzburg–Landau relation [C-007] gives κ ≈ 11.0 and 7.8 from the same fields, and λ ≈ 210 nm instead of 173–182 nm. **Resolution:** sample mass and dimensions, corrected Hc1, recomputed κ and λ.

#### I-5: The dirty limit is asserted, not shown (C-03)

No mean free path is estimated, and Eq. (5) is the expression without scattering. **Resolution:** estimate ℓ/ξ0 and use the matching formula.

## 4. Minor and cosmetic points

- A-03: ρ(300 K) ≈ 109 µΩcm and ρ0 = 11.46 µΩcm give RRR ≈ 9.5 (about 11 using ρ just above Tc), not 18.
- B-04, B-05: in anisotropic GL theory 19.1 nm is the transverse length and 26.8 nm a geometric mean (ξb ≈ 38 nm). γ = 1.97 is the Hc2 ratio, not the ratio of the two quoted lengths.
- A-05, A-06: Eq. (7) with the printed parameters gives 145 µΩcm at 300 K against about 111 plotted; ρ0, A and α do not agree with ref. [17].
- A-01, A-08: one XRD reflection and a full-scale M(T) cannot show phase purity or exclude a small magnetic fraction.
- B-01, B-03: Hc2(0) errors are fit errors only; agreement with Eq. (2) does not test pairing.
- B-09: λe-ph = 0.81 appears only in the abstract; a McMillan estimate gives 0.79–0.87.
- F-01: ref. [21] reports the absence of ferromagnetism, not coexistence.
- F-02: bulk Bi is not a strong topological insulator [C-009].
- F-03: specific-heat measurements are mentioned but none are shown.
- Cosmetic, not registered as claims: the text calls Fig. 2 panels "figure 1"; G lacks its unit; ref. [5] page is 852, not 916; "isotropy ratio" for anisotropy.

## 6. References

Ref. [17] supports the gap comparison but not the statement that the resistivity parameters agree. Ref. [28] states the calibration number for a different sample. Ref. [21] contradicts the sentence it is cited for in the introduction. Refs. [19] and [20] report magnetic signals in narrower terms (surface fluctuations; amorphous-Ni impurities). All five were read as arXiv preprints. Two further cited works bear on the coupling strength and are not discussed by the paper: ref. [23] (2∆/kBTc = 3.51) and ref. [20] (weak-coupling specific-heat jump).

## 7. Methods

The transition is measured consistently by three probes, and two field orientations are used. Gaps: borrowed TDO calibration, a fit range that is too high in temperature, model curves that do not follow from the stated equations, no demagnetisation correction, a non-standard κ relation, no uncertainties on gap ratios, and no data statement.

## 8. What would settle the open questions

1. Release ∆F(T), M(H), sample mass and dimensions, and fitting code; regenerate Figs. 3b,d and 5a from the stated equations. **(Resolves the Critical issue.)**
2. Calibrate the TDO for the measured crystal.
3. Measure ∆λ below 0.5 K and compare one-gap, two-gap and nodal models with a free offset.
4. Correct Hc1 for demagnetisation and recompute κ and λ.
5. Estimate the mean free path; correct RRR and the Eq. (7) parameters.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: sharp transition near 4 K | established |
| B-08: type-II superconductivity | established |
| C-01: Hc1-based gap 4.12 and 4.01 | contradicted |
| D-03: BCS fit to ∆λ, ratio 4.12 | established in part |
| D-04: linear and quadratic laws fail | established in part |
| D-05: full gap from ∆λ | established in part |
| E-02: superfluid-density fit gives 4.07 | contradicted |
| E-03: moderately strong coupling | not established |
| E-05: nodeless single-gap s-wave | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Phase purity from XRD | 1 | Partially Supported | Minor | Medium |
| A-02 | Sharp transition near 4 K | 1 | Supported | none | High |
| A-03 | RRR = 18 | 1 | Contradicted | Minor | High |
| A-04 | High crystal quality | 1 | Partially Supported | Minor | High |
| A-05 | Bloch–Grüneisen–Mott fit parameters | 1 | Contradicted | Minor | Medium |
| A-06 | Fit parameters consistent with earlier work | 1 | Contradicted | Minor | High |
| A-07 | Transition at 4 K in ZFC/FC | 1 | Supported | none | High |
| A-08 | No magnetic impurity | 1 | Unsupported | Minor | Medium |
| B-01 | Upper critical fields | 1 | Partially Supported | Minor | High |
| B-02 | Orbital pair breaking | 1 | Supported | none | High |
| B-03 | GL-form agreement indicates conventional pairing | 2 | Unsupported | Minor | Medium |
| B-04 | Coherence lengths | 1 | Partially Supported | Minor | High |
| B-05 | Anisotropy ratio | 1 | Contradicted | Minor | High |
| B-06 | Lower critical fields | 1 | Unsupported | Major | Medium |
| B-07 | κ and λ(0) | 1 | Contradicted | Major | High |
| B-08 | Type-II superconductivity | 1 | Supported | none | High |
| B-09 | Electron–phonon coupling | 1 | Partially Supported | Minor | Medium |
| C-01 | Gap ratio from Hc1 | 2 | Contradicted | Critical | High |
| C-02 | s-wave fit of the Hc1 data | 2 | Partially Supported | Major | Medium |
| C-03 | Dirty limit | 2 | Unsupported | Major | Medium |
| D-01 | TDO calibration | 1 | Unsupported | Major | Medium |
| D-02 | Sharp rise in ∆λ at Tc | 1 | Supported | none | High |
| D-03 | BCS exponential fit and its gap ratio 4.12 | 2 | Partially Supported | Major | High |
| D-04 | Linear and quadratic laws fail | 2 | Partially Supported | Major | Medium |
| D-05 | Strong evidence for a full gap from ∆λ | 2 | Partially Supported | Major | High |
| E-01 | ρs computed from ∆λ | 1 | Contradicted | Major | High |
| E-02 | s-wave fit with ratio 4.07 | 2 | Contradicted | Critical | High |
| E-03 | Moderately strong coupling | 2 | Unsupported | Critical | Medium |
| E-04 | Agreement with µSR | 1 | Supported | none | High |
| E-05 | Compelling evidence for single-gap, nodeless pairing | 2 | Partially Supported | Major | High |
| F-01 | Ferromagnetism literature | 1 | Contradicted | Minor | High |
| F-02 | Bismuth topology | 1 | Contradicted | Minor | High |
| F-03 | Specific heat mentioned | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Shang et al. 2023 | full_text | confirmed |
| C-002 | Wang et al. 2023 | full_text | confirmed |
| C-003 | Zhu et al. 2012 | full_text | confirmed |
| C-004 | Silva et al. 2013 | full_text | confirmed |
| C-006 | Prozorov and Giannetta 2006 | full_text | confirmed |
| C-007 | Brandt 2003 | full_text | confirmed |
| C-008 | Prozorov and Kogan 2018 | full_text | confirmed |
| C-009 | Schindler et al. 2018 | full_text | confirmed |
| C-010 | Yadav et al. 2025 | full_text | confirmed |
| C-013 | Zhao et al. 2018 | full_text | confirmed |
| C-014 | McMillan 1968 | abstract | unverified |
| C-015 | Sant'ana et al. 2026 | full_text | confirmed |

## Appendix C: Limits of this review

- No raw data or code were available. Figure readings carry the uncertainties given in the claim blocks; digitised fits used 28 of the points in Fig. 5b.
- The sources were read as arXiv preprints where one exists; published versions were not opened. McMillan was read as an abstract only. The McMillan expression used for B-09 comes from recall and is unverified.
- Refs. [12], [16], [18], [27] were not deep-dived. Books [25], [26] were not checked.
- The cause of the mismatch between curves and equations cannot be determined from the paper, and this review does not address it.
- The crystallographic density used for the diamagnetic limit assumes a standard NiBi3 cell (a = 8.88, b = 4.10, c = 11.48 Å, Z = 4).
