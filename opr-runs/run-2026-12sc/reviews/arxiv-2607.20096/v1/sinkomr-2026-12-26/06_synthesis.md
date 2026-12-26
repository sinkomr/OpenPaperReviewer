# Review of "Power-Law Suppression of Superfluid Stiffness in High-Kinetic-Inductance NbN Films"

| | |
|---|---|
| Paper | arXiv:2607.20096, v1 (with Supplementary Material) |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures NbN films of 2.8, 5, 7 and 25 nm by transport and microwave resonators. It reports BKT signatures, a low-temperature power-law shift of the resonance frequency that Mattis-Bardeen theory does not give, a weakening of that anomaly with thickness, and a crossover governed by Θ(0)/Tc. The departure from Mattis-Bardeen and its decrease with thickness stand. The quantitative layer does not stand as written: the exponent is fitted without removing a two-level-system (TLS) frequency shift that the paper's own Fig. S14 shows to be appreciable below 1 K; the combined fit of Eq. (4) is never shown; the Mattis-Bardeen Tc of the 2.8 nm film is 21 % below the transport value; Table I's fit values for the 5 and 7 nm films do not reproduce the data in Fig. 3; and Fig. S9, labelled 25 nm, repeats the 5 nm data. No measurement separates Θ(0)/Tc from thickness or sheet resistance.

**In plain language.** Very thin superconducting films respond to warming at very low temperature more strongly than standard theory predicts, and this is seen clearly. How steeply, why, and what single number controls it are less settled than the paper says. Some numbers and supplementary plots do not match each other and need to be corrected.

## 2. What the paper establishes

- A film series whose sheet resistance rises from 129 to 1686 Ω/□ (A-04), with a crystalline, twin-oriented structure in the imaged 5 nm film (A-01, A-03).
- Kinetic-inductance-dominated resonators; Lk ≈ 300 pH/□ at 2.8 nm as a Mattis-Bardeen estimate from transport (A-06, A-08).
- A resistive tail in the 2.8 nm film consistent with BKT (A-09).
- A low-temperature frequency shift far from single-gap Mattis-Bardeen, approximately a power law (B-01). The exponent exceeds the amorphous InOx values (B-06).
- The anomaly shrinks with thickness (C-11), and T0 rises with Θ(0) (C-06). T0 is not proportional to Θ(0) (C-08).
- Non-monotonic, power-dependent Qi in the 2.8 nm film, reproduced by a TLS plus quasiparticle model; clear resonances in all films (E-01, E-02, E-07).
- The supplement shows fabrication detail, several drive powers, extra modes, and a device that the loss model does not fit.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The TLS frequency shift is not negligible where the power law is fitted (B-02, B-03)

The supplement says the predicted TLS dispersive shift is much smaller than the data. That holds over 0-3 K, where the scale is set by the 2-3 K points. In the zoomed panel of Fig. S14 (ticks 0.075e-3 apart, labelled rounded) the TLS curve is about +0.02e-3 at 0.5 K against data of -0.03e-3, and +0.05e-3 at 1 K against -0.21e-3. It has the opposite sign, so the condensate shift would be larger than the raw one. Reviewer estimate: subtracting the plotted curve lowers the exponent over 0.5-2 K from about 2.8 to about 2.4-2.5; the expression of [C-005] at the 5.4 or 3.7 GHz mode frequencies gives 2.3 or 2.1. The authors can reply that the small negative dip the curve predicts at 0.1-0.2 K is not seen. That is right, and it means the correction may be overstated; it also means the TLS model used to dismiss the effect does not describe these data. The departure from Mattis-Bardeen is not affected. Resolution: a joint fit of TLS and condensate terms per mode.

#### I-2: The two-component description and the gap check do not hold up as shown (B-04, C-04)

