# Review of "Microscopic origin of an exceptionally large phonon thermal Hall effect from charge puddles in a topological insulator"

| | |
|---|---|
| Paper | arXiv:2602.05569v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports thermal Hall ratios of 2.1–2.7% in two crystals of TlBi0.15Sb0.85Te2, with κxy peaking at a few tesla, and attributes this to charge puddles that pass a carrier Hall effect to the phonons. The measured ratio and the unusual field dependence are supported by the data, although the paper gives no description of the thermal measurement. The mechanism is a plausible, quantitatively possible explanation, but it is not yet demonstrated: the amplitude comes from a fitted density, the large-puddle limit behind the fit is assumed, and the external values offered as support are order-of-magnitude ones from another compound or from a model fit for the other carrier type. The internal test on the field dependence of κxx is met only to order of magnitude. No headline claim is overturned.

**In plain language.** A magnetic field makes heat in this material drift sideways much more than is usual for a non-magnetic solid, and the measurements show this in two samples. The authors explain it by small conducting pockets inside an otherwise insulating crystal. The explanation fits the shape of the data, but the sizes and numbers of the pockets have not been measured independently, so it remains a good hypothesis rather than a proven cause.

## 2. What the paper establishes

- Both crystals show κxy/κxx of about 2% or more (B-01), larger than the nonmagnetic phonon values found in the sources opened (B-02) and comparable to the largest reported in magnetic cuprates (B-07).
- κxy(B) has a clear maximum at a few tesla at low and intermediate temperature, and the peaks move with field and temperature (B-03, B-04).
- A Wiedemann-Franz estimate shows that mobile carriers measured in transport cannot produce most of the signal, above all at low temperature (C-02 in the narrower sense, C-03, D-02); κxx is mainly phononic (A-05).
- A single-band Drude form with two parameters describes κxy(B) well (D-01, D-03), and one mobility suffices (G-06).
- The theory's volume-average result (E-01) and its analytic small-field susceptibility, Eq. (A13) (E-02, E-04), hold under the stated assumptions; Eq. (A13) was rederived.
- Thermal and electrical transport were measured on the same two crystals, and the paper offers its own test of the model on κxx.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The mechanism is consistent with the data but not demonstrated (G-01, G-02, G-08)

Eq. (1) has two free parameters at every temperature, so the field shape is tested and the amplitude is not: any mechanism with this shape could be matched by choosing n. No puddle density, size, volume fraction or electron-phonon coupling is determined for these crystals, and no measurement varies the puddles. Alternatives not tested by measurement include phonon scattering from charged defects and, at high temperature, bipolar carrier transport. Established: a large κxy with a Drude-like field dependence for which puddles are a credible explanation. Resolution: fix n, μ and Reff independently and predict κxy(B,T), or vary the compensation and show that κxy follows the measured puddle population.

#### I-2: The large-puddle limit is assumed (D-06)

Eq. (1) follows from the model only for Reff = R (α/κ_ch)^1/2 ≫ 1. Neither α nor R is estimated. Nearness to percolation, proposed for a different crystal [C-002], favours large connected regions, but not large compared with the thermalization length. The good fit does not settle this: in a numerical solution of Eq. (A6) made for this review, the Eq. (1) form fits χ⊥ over μB = 0.25–8 to 1–1.5% rms of the peak for Reff = 1–5, while the fitted mobility is only 0.2–0.8 of the true one. Established: a Drude-like shape that a puddle model gives over a wide range of Reff. Resolution: estimate α and R, which also fixes what the fitted n and μ mean.

## 4. Minor and cosmetic points

- D-05: density and mobility agree with expectations only to order of magnitude and at low temperature. The density for BiSbTeSe2 at 5 K, 4×10¹⁷ cm⁻³ [C-003], is 3–8 times below the low-temperature fit; puddle carriers there almost vanish by about 40 K [C-001].
- F-01: for S2 near 65–80 K the measured Δκxx is below the estimate that the caption calls a lower bound (0.095 against 0.13 W/Km at 77 K). It is larger elsewhere, by up to a factor of about 8 for S2 at 12 K, still within an order of magnitude (F-02).
- G-07: the peak field agrees with the mobility of Ref. [47] at about 10 K only; that value is an order-of-magnitude fit for electron puddles [C-002].
- A-02: S1 near 10 K has about the same ρxx as the Ref. [47] crystal, not lower.
- A-04: the S2 κxx maximum is near 5 K, not 10–20 K.
- A-06: κxx changes by 10–20% at low temperature, against below 2% in the group's other samples.
- B-06: S2 at 8 T has a ratio of only 1.0–1.5% above 50 K, not "about 2 %".
- B-08: the priority claim could not be checked.
- C-01: the carrier share is near 10% already at 70 K and above 20% for S1 at 200 K, 8 T.
- C-02: a bipolar term at high temperature is not examined.
- D-04: reading n as a hole density holds only inside the model.
- D-07: the puddle estimate for BiSbTeSe2 is hundreds of times below the κxy seen near 10 K in Ref. [48], which goes to 14 T, not 15 T.
- E-03: Eq. (A12) lacks a cosh factor and f1 has the wrong sign; Eq. (A13) is unaffected. Eq. (4) writes ∇p for a divergence.
- G-03: "a few ppm" of charged impurities conflicts with 10¹⁹–10²⁰ cm⁻³ in the cited work [C-001, C-002, C-003].
- G-04, G-05: the STM citations do not show bulk puddle carriers; the source of ε could not be read.
- H-01: the Zenodo DOI did not resolve on 2027-01-02.
- Wording: Fig. 2 caption says "Electrical conductivities ρxx" for resistivities; "Y2Ti7O7" for Y2Ti2O7; the high-temperature Lorenz number 5/2 is 24% below π²/3, not "only 20%".
- The methods needed to judge the thermal measurement (geometry, thermometry, antisymmetrization, uncertainties) are absent.

