# Review of "Structural disorder and critical voltage scaling in Al/AlOx/Al Josephson junction arrays"

| | |
|---|---|
| Paper | arXiv:2608.22654v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. A related journal record (doi:10.1103/6hfy-jkgj) exists; the published version was not opened, and nothing here is a statement about it.

## 1. Summary

The paper measures critical voltages of 1000-junction Al/AlOx/Al chains at 20 mK and asks which fabrication changes alter the scaled critical voltage. The measurements show that evaporation rates of 0.5, 1 and 4 Å/s give data on one trend within the scatter, and that post-oxidised and Type-B (nanogap) arrays give visibly different data. The interpretive layer is much weaker. The comparisons of bare stiffness K0 hold by construction, because K0 and the abscissa w are both fixed by EJ/ECP when one screening length is used. The effective stiffness taken from local slopes is not the stiffness of the model that the paper fits. Their contrast is therefore no evidence that disorder renormalises the response. No finding is rated Critical: the statements in the abstract survive in narrower forms. The fitted curves also need a screening length that differs between families and from the stated 5.5.

**In plain language.** The authors changed how tiny chains of superconducting junctions were made and watched whether the voltage needed to start a current followed the same rule. It does when only the speed of depositing the metal changes (over the range tested), and it looks different for two other changes. The paper's explanation of why, in terms of hidden disorder, is not supported by the calculations it offers.

## 2. What the paper establishes