Eq. (4) sums the power law and a Mattis-Bardeen term, but Figs. 2b and 3 plot them separately. In Fig. 2b the Mattis-Bardeen curve alone matches the high-temperature points; adding the plotted power law would overshoot by about 60 % at 3 K. Fig. 3c gives DC against Mattis-Bardeen Tc of 7.8/6.1, 9.8/9.1, 10.5/11.4 and 11.7/12.2 K: close for three films, not for the 2.8 nm film on which the argument is built. That the Mattis-Bardeen Tc rises with thickness as the transport Tc does supports an activated high-temperature term (C-05). Resolution: fit and plot Eq. (4) with stated parameters and errors.

#### I-3: The T0 values are not reproduced, and some of the supplement's data are not what they are labelled (C-07)

- Fig. S9, "another mode from the 25 nm NbN sample", agrees point for point with the 5 nm data of Fig. 3a (36 points, to about 0.001 K and 0.002e-3, read from the vector graphics).
- With Table I's b and T0, Eq. (3) gives 2.2-2.6 times the shift that Fig. 3 plots for the 5 and 7 nm films. The fit lines drawn in Fig. 3a have b ≈ 3.11 and 2.86 (Table I: 2.82, 2.58), outside the stated 2.3-2.8 range (C-02).
- No per-film T0 values are shown. The "averaged" 2.8 nm value in Fig. 3c equals the single Fig. 2b fit, while the sister 2.8 nm modes (Fig. S7 insets) imply about 33 K, not 20.9 K.
- The main panels of Figs. S7-S8 are a factor of ten below their insets.

The broad result survives: T0 is far larger at 25 nm than at 2.8-7 nm, and a proportionality T0 ∝ Θ(0) fails for every value shown (C-08). The 10 K offset of Eq. (5) is not determined (10-18 K across the alternatives). Resolution: a per-mode table of b and T0, and corrected Figs. S7-S9 and Table I.

#### I-4: Θ(0)/Tc is not separated from thickness or sheet resistance (C-12)

All of Θ/Tc, Θ, R□, d and α change together along one series, Tc varies by only 1.5, and no crossover quantity is plotted against Θ/Tc. The ratio orders the films; it is not shown to govern them. The text words it more cautiously (p.5, "a useful parameter for classifying the crossover"), but the abstract and summary do not. This is a headline claim; the narrower statement that stands is a correlation. Resolution: films of equal thickness with different disorder.

#### I-5: The mechanism and the role of microstructure are untested (B-05, D-01)

Collective modes from pairing inhomogeneity, and twin-domain disorder as a crucial factor, are compatible with the data but not tested: microstructure is imaged for one thickness and never varied, and a proximity layer under the native oxide, dielectric TLS or a gap distribution are not excluded. The wording is hedged ("We associate", "pointing to"), yet the abstract carries the microstructure statement. Resolution: change the surface layer or microstructure at fixed R□, and map the local gap.

#### I-6: The 5 nm film is not a low-loss film in these data (E-05)

Fig. S11 gives Qi of 1.1e4 to 1.5e4 for the 5 nm resonator, about the same as the 2.8 nm film (0.9e4 to 1.6e4 at base temperature). Its power dependence is opposite to TLS saturation, so the statement about TLS may hold, but the statement that thicker films retain substantially higher Qi holds only for 7 and 25 nm.

## 4. Minor and cosmetic points