## 6. References

Supports: [45], [49], [50], [25], [26], [39]. Supports in part: [40] (no STM; puddles vanish near 40 K), [47] (order-of-magnitude fit for electrons), [48] (14 T maximum), [44] (surface states). Could not access: [41]. The data record [55] was not found.

## 7. Methods

The thermal Hall measurement is not described (gap). Using the same two crystals for thermal and electrical data is sound, as is showing fits with data and testing the model on κxx. Fit parameters lack uncertainties and independent checks. The model's assumptions are stated clearly but not verified numerically for these samples. The data record was not retrievable.

## 8. What would settle the open questions

1. Measure puddle density and scattering rate on S1 and S2 (for example optical conductivity, 5–150 K) and predict κxy(B,T) with no free amplitude. *(resolves I-1)*
2. Vary compensation or disorder in a series of crystals and follow κxy. *(resolves I-1)*
3. Estimate α, R and puddle volume fraction against temperature. *(resolves I-2)*
4. Fit κxy(B) and κxx(B) jointly with electron and hole puddles, with uncertainties. *(tests the κxx comparison, F-01)*
5. Publish the measurement procedure, raw ±B data, data and code.
6. Estimate the bipolar thermal Hall term from the two-band parameters.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Hall ratio above 2% | established |
| B-02: unprecedented for a nonmagnetic material | established |
| B-03: maximum of κxy at a few tesla | established |
| G-01: field dependence identifies the origin | established in part |
| G-02: puddles account for magnitude and field dependence | established in part |
| G-08: compelling evidence that puddles are the source | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Resistivity behaviour | 1 | Supported | none | High |
| A-02 | Resistivity against earlier samples | 1 | Partially Supported | Minor | High |
| A-03 | Compensation differs between batches | 1 | Supported | none | Medium |
| A-04 | Position of the longitudinal maximum | 1 | Contradicted | Minor | High |
| A-05 | Longitudinal heat transport is phonon dominated | 1 | Supported | none | High |
| A-06 | Field dependence of κxx is small | 1 | Partially Supported | Minor | High |
| B-01 | Hall ratio above 2% | 3 | Supported | none | Medium |
| B-02 | Unprecedented for a nonmagnetic material | 3 | Supported | none | Medium |
| B-03 | Maximum of κxy at a few tesla | 2 | Supported | none | High |
| B-04 | Temperature evolution of κxy peaks | 1 | Supported | none | High |
| B-05 | Size of κxy over a wide range | 1 | Supported | none | Medium |
| B-06 | About 2% from 2 to 8 T | 2 | Partially Supported | Minor | High |
| B-07 | Among the largest ratios reported | 2 | Supported | none | High |
| B-08 | First strong effect with this combination | 3 | Cannot Evaluate | Minor | Low |
| C-01 | Size of the Wiedemann-Franz Hall estimate | 1 | Partially Supported | Minor | Medium |
| C-02 | Mobile carriers cannot explain κxy | 2 | Partially Supported | Minor | Medium |
| C-03 | Electrical Hall conductivity differs from κxy/L0T | 1 | Supported | none | High |
| C-04 | Two-band description of electrical transport | 1 | Supported | none | Medium |
| D-01 | Single-band form reproduces κxy(B) | 1 | Supported | none | High |
| D-02 | Wiedemann-Franz does not connect κxy and σxy here | 1 | Supported | none | High |
| D-03 | Fitted densities and mobilities | 2 | Supported | none | Medium |
| D-04 | Fitted density as net hole density | 2 | Partially Supported | Minor | Medium |
| D-05 | Parameters match those expected for puddles | 2 | Partially Supported | Minor | Medium |
| D-06 | Percolation implies large puddles | 2 | Partially Supported | Major | Medium |
| D-07 | Contrast with other topological insulators | 2 | Partially Supported | Minor | Medium |
| E-01 | Volume-average result of the model | 2 | Supported | none | Medium |
| E-02 | Analytic small-field susceptibility | 1 | Supported | none | High |
| E-03 | Printed radial solutions | 1 | Contradicted | Minor | High |
| E-04 | Large and small puddle limits | 1 | Supported | none | Medium |
| F-01 | Measured κxx changes exceed the model lower bound | 2 | Partially Supported | Minor | High |
| F-02 | Estimate and measurement roughly agree | 2 | Supported | none | Medium |
| F-03 | Wiedemann-Franz κxx terms at low temperature | 1 | Supported | none | High |
| G-01 | Microscopic origin identified | 3 | Partially Supported | Major | Medium |
| G-02 | Accounts for magnitude and field dependence | 3 | Partially Supported | Major | High |
| G-03 | Charged impurities at a few ppm | 1 | Contradicted | Minor | High |
| G-04 | Puddle carriers seen in optics and STM | 1 | Partially Supported | Minor | Medium |
| G-05 | Large dielectric constant | 1 | Partially Supported | Minor | Medium |
| G-06 | One mobility suffices | 1 | Supported | none | High |
| G-07 | Independent mobility link | 3 | Partially Supported | Minor | Medium |
| G-08 | Compelling evidence that puddles are the source | 3 | Partially Supported | Major | Medium |
| G-09 | Mechanism may apply more broadly | 2 | Supported | none | Medium |
| H-01 | Data and code on Zenodo | 1 | Contradicted | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ref. [40], Borgwardt et al., Self-organized charge puddles in a three-dimensional topological material, Phys. Rev. B 93, 245149 (2016) | full_text | confirmed |
| C-002 | Ref. [47], Breunig et al., Gigantic negative magnetoresistance in the bulk of a disordered topological insulator, Nat. Commun. 8, 15545 (2017) | full_text | confirmed |
| C-003 | Ref. [45], Knispel et al., Charge puddles in the bulk and on the surface of the topological insulator BiSbTeSe2, Phys. Rev. B 96, 195135 (2017) | full_text | confirmed |
| C-004 | Ref. [48], Sharma et al., Phonon thermal Hall effect in charge-compensated topological insulators, Phys. Rev. B 109, 104304 (2024) | full_text | confirmed |
| C-005 | Ref. [49], Boulanger et al., Thermal Hall conductivity of electron-doped cuprates, Phys. Rev. B 105, 115101 (2022) | full_text | confirmed |
| C-006 | Ref. [50], Ataei et al., Phonon chirality from impurity scattering in the antiferromagnetic phase of Sr2IrO4, Nat. Phys. 20, 585 (2024) | full_text | confirmed |
| C-007 | Ref. [25], Li et al., The phonon thermal Hall angle in black phosphorus, Nat. Commun. 14, 1027 (2023) | full_text | confirmed |
| C-008 | Ref. [26], Jin et al., Discovery of universal phonon thermal Hall effect in crystals, Phys. Rev. Lett. 135, 196302 (2025) | full_text | confirmed |
| C-009 | Ref. [44], Beidenkopf et al., Spatial fluctuations of helical Dirac fermions on the surface of topological insulators, Nat. Phys. 7, 939 (2011) | abstract | confirmed |
| C-010 | Ref. [41], Deger et al., Dielectric properties and ac conductivity of TlSbTe2 thin films, Mater. Sci. Semicond. Process. 38, 1 (2015) | metadata | unverified |
| C-011 | Ref. [55], DOI handle system, lookup of 10.5281/zenodo.18482807 (2027-01-02) | full_text | confirmed |
| C-012 | Ref. [39], Skinner, Chen, Shklovskii, Why is the bulk resistivity of topological insulators so small?, Phys. Rev. Lett. 109, 176801 (2012) | full_text | confirmed |

## Appendix C: Limits of this review

- No supplementary material: the Zenodo record named in the paper could not be found, so raw data, fits and the Mathematica code were not checked.
- Values from plots were read by eye from 300–400 dpi renders; stated uncertainties are reading uncertainties.
- Sources read as arXiv versions only; statements about cited values rest on these preprints.
- Ref. [41] could not be read; Ref. [43] and most background references were not opened.
- The literature search for B-02 and B-08 was not exhaustive.
- Fig. 9 was not recomputed; Eq. (A6) was solved numerically only to test how well the Eq. (1) form fits χ⊥ (I-2).
- The atomic density used in G-03 (about 3×10²² cm⁻³) is an order-of-magnitude assumption.
