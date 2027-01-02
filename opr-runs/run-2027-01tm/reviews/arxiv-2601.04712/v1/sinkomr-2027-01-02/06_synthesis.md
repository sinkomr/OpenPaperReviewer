# Review of "Multigap nodeless superconductivity in Dirac semimetal PdTe"

| | |
|---|---|
| Paper | arXiv:2601.04712v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper uses soft and mechanical point-contact spectroscopy, with resistance and heat capacity, to argue that PdTe is a nodeless two-gap superconductor with 2ΔL = 3.7 kBTc, 2ΔS = 1.1–2.2 kBTc and weak interband scattering, with contact-to-contact variation from Fermi-surface anisotropy. Several spectra do need more than one gap scale (or an anisotropic gap), with a larger scale near 0.55–0.6 meV, and the authors' raw data are deposited. The main quantitative support does not hold as presented. The heat-capacity analysis assumes a normal state (γn = 8.49 mJ mol⁻¹K⁻²) that the deposit's own 2000 Oe run does not support (γn ≈ 5–6), the plotted data and curve violate entropy balance, and the curve is not the model with the quoted parameters. The headline ratio 3.7 does not follow from the paper's own point-contact gaps (3.0–3.2). The two-gap fits leave the small gap weakly determined, and one contact appears under two numbers.

**In plain language.** The measurements suggest that this superconductor has a more complicated energy gap than the simplest kind. Some of the numbers attached to that picture are not secure. In particular the heat-based confirmation needs to be redone with a background that the authors' own files support.

## 2. What the paper establishes

- Superconductivity near 4.3 K in the crystals, with spectroscopic features that vanish there (B-01, D-01).
- Spectra of contacts #2 and #3 are much better described by two gap scales than by one isotropic gap (refit: rms 2.4–3 times smaller) (C-02, E-01 in part).
- The larger gap follows a BCS-like temperature dependence within the error bars (D-02).
- The small gap falls below a single BCS curve, as refits of contact #1 confirm; a weakly coupled second band is a reasonable suggestion (D-03, E-03).
- The deposited band eigenvalues show four band pairs at the Fermi level with density-of-states shares that reproduce the quoted 72% and 24% (E-06, E-07).
- The accounts of earlier ARPES and heat-capacity results are accurate (A-02, A-03, A-04), as is the MgB2 analogy as a precedent (E-05).
- A raw-data deposit under CC BY 4.0, which made most of the checks below possible.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The heat-capacity analysis does not hold as presented (B-02, B-03, B-04)

With the paper's normal state the plotted Ce/T integrates to about 0.80 of γnTc. The red curve integrates to 0.83 γnTc, which no α-model can do, and lies about 15% below the model computed with 2Δ/kTc = 3.7 and 1.7 (20–21 against 17.6 mJ mol⁻¹K⁻² just below Tc). The deposit holds a 2000 Oe run down to 0.52 K. Fits to it give γn ≈ 5.0–6.2 mJ mol⁻¹K⁻², not 8.49, depending on whether the lowest points, which may keep some superconductivity, are included. With these backgrounds ΔC/γTc ≈ 1.1–1.35 and a single gap gives 2Δ/kTc ≈ 3.5–3.7; a second gap improves the fit, by an amount and with parameters that depend on the background. The deposited values also sit about 5–13% below the plotted ones over most of the range. Published γn values for PdTe are 4.8–6.8 [C-002, C-003, C-004].

![Heat capacity from the deposit](figures/heat_capacity_balance.png)

*What to look at: (a) the measured 2000 Oe points lie far below the assumed normal state at low temperature; (b) the two measured entropies meet above Tc, the assumed one lies well above. Redrawn from the authors' deposit, doi:10.5281/zenodo.17837859 (CC BY 4.0), values as deposited.*

Resolution: redo the subtraction with in-field data at a field that fully suppresses superconductivity, plot the curve from stated code, compare one and two gaps.

#### I-2: The headline ratio 2ΔL = 3.7 kBTc is not what the spectroscopy gives (C-04)

ΔL = 0.55–0.61 meV and Tc = 4.3 K give 2.97–3.29. The text's own 3.54 (0.61 meV) and 3.59 are also not reproduced (C-06, minor). A dominant ratio of 3.5–3.7 is possible from a corrected heat-capacity analysis, so a weaker statement, a larger gap of about 3.0–3.7 kBTc, survives. With both spectroscopic gaps below 3.53, the usual two-band expectation of one above and one below [C-007] is not met; the paper does not discuss this.

#### I-3: Two-gap fits are not constrained enough for the quoted values or for the multigap statement as worded (C-02, C-03, C-05, E-01)

No Γ or Z is given. In refits of the deposited spectra, two gaps clearly help #2 and #3 (and #9), only slightly #1 and #5, and hardly #4. With the gaps and weights printed in Fig. 2, #3, #4 and #5 fit no better than with one gap. The small gap is flat in residual over 0.1–0.5 meV for #4 and 0.1–0.4 for #5. Contact #1 is quoted as 0.38 meV in Fig. 2 and about 0.31 meV in Fig. 4(d) from the same file; the refit gives 0.33. Resolution: fit tables with confidence regions, and an anisotropic single-gap comparison.