- A-05: Tc = 7.72 K is the Aslamazov-Larkin value; Fig. 1b gives a midpoint near 7.9 K and (T10+T90)/2 near 8.7 K.
- A-10: Halperin-Nelson form uses sinh, the standard form sinh² [C-006]; Eq. (2) of the SM has an extra 1/d; Fig. 1 caption swaps the colours; the TBKT error is from the fit only.
- A-02: only the 5 nm film is imaged.
- A-07: NbN films with about 0.5-0.9 nH/□ follow from the data of [C-004].
- C-05: the gap check supports an activated term tied to Tc; that it is not compensating the power law needs the joint fit.
- C-08, C-09: the slope and offset of Eq. (5) carry no errors; Toff as a pairing scale rests on a coincidence of size.
- C-13: the 25 nm Lk from Eq. (1) is 15.2 pH/□, not 14, so Θ/Tc ≈ 44.
- C-02, C-03: the 5 nm Fig. 3a fit line (b ≈ 3.1) and Fig. S8a (3.25) lie outside "2.3-2.8"; no b has an error.
- C-01, C-10: fit ranges and crossover criterion are not given; thick-film data flatten at a floor; the 2.8 nm power law ends nearer 0.28 Tc than 0.35 Tc.
- C-14: Figs. S7 and S8 main panels and insets differ by about ten (the main-panel axis is the likely error); mean sister b is 2.44, not 2.6.
- The tick labels of Fig. S14 and of the upper panel of Fig. 4a are rounded so coarsely that they mislead.
- D-02: [C-001]'s own experiment finds b independent of disorder.
- E-03, E-04: the 5 nm and one 25 nm mode show visible power dependence.
- E-06: Kerr coefficient given without data.
- E-08 (cosmetic): Qc = 2.0e4 does not fit the plotted resonance; about 3e4 would.
- B-07 (cosmetic): one of three references [C-007] is not about superfluid stiffness.
- The SM's AFM text says "no preferred orientation", against the STEM result.

## 6. References

Ref. 36 [C-010] concerns phase fluctuations in NbN films of 50 nm or more, not BKT in ultrathin films; it supports its bracket only in part. [C-001] (ref. 48) supports the comparison of b and T0 and the functional form, not an experimentally observed disorder dependence of b. [C-002], [C-003], [C-004] and [C-008] support their use; [C-006] is a benchmark the review brought in. [C-009] supports the power-law statement in part. [C-007] does not concern stiffness. All were read as arXiv versions.

## 7. Methods

Sound: kinetic-inductance-dominated design, wide temperature and signal range, transport heating checks, several powers in the loss study. Gaps: no TLS correction, no uncertainties or fit ranges, no f0-based Lk, no per-device values, no data statement, a repeated dataset (Fig. S9), and axis or value inconsistencies.

## 8. What would settle the open questions

