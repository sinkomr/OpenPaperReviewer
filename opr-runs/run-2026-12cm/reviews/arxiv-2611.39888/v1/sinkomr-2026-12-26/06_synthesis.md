# Review of "Influence of the pH on the synthesis of carbon quantum dots and graphene quantum dots with applications potential nanosensors"

| | |
|---|---|
| Paper | arXiv:2611.39888v1 |
| Notices on the paper | none found on arXiv or in Crossref |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The journal version (doi:10.1007/s13538-026-02116-5) could not be opened; findings apply to arXiv v1.

## 1. Summary

The paper heats cellulose in sulfuric acid, takes the first and the twenty-first wash filtrates ("pH 0" and "pH 4"), and reports their absorption, photoluminescence and, for the pH 4 liquid only, electron micrographs. It shows that both liquids absorb UV light and fluoresce, that the second emits at longer wavelength over a broader range, and that the pH 4 liquid contains nanometre-scale crystalline domains. It does not show graphene quantum dots, a pH effect separated from washing, any functional group, or any sensing. The most important reason is that the two samples differ in more than pH and neither was purified or chemically analysed.

**In plain language.** The authors made two glowing liquids from cellulose and acid. The liquids do glow differently. But one is the first rinse and the other the twenty-first, so the difference cannot be put down to acidity alone. The claimed graphene dots and sensor use were not demonstrated.

## 2. What the paper establishes

- The preparation is clearly described (A-01, A-02) and both filtrates fluoresce under UV (A-03).
- Excitation-emission maps of both liquids are a useful, direct record: the 21st filtrate emits near 466 nm instead of 432 nm (C-01), more broadly (C-02), and keeps more of its response at short excitation wavelengths (C-06). Raw intensities differ strongly (C-03), with excitation maxima close to those stated (C-04).
- The first filtrate has a strong absorption band near 283 nm, and absorbance is highest in the far UV for both (B-02).

## 3. Main problems

### 3.1 Critical

#### I-1: Graphene quantum dots and graphene layers are not shown (D-04, D-06, D-07, D-03)

The GQD identification rests on two elongated fringe patches (axis ratios 1.94, 1.90; Fig. 5b). Projected shape does not give thickness or structure; no AFM, Raman or indexed diffraction is reported. The results and conclusions hedge the GQD claim, but the introduction says HR-TEM confirms them and the title presents them as synthesised. Both fringe sets labelled 0.20 nm in Fig. 5c measure 0.24 nm (+/- 0.005) against the figure's own 10 nm bar (Fig. 5c is an enlargement, about 1.73x, of part of Fig. 5a); graphene (100) is 0.213 nm [C-004], and graphene has no in-plane spacing at 0.24 nm. The calibration of the printed figure may be wrong, but then the figure needs correcting. The statement that pH 4 gives GQDs and pH 0 gives CQDs has no structural data for pH 0. Resolution: calibrated micrographs with indexed FFT, AFM heights and Raman for both samples.

#### I-2: pH is not isolated as a variable (E-02, E-01)

"pH 0" is the first filtrate and "pH 4" the 21st (Sec. 2.3). Washing changes which species are present and their concentration as well as acidity. Only pH 4 has structural data and nothing measures yield, so no dependence of structure or production on pH is shown. The optical difference between the two liquids is real; its cause is open. Resolution: adjust the pH of one purified batch.

#### I-3: No functional group is detected, and the 285 nm band has an untested ordinary source (E-04, B-05)

The methods list UV-Vis, PL and HR-TEM only. Hydroxyl, carboxyl, carbonyl and sulfoxide groups are named but not measured (sulfonation would give sulfonic acid groups). The strong band near 283 nm, largely gone after 21 washes, is near the 284 nm maximum of 5-hydroxymethylfurfural, a sugar dehydration product [C-005]. This is a candidate, not an identification: its survival in these conditions was not checked. Resolution: FTIR/XPS on dialysed material and HPLC or NMR of the first filtrate.

#### I-4: Sensing is proposed but not tested (F-03, F-02)

No functionalisation, biological system, analyte or quencher appears in the experiments. Fluorescence makes the liquids candidates; "easy functionalization" and detection by spectral shifts are not demonstrated. Resolution: a calibrated response to one target with a negative control.

### 3.2 Major

#### I-5: Carbon dots are not separated from dissolved molecules, and the imaging is thin (A-04, D-01, D-02)