- Evaporation rate changes film appearance and junction resistance, strongly below about 1 Å/s (B-01, B-02, B-06).
- Type-B arrays have visible gaps at alternate junctions (E-01), and the three representative arrays switch at about 4.2, 5.4 and 0.72 mV (E-05).
- The 1 Å/s data show a slope that steepens toward small w (C-03); the pooled slope in the middle window is reproduced (C-04).
- A single-junction Type-BI slope of 0.54 is outside what the model can produce, and the paper says so (E-10).
- The background statements on the Bose-glass picture and on phase-slip disorder agree with the sources read (F-04, F-05).
- Method: a dose series across many arrays gives smooth resistance trends; the scaled quantities appear to be computed with a numerically diagonalised Bloch bandwidth, the appropriate choice at these EJ/ECP (methods Topic 2); array length and series-resistance arguments are sound (A-01, A-02, A-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The K0 versus Keff argument does not test for disorder (F-02, C-06, C-07, D-08, E-11, E-12)

Eq. 1 gives K0 = (π/Λ) sqrt(g/2) and Eqs. 2-3 give w as a function of g = EJ/ECP alone. With one Λ, two devices matched in ln w therefore have the same K0, whatever their film, oxidation or geometry. The small ΔK0 values of Tables 1-3 measure only how closely the pairs are matched (C-07, D-08, E-12). Some Table 2 rows do not even lie on the single K0(w) relation.

Eq. 6 converts a local slope d ln υ/d ln w into a Luttinger parameter as if that slope were α. But Eq. 4 has α depending on w, so the slope is α + ln w dα/d ln w, which is larger. Even with the paper's Λ = 5.5, the model's own curve gives an Eq. 6 value of 0.47 between ln w = -2.82 and -2.09, where its K is 0.25 to 0.32 and the paper measures 0.57 ± 0.13; with the better-fitting Λ = 4.16 it gives about 0.6 where K is about 0.38 (C-06). So the "much larger changes" and excess of Keff over K0 do not indicate renormalisation by disorder beyond the model (F-02), and the Keff = 0.33 reading for the SQUID arrays has no basis as a stiffness (E-11).

The post-oxidised and Type-B data do depart from the standard curve at matched w. What is not shown is that disorder, rather than a different Λ or prefactor, is the reason.

Basis: the paper's Eqs. 1-6 and Tables 1-3; Ref. [15] for the form of the fit [C-001]. Resolution: fit Eq. 4 with K(w) for each family, and compare fitted screening lengths with independently measured ones.

#### I-2: Screening length and fit parameters are not supported or reported (A-05, C-08)

Λ = 5.5 appears without data. Ref. [15] reports 7.7 and 3.2 from gate periodicity (without and with ground planes) and fits 13.1 and 4.0 [C-001]. On points digitised from the figures, Eq. 4 fits well only with Λ near 4.2 (standard), 2.9 (post-oxidised) and 9.4 (SQUID); 5.5 leaves systematic residuals. The plotted curves' parameters are not given.

#### I-3: Robustness to evaporation rate is narrower than stated (C-02, C-05)

The strongest morphology and resistance contrast is at 0.3 Å/s (Fig. 2a,d,e), and no 0.3 Å/s device appears in the scaling plot (Fig. 2h). The 0.5 Å/s films, which the paper reports to be more oxidised, do fall on the common trend. What is shown is no resolved difference between 0.5, 1 and 4 Å/s, with three devices each at 0.5 and 4, to about 0.4 in ln υ. In the joint-slope window those two sets have two points each and do not overlap one another, so the pooled slope cannot test rate dependence.

#### I-4: Variables listed in the conclusion have no data (F-01)

Substrate type, film thickness, junction number and island size are said to have no measurable effect. No figure or table compares them.

#### I-5: Post-oxidation changes more than a prefactor, and its cause is not identified (D-04, D-05, D-06, D-07)

The post-oxidised data differ clearly from the standard data. The introduction says oxidation primarily changes prefactors, but the offset shrinks from about 1.4 to 0.3 in ln υ across the measured w, and a free prefactor at fixed Λ leaves residuals of ±0.6 (D-06, Contradicted). Refitting changes the screening parameter, not the prefactor; the abstract's "scaling coefficient" is not identified (D-05). The proposed cause, smaller junction-to-junction variation, was not measured (D-07).

#### I-6: The effect of nanogaps is not isolated (E-07)

Type-B and Type-A arrays differ in deposition run, island length, metal strips and, per Fig. 1, nominal junction area for BI. The two Type-B designs also differ strongly from each other. That Type-B data differ is shown; that gap variation causes it is not (E-07). The higher resistance of both Type-B designs (E-04, Minor) suggests the geometry does change the junctions.

#### I-7: The overall statement of which defects matter (F-03)

The data show which process changes moved the critical voltage, not which microscopic defect did. No defect population or spread is measured. The stated design guidance is limited accordingly.

## 4. Minor and cosmetic points

- A-04: the printed bandwidth formula (Eq. 2) does not reproduce the tables; a numerical bandwidth does. The printed 4π should also be π, as in Ref. [15].
- B-03: one cited source uses a single evaporation rate [C-004]; another finds larger grains at higher rate in a different regime [C-005].
- B-04: the "fifteen times" ratio ranges from about 8 to 28 in Fig. 2d,e.
- B-05: ellipsometry oxide fractions have no data or model.
- B-07: the "five times" ratio depends on an unstated exposure law.
- B-08, B-09: the area anomaly is weak in one family; the short-oxidation data are not shown.
- C-01, C-09: collapse and "unchanged disorder" hold only to the scatter of sparse data.
- D-01: Fig. 3a,b show resistance ratios of 1.3 to 1.8, not "at least a factor of two".
- D-02, D-03: SEM comparison not shown; the cited source for water-vapour suppression was not readable.
- E-04: both Type-B designs are more resistive than expected, but the comparison with Type-A is across runs and geometries.
- E-02, E-03: resistance ratios are about 1.5 to 1.85 (not 2) and 0.65 to 0.75 (not 0.5).
- E-06: asymmetry rests on one trace per type.
- E-11 (in I-1): Eq. 6 gives 0.36, not 0.33, for the quoted slope 1.75.
- E-08: the Bloch-bandwidth intervals on p. 16 are interchanged between BI and BII; the AI slopes quoted there (2.36, 2.38) were not reproduced (2.7 and 2.3 on digitised points).
- E-09: BI exceeds AI only below ln w of about -1.9.
- F-06: the sources cited for the prior scaling could not be confirmed; Ref. [15] does show it.
- Cosmetic: "Fig. 5(c)" for 5(d) on p. 16; (MΩ)⁻¹ values are conductances, not conductivities.

## 6. References

Ref. [15] supports the framework and threshold definition but not Λ = 5.5, and computes the bandwidth numerically. Ref. [16] supports the two disorder mechanisms, not their assignment to measured shifts. Ref. [20] supports the gap value. Ref. [21] does not vary evaporation rate; Ref. [22] supports a rate dependence with the opposite grain-size trend in another regime. Refs. [26], [14], [4] and [28] could not be read well enough to judge. The other references were checked as records only.

## 7. Methods

Sound: the measurement recipe follows the cited work, and the resistance dose series are systematic. Gaps: no device table or uncertainties; no noise level; W described by a formula that was apparently not used; one Λ without data; fit parameters unreported; Keff from an inconsistent inversion; comparisons across separate runs; no measured junction areas, grain or gap sizes; no data statement.

## 8. What would settle the open questions

**Most decisive (there is no Critical finding; these resolve I-1 and I-2):**

1. A direct fit of υ = a w^α(K(w)) for every family, reporting Λ, a and uncertainties.
2. An independent Λ (gate periodicity or capacitance) for each family.

Then, in order:

3. A device table with EJ, ECP, ħωp, VC and uncertainties, and the noise level.
4. Critical voltages of the 0.3 Å/s arrays.
5. Gap and gap-free junction arrays on one chip.
6. Replicate runs with and without post-oxidation, with junction-resistance statistics.
7. The substrate, thickness, length and island-size comparisons.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: rate changes morphology and resistance | established |
| C-02: scaling preserved across evaporation rates | established in part |
| D-05: post-oxidation changes coefficient, keeps form | established in part |
| E-07: nanogaps modify the scaling | established in part |
| F-03: which defects matter, with guidance | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Array length | 1 | Supported | none | High |
| A-02 | Two-point resistance | 1 | Supported | none | Medium |
| A-03 | Threshold definition | 1 | Supported | none | Medium |
| A-04 | Which Bloch bandwidth | 1 | Contradicted | Minor | High |
| A-05 | Screening length | 2 | Cannot Evaluate | Major | High |
| B-01 | Morphology from SEM | 1 | Supported | none | Medium |
| B-02 | Rate changes morphology and resistance | 1 | Supported | none | High |
| B-03 | Cited basis for grain size | 1 | Partially Supported | Minor | Medium |
| B-04 | Factor of fifteen | 1 | Partially Supported | Minor | High |
| B-05 | Ellipsometry oxide fraction | 2 | Cannot Evaluate | Minor | High |
| B-06 | 0.6 to 0.5 Å/s | 1 | Supported | none | High |
| B-07 | Factor of five after exposure correction | 2 | Unsupported | Minor | High |
| B-08 | Anomalous area dependence | 2 | Partially Supported | Minor | Medium |
| B-09 | Short-oxidation set | 1 | Cannot Evaluate | Minor | High |
| C-01 | Collapse of the data | 2 | Partially Supported | Minor | Medium |
| C-02 | Robustness to evaporation rate | 2 | Partially Supported | Major | High |
| C-03 | Curvature of the 1 Å/s data | 1 | Supported | none | High |
| C-04 | Joint slope | 1 | Supported | none | High |
| C-05 | Rate insensitivity of the local slope | 2 | Partially Supported | Major | High |
| C-06 | Inverting the local slope | 2 | Contradicted | Major | High |
| C-07 | Matched K0 comparison | 2 | Unsupported | Major | High |
| C-08 | Undisclosed fit parameters | 2 | Partially Supported | Major | High |
| C-09 | Disorder unchanged | 2 | Partially Supported | Minor | Medium |
| D-01 | Factor of two | 1 | Contradicted | Minor | High |
| D-02 | SEM comparison | 1 | Cannot Evaluate | Minor | High |
| D-03 | Cited effect of post-oxidation | 1 | Cannot Evaluate | Minor | Medium |
| D-04 | Slope and stiffness after post-oxidation | 2 | Partially Supported | Major | High |
| D-05 | Coefficient changes, form preserved | 2 | Partially Supported | Major | Medium |
| D-06 | Prefactor or exponent | 2 | Contradicted | Major | High |
| D-07 | Cause of the reduced VC | 2 | Unsupported | Major | High |
| D-08 | Comparable K0 in Table 2 | 2 | Unsupported | Major | High |
| E-01 | Gaps in Type-B arrays | 1 | Supported | none | Medium |
| E-02 | BI against AI resistance | 1 | Partially Supported | Minor | High |
| E-03 | SQUID halving | 2 | Partially Supported | Minor | High |
| E-04 | Resistance increase from gaps | 2 | Partially Supported | Minor | Medium |
| E-05 | Three critical voltages | 1 | Supported | none | High |
| E-06 | Asymmetric switching | 2 | Partially Supported | Minor | Medium |
| E-07 | Gaps change the scaling | 2 | Partially Supported | Major | High |
| E-08 | Interchanged intervals | 1 | Contradicted | Minor | High |
| E-09 | BI has larger critical voltages | 2 | Partially Supported | Minor | High |
| E-10 | BI fit fails | 1 | Supported | none | High |
| E-11 | BII renormalised stiffness | 2 | Unsupported | Major | High |
| E-12 | Table 3 inference | 2 | Unsupported | Major | High |
| F-01 | Variables without data | 2 | Unsupported | Major | High |
| F-02 | Renormalisation from K0 versus Keff | 2 | Unsupported | Major | High |
| F-03 | Which defects matter | 2 | Partially Supported | Major | High |
| F-04 | Bose-glass background | 1 | Supported | none | Medium |
| F-05 | Bard's disorder mechanism | 1 | Supported | none | High |
| F-06 | Cited prior scaling | 1 | Cannot Evaluate | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Cedergren et al. (doi:10.1103/PhysRevLett.119.167701) | full_text | confirmed |
| C-002 | Bard et al. (doi:10.1103/PhysRevB.96.064514) | full_text | confirmed |
| C-003 | Cedergren et al. (doi:10.1103/PhysRevB.92.104513) | full_text | confirmed |
| C-004 | Nik et al. (doi:10.1186/s40064-016-2418-8) | full_text | confirmed |
| C-005 | Fritz et al. (doi:10.1063/1.5089871) | full_text | confirmed |
| C-006 | Koppinen et al. (doi:10.1063/1.2355335) | abstract | unverified |
| C-007 | Chow et al. (doi:10.1103/PhysRevLett.81.204) | abstract | unverified |
| C-008 | Haviland et al. (doi:10.1016/S0921-4534(00)01675-0) | metadata | unverified |
| C-009 | Kanda et al. (doi:10.1016/j.physe.2005.06.065) | metadata | unverified |
| C-010 | Oh et al. (doi:10.2139/ssrn.4735489) | metadata | unverified |

## Appendix C: Limits of this review

- Refits and slopes use points digitised from the embedded figure images (about ±0.1 in ln υ; overlapping symbols were read by eye). Device-level values are not published in the paper.
- The numerical-bandwidth reconstruction assumes ħωp = sqrt(2 EJ ECP), as in Ref. [15]; the paper does not define ωp.
- Refs. [26], [14] were read as abstracts only; Refs. [4], [28], [23] as records only. Searches are listed in the reference files and citations table. No verdict of Contradicted rests on them, and no finding is Critical.
- Refs. [15], [16], [20], [22] were read as arXiv preprints; published versions were not opened.
- Background references were checked as bibliographic records only.
- The published journal version was not opened. No supplementary material exists for v1; no data are available.