1. Joint TLS plus power-law plus activated fit for every mode, with errors, at two drive powers (I-1, I-2, I-3).
2. Corrected Figs. S7-S9 and Table I, and a per-mode table of b, T0 and M-B gap (I-3).
3. Films that decouple thickness from sheet resistance and Tc (I-4).
4. Capped versus oxidised films, or different microstructure at equal R□ (I-5).
5. Lk from measured f0.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-06: resonators down to 2.8 nm, Lk up to 300 pH/□ | established (as a transport-based estimate) |
| A-09: BKT signatures in the thinnest film | established |
| B-01: power-law suppression inconsistent with Mattis-Bardeen | established |
| C-11: anomaly suppressed with increasing thickness | established |
| C-12: crossover governed by Θ(0)/Tc | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Continuous oriented crystalline film | 1 | Supported |  | High |
| A-02 | 5 nm image taken as characteristic of the series | 1 | Unsupported | Minor | High |
| A-03 | Nanocrystalline, twin domains | 1 | Supported |  | Medium |
| A-04 | Sheet resistance series | 1 | Supported |  | High |
| A-05 | Definition of Tc | 1 | Contradicted | Minor | High |
| A-06 | Sheet kinetic inductance up to 300 pH/□ | 1 | Supported |  | Medium |
| A-07 | One of the highest NbN values; disorder only | 2 | Partially Supported | Minor | High |
| A-08 | Kinetic inductance fraction | 1 | Supported |  | High |
| A-09 | BKT signatures in transport | 1 | Supported |  | Medium |
| A-10 | Value of TBKT | 1 | Partially Supported | Minor | Medium |
| B-01 | Power-law suppression, not Mattis-Bardeen | 2 | Supported |  | Medium |
| B-02 | Exponent b ≈ 2.8 and T0 | 2 | Partially Supported | Major | Medium |
| B-03 | TLS dispersive shift said not to matter | 2 | Contradicted | Major | Medium |
| B-04 | Crossover form describes the full range | 2 | Unsupported | Major | High |
| B-05 | Collective modes from pairing inhomogeneity | 2 | Unsupported | Major | Medium |
| B-06 | Exponent larger than in amorphous superconductors | 2 | Supported |  | Medium |
| B-07 | Power law in strongly disordered superconductors | 1 | Partially Supported | Cosmetic | High |
| C-01 | Two regimes in all films | 2 | Partially Supported | Minor | Medium |
| C-02 | Range of b | 2 | Contradicted | Minor | High |
| C-03 | b insensitive to disorder | 2 | Partially Supported | Minor | Medium |
| C-04 | Microwave and DC Tc agree | 2 | Partially Supported | Major | High |
| C-05 | High-T term tied to the transition | 2 | Partially Supported | Minor | Medium |
| C-06 | T0 rises with Θ(0) in Table I | 2 | Supported |  | Medium |
| C-07 | Trend reproduced on several films | 2 | Unsupported | Major | High |
| C-08 | Linear T0 relation beats proportionality | 2 | Partially Supported | Minor | Medium |
| C-09 | Offset as a pairing scale | 2 | Unsupported | Minor | High |
| C-10 | Temperature extent of power law | 2 | Partially Supported | Minor | Medium |
| C-11 | Anomaly suppressed with thickness | 2 | Supported |  | Medium |
| C-12 | Θ(0)/Tc governs the crossover | 2 | Partially Supported | Major | High |
| C-13 | Span of Θ/Tc | 1 | Partially Supported | Minor | High |
| C-14 | Sister-sample modes, b ≈ 2.6 | 1 | Partially Supported | Minor | High |
| D-01 | Microstructure as a crucial factor | 2 | Unsupported | Major | High |
| D-02 | Contrast with homogeneously disordered systems | 2 | Partially Supported | Minor | High |
| E-01 | Qi of 2.8 nm film | 1 | Supported |  | High |
| E-02 | TLS plus quasiparticle decomposition | 1 | Supported |  | Medium |
| E-03 | 5 nm film power dependence | 1 | Partially Supported | Minor | High |
| E-04 | 25 nm film power independence | 1 | Partially Supported | Minor | High |
| E-05 | Thicker films have much higher Qi | 2 | Partially Supported | Major | High |
| E-06 | Kerr coefficient | 1 | Unsupported | Minor | High |
| E-07 | Devices remain usable | 1 | Supported |  | Medium |
| E-08 | Quoted fit of the example resonance | 1 | Partially Supported | Cosmetic | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Khvalyuk et al., PRB 109, 144501 | full_text (arXiv) | confirmed |
| C-002 | Frasca et al., PR Applied 20, 044021 | full_text (arXiv) | confirmed |
| C-003 | Niepce et al., PR Applied 11, 044014 | full_text (arXiv) | confirmed |
| C-004 | Yong et al., PRB 87, 184505 | full_text (arXiv) | confirmed |
| C-005 | Gao et al., APL 92, 152505 | full_text (arXiv) | confirmed |
| C-006 | Mondal et al., PRL 107, 217003 | full_text (arXiv) | confirmed |
| C-007 | Sacépé et al., Nat. Commun. 1, 140 | full_text (arXiv) | confirmed |
| C-008 | Khvalyuk and Feigel'man, PRL 136, 256001 | full_text (arXiv) | confirmed |
| C-009 | Charpentier et al., Nat. Phys. 21, 104 | full_text (arXiv) | confirmed |
| C-010 | Mondal et al., PRL 106, 047001 | full_text (arXiv) | confirmed |

## Appendix C: Limits of this review

- Values from figures were read from rendered panels or from the figures' vector paths; the raw data are not available.
- Which of Fig. S9 and the 5 nm curve of Fig. 3a carries the wrong label cannot be settled from the paper.
- The TLS-corrected exponent is a reviewer estimate that assumes ordinary dielectric TLS; the mode frequency of Fig. 2b is not stated.
- Sources were read as arXiv versions; published versions were not opened.
- Most of the paper's references were not checked. The checklist benchmarks named by card id were not re-opened.
- Citation verification "all" covers the ten sources in Appendix B, read as arXiv versions; it does not cover the paper's reference list.
