# Phase 3: Group E (Tc, T0 and the column picture)

Date written: 2026-12-15. Passages and figures re-read for this group: Section III p. 5, Conclusion p. 6, Fig. 8, with Figs. 1, 3(d), 7 and 4(a) for cross-checks. Sources opened: Beloborodov et al., Rev. Mod. Phys. 79, 469 (arXiv:cond-mat/0603522, full text) [C-009]; Lu et al. [C-007]. Values read from Fig. 8 are approximate: 17 symbols (3 circles at 2.41 W cm-2, 11 squares at 3.29 W cm-2, 3 triangles at 4.39 W cm-2; two triangles and three squares nearly overlap). T0 runs from 1.7×10^-3 to 0.125 K (1.87 decades) and Tc from 2.1 to 3.8 K; Tc values fall on a grid of about 0.05 to 0.1 K. Spearman rank correlation of Tc with T0: -0.08 (p = 0.75) for all 17 points; +0.25 (p = 0.46) for the 11 squares alone (calculation in `work/2609.13568v1/calc.py`).

### E-01: no clear dependence of Tc on T0

**Claim (verbatim).** "No clear dependence of Tc on T0 is observe as samples spanning nearly two orders of magnitude in T0 exhibit comparable values of Tc" (Section III, p. 5, Fig. 8)

**Internal evidence.** Within the 17 plotted points there is no monotonic trend (rank correlations above). Three things limit this. (1) The set is selected: Fig. 8 has only films with Tc above about 2 K, while Fig. 1 shows films with Tc below the 1.68 K base or near 0.1 K (3 to 6 sccm), and Fig. 7 shows T0 from 6×10^-5 to 0.65 K for 25 films, but Fig. 8 covers 1.7×10^-3 to 0.125 K, omitting nine films with lower T0 and two with higher; films with no transition are not plotted. (2) Tc spans 2.1 to 3.8 K (a factor 1.8) and is organised by power density (2.41 W cm-2: 3.2 to 3.8 K; 4.39 W cm-2: 2.1 to 2.2 K), not by T0. (3) No uncertainties or Tc criterion are given, and with 17 points a rank correlation near 0.5 is needed for p < 0.05. The symbol counts and T0 values also differ from Fig. 7 (11 squares against 5; three 4.39 W cm-2 films with T0 of 0.10 to 0.125 K that match no Fig. 7 symbol), so which films are in which figure is unclear (P-15, P-21).

**Literature.** None.

**Alternatives.** A selected subset with a narrow Tc window, and power density as a confound, would give the same picture.

**Standard practice.** Plot all films (with upper limits on Tc), define Tc, give uncertainties (P-3, P-19, P-20, P-21).

**Strongest reading.** Among 17 films with Tc of 2.1 to 3.8 K and T0 of 1.7×10^-3 to 0.125 K, Tc is not monotonic in T0; the full set is not tested.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8; paper: Fig. 1; paper: Fig. 7
- **Would settle it:** Tc (or an upper limit) against T0 for all films, with the Tc criterion and uncertainties.

### E-02: "decoupling between localization physics and the superconducting energy scale" (H-6)

**Claim (verbatim).** "Tc exhibits no systematic dependence on T0, indicating a decoupling between localization physics and the superconducting energy scale." (Abstract; Section III, p. 5)

**Internal evidence.** The abstract itself says that increasing nitrogen flow suppresses Tc, and Fig. 1 shows that suppression (Tc of about 2.9 K at 1.1 sccm, none above 1.68 K at 3 sccm, about 0.1 K at 4 sccm); Fig. 7 shows that T0 rises with R□, and R□ rises with nitrogen flow (A-07). Taken together, Tc does depend on the disorder variable and the null result of Fig. 8 arises only in the subset with Tc above about 2 K (E-01). The step from "No clear dependence of Tc on T0" to "a decoupling between localization physics and the superconducting energy scale" also assumes that T0 measures localisation, which D-04 shows it does not (T0/T of order 0.01). Tc, not tested against R□, power density, nitrogen flow or column width, is organised by power density in Fig. 8. Ordinary explanations of a flat Tc over a narrow window are that Tc was set by the growth condition (power density), or by selection (E-01).

**Literature.** The review of granular systems treats superconducting or insulating behaviour as set by the intergrain conductance, the same quantity that controls the normal-state resistance, so Tc and the low-temperature resistance are not expected to be independent [C-009]. A decoupling would be unusual (tier 3) and needs strong evidence.

**Alternatives.** Selection of films by Tc; power density as a separate control of Tc; superconductivity that is homogeneous and weakly disorder-limited in the films that are superconducting, with the insulating films a separate group.

**Standard practice.** A tier 3 claim needs the full set of films with upper limits, an independent measure of localisation, controls for confounds and a quantitative test of "no dependence" (P-7, P-11, P-12, P-14, P-21).

**Strongest reading.** Among 17 selected films with Tc above about 2 K, Tc does not follow T0 in a monotonic way; the paper's own Fig. 1 shows that Tc is suppressed at higher resistance.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: Fig. 8; paper: Fig. 1 (Tc suppressed with nitrogen flow); paper: Fig. 7; C-009
- **Would settle it:** Tc (with upper limits) and R□ against T0 for every film grown, including those with no transition above the base temperature.

### E-03: pairing set by the column interior; hopping governed by the boundaries

