# Review of "Large anisotropic magnetoresistance in paramagnetic Fe-doped Ta4SiTe4"

| | |
|---|---|
| Paper | arXiv:2610.29463, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that an Fe-doped crystal of the quasi-one-dimensional semiconductor Ta4SiTe4, with no magnetic order down to 2 K, has an anisotropic magnetoresistance of -33% at 8 K and 10 T, and attributes it to the field polarizing anisotropic Fe moments unequally along and across the chains. The measurements of anisotropic paramagnetism and of the large, nonmonotonic magnetoresistance anisotropy hold up and recompute from the figures. The mechanism does not: the resistivity does not follow the moment polarization. With the field across the chains the moments reach a polarization comparable to that along them, yet the resistivity barely changes (+1.5% against -27% at 8 K). The model curve that matches the anisotropy ratio gets both underlying resistivities wrong by large amounts.

**In plain language.** Adding a little iron to this needle-shaped crystal makes its electrical resistance depend strongly on the direction of a magnet, and that observation is solid for the crystal measured. The paper says this is because the iron's tiny magnets line up more easily in one direction. The difference in how easily they line up is modest, far smaller than the difference in resistance. So something else must be involved, and the paper has not shown what.

## 2. What the paper establishes

- Fe-nominal crystals show a Curie-like, anisotropic paramagnetic moment with c as the easy axis, absent in the undoped crystal (B-01, B-02, B-03). Both field directions were measured on one crystal, and the data roughly scale with B/T (B-07). The g ratio does not depend on the assumed spin (B-08).
- The doped crystal shows a large negative magnetoresistance for field along the current and almost none across it (C-03), giving -33% at 8 K, 10 T (C-05) with a maximum near 8 K (C-06). Ordinary orbital magnetoresistance does not by itself explain this (C-07).
- The difference of two squared Brillouin functions peaks near 8.5 K (D-03), and the paper states that its model deviates at the ends of the temperature range (D-06). The supplement discloses a second fit with its residuals.

## 3. Main problems

### 3.1 Critical

#### I-1: The magnetoresistance does not follow the moment polarization (E-01)

The model of Eq. (2) makes the field dependence a function of the polarization P = tanh(g muB B / 2 kB T) alone, with a direction-independent coefficient. Then rho for B//ab at field B should equal rho for B//c at 0.7B (the g ratio 2.8/4.0). At 8 K this predicts about 1.56 ohm cm at 10 T across the chains; the measured value is 2.07 ohm cm (Fig. 3b). The squared-polarization ratio is 0.78 while the measured MR ratio is about -0.05. An extra positive orbital term for B across the current is the natural defence, and the supplement fits one; the fit still gives -21% at 8 K against -33%, peaks at 4 K, and misses individual curves (Fig. S3-1). The evidence therefore does not show that the AMR arises from anisotropic polarization. It remains possible that polarization contributes, together with something not identified (direction-dependent exchange scattering, carrier spin splitting in a resistive host, or anisotropic localized transport). The undoped control, about a hundred times less resistive at 8 K, does not test these.

What would resolve it: rho versus measured M for both directions on the same crystal; a series of Fe contents; a nonmagnetic dopant giving similar resistivity.

### 3.2 Major

#### I-2: The model agreement is in the ratio only (D-01, D-02, D-04)