Only centrifugation and 0.22 um filtration are used. Molecular fluorophores have dominated emission in some other carbon-dot syntheses until removed [C-001]; that precedent is for different precursors. The TEM shows crystalline domains in the pH 4 liquid, but two size measurements and no elemental analysis do not give a size distribution or show the domains are carbon.

#### I-6: The intensity data do not support the protonation account (E-03)

The more acidic liquid is brighter: map maxima of about 240 against 45 (Fig. 3). Where the pH 4 liquid is the brighter one (below about 320 nm excitation; 29 against almost zero at 300 nm), the pH 0 liquid also absorbs strongly. Dilutions and settings are not given, so intensities cannot be compared quantitatively. No protonation is measured.

## 4. Minor and cosmetic points

- A pi-pi* core assignment of the far-UV band is plausible but not localised (B-01).
- No blue shift can be read: the pH 4 spectrum has no maximum in range (B-03).
- The pH 4 "285 nm band" is a weak plateau with a step near 300 nm that needs explaining (B-04).
- pH 0 shows no band at 360 nm (B-06); the explanation that excitation hides it conflicts with p. 8 (B-07).
- Lack of emission does not make the 285 nm band intense, and 285 nm excitation was not measured (B-08).
- A Tauc plot with one exponent does not show a direct gap (B-09); agreement with PL is qualitative (B-11).
- The gaps of 2.9 and 2.7 eV depend on the unstated fit window: refitting the digitised Fig. 2a, the (ahv)^2 intercept runs from 2.9 to 3.8 eV for pH 0 and 2.8 to 3.5 eV for pH 4 across windows between 2.9 and 4.1 eV. It is lower for pH 4 in every window tried (B-10).
- "An increase in fluorescence" at higher pH holds only for short-wavelength excitation; the Conclusions claim only the wider excitation range (E-05).
- The redshift comparison with ref. [15] could not be checked (C-05).
- Particle anisotropy rests on indistinct outlines (D-05); "significant concentrations" is not quantified (F-01).
- Quenching "simple to measure" and an electrochemical biosensor are untested (F-04, F-05).
- Ref. [15] is cited as vol. 7, pp. 5172-5184, June 2022; the record is vol. 19, 101193, September 2022.
- Water pH "around 5,6" is given; how sample pH was measured is not.

## 6. References

All 21 records resolve. The four deep-dived references ([3], [10], [15], [20]) could not be judged: three were read in abstract only and [15] not at all. No finding rests on a claim that any of them says something different.

## 7. Methods

Synthesis is clear but unpurified. PL mapping is a sound qualitative record. Tauc analysis lacks a window and uncertainty. TEM lacks calibration checks, statistics, composition and the pH 0 sample. There are no blanks, replicates or data statement.

## 8. What would settle the open questions

The first four form the smallest set for the Critical findings.