**Claim (verbatim).** "Pairing is therefore set by the local environment of the column interior, while hopping transport is governed by the highest-resistance path through the film, namely the intercolumnar boundaries." (Section III, p. 5)

**Internal evidence.** Nothing measures where pairing or hopping occurs. The argument is the ξ(0) against column-width comparison (C-12), which holds for any polycrystalline film. The statement that T0 and Tc "probe spatially distinct regions" is an assertion. It is also in tension with the paper's next sentence (E-05): if the resistive transition marks "the onset of phase coherence across the columnar array", the measured Tc depends on the boundary network too, which is what the paper says T0 depends on. The hopping half rests on D-04, which fails.

**Literature.** For granular conductors, Beloborodov et al. state that whether an array is superconducting or insulating is determined by the intergrain conductance g relative to a critical value, so one parameter of the boundary network governs both [C-009].

**Alternatives.** Homogeneous superconductivity with boundary-limited normal transport is possible; so is a transition that is also boundary-limited. A test is Tc against column width or boundary resistance at fixed composition.

**Standard practice.** Local-structure claims are tested by varying the structural scale (grain size) at fixed composition and by local probes (P-7, P-30).

**Strongest reading.** The coherence length is several times smaller than the measured column width; the assignment of pairing and hopping to different regions is not tested.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: Fig. 3(d); paper: p. 4-5 (the ξ and column-width figures; the sentences on phase coherence); C-009
- **Would settle it:** Tc and Hc2 against column width on films of fixed composition and R□, or scanning measurements showing local order parameter inside and across columns.

### E-04: the lack of correlation is explained by the ratio of coherence length to column width (H-10)

**Claim (verbatim).** "The lack of correlation between T0 and Tc can be explained by the ratio of the coherence length to the columnar width." (Conclusion, p. 6; Section III, p. 5)

**Internal evidence.** The explanation is a single ratio from one ξ (3.9 to 7.2 nm, C-10) and one column width (about 25 nm; Fig. 3(d) spans 21 to 34 nm). The ratio is not shown to vary between films, and a quantity that does not vary cannot explain whether two film properties correlate: the same ratio would hold for films whose Tc and T0 do correlate. The measured ξ is not the coherence length of the films in Fig. 8 (one unidentified film), and Fig. 3(d) widths are for nine other films. No test relates Tc to column width, and the 1.6 times variation in width (Fig. 3d) is not related to the 1.8 times variation in Tc (Fig. 8). The explanation's premises are themselves in doubt: the lack of correlation (E-01), the nature of T0 (D-04), and the separation of regions (E-03). ξ much smaller than the grain size is the ordinary situation of polycrystalline superconducting films: the IBAS NbN films of ref. 18 have ξ(0) = 3.2 nm and grain width 25 ± 5 nm (a ratio near 8, as here).

**Literature.** Granular-superconductor theory uses the intergrain conductance, not ξ over grain size, as the control parameter [C-009]. Those NbN films reach Tc of 14.5 K at that ratio [C-002].

**Alternatives.** Selection (E-01); power density as the control of Tc (Fig. 8); homogeneous superconductivity.

**Standard practice.** A proposed explanation is tested by a prediction that could fail, such as Tc against column width at fixed composition (P-7, P-11, P-12, P-30).

**Strongest reading.** ξ(0) is several times smaller than the column width; this does not distinguish between the scenarios and does not predict a lack of Tc-T0 correlation.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-03
- **Basis:** paper: Fig. 3(d); paper: Fig. 8; paper: p. 4-5 (the one ξ and one width); C-009; C-002
- **Would settle it:** Tc and Hc2 (hence ξ) against column width for films of one composition, showing the dependence the explanation predicts.

### E-05: field-induced broadening in Fig. 4a "further consistent" with the granular picture

**Claim (verbatim).** "This picture is further consistent with the field-induced broadening evident in Fig. 4a, since in a granular film the resistive transition marks the onset of phase coherence across the columnar array rather than the loss of pairing within columns." (Section III, p. 5)

**Internal evidence.** The broadening of the transition with field (Fig. 4a, about 1 K wide already at 0.25 T) is generic: it occurs with thermal and vortex fluctuations, inhomogeneity and flux motion in many type-II films. It does not distinguish a granular array from a homogeneous film, so "consistent with" has no discriminating power. Read as written, the sentence also says that the resistive transition (hence Tc as measured in Fig. 8) marks phase coherence across the column array, and so depends on the boundary network; this contradicts the use of the same Tc as a measure of column-interior pairing independent of boundaries (E-03, E-04).

**Literature.** For granular arrays the global resistive transition is controlled by intergrain coupling [C-009].

**Alternatives.** Fluctuation and vortex broadening; inhomogeneity of Tc; sample heating.

**Standard practice.** Broadening is compared across films of different granularity or with a model; none is done (P-7, P-30).

**Strongest reading.** The transition broadens with field, as in most type-II films; this does not test the granular picture.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a); C-009
- **Would settle it:** Transition width against field for films with different column widths.

## Group E summary

- Verdicts: 0 Supported, 1 Partially Supported (E-01), 4 Unsupported (E-02, E-03, E-04, E-05), 0 Contradicted, 0 Cannot Evaluate (5 claims)
- Claims that other groups depend on: E-02 and E-04 (F-01).
- Registry changes made in this phase: none.
