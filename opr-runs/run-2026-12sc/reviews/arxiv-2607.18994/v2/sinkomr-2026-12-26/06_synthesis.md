# Review of "Annealing-enhanced spin-orbit effects in non-centrosymmetric superconducting NbRe films"

| | |
|---|---|
| Paper | arXiv:2607.18994v2 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that annealing sputtered NbRe films strengthens spin-orbit effects, seen as an upper critical field above the orbital and Pauli limits (20 nm films) and as stronger weak anti-localization (150 nm films). The measurements show that annealing sharpens the diffraction peak, lowers Tc, and changes both Bc2(T) and the normal-state magnetoconductivity. The headline interpretation is not established. No field measured on the annealed film exceeds 5 T, against a Pauli limit of 11.6 T; the annealed film has the weaker, not stronger, magnetoresistance; and the fitted weak-localization amplitude is about 10 to 50 times what three-dimensional theory allows for plausible resistivities. The last point is the most important: the spin-orbit lengths on which the mechanism rests come from that fit.

**In plain language.** The authors heated thin superconducting films and argue that this made an internal effect, spin-orbit coupling, much stronger. Heating clearly changed the films. The data shown do not demonstrate that it strengthened this effect, and some statements in the text disagree with the paper's own graphs.

## 2. What the paper establishes

- Films were prepared by a clearly described recipe (A-01). Annealing sharpens the main diffraction peak and grows the crystallites from about 2 nm to several nanometres (A-04, in part).
- Annealing lowers Tc: by 0.3 K after 30 min and by about 2 K after 45 min (B-01, B-03, in part).
- The as-grown 8 and 20 nm films follow the one-band orbital WHH shape over the measured range (B-04).
- The annealed 20 nm film's Bc2 rises above that shape at the lower measured temperatures, by about 9% to 20% depending on the slope used (B-07, B-10, in part).
- The 150 nm NbRe films have negative magnetoconductivity at 8 K, smaller after annealing, and the two nearly coincide at 9 K (D-07). The Table II parameters reproduce the plotted curves (D-02).
- A Nb film was measured for comparison, and the paper states correctly that its transport analysis gives no direct evidence for triplet pairing (D-09).

## 3. Main problems

### 3.1 Critical

#### I-1: The Pauli-limit violation is an extrapolation that the data do not fix (B-08, B-09)