1. Dialyse one batch; split it; set several pH values at equal dilution; measure absorption and quantum yield.
2. FTIR and XPS of purified material, and HPLC or NMR of the first filtrate.
3. TEM with indexed FFT, AFM heights and Raman for both samples, with counts.
4. A sensing titration with negative controls.
5. Deposit raw spectra and micrographs; repeat the synthesis at least three times.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: CQDs confirmed by optics | established in part |
| C-01: redshift between the two samples | established |
| D-01: particles below 10 nm | established in part |
| D-02: crystalline carbon nanoparticles | established in part |
| D-04: graphene-layer structure | not established |
| D-06: GQDs indicated | not established |
| E-01: pH shifts emission | established in part |
| E-02: structure and production depend on pH | not established |
| E-04: functional groups and fluorescence origin | not established |
| F-02: potential as nanosensors | established in part |
| F-03: detection by PL shifts | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | synthesis conditions | 1 | Supported |  | High |
| A-02 | two samples from first and 21st rinse | 1 | Supported |  | High |
| A-03 | both liquids glow under UV | 1 | Supported |  | High |
| A-04 | CQDs confirmed by optics | 2 | Partially Supported | Major | Medium |
| B-01 | ~200 nm band assigned to core | 1 | Partially Supported | Minor | Medium |
| B-02 | first band is the most intense | 1 | Supported |  | High |
| B-03 | blue shift with pH | 1 | Unsupported | Minor | High |
| B-04 | 285 nm band present in both | 1 | Partially Supported | Minor | High |
| B-05 | 285 nm band as CQD edge groups | 2 | Unsupported | Major | Medium |
| B-06 | 360 nm band present in both | 1 | Unsupported | Minor | High |
| B-07 | 360 nm band hidden by excitation | 2 | Unsupported | Minor | High |
| B-08 | 285 nm band intense for lack of emission | 2 | Unsupported | Minor | High |
| B-09 | gap is direct | 2 | Unsupported | Minor | High |
| B-10 | optical gaps 2.9 and 2.7 eV | 2 | Partially Supported | Minor | Medium |
| B-11 | gaps corroborate PL wavelengths | 1 | Partially Supported | Minor | Medium |
| C-01 | emission redshift from pH 0 to pH 4 sample | 1 | Supported |  | High |
| C-02 | broader spectrum in pH 4 sample | 1 | Supported |  | High |
| C-03 | intensity differs | 1 | Supported |  | High |
| C-04 | excitation maxima 370 and 360 nm | 1 | Supported |  | Medium |
| C-05 | redshift agrees with other works | 1 | Cannot Evaluate | Minor | Low |
| C-06 | wider excitation range at pH 4 | 1 | Supported |  | High |
| D-01 | particles below 10 nm | 2 | Partially Supported | Major | Medium |
| D-02 | crystalline carbon nanoparticles confirmed | 2 | Partially Supported | Major | Medium |
| D-03 | lattice spacing 0.2 nm | 2 | Contradicted | Major | Medium |
| D-04 | graphene-layer structure confirmed | 2 | Unsupported | Critical | Medium |
| D-05 | anisotropic particles seen | 1 | Partially Supported | Minor | Medium |
| D-06 | anisotropy indicates GQDs | 2 | Unsupported | Critical | High |
| D-07 | pH 0 gives CQDs, pH 4 gives GQDs | 2 | Unsupported | Major | High |
| E-01 | pH shifts the emission | 2 | Partially Supported | Major | High |
| E-02 | structure and production depend on pH | 2 | Unsupported | Critical | High |
| E-03 | protonation quenches at low pH | 2 | Unsupported | Major | Medium |
| E-04 | functional groups and fluorescence origin | 2 | Unsupported | Critical | High |
| E-05 | higher pH raises broad-spectrum fluorescence | 2 | Partially Supported | Minor | High |
| F-01 | significant concentration after rinsing | 1 | Partially Supported | Minor | Medium |
| F-02 | potential as nanosensors | 1 | Partially Supported | Major | Medium |
| F-03 | easy functionalization, detection by PL shifts | 2 | Unsupported | Critical | High |
| F-04 | quenching simple to measure | 1 | Unsupported | Minor | Medium |
| F-05 | electrochemical biosensor | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Essner (doi:10.1021/acs.chemmater.7b04446) | abstract | confirmed |
| C-002 | Makuła (doi:10.1021/acs.jpclett.8b02892) | metadata | unverified |
| C-003 | Würth (doi:10.1038/nprot.2013.087) | metadata | unverified |
| C-004 | Castro Neto (doi:10.1103/RevModPhys.81.109) | full_text | confirmed |
| C-005 | Zhang (doi:10.1155/2013/506329) | full_text | confirmed |
| C-006 | Liu (doi:10.3389/fchem.2020.605028) | full_text | confirmed |
| C-007 | Zhu et al. (doi:10.1007/s12274-014-0644-3) | abstract | confirmed |
| C-008 | Souza et al. (doi:10.1016/j.biteb.2022.101193) | metadata | unverified |
| C-009 | Ozyurt et al. (doi:10.1016/j.cartre.2023.100276) | abstract | confirmed |
| C-010 | Shabbir (doi:10.3390/inorganics11060262) | abstract | confirmed |
| C-011 | Liu (doi:10.1039/c5cp00646e) | abstract | confirmed |
| C-012 | Bai (doi:10.1039/d3an01024d) | abstract | confirmed |
| C-013 | Manoj (doi:10.1038/s41598-017-18338-2) | full_text | confirmed |

## Appendix C: Limits of this review

- The published journal version was not opened (publisher page returned HTTP 503).
- Refs [3], [10], [20] read in abstract only; [15] not read (in verification its SSRN preprint host could not be resolved and the publisher link gave only a redirect page); several publisher and repository sites refused or were unreachable. Other references were checked by record only unless listed above.
- Benchmarks C-002 and C-003 were not opened and are unverified judgement; no verdict rests on them alone.
- Spectra, maps and micrographs were measured from the embedded figure images, not from raw data. The Fourier analysis uses the printed, compressed micrograph and its scale bar.
- No supplementary material or data were available.
