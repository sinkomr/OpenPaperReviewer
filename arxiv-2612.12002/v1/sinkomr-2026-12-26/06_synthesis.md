# Review of "Composition-Driven Perpendicular Magnetic Anisotropy in Potentiostatically Electrodeposited Co1-xTbx Thin Films"

| | |
|---|---|
| Paper | arXiv:2612.12002v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports Co-Tb films electrodeposited on Si, with perpendicular magnetic anisotropy (PMA) at 22-28 at.% Tb, magnetic compensation there, domain walls pinned by surface mounds, and DFT support. The measurements show that changing the potential changes the deposit's Tb signal, in-plane coercivity and moment, and that the deposits are structurally disordered with small crystalline regions. The central claims do not follow. The most important reason is that the paper's own hysteresis loops show an in-plane easy axis for every film, including the two called perpendicular. Separately, the two EDS spectra labelled 22 and 65 at.% Tb have nearly the same Tb/Co peak ratio.

**In plain language.** The authors say that adding the right amount of terbium makes the film's magnetism point out of the surface. Their own magnetic measurements show it still prefers to lie flat. The chemical spectra also do not show the large difference in terbium between films that the labels state.

## 2. What the paper establishes

- No Tb signal at -1.10 V (A-01); Tb appears only at more negative potentials (A-03, in part).
- No Co-Tb Bragg peaks (B-01); an amorphous layer between Si and film (B-03); crystalline regions of nanometre size in at least one film (B-04, in part).
- The x = 0 and x = 0.65 films are in-plane (C-01), and in-plane coercivity is larger at 22-28 % (C-04).
- The two model intermetallics are metallic in the calculation (F-01), and the relaxed lattice constants are close to reference values (F-03).
- The full loops in both directions, the Pearson coefficients including near-zero ones, and the simulation parameters are printed, which makes the checks below possible.

## 3. Main problems

### 3.1 Critical

#### I-1: The loops show an in-plane easy axis, not PMA (C-02, C-03, C-05)

Read from Fig. 5a,b (ratios ±0.05): x = 0.22 has Mr/Ms about 0.69 in plane and 0.08 out of plane; x = 0.28 about 0.65 and 0.06. In plane the loops saturate by about 2 kOe; out of plane only near 8-9 kOe. These two films have the lowest out-of-plane remanence of the series. Fig. 5c also shows out-of-plane coercivity at its minimum there, where the text says it rises. Rounder MFM domains do not determine an easy axis. An effective anisotropy from both loops, or anomalous Hall data, would settle it.

![Fig. 5a,b: in-plane (left) and out-of-plane (right) loops](figures/fig5ab_loops.jpg)

*Compare the remanence and saturation field of the blue and green loops in the two panels. From Fig. 5 of Rodrigues et al., arXiv:2612.12002v1; cropped to panels a and b.*

#### I-2: The Tb contents do not match the spectra shown (A-02, A-04)

Tb L-alpha / Co K-alpha is about 0.76 (height) and 0.72 (area) in the spectrum labelled x = 0.65, and 0.70 and 0.61 in the one labelled x = 0.22 (±0.1). The labels imply atomic ratios 1.86 and 0.28, a factor 6.6 apart. A strong S peak in both Tb films appears in no composition, O is outside the plotted range, and nothing shows that the Tb is metallic or alloyed. Every composition-dependent statement rests on these numbers. Raw spectra with full quantification and XPS would settle it.

![Fig. 1d: EDS spectra](figures/fig1d_eds.png)

*Compare the Tb and Co peaks in the top two spectra, and note the S peak. From Fig. 1d of Rodrigues et al., arXiv:2612.12002v1; cropped.*

#### I-3: Compensation is not shown (C-06, C-07, F-05)

At 27 % Tb the measured moment is 154 uemu in plane (57 % of Co) and 182 uemu out of plane, the largest in that direction. The in-plane data alone do dip in moment and peak in coercivity (650 Oe) there, but the out-of-plane data do the opposite and no moment is per volume. No divergence of coercivity or sign change is shown; a sputtered-film study saw both at compensation [C-005, preprint]. The VSM values in Table I (-3.33 and about 0 uB) follow from assumed per-atom moments, not from the measured totals. The DFT "drop" from 8.01 to 4.77 uB compares formula units of 9 and 4 atoms; per atom the moment rises from 0.89 to 1.19 uB.

#### I-4: Pinning by surface mounds is not demonstrated (D-04, D-01, D-02, D-03)

The evidence is static AFM/MFM pairs: r = 0.26, 0.0, 0.5, 0.45 for x = 0, 0.22, 0.28, 0.65, without null tests or crosstalk controls. SEM mounds at x = 0.22 (100-160 nm) are several times smaller than the MFM domains. Pinning needs walls followed through a field sweep.