Eq. (2) scales a P-squared term by the whole zero-field resistivity, which varies about 75-fold from 2 to 20 K. The cited theory gives a squared-magnetization form for magnetic scattering [C-001], and states it for the magnetic part of the resistivity, constant in temperature in a paramagnet [C-002]. With the fitted f = -0.745, Eq. (2) predicts -65% (B//c) and -51% (B//ab) at 8 K, 10 T, against -27.5% and +1.5% measured; the errors offset in Eq. (3). At 2 K it predicts a 32% anisotropy at 2 T that vanishes by 10 T, unlike the data. The supplementary fit uses a coefficient four times smaller and peaks at 4 K. A model that reproduces the field sweeps for both orientations is needed.

#### I-3: The fitted moment model misses the magnetization by more than its quoted precision (B-04)

Fit curves lie below the susceptibility (at 4.8 K, 0.62 against 0.83e-3 cm3/mol along c and -0.12 against 0.08 across), and the 2 K data do not collapse. A ratio of roughly 1.3 to 1.5 is supported; +/-0.01 is a fit error that does not include model error.

#### I-4: The control's magnetoresistance is not shown (C-04)

Only the undoped crystal's angle dependence appears (about 2%), normalized to the 90 degree value. "Little magnetoresistance for either field orientation" needs its field sweeps.

#### I-5: The design principle goes beyond one composition (E-07)

No coordination environment was varied, and the Fe site is unknown. One doped crystal of one host shows the effect; this makes such hosts candidates, not a demonstrated route through environment engineering.

## 4. Minor and cosmetic points

- XRD is shown for the undoped crystal only (A-01).
- The supplementary fit has the sign and rough size of the AMR but its maximum is at 4 K, not 8 K (D-05).
- n and g are effective, S-dependent values (B-05); "dilute, isolated" moments are only approximately supported (B-09).
- The resistivity rise on doping does not show enhanced scattering without carrier densities (C-02).
- Zero-field resistivities in Fig. S3-1 (9.82, 5.17, 5.11 ohm cm at 2, 3, 4 K) are hard to reconcile with the smooth curve of Fig. 3a (C-08); please overlay them.
- The comparison with earlier undoped data could not be checked (C-01).
- The g anisotropy is not tied to any identified crystal field (E-06).
- Reference 10 is a theory paper with no AMR, cited among reports of large AMR (E-03).
- The ~68% value: a secondary review lists it for (Ni80Co20)86Fe14, not Ni80Co20; the original could not be read (E-05).
- The colour bar of Fig. S3-1h reads "0, -5, -0, -15"; the third label is presumably -10.
- Contact geometry, current, crystal dimensions and number of crystals are not given.

## 6. References

Refs. 32 (abstract read) and 33 support the squared-magnetization form for magnetic scattering; neither passage read supports scaling it by the total resistivity. Ref. 10 does not support the statement it is cited with. Ref. 35 shows percent-level paramagnetic AMR; the 1.5% figure was not located in the preprint. Ref. 13 reports about 40 000% in EuTe2, as cited. Ref. 36 could not be read, so the ~68% value stays unverified at its source. Ref. 34 was not opened.

## 7. Methods

Sound: the same crystal rotated for both magnetic axes; several temperatures; spin-value dependence tabulated; field sweeps for both orientations at seven temperatures, which make the headline ratio recomputable; a supplementary fit reported with its shortcomings. Gaps: no chemical analysis or doped-crystal refinement, no contact description, no control field sweeps, no replication, data on request only.

## 8. What would settle the open questions

1. Plot rho(B) for both orientations against M(B) from the same crystal and temperature. (Smallest step toward resolving I-1.)
2. Vary the Fe content, and add a nonmagnetic dopant sample of similar resistivity. (With item 1, resolves I-1.)
3. Show rho(B) of the undoped crystal.
4. Hall measurements for carrier density and mobility.
5. Chemical analysis, Fe site determination, doped-crystal XRD.
6. A second transport crystal, contact description, and zero-field rho(T) overlaid with the sweep values.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: AMR arises from anisotropic polarization of dilute moments | not established |
| B-02: Curie-like paramagnetism to 2 K | established |
| B-03: c is the easy axis | established |
| B-04: S = 1/2 description, ratio 1.43(1) | established in part |
| C-03: large negative MR along c, weak positive across | established |
| C-04: undoped crystal has little MR | established in part |
| C-05: AMR -33% at 8 K, 10 T | established |
| C-06: nonmonotonic temperature dependence | established |
| D-02: model captures the peak | established in part |
| E-07: environment engineering as a route | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Single-crystal XRD measurements confirmed that the crystals adopt… | 1 | Partially Supported | Minor | High |
| A-02 | the magnetic and magnetotransport results presented below are… | 1 | Supported | none | Medium |
| A-03 | The Si atom is surrounded by eight Ta… | 1 | Supported | none | High |
| B-01 | The magnetic susceptibility of undoped Ta4SiTe4 was negative… | 1 | Supported | none | High |
| B-02 | Magnetization measurements reveal Curie-like paramagnetism down to 2… | 1 | Supported | none | Medium |
| B-03 | with the c axis as the magnetic easy… | 1 | Supported | none | High |
| B-04 | The magnetization is described by an effective S… | 2 | Partially Supported | Major | Medium |
| B-05 | The global fit gives n = 3.2(2) ×… | 2 | Partially Supported | Minor | Medium |
| B-06 | The calculated curves capture the overall Curie-like increase… | 1 | Supported | none | High |
| B-07 | the data obtained at different temperatures approximately collapse… | 1 | Supported | none | High |
| B-08 | Although the fitted values of g_i and n… | 1 | Supported | none | High |
| B-09 | These results are consistent with the response of… | 2 | Partially Supported | Minor | Medium |
| C-01 | Undoped Ta4SiTe4 exhibits a temperature dependence consistent with… | 1 | Cannot Evaluate | Minor | Low |
| C-02 | the resistivity of the Fe-doped sample increases more… | 2 | Unsupported | Minor | Medium |
| C-03 | the Fe-doped sample exhibits a large negative magnetoresistance… | 2 | Supported | none | High |
| C-04 | the undoped sample shows little magnetoresistance for either… | 1 | Partially Supported | Major | High |
| C-05 | The resulting AMR ratio reaches –33% at 8… | 2 | Supported | none | Medium |
| C-06 | the magnitude of 𝑟AMR increases upon cooling, reaches… | 2 | Supported | none | High |
| C-07 | points to an anisotropic contribution to AMR that… | 1 | Supported | none | Medium |
| C-08 | In contrast, the resistivity of the Fe-doped sample… | 1 | Supported | none | High |
| D-01 | In the simplest model32,33, polarization reduces the spin-disorder… | 2 | Partially Supported | Major | High |
| D-02 | Despite its simplicity, the model captures the unusual… | 2 | Partially Supported | Major | High |
| D-03 | At 10 T, the model predicts a minimum… | 1 | Supported | none | High |
| D-04 | the observed evolution of the AMR with temperature… | 2 | Partially Supported | Major | High |
| D-05 | The model qualitatively captures key features of the… | 2 | Partially Supported | Minor | High |
| D-06 | Substantial deviations remain at both the lowest and… | 1 | Supported | none | High |
| E-01 | we demonstrate that pronounced AMR can instead arise… | 3 | Unsupported | Critical | Medium |
| E-02 | large AMR has been observed predominantly in magnetically… | 2 | Supported | none | Low |
| E-03 | Large AMR has been reported in dilute magnetic… | 1 | Partially Supported | Minor | High |
| E-04 | the value of |𝑟𝐴𝑀𝑅 | = 33% observed… | 2 | Supported | none | Medium |
| E-05 | larger values have been reported for an optimized… | 1 | Partially Supported | Minor | Low |
| E-06 | The anisotropic 𝑔-factors of these moments are consistent… | 2 | Unsupported | Minor | Medium |
| E-07 | These results show that engineering the local environment… | 3 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | K. Yosida, Anomalous Electrical Resistivity and Magnetoresistance Due to an s-d Interaction in Cu-Mn Alloys, Phys. Rev. 107, 396 (1957) | abstract | confirmed |
| C-002 | A. L. Wysocki et al., First-principles analysis of spin-disorder resistivity of Fe and Ni, Phys. Rev. B 80, 224423 (2009) | full_text | confirmed |
| C-003 | R. D. dos Reis et al., On the search for the chiral anomaly in Weyl semimetals: The negative longitudinal magnetoresistance (2016) | abstract | confirmed |
| C-004 | T. Inohara et al., Large thermoelectric power factor at low temperatures in one-dimensional telluride Ta4SiTe4, Appl. Phys. Lett. 110, 183901 (2017) | abstract | confirmed |
| C-005 | D. V. Baxter et al., Anisotropic magnetoresistance in Ga1-xMnxAs, Phys. Rev. B 65, 212407 (2002) | abstract | confirmed |
| C-006 | K. Y. Wang et al., Anisotropic magnetoresistance and magnetic anisotropy in high-quality (Ga,Mn)As films, Phys. Rev. B 72, 085201 (2005) | abstract | confirmed |
| C-007 | A. W. Rushforth et al., Anisotropic Magnetoresistance Components in (Ga,Mn)As, Phys. Rev. Lett. 99, 147207 (2007) | abstract | confirmed |
| C-008 | S. Katsumoto et al., Strongly Anisotropic Hopping Conduction in (Ga,Mn)As/GaAs, Phys. Status Solidi B 205, 115 (1998) | abstract | confirmed |
| C-009 | I. Genish et al., Paramagnetic anisotropic magnetoresistance in thin films of SrRuO3, J. Appl. Phys. 95, 6681 (2004) | full_text | confirmed |
| C-010 | M. Foygel and A. G. Petukhov, Scattering by atomic spins and magnetoresistance in dilute magnetic semiconductors, Phys. Rev. B 76, 205202 (2007) | full_text | confirmed |
| C-011 | S. Kokado et al., Anisotropic Magnetoresistance Effects in Fe, Co, Ni, Fe4N, and Half-Metallic Ferromagnet: A Systematic Analysis, J. Phys. Soc. Jpn. 81, 024705 (2012) | full_text | confirmed |
| C-012 | H. Yang et al., Colossal angular magnetoresistance in the antiferromagnetic semiconductor EuTe2, Phys. Rev. B 104, 214419 (2021) | abstract | confirmed |
| C-013 | P. Ritzinger and K. Vyborny, Anisotropic magnetoresistance: materials, models and applications, R. Soc. Open Sci. 10, 230564 (2023) | full_text | confirmed |
| C-014 | S. Ishio et al., Anisotropic Magnetoresistance in Fe-Co-Ni Alloys, J. Magn. Soc. Jpn. 23, 427 (1999) | metadata | unverified |
| C-015 | T. McGuire and R. Potter, Anisotropic magnetoresistance in ferromagnetic 3d alloys, IEEE Trans. Magn. 11, 1018 (1975) | metadata | unverified |

## Appendix C: Limits of this review

Ref. 36 was not reachable and ref. 34 was not opened. Several sources were read as abstracts only. Values from plots carry reading uncertainty; the recomputations use points read from Fig. S3-1. Raw data were not available. The search for earlier large paramagnetic AMR was brief. Checklist card benchmarks were not used as evidence.