The highest point in Fig. 2f is 5.0 T at t = 0.64, 43% of Bp = 11.6 T. The violation rests on the form Bc2(0)(1 - t^2)/(1 + t^2). Fitted to the 17 plotted points it gives 12.0 T, not the 13 T of Table I (the same procedure reproduces the paper's 10 and 10.5 T for the as-grown films). Its slope at Tc is Bc2(0)/Tc, so it returns 1.44 times the WHH orbital value for the same slope. WHH fitted to the points reaches 8.9 to 9.8 T, depending on the fit window, and the Table I orbital value is 8.25 T. Bulk NbRe shows the same spread between the two forms [C-005]. Data below 2 K in fields above 12 T would settle it.

![Fig. 2f of the paper: annealed-film data and the orbital curve](figures/fig2f.png)

*What to look at: the points stop at t = 0.64 and 5 T; y ticks are 0, 2, 4, 6, 8 T. From Fig. 2f of Makhdoumi Kakhaki et al., arXiv:2607.18994v2; cropped.*

#### I-2: Annealing does not strengthen the anti-localization signal (D-01)

At 8 K and 7 T the magnetoconductivity is -11.6e-3 for the as-grown film and -7.7e-3 for the annealed one. A strong negative magnetoconductivity is present before annealing and is reduced by it. The fitted ratio Bso/Bphi does rise, but it comes from the fit questioned in I-3. See also I-6 and the figure there.

#### I-3: The weak-localization fit does not identify weak localization, so the spin-orbit parameters are not established (D-03, D-04, D-06)

In three dimensions the normalized amplitude is fixed: A_K = rho x 481 S m^-1 T^-1/2 [C-007]. Table II would need rho of about 7100 (A150) and 3300 microohm cm (N150). A related preprint measures 143 and 330 microohm cm for as-grown and annealed 20 nm films [C-001], an excess of about 50 and 10. The paper gives no resistivity for the 150 nm films; rho would have to be 10 to 50 times these values to remove the problem. No superconducting-fluctuation term is included, although the anomalous Maki-Thompson term is singular near Tc [C-006] (that source treats two-dimensional films), Tc of the 150 nm films is not given, and the 7 T signal of A150 falls from 11.6e-3 to about 4.5e-3 between 8 and 9 K. Bso is also weakly fixed: for N150, any value from 5 to 100 T fits almost as well as 7.36 T. The ratio 20 to 80 and the lengths Lso therefore cannot be relied on. Measuring rho and Tc, fixing A_K, adding fluctuation terms and measuring well above Tc would settle it.

#### I-4: No proof of a local enhancement, or of a protecting mechanism (E-01, E-02)

D comes from 20 nm films annealed for 30 min; Lso from 150 nm films annealed for 6 h. No D is given for the latter, and Lso^2 = D x tau_so. More scattering from oxidized boundaries could also shorten tau_so without any stronger atomic coupling. The Bc2 curves are drawn with lambda_so = 0, so no spin-orbit rate comes from them, and nothing links the two measurements quantitatively.

### 3.2 Major

#### I-5: The orbital-limit excess is smaller than drawn and its explanation does not work (B-07, B-10, B-11, B-12)

The dashed curve in Fig. 2f ends at 7.86 T, implying a slope of 1.80 T/K, below the 1.96 T/K of Table I and the 2.0-2.2 T/K given by the points near Tc. The excess at t = 0.64 is about 30% against the drawn curve and about 9% to 20% for slopes of 2.17 down to 1.96 T/K. The text attributes it to weaker paramagnetic pair breaking and antisymmetric spin-orbit coupling. Those can at most remove paramagnetic limiting, leaving the orbital curve [C-002]; the paper itself calls that curve the ceiling for spin effects. The paper also invokes singlet-triplet mixing, but does not model or test it (B-12). Multiband superconductivity, which can raise Bc2 above the one-band value [C-003] and has been reported for bulk NbRe [C-004], is not considered.

#### I-6: The magnetoresistance text contradicts Fig. 3a (C-01, C-02)

The annealed film has the smaller magnetoresistance at all fields above about 1 T. The quoted alpha = 531, beta = 908 give 1.1e-3 at 7 T for A150 against 11.7e-3 plotted. The drawn curves follow (531, 77) for A150 and (908, 118) for N150, so both parameters are larger after annealing, the opposite of the text.

![Fig. 3a of the paper: magnetoresistance of as-grown and annealed films](figures/fig3a.png)

*What to look at: the annealed film (red) lies below the as-grown film (black). From Fig. 3a of Makhdoumi Kakhaki et al., arXiv:2607.18994v2; cropped, field axis (0-7 T) omitted.*

#### I-7: What annealing is shown to control (E-03)

Annealing changes structure, Tc and transport. Control of spin-orbit effects is not shown, for the reasons in I-1 to I-4.

## 4. Minor and cosmetic points

- A-02: weak extra features near 36 and 43 deg are not discussed, and one broad hump cannot fix the as-grown phase.
- A-03: the text puts the as-grown XRD peak at 40.82 deg, but Fig. 1a puts it at 40.2-40.4 deg, so the quoted expansion from a = 9.37 to 9.49 A is not shown. The abstract and conclusions do not use it.
- A-04: Fig. 1a gives about 7 nm for N20-45min, not 10 nm (instrumental width not removed).
- A-05, B-02: causes of the expansion and of the Tc drop are asserted without measurement.
- A-06: the chi phase is said to be absent in as-grown films, yet A20 is indexed to it; [27] could not be read.
- B-01: Fig. 1b gives Tc = 6.84 K for A20; the text and Table I give 6.60 K.
- B-03: "minor" suppression holds for 30 min, not for 45 min.
- B-05: the A8 curve ends near 8.8 T; Table I gives 8.12 T.
- B-06: for N20-30min, slope 1.96 T/K implies D = 0.56 cm2/s and Borb = 8.52 T, not 0.57 and 8.25.
- B-13: exceeding the Pauli limit would not be specific to antisymmetric spin-orbit coupling.
- D-05, D-08: the 3D criterion and the Nb interpretation rest on fits with the same amplitude problem.

## 6. References

[11] was read (preprint) and supports the use of the two-parameter magnetoresistance form, which it motivates by a two-band model [C-004]. [7] was read (preprint) as background [C-002]. [27], [28], [31] and [35] could not be read [C-008 to C-011]. A related preprint not cited by the paper [C-001] reports resistivity of as-grown and annealed 20 nm films, which bears directly on the transport analysis and on "diffusivity is preserved".

## 7. Methods

Sound: a described growth and annealing recipe, raw resistive transitions shown at every field, a Nb comparison film, and fitted curves that reproduce the plotted magnetoconductivity. Gaps: different annealed films carry structure, Bc2 and magnetotransport; no resistivity or Tc for the 150 nm films; no uncertainties or replication; one-band WHH without slope fit or alternative models; free weak-localization amplitude without fluctuation terms. Numbers read from the figures in this review come from the vector graphics of the PDF.

## 8. What would settle the open questions

The smallest set for the Critical findings is the first three.

1. Resistivity and Tc of A150, N150 and Nb150; refit with the amplitude fixed to theory and with fluctuation terms; data at 20-30 K.
2. Bc2 of N20-30min below 2 K in fields above 12 T.
3. D, resistivity, Bc2, magnetoconductivity and XRD on one matched pair of as-grown and annealed films.
4. A two-band fit of Bc2(T), and criterion dependence.
5. Corrected Eq. (2) parameters, A20 XRD peak position and A20 Tc.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: Annealing drives strong WAL | contradicted |
| B-09: Pauli limit violation | not established |
| B-10: Orbital limit exceeded | established in part |
| D-03: Negative MC is weak anti-localization | not established |
| D-06: Spin-orbit ratio rises | not established |
| E-01: Proof of local enhancement | not established |
| E-02: Mechanism protecting superconductivity | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sample set | 1 | Supported | none | High |
| A-02 | Phase from XRD | 2 | Partially Supported | Minor | Medium |
| A-03 | Peak shift and lattice expansion | 2 | Contradicted | Minor | High |
| A-04 | Grain growth | 2 | Partially Supported | Minor | Medium |
| A-05 | Cause of the expansion | 2 | Unsupported | Minor | Medium |
| A-06 | Chi phase after annealing only | 2 | Cannot Evaluate | Minor | Low |
| B-01 | Tc suppression | 1 | Partially Supported | Minor | High |
| B-02 | Cause of Tc suppression | 2 | Unsupported | Minor | Medium |
| B-03 | Size of the suppression | 1 | Partially Supported | Minor | High |
| B-04 | As-grown films are orbital limited | 2 | Supported | none | Medium |
| B-05 | Extrapolated WHH values | 1 | Partially Supported | Minor | High |
| B-06 | Diffusivity unchanged | 2 | Partially Supported | Minor | Medium |
| B-07 | Data above the orbital curve | 2 | Partially Supported | Major | High |
| B-08 | GL extrapolation of 13 T | 2 | Contradicted | Major | High |
| B-09 | Pauli limit violation | 3 | Unsupported | Critical | High |
| B-10 | Orbital limit exceeded | 2 | Partially Supported | Major | Medium |
| B-11 | Read as weakened pair breaking | 3 | Unsupported | Major | High |
| B-12 | ASOC and the orbital ceiling | 3 | Unsupported | Major | Medium |
| B-13 | Hallmark of ASOC | 2 | Partially Supported | Minor | Medium |
| C-01 | MR fit parameters | 1 | Contradicted | Major | High |
| C-02 | MR stronger after annealing | 2 | Contradicted | Major | High |
| D-01 | Annealing drives strong WAL | 2 | Contradicted | Critical | Medium |
| D-02 | Kawabata form fits the data | 1 | Supported | none | High |
| D-03 | Negative MC is weak anti-localization | 2 | Unsupported | Critical | Medium |
| D-04 | Extracted lengths | 2 | Unsupported | Major | Medium |
| D-05 | Three-dimensional regime | 1 | Partially Supported | Minor | Medium |
| D-06 | Spin-orbit ratio rises | 3 | Unsupported | Critical | Medium |
| D-07 | Temperature dependence | 1 | Supported | none | High |
| D-08 | Nb reference | 2 | Partially Supported | Minor | Medium |
| D-09 | No direct triplet evidence | 1 | Supported | none | High |
| E-01 | Proof of local enhancement | 3 | Unsupported | Critical | High |
| E-02 | Mechanism protecting superconductivity | 3 | Unsupported | Critical | High |
| E-03 | Annealing as tuning parameter | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Makhdoumi Kakhaki et al.: Annealing-induced grain coarsening and voltage kinks in superconducting NbRe films, arXiv  | full_text | confirmed |
| C-002 | Smidman: Salamon, Yuan, Agterberg, Superconductivity and spin-orbit coupling in non-centrosymmetric | full_text | confirmed |
| C-003 | Gurevich: Enhancement of the upper critical field by nonmagnetic impurities in dirty two-gap superco | full_text | confirmed |
| C-004 | Sundar et al.: Study of Nb0.18Re0.82 non-centrosymmetric superconductor in the normal and superconducting | full_text | confirmed |
| C-005 | Karki et al.: Physical properties of the noncentrosymmetric superconductor Nb0.18Re0.82, Phys. Rev. B 83 | full_text | confirmed |
| C-006 | Glatz et al.: Fluctuoscopy of disordered two-dimensional superconductors, arXiv (2010) | full_text | confirmed |
| C-007 | Willems van Beveren et al.: Anisotropic three-dimensional weak localization in ultrananocrystalline diamond films with | full_text | confirmed |
| C-008 | Makhdoumi Kakhaki et al.: Effect of thermal annealing on the average and local structure of superconducting polycrys | metadata | unverified |
| C-009 | Werthamer: Helfand, Hohenberg, Temperature and purity dependence of the superconducting critical fiel | metadata | unverified |
| C-010 | Kawabata: Theory of negative magnetoresistance I, J. Phys. Soc. Jpn. 49, 628 (1980) | metadata | unverified |
| C-011 | Makhdoumi Kakhaki et al.: Upper critical magnetic field in NbRe and NbReN micrometric strips, Beilstein J. Nanotechn | metadata | unverified |

## Appendix C: Limits of this review

- [27], [28], [31], [35] were not read; several repository and publisher hosts were refused by the session network policy. A-06 is Cannot Evaluate for this reason.
- Sources read only as preprints: C-001 to C-007. The I-3 resistivities come from a preprint and from 20 nm films, not the 150 nm films measured here.
- No raw data: values were read from the plotted points. Fits in this review carry statistical errors only.
- Checklist benchmarks for P-14 and P-15 are unverified judgement.
- References [14], [17]-[20], [22]-[25], [29], [33], [34] were not record-checked.