#### I-4: "Weak interband scattering" is suggested, not tested (E-03)

The small gap does fall below a BCS curve: refits of contact #1 with Γ and Z free give 0.24 meV at 2.5 K against 0.30 for BCS, fixed-barrier fits are much worse, and Fig. 4(b) still shows a weak signal at 4 K. What is missing is the step to a mechanism. No coupling matrix or scattering rate is given for the curve in Fig. 3(c), and the cited Suhl–Matthias–Walker mechanism is interband pairing, which the text calls scattering. The supported statement is that the data are compatible with a weakly coupled second band. Resolution: a two-band fit with quoted parameters.

#### I-5: The contact-to-contact evidence in Fig. 5 (D-05, D-06, D-07)

The files behind Fig. 5(b) contact #7, Fig. 2 contact #1 and Fig. 4 contact #1 are byte-identical, so #7 is not an additional contact. Contact #9, listed as showing only the small gap, fits with Δ ≈ 0.49 meV, outside 0.2–0.4 (Δ = 0.40 meV raises the residual 4.5-fold). Fig. 5(c) itself shows two separate groups (Δ/Δ0 ≈ 0.46 and 0.73 at 2 K) where one common temperature dependence is stated. The histogram's inclusion rule and fit values are not given.

#### I-6: "Nodeless" is not tested by the point-contact data (E-02)

Only s-wave forms are fitted. A simple d-wave form fits #1 and #3 about as well as or better than a single s-wave gap, though worse than two s-wave gaps for #3 and worse for other contacts. This is not evidence for nodes. Thermal conductivity supports a nodeless gap [C-004]; ARPES and one heat-capacity study report bulk nodes [C-001, C-003]. The supported statement is that the spectra are compatible with fully gapped s-wave forms.

#### I-7: The anisotropy explanation and the two-dimensional α band (E-04, E-08)

Crystal orientations are unknown, so spectra are not correlated with direction. In the deposited eigenvalues the band with about 71% of N(EF) disperses about 0.9 eV along kz, like the second band, crosses the Fermi level along kz in 59% of in-plane k-columns, and has ⟨vz²⟩/⟨vx²⟩ ≈ 2. That does not support calling it quasi-two-dimensional. Anisotropy remains a possible cause among others; the proposed 2D/3D mechanism is not supported.

## 4. Minor and cosmetic points

- A-01: "type-II" Dirac semimetal; the cited ARPES study reports type I [C-001].
- A-05: ref. [28] has no heat-capacity measurement. A-06: refs [28, 29] have no ARPES.
- C-01: not all Fig. 2 spectra show shoulders; #2 and #4 are 0.4 K and 0.5 K files, not 0.3 K.
- C-06: 3.54 and 3.59 do not follow from the gap values at 4.3 K.
- C-07: absence of dips does not ensure a ballistic contact [C-008].
- D-03: the small gap's deviation from BCS is supported, but its values above 2 K depend on Γ and Z and end at 3.2 K.
- D-04: the field law is loose, with a different Hc2 for each gap.
- D-08, E-09, E-10: common origin, band assignment and a 0.2 meV gap minimum are not established.
- E-11: fit parameters, histogram values and several temperature series are not deposited.

## 6. References

Refs [27], [29], [30] and [31] support what they are mainly cited for (read as preprints). [28] supports only in part. [32] could not be read. Background references were checked as records only. Two records needed the DOI printed in the PDF ([26], [35]) and match.

## 7. Methods

Sound: a second probe and a public raw deposit; density of states reproduces; transition seen in resistance and heat capacity. Gaps: normal-state subtraction, curve generation, missing Γ and Z, no alternative gap forms, no contact table, no calculation details in the paper.

## 8. What would settle the open questions