#### I-5: The simulations do not validate the experiment (E-05, E-01, E-02, E-03, E-04)

The paper reports r = 0.14 and -0.06 between simulation and MFM, and in Fig. 8 the processed simulations show elongated bands where the MFM crops show compact blobs. The model uses a positive perpendicular anisotropy (about nine times the demagnetizing energy) although the loops show the opposite; 100 nm thickness, while the deposition charge allows about 40-70 nm of metal at most (calculation in E-02) and TEM shows roughly 10-20 nm; and D = 3 mJ/m^2, about 4.6 times the spiral threshold [C-008], which would set a stripe period near 40 nm (order-of-magnitude estimate). The comparison converts colours of a rendered image to luminance, which is not a stray-field signal.

#### I-6: The anisotropy mechanism is not computed (F-06)

No anisotropy energy or orbital moment is calculated, so the statement that the 4f-5d-3d bridge transmits Tb single-ion anisotropy to Co, and so drives the PMA, is untested. The PMA it is meant to explain is itself not observed (I-1).

### 3.2 Major

#### I-7: The abstract's 3d-4f mechanism holds only in the indirect form (F-02)

The abstract gives strong 3d-4f hybridization near EF as the origin of ordering; Sec. IV says direct 4f-3d overlap is negligible and Fig. 10c,d shows it. The Sec. IV and Conclusions version, indirect 4f-5d-3d exchange, is what survives.

#### I-8: Nanostructure and structural approximants are not tied to a sample or phase (B-04, B-05)

The imaged film is not identified and no size statistics are given. A 2.05-2.10 A spacing is also that of metallic Co, so it cannot validate Tb2Co7 or TbCo3 as local references.

#### I-9: Anisotropy and domain engineering are shown only in part (G-01)

Deposition potential changes the Tb signal, coercivity and MFM appearance. Control of the easy axis, or of domains through morphology, is not shown.

## 4. Minor and cosmetic points

- A-03: the composition trend inherits the quantification problem.
- A-05: ref. 27 deposits from DMF with citric acid [C-001], not from an aqueous bath.
- B-02: absence of XRD peaks may partly reflect the small amount of material.
- B-07: no AFM roughness values.
- C-08: the Co film's moment over 100 nm would give about 96 kA/m, far below bulk Co.
- F-04: the bulk moment ranges in Table I are uncited.
- G-02: ref. 19 is magnetron-sputtered CoGd [C-004]; ref. 4 reports bulk samples [C-009].
- -1.10 V is called x = 0 and x = 0.02; 27 % in Fig. 5 is 28 % in the text.
- Table S2: Tb charge 7.46 e is inconsistent with M/q = 0.87; one Co M/q (-0.13) should be near -0.18.
- Fig. 1b current labels lack minus signs; Ku is printed in J/m; the field axis is labelled B in Oe.

## 6. References

Ref. 27 does not support the aqueous recipe. Ref. 19 does not support the ion-beam statement (preprint read), and ref. 4's abstract does not support sputtered films. Refs. 30 and 31 report aqueous rare-earth codeposition (30 with glycine); abstracts only. Ref. 2 supports the compensation background (preprint). Ref. 1 supports PMA only conditionally. Ref. 34, source of the simulation parameters, could not be read beyond its abstract. Ref. 26 was not opened.

## 7. Methods

XRD plus STEM is a sound way to show disorder. Showing both loop directions is good; moments lack volume normalization and background treatment. EDS omits S and O. MFM lacks crosstalk controls and nulls. The simulations use real topography but unsupported parameters and a non-physical MFM proxy. The DFT is documented but computes no anisotropy.

## 8. What would settle the open questions

Smallest set for the Critical findings:
1. Loops to saturation in both directions with background subtraction and measured film thickness; K_eff (I-1, I-3).
2. Independent composition with S and O (ICP/RBS, XPS) (I-2).
3. In-field MFM with tip-reversal control (I-4).
4. Simulations with measured parameters and computed MFM phase (I-5).
5. Anisotropy energy and orbital moments in DFT (I-6).

