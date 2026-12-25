# Review of "Tuning of superconducting and physical properties of Mo1-xSix thin films for Superconducting Nanowire Single-Photon Detector Applications"

| | |
|---|---|
| Paper | arXiv:2611.28927v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | claude-sonnet-5-6; effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper surveys sheet resistance of co-sputtered Mo1-xSix films, with four Tc values on thick films and an estimate of kinetic inductance. The qualitative trends hold: R_sq rises as films get thinner and as Si content rises, Tc is lower at high Si content, and SiO2 and Si3N4 substrates give the same R_sq within about 11%. Several headline numbers do not follow from the paper's own data: the R_sq and resistivity ranges, a monotonic Tc, and the R_sq values that enter the kinetic inductance. The most important reason for caution is that no single sample list exists from which the quoted numbers can be reproduced. No finding is rated Critical.

**In plain language.** The authors made very thin films of a superconducting alloy and measured how strongly they resist current. The general behaviour looks right. Several of the summary numbers disagree with the paper's own tables and plots, so they should not be used as design values until corrected.

## 2. What the paper establishes

- R_sq increases with decreasing thickness and with Si content (C-03, C-04, C-10); at 42 nm the x = 0.5 film has about twice the R_sq of the x = 0.2 films.
- Four thick films have Tc between 5.2 and 7.7 K (D-01), consistent with published MoSi values (D-04).
- Films on Si/SiO2 and Si/Si3N4 agree within 11% from 1 to 30 nm (E-01), one film per condition.
- The x = 0.35, 41 nm film shows no crystalline reflection, against a Mo reference that does (B-02). Including that positive control and attempting XRR are sound practice.
- The deposition recipe and the composition formula are stated (A-01); the kinetic inductance expression is the standard one (F-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Quoted R_sq and resistivity ranges disagree with the data (C-01, C-02)

Table II lists 125-18518 ohm/sq on Si substrates and Fig. 4 shows about 21 ohm/sq, against the quoted 110-1990. From Table II, rho = R d gives 553-596 uOhm cm at 1.54 nm and about 1800 uOhm cm at 1 nm, against 125-478 (and 273-478 for the series). Restricting to the d >= 2.4 nm set named in Sec. III E still gives up to 2281 ohm/sq and 547 uOhm cm. A per-film table and corrected ranges would resolve it.

#### I-2: Kinetic inductance is computed from resistances that the data do not show (F-02, F-03)

For x = 0.27-0.32, Fig. 1 shows 312, 326, 359 and 474 ohm/sq, not 200-360. With the paper's own formula and gap the range is about 66-104 pH/sq, not 42-79. The order of magnitude is unchanged.

#### I-3: Thickness verification is asserted, and the XRR figure does not match it (B-04)

No XRR or QCM values are tabulated. Assuming Cu K-alpha, the fringe periods of Fig. 3 on the labelled 2-theta axis correspond to about 82-95 nm (stated 41) and 111-137 nm (stated 72). Read as an incidence angle theta, they give 41-44 nm and 56-61 nm, so the first agrees and the second (the Mo reference) is 15-22% low; the position of the low-angle edge favours this reading (background knowledge). The result depends on the unstated wavelength and axis. Since every resistivity uses d, fitted values with uncertainties are needed.

#### I-4: Tc is not monotonic in Table I (D-02)

6.28 K at x = 0.25 is followed by 6.52 K at x = 0.30. The body discounts the step on uncertainties it does not give. An overall decrease from x = 0.16 to 0.40 is supported; "monotonically" is not.

#### I-5: Amorphous structure is shown for one composition (B-01)

The abstract says XRD confirms it across the full range. One alloy pattern (x = 0.35, 41 nm) is shown, and Sec. III A says nanocrystals cannot be excluded at x = 0.143. Patterns at the ends of the range and TEM on a thin Mo-rich film would settle it.

#### I-6: The basis for choosing a stoichiometry is incomplete (F-06)

Composition is nominal, Tc is measured only on four thick films, and no selection criterion or thin-film R(T) is given. The paper supports a preliminary survey of R_sq.

## 4. Minor and cosmetic points

- A-02 (Minor): The formula is standard, but composition is nominal: no independent composition measurement is reported.
- A-03 (Minor): Factors below 4.53 that depend on dimensions describe a finite-size four-probe correction, not the van der Pauw method as named.
- A-04 (Minor): No transition width or R(T) curve is reported for any film.
- A-05 (Minor): The inclusion rule is not stated, so it cannot be tested.
- A-06 (Minor): Table II and Fig. 4 show films of 1.0-61 nm, and the summary gives 2-6.1 nm for 21 films.
- B-03 (Minor): The alloy trace also has a second broad maximum near 57 deg and a rise to a strong feature near 89 deg that are not discussed.
- B-06 (Minor): The cited abstract supports amorphous films from 20% Si upward but says nothing about bcc; another source supports crystallization above 80% Mo.
- C-05 (Cosmetic): The dashed line is straight on linear axes, not exponential.
- C-06 (Minor): Per-point thickness is not given, so the attribution cannot be checked.
- C-07 (Minor): Values near 185-220 uOhm cm are reported for MoSi; the higher values the data reach were not checked against the cited works.
- C-08 (Minor): Resistivity magnitude fits disordered metals, but the cited correlation concerns the temperature coefficient, which is not reported.
- C-09 (Minor): The endpoints hold only for x = 0.2 at large d and only for x = 0.5 below 3 nm.
- C-11 (Minor): R times d is near constant from 5 to 30 nm, but only the 1 nm films are clearly steeper.
- C-13 (Minor): The series resistivity is not 273-478 uOhm cm: even for d >= 2.4 nm (Sec. III E) it is about 259-547, a factor of about 2.1. The conclusion of a roughly inverse dependence survives.
- C-14 (Minor): This holds to about 30% from 1.5 to 30 nm but not at 1 nm.
- D-03 (Minor): Neither a composition uncertainty nor a transition width is reported.
- D-05 (Minor): The full text of ref. 8 was not reached and its abstract gives no Tc.
- D-06 (Minor): The abstract of ref. 14 gives a maximum of 7.6 K for 100 nm films at Mo83Si17.
- E-02 (Minor): Al2O3 films are higher by 10-40% from 1.54 to 2.9 nm but lower at 1 nm.
- E-03 (Minor): At 1 nm the Al2O3 film is lower than both Si-substrate films.
- E-04 (Minor): Neither mechanism is tested, as the paper says.
- E-05 (Minor): Fig. 4, part of the transport analysis, plots Si-substrate x = 0.5 films near 1.5 and 1.9 nm, and Table II goes to 1 nm.
- E-06 (Minor): No 1/d guide appears in any figure, and Al2O3 resistivity varies from 408 to 714 uOhm cm between 30 and 1.54 nm.
- F-04 (Minor): A lower thin-film Tc raises LK, but the bound also assumes Delta = 1.76 kTc and room-temperature R.
- F-05 (Minor): The order of magnitude is plausible for SNSPD films, but the quoted numbers do not follow from the data.
- F-07 (Cosmetic): The relation is correct, but the arXiv version of ref. 24 does not discuss kinetic inductance.
- Reference 15 is printed with the wrong venue (the record found is Nanotechnology 21, 445202 [C-001]). Reference 5 is printed with article number 062601; the record has 172601 [C-013].
- Wording: "S3N4" for Si3N4, "respectfully" for "respectively", a stray comma in "7.7,K", and x = 0.16 in Table I against 0.17 in the text.

## 6. References

Refs. 15 (formula; venue wrong), 16 and 11 support their use. Ref. 14 gives 7.6 K where the paper says 7.4 K (abstract only). Ref. 24, read as its arXiv version, does not discuss kinetic inductance. Refs. 8, 17 and 23 could not be judged from their abstracts. Full texts of refs. 8 and 14 were not reachable. Ref. 10 supports the 93% WSi figure; the MoSi material behind the 98% figure of ref. 13 is taken from a later study that cites it [C-004], not from its abstract.

## 7. Methods

Sound: stated deposition conditions, a Mo positive control for XRD, a three-substrate comparison, standard formulas. Gaps: no sample table, no composition measurement, no XRR values, no probe geometry, no R(T), no replicates or uncertainties, no data statement.

## 8. What would settle the open questions

1. A table of every film: x, d (QCM and XRR), substrate, R_sq, rho, Tc, and which figures use it. This resolves I-1, I-2 and most of the minor points.
2. XRR fits with fitted thickness, uncertainty, wavelength and correct axis (I-3).
3. R(T) curves with criterion and widths, and repeats at x = 0.25 and 0.30 (I-4).
4. XRD at x = 0.14 and 0.5 with substrate background, and TEM (I-5).
5. Composition by EDS, XPS or RBS, and thin-film Tc(x) (I-6).

No finding is Critical, so no smallest set is marked for one.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Amorphous across the composition range | established in part |
| B-04: XRR verifies thickness | established in part |
| C-01: R_sq ranges 110-1990 ohm/sq | established in part |
| C-02: rho is 125-478 uOhm cm | established in part |
| C-03: R_sq rises with x and falls with d | established |
| D-01: Tc 5.2-7.7 K on thick films | established |
| D-02: Tc falls monotonically with x | established in part |
| F-03: L_K about 42-79 pH/sq | established in part |
| F-06: Basis for choosing stoichiometry | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Films with Si contents of x = 0.14–0.5… | 1 | Supported | none | High |
| A-02 | The Si fraction x was calculated from the… | 1 | Partially Supported | Minor | High |
| A-03 | The correction factor for finite sample geometry was… | 2 | Partially Supported | Minor | Medium |
| A-04 | The width of the resistive transition δTc was… | 1 | Unsupported | Minor | High |
| A-05 | Samples with well-defined composition and thickness were included… | 2 | Unsupported | Minor | High |
| A-06 | The film thicknesses in the primary thin-film series… | 1 | Contradicted | Minor | Medium |
| B-01 | X-ray diffraction confirms an amorphous structure across the… | 2 | Partially Supported | Major | High |
| B-02 | A crystalline Mo peak was observed only in… | 1 | Supported | none | Medium |
| B-03 | the M o0.65 Si0.35 film of comparable thickness… | 1 | Partially Supported | Minor | High |
| B-04 | X-ray reflectometry is used to verify film thicknesses.… | 2 | Partially Supported | Major | Medium |
| B-05 | Both the 41 nm M o0.65 Si0.35 film… | 1 | Supported | none | Medium |
| B-06 | Films with Mo content exceeding ≈ 80% are… | 1 | Partially Supported | Minor | Medium |
| C-01 | The room-temperature sheet resistance ranges from 110 to… | 2 | Partially Supported | Major | High |
| C-02 | corresponding to resistivities of 125–478,µΩ·cm… | 2 | Partially Supported | Major | High |
| C-03 | The sheet resistance generally increases with increasing Si… | 2 | Supported | none | High |
| C-04 | R□ tends to increase with Si content.… | 1 | Supported | none | Medium |
| C-05 | Dashed line: exponential guide R□ = a exp(bx).… | 1 | Contradicted | Cosmetic | High |
| C-06 | We attribute a large part of the scatter… | 2 | Unsupported | Minor | High |
| C-07 | These values are in line with those reported… | 1 | Partially Supported | Minor | Medium |
| C-08 | which supports the interpretation of our films as… | 1 | Partially Supported | Minor | Medium |
| C-09 | For both compositions R□ increases with decreasing thickness,… | 1 | Partially Supported | Minor | High |
| C-10 | At a given thickness the x ≈ 0.5… | 1 | Supported | none | High |
| C-11 | In the range d ≈ 5–30 nm the… | 2 | Partially Supported | Minor | High |
| C-12 | In the thickness range of 5–15 nm the… | 1 | Supported | none | Medium |
| C-13 | Within this series, ρ ranges from 273 to… | 2 | Contradicted | Minor | High |
| C-14 | The data are thus broadly compatible with an… | 2 | Partially Supported | Minor | High |
| D-01 | Additional measurements on thicker reference films show superconducting… | 2 | Supported | none | Medium |
| D-02 | with Tc decreasing monotonically at higher Si contents… | 2 | Partially Supported | Major | High |
| D-03 | The two intermediate compositions, x ≈ 0.25 and… | 2 | Unsupported | Minor | High |
| D-04 | Our values of 7.7 K at x ≈… | 1 | Supported | none | Medium |
| D-05 | Banerjee et al.8 found Tc ≈ 7.3 K… | 1 | Cannot Evaluate | Minor | Medium |
| D-06 | Bosworth et al.14 similarly reported Tc ≈ 7.4… | 1 | Partially Supported | Minor | Medium |
| D-07 | the values in Table I represent an upper… | 2 | Supported | none | Medium |
| D-08 | increasing the Si content raises the normal-state resistance… | 2 | Supported | none | Medium |
| D-09 | The Tc values in I therefore refer to… | 1 | Supported | none | Medium |
| E-01 | A comparison of films on different substrate types… | 2 | Supported | none | High |
| E-02 | while films on Al2 O3 exhibit elevated sheet… | 2 | Partially Supported | Minor | High |
| E-03 | Films on Al2 O3 , by contrast, show… | 2 | Contradicted | Minor | High |
| E-04 | This behaviour may be attributed to enhanced interface… | 2 | Unsupported | Minor | High |
| E-05 | Since the films used for the transport analysis… | 1 | Contradicted | Minor | High |
| E-06 | Over most of the thickness range the data… | 2 | Partially Supported | Minor | High |
| F-01 | In the dirty limit and at T ≪… | 1 | Supported | none | High |
| F-02 | For the films with x = 0.27–0.32 and… | 2 | Contradicted | Major | High |
| F-03 | Eq. (3) yields LK ≈ 42–79 pH/□.… | 2 | Partially Supported | Major | High |
| F-04 | these values represent a lower bound for the… | 2 | Partially Supported | Minor | Medium |
| F-05 | The roughly estimated kinetic inductance of approximately 42–79… | 1 | Partially Supported | Minor | Medium |
| F-06 | These results characterize the accessible parameter space of… | 2 | Partially Supported | Major | High |
| F-07 | The practical relevance of R□ for detector design… | 1 | Partially Supported | Cosmetic | Medium |
| G-01 | WSi-based detectors have demonstrated system detection efficiencies above… | 1 | Supported | none | High |
| G-02 | MoSi-based detectors have since reached system detection efficiencies… | 1 | Supported | none | Medium |
| G-03 | Mo1−x Six was introduced as an SNSPD material… | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | A. J. Annunziata, D. F. Santavicca, L. Frunzio, G. Catelani, M. J. Rooks, A. Frydman, D. E. Prober, Tunable superconducting nanoinductors, Nanotechnology 21, 445202 (2010) | full_text | confirmed |
| C-002 | M. Erbe et al., Mo-Si superconducting nanowire single-photon detectors on GaAs, Phys. Rev. Applied 22, 014072 (2024) | full_text | confirmed |
| C-003 | Yu. P. Korneeva et al., Superconducting single-photon detector made of MoSi film, Supercond. Sci. Technol. 27, 095012 (2014) | full_text | confirmed |
| C-004 | X. Zhang, I. Charaev, H. Liu, T. X. Zhou, D. Zhu, K. K. Berggren, A. Schilling, Physical properties of amorphous molybdenum silicide films for single-photon detectors, arXiv (2021) | full_text | confirmed |
| C-005 | D. Bosworth, S. L. Sahonta, R. H. Hadfield, Z. H. Barber, Amorphous molybdenum silicon superconducting thin films, AIP Advances 5, 087106 (2015) | abstract | confirmed |
| C-006 | A. Banerjee et al., Characterisation of amorphous molybdenum silicide (MoSi) superconducting thin films and nanowires, Supercond. Sci. Technol. 30, 084010 (2017) | abstract | confirmed |
| C-007 | S. Kubo, Superconducting properties of amorphous MoX (X=Si, Ge) alloy films for Abrikosov vortex memory, J. Appl. Phys. 63, 2033 (1988) | abstract | confirmed |
| C-008 | A. Semenov, A. Engel, H.-W. Hübers, K. Il'in, M. Siegel, Spectral cut-off in the efficiency of the resistive state formation caused by absorption of a single-photon in current-carrying superconducting nano-strips, Eur. Phys. J. B 47, 495 (2005) | full_text | confirmed |
| C-009 | A. Semenov et al., Optical and transport properties of ultrathin NbN films and nanostructures, Phys. Rev. B 80, 054510 (2009) | abstract | confirmed |
| C-010 | J. H. Mooij, Electrical conduction in concentrated disordered transition metal alloys, Phys. Status Solidi A 17, 521 (1973) | abstract | confirmed |
| C-011 | F. Marsili et al., Detecting single infrared photons with 93% system efficiency, Nature Photonics 7, 210 (2013) | full_text | confirmed |
| C-012 | D. V. Reddy, R. R. Nerem, S. W. Nam, R. P. Mirin, V. B. Verma, Superconducting nanowire single-photon detectors with 98% system detection efficiency at 1550 nm, Optica 7, 1649 (2020) | abstract | confirmed |
| C-013 | F. Avitabile et al., Superconducting nanowire single photon detectors based on NbRe nitride ultrathin films, Appl. Phys. Lett. 127, 172601 (2025) | abstract | confirmed |
| C-014 | X. Zhang et al., Characteristics of superconducting tungsten silicide WxSi1-x for single photon detection, Phys. Rev. B 94, 174509 (2016) | full_text | corrected |

## Appendix C: Limits of this review

- Full texts of refs. 8, 14, 17 and 23 were not read, so what the review says of them rests on their abstracts; several institutional and publisher hosts were blocked or refused. Tinkham (ref. 25), refs. 18-20 and 22 were not checked.
- Values from figures were read from 400-900 dpi renders; no raw data exist for this review to use.
- The XRR estimate assumes Cu K-alpha and a simple refraction-corrected fringe formula, not a layer-model fit.
- Statements about van der Pauw geometry factors and bulk Mo Tc rest on background knowledge not checked in this run.