1. Redo Fig. 1(b) with a normal state measured at a field that fully suppresses superconductivity, state any scaling, and compare one and two gaps (smallest set for I-1 and I-2, with item 2).
2. Give Tc, Δ, Γ, Z, ω and uncertainties for every contact, with χ² profiles.
3. Label contacts uniquely and state that #7 is #1; list all contacts behind the histogram.
4. Fit anisotropic s-wave and nodal forms.
5. Directional contacts on oriented surfaces, with temperature series through 4.3 K.
6. Show Fermi surfaces and velocity anisotropy.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-02: single gap fails, so multiple gaps | established in part |
| C-03: ΔL 0.55–0.6, ΔS 0.2–0.4 meV | established in part |
| C-04: 2ΔL = 3.7 kBTc | established in part |
| C-05: 2ΔS = 1.1–2.2 kBTc | established in part |
| E-01: multiband superconductivity | established in part |
| E-02: nodeless | established in part |
| E-03: weak interband scattering | established in part |
| E-04: variation from Fermi-surface anisotropy | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Type-II Dirac semimetal | 1 | Unsupported | Minor | Medium |
| A-02 | Reported nodal bulk and nodeless surface gaps | 1 | Supported | none | High |
| A-03 | T³ electronic heat capacity | 1 | Supported | none | High |
| A-04 | p-wave fit from ultralow-temperature heat capacity | 1 | Supported | none | High |
| A-05 | Thermal conductivity, heat capacity and Hc2 | 1 | Partially Supported | Minor | High |
| A-06 | Band structure from ARPES and dHvA | 1 | Partially Supported | Minor | Medium |
| B-01 | Sharp transition at 4.3 K | 1 | Supported | none | High |
| B-02 | Normal-state heat capacity | 2 | Contradicted | Major | High |
| B-03 | Two-gap heat-capacity fit | 2 | Contradicted | Major | High |
| B-04 | Heat capacity confirms multiband superconductivity | 2 | Unsupported | Major | High |
| C-01 | All spectra show two peaks plus shoulders | 1 | Partially Supported | Minor | High |
| C-02 | Single-gap fits fail, so there are several gaps | 2 | Partially Supported | Major | High |
| C-03 | Two consistent gap values | 2 | Partially Supported | Major | High |
| C-04 | 2ΔL = 3.7 kBTc | 2 | Partially Supported | Major | High |
| C-05 | 2ΔS = 1.1–2.2 kBTc | 2 | Partially Supported | Major | Medium |
| C-06 | ΔL ratio of 3.54 from contact #2 | 1 | Contradicted | Minor | High |
| C-07 | Contacts are ballistic | 1 | Unsupported | Minor | Medium |
| D-01 | Features vanish at Tc | 1 | Supported | none | High |
| D-02 | Large gap is BCS-like | 1 | Supported | none | Medium |
| D-03 | Small gap deviates from BCS with a long tail | 2 | Partially Supported | Minor | Medium |
| D-04 | Field dependence of both gaps | 1 | Partially Supported | Minor | Medium |
| D-05 | Gap histogram | 2 | Cannot Evaluate | Major | High |
| D-06 | Four contacts without the large gap | 2 | Contradicted | Major | Medium |
| D-07 | Same temperature evolution for all contacts | 2 | Contradicted | Major | High |
| D-08 | Common origin of the small gaps | 2 | Unsupported | Minor | Medium |
| E-01 | Multigap superconductivity | 2 | Partially Supported | Major | Medium |
| E-02 | Nodeless gap | 2 | Partially Supported | Major | Medium |
| E-03 | Weak interband scattering | 2 | Partially Supported | Major | Medium |
| E-04 | Variation explained by Fermi-surface anisotropy | 2 | Partially Supported | Major | Medium |
| E-05 | MgB2 directional analogy | 1 | Supported | none | Medium |
| E-06 | Four bands cross the Fermi level | 1 | Supported | none | High |
| E-07 | Density-of-states shares | 1 | Supported | none | High |
| E-08 | α band is quasi-two-dimensional | 2 | Contradicted | Major | Medium |
| E-09 | Band assignment of the two gaps | 2 | Unsupported | Minor | Medium |
| E-10 | Anisotropic small gap, minimum 0.2 meV | 2 | Unsupported | Minor | Medium |
| E-11 | Data availability | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Yang et al., doi:10.1103/PhysRevLett.130.046402 | full_text | confirmed |
| C-002 | Chapai et al., doi:10.1038/s41598-023-33237-5 | full_text | confirmed |
| C-003 | Yadav et al., doi:10.1103/PhysRevB.110.054515 | full_text | confirmed |
| C-004 | Zhao et al., doi:10.1103/PhysRevB.109.174502 | full_text | confirmed |
| C-005 | Vashist et al., arXiv:2408.06424 | full_text | confirmed |
| C-006 | Kogan et al., doi:10.1103/PhysRevB.80.014507 | full_text | confirmed |
| C-007 | Daghero et al., doi:10.1088/0953-2048/23/4/043001 | full_text | confirmed |
| C-008 | Sheet et al., doi:10.1103/PhysRevB.69.134507 | full_text | confirmed |
| C-009 | Suhl et al., doi:10.1103/PhysRevLett.3.552 | metadata | unverified |
| C-011 | Shi et al., doi:10.5281/zenodo.17837859 | full_text | confirmed |

## Appendix C: Limits of this review

- The refits use this review's own BTK code with Dynes broadening and a free ±10% scale. The authors' normalization and code are not available, so individual gap values may differ by a few hundredths of a meV. A separate check reproduced the main refits; the scripts are not part of this folder.
- The 2000 Oe run may not be fully normal at the lowest temperatures, so γn from it is a range, not a value.
- Fig. 1(b) and Fig. 5(c) values were read from the rendered figures (heat capacity digitized; about ±0.3 mJ mol⁻¹K⁻²).
- The d-wave comparison is a two-dimensional toy form.
- The sources read on arXiv were not compared with their published versions; ref. [32] and most background references were not read.
- XRD frames and the resistance file were not reanalysed.
- No supplementary text was found; only raw files in the deposit.