Then: identify the STEM sample, give size statistics, and run EXAFS (I-8).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: Tb contents 0, 22, 28, 65 % | contradicted |
| B-04: 5-12 nm nanodomains in amorphous matrix | established in part |
| C-01: x = 0 and 0.65 films are in-plane | established |
| C-02: PMA at x = 0.22 and 0.28 | contradicted |
| C-06: Films near magnetic compensation at 22-28 % Tb | not established |
| D-04: Mounds actively pin domain walls at peak tops | not established |
| E-05: Simulations reproduce and validate the experiment | contradicted |
| F-02: Strong 3d-4f hybridization causes the ordering | established in part |
| F-06: DFT shows how Tb anisotropy drives PMA | not established |
| G-01: Electrodeposition engineers anisotropy and domains | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | No Tb in the -1.10 V film | 1 | Supported | none | High |
| A-02 | Tb contents 0, 22, 28, 65 % | 2 | Contradicted | Critical | High |
| A-03 | Tb fraction rises with more negative potential | 1 | Partially Supported | Minor | Medium |
| A-04 | Tb is co-deposited as an alloy with Co | 2 | Unsupported | Major | Medium |
| A-05 | Recipe follows previous studies | 1 | Partially Supported | Minor | Medium |
| B-01 | No Co-Tb Bragg peaks in GIXRD | 1 | Supported | none | High |
| B-02 | Films lack long-range order | 1 | Partially Supported | Minor | Medium |
| B-03 | Amorphous interlayer on Si | 1 | Supported | none | Medium |
| B-04 | 5-12 nm nanodomains in amorphous matrix | 1 | Partially Supported | Major | Medium |
| B-05 | Tb2Co7 and TbCo3 validated as local references | 2 | Unsupported | Major | High |
| B-07 | x = 0.22 film is roughest by AFM | 1 | Cannot Evaluate | Minor | High |
| C-01 | x = 0 and 0.65 films are in-plane | 1 | Supported | none | High |
| C-02 | PMA at x = 0.22 and 0.28 | 3 | Contradicted | Critical | High |
| C-03 | Out-of-plane Hc and Mr rise with Tb | 2 | Contradicted | Major | High |
| C-04 | In-plane coercivity larger at 22-28 % Tb | 1 | Supported | none | High |
| C-05 | MFM shows out-of-plane anisotropy at 22 and 28 % | 2 | Unsupported | Major | High |
| C-06 | Films near magnetic compensation at 22-28 % Tb | 2 | Unsupported | Critical | High |
| C-07 | VSM moment -3.33 to about 0 uB | 2 | Contradicted | Major | High |
| C-08 | Co film has high moment and low coercivity | 1 | Partially Supported | Minor | Medium |
| D-01 | Topography correlates with MFM contrast | 2 | Partially Supported | Major | Medium |
| D-02 | Domain size set by mound size | 2 | Unsupported | Major | Medium |
| D-03 | Domain boundaries form at mound tops | 2 | Unsupported | Major | High |
| D-04 | Mounds actively pin domain walls at peak tops | 2 | Unsupported | Critical | High |
| E-01 | Simulation parameters come from the loops | 2 | Contradicted | Major | High |
| E-02 | Films are about 100 nm thick | 1 | Contradicted | Major | Medium |
| E-03 | Simulated stripes meet at mound tops | 2 | Partially Supported | Major | Medium |
| E-04 | Smoothed colour luminance approximates MFM | 2 | Unsupported | Major | High |
| E-05 | Simulations reproduce and validate the experiment | 2 | Contradicted | Critical | Medium |
| F-01 | Model crystals are metallic | 1 | Supported | none | High |
| F-02 | Strong 3d-4f hybridization causes the ordering | 2 | Partially Supported | Major | High |
| F-03 | Relaxed lattice within 4 % | 1 | Supported | none | Medium |
| F-04 | Co moments match bulk values | 1 | Partially Supported | Minor | Medium |
| F-05 | DFT moments fall toward compensation with Tb | 2 | Contradicted | Major | High |
| F-06 | DFT shows how Tb anisotropy drives PMA | 2 | Unsupported | Critical | High |
| G-01 | Electrodeposition engineers anisotropy and domains | 2 | Partially Supported | Major | High |
| G-02 | Co-Tb films are made by vacuum PVD | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Li 2009 | abstract | confirmed |
| C-002 | Schwartz 2004 | abstract | confirmed |
| C-003 | Mishra and Podlaha 2006 | abstract | confirmed |
| C-004 | Mishra 2017 | full_text (preprint) | confirmed |
| C-005 | Finley and Liu 2016 | full_text (preprint) | confirmed |
| C-006 | Thorarinsdottir 2023 | abstract | confirmed |
| C-007 | Zhang 2020 | abstract | confirmed for its system only |
| C-008 | Rohart and Thiaville 2013 | full_text (preprint) | confirmed |
| C-009 | Wilfong 2021 | abstract | confirmed |
| C-010 | Johnson 1996 | abstract | confirmed |
| C-011 | Kazakova 2019 | abstract | confirmed |

## Appendix C: Limits of this review

- Plot values were read from the preprint's figures; raw data are not available.
- Ref. 34 was read only as an abstract; refs. 1, 4, 27, 30, 31 likewise. Refs. 19 and 2 were read as preprints. Ref. 26 and the database entries behind Table S1 (crystallography.net, blocked) were not opened.
- Benchmarks for moment normalization, DFT anisotropy practice and local-structure probes are unverified judgement.
- The deposition-charge thickness bound and the DMI period are estimates of this review.
