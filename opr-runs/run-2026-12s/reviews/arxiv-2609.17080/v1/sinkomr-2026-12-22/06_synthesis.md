# Review of "La substitution studies on the heavy-fermion superconductor CeRh2As2"

| | |
|---|---|
| Paper | arXiv:2609.17080v1 |
| Notices on the paper | none found on the arXiv page or in the Crossref record of the published version |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

A version of this work is published as Phys. Rev. B 114, 115129 (2026) [C-012]. Its full text was not opened, so points made here about arXiv v1 may have been changed there.

## 1. Summary

The paper reports crystals of Ce1−xLaxRh2As2 up to nominal x = 0.1 and finds a small lattice expansion, an unchanged Ce3+ local state, persisting non-Fermi-liquid behaviour, a lower coherence maximum at x = 0.1, and rapid loss of both the superconducting transition (Tc) and the phase-I transition (T0). The central result holds: the loss of Tc and T0 is much larger than the lattice expansion can explain, judged against the measured hydrostatic-pressure dependence, so other effects of substitution dominate. Three headline statements go further than the data: a progressive shift of the coherence maximum, its attribution to lattice expansion, and the pointer to an itinerant phase I. The most important reason is that one crystal series whose transitions are seen only in resistivity, with no measure of sample-to-sample spread, cannot separate a few-kelvin shift or choose between microscopic models. Several numerical or sign errors, none of which overturns a headline result, should be corrected, the largest being paramagnetic-impurity concentrations too high by a factor of 6 to 7.

**In plain language.** Replacing a few percent of the cerium atoms with lanthanum stretches the crystal very slightly and quickly destroys both superconductivity and another low-temperature ordered state. The stretching alone cannot do this, so the disorder or missing cerium magnetism that comes with the lanthanum is the likely cause. The data do not say what the ordered state is. Some supporting numbers are wrong and are listed below.

## 2. What the paper establishes

- The lattice expands monotonically with x, by about 0.15 % in volume at x = 0.1, equivalent to about −0.25 GPa (A-04, A-05, A-07). Lattice constants were measured against a LaB6 standard.
- La content measured by EDX is about 1.35 times nominal and uniform where detectable (A-02 apart from a misprint, A-03); the crystals are reported single phase (A-01).
- The Ce3+ susceptibility at x = 0.1 matches the pristine compound at high temperature, and the pristine crystal-field parameters still describe it roughly (B-01, B-02, B-04).
- C/T and resistivity at x = 0.1 show no Fermi-liquid form; low-temperature C/T and its effective exponent fall with x (B-06, B-07).
- Resistive Tc and T0 fall steadily and are lost (C-05); normalized residual resistivity rises (C-02).
- The collapse of Tc is far steeper than the pressure dependence predicts, and disorder or other non-volume effects dominate (D-03, D-05, D-06, D-07). Using the published pressure study as a control for the volume effect is a sound design.
- The pair-breaking reading is stated in the abstract only as consistency, which is fair (E-01); the main text rightly draws no conclusion from the Abrikosov-Gorkov fit (E-06). The pressure-induced critical point is reported correctly (F-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The shift of the coherence maximum and its cause (C-03, C-04)

The values read from Fig. 4b are 45.0, 44.1, 43.7, 44.1 and 40.3 K for x = 0 to 0.1, not monotonic and without uncertainties. The pressure study has 42 K for undoped CeRh2As2 [C-002], and the paper attributes this 3 K difference to sample quality. Only x = 0.1 shifts by more than that. Compression raises the maximum by 8.9 K/GPa [C-002], so the expansion at x = 0.1 predicts about 2.2 K of the 4.7 K seen, if linear. Removing Ce from the lattice and disrupting coherence, which the Results section itself names, is not excluded; the Discussion (pp. 4–5) allows a disorder contribution, but the abstract and Summary do not. What stands: the maximum is lower at x = 0.1, with the sign expected for expansion. Replicate crystals and an independent measure of the Kondo scale would resolve it.

#### I-2: Itinerant origin of phase I (F-01)

Disorder, dilution and the lattice change can suppress local multipolar or antiferromagnetic order in a Kondo lattice near a critical point as well as a Fermi-surface instability. The paper gives no estimate or measurement that differs between these. The observations are compatible with an itinerant origin and do not select it. The paper says "may imply", but its Introduction also announces insights into "the itinerant nature of phase I". The pressure study [C-002] does not rule out a density-wave state, and Ref. [18] reads the sample-quality dependence of T0 as consistent with itinerancy [C-003]; neither is a test against local order. A probe or model calculation whose outcome differs between the scenarios is needed.

## 4. Minor and cosmetic points

- **Impurity concentration (B-05).** The fitted Curie constants 0.00746 and 0.00965 emu K/mol, divided by 0.375 for spin-1/2, give 2.0 % and 2.6 %, not 14 % and 16 %. The printed numbers equal the square roots of these ratios. The sentence calling them comparable to the La content, and so reasonable, should go.
- **Tc expectation (D-04).** The text expects Tc to rise on negative pressure from its positive-pressure behaviour. The cited study reports dTc/dP > 0 at zero pressure and a dome near 0.5 GPa [C-002], so the expectation is the opposite or nil; the paper's Introduction also says Tc is maximized at 0.5 GPa. Fig. 5a leaves out about 0.33–2.37 GPa. The conclusion on disorder does not depend on this premise.
- **Pristine values and slopes (C-08).** Tc(0) appears as 0.35, 0.37 and 0.40 K. Fig. 4b gives −5.1 K/x for Tc, not −5.9; −5.9 follows only with 0.40 K. Against La content from EDX (taken as 1.35 times nominal at x = 0.01, where it is not measured) both slopes are about −3.8 K/x.
- **Fig. 6 ranking (E-04).** With Tc(0) = 0.37 K and measured La content, the initial loss is 10.7 % per 1 % La against 8.5 % for CeCu2.2Si2 [C-004], so CeRh2As2 still ranks first but by about 1.3 times, not the 1.9 times the plotted values give. **Factor of 2 (E-03).** The CeCoIn5 point at x = 0.103 is a factor 1.9.
- **AG fit (E-07).** A refit with the plotted Tc0 = 0.40 K gives χ = 0.41 ± 0.18 for the 0.09 K case, not 0.71 (with the measured 0.37 K it gives 0.69); C2 = 10.000 looks like a bound or start value. The x = 0.01 residual-resistivity change (0.0017 mΩ cm) does not match Fig. 4a, where x = 0.01 and 0.03 coincide. The range 0.71–0.99 is not established.
- **Weiss temperatures (B-03).** Both should be negative; B20 = +6.04 K requires it.
- **Specific heat (B-08, B-09).** Weaker correlations and entropy compensation are not established with data ending at 0.6 K and no entropy calculation.
- **0.1 K (C-06).** The measurement floor is 0.12 K.
- **T0 definition (C-07).** Smoothing parameters and uncertainties are missing; the derivative traces have unexplained constant segments; for x = 0.01 the marked range 0.418–0.443 K excludes the quoted 0.41 K.
- **Tmax across pressure (D-01, D-02).** The two data sets differ by 3 K at zero pressure; the steeper negative-side slope comes from the x = 0.1 point alone (5.4 ± 4.1 K/GPa without it).
- **In-plane field (D-08).** T0 is not insensitive: one study calls the dependence weak [C-002], another reports about +0.04 K/T [C-006].
- **Hc2 (F-02).** The cited reference gives 14 T, not 18 T [C-001].
- **c-axis expansion (A-06).** Δc/c (0.038 %) is smaller than Δa/a (0.057 %).
- **Structural mechanism (E-05).** A hypothesis without a calculation or test. **4f-site disorder (E-02).** Consistent with unconventional pairing, not diagnostic of it.
- **Not evaluable (C-01, F-04).** Room-temperature resistivity values are not given; the data deposit could not be reached.
- **Cosmetic.** "x = 0.5" for 0.05 (A-02); "[URL]" in Ref. [38]; "Eq. R1" in the Fig. S4 caption; "T n" for T^-n in the C/T power law.

## 6. References

[30] supports the T0 expectation and the plotted data but contradicts the Tc expectation. [1] reports 14 T, not 18 T. [36] supports its use in Fig. 6. [40] was not read. [18] supports the benchmark on sample variation. Records of 50 references with a DOI were looked up; one differed only in the spelling of a name. No retraction or correction was reported.

## 7. Methods

Sound: flux-grown crystals characterized with a lattice standard and EDX; per-Ce normalization and direct comparison with pristine susceptibility; a hydrostatic-pressure control for the volume effect with the anisotropy caveat stated. Gaps: trends plotted against nominal x; numbers of crystals not stated; low-temperature transitions from resistivity only, although resistive Tc exceeds bulk Tc in this compound [C-003, C-001]; specific heat stops above T0; residual resistivity inferred rather than measured. The bulk modulus is a theoretical value that was not checked [C-011].

## 8. What would settle the open questions

No Critical finding. In order of value:

1. Several crystals at x = 0 and each x from one batch, with measured La content: resolves I-1 and the spread behind C-05.
2. Specific heat below 0.1 K: bulk Tc and T0, entropy.
3. Absolute residual resistivity per crystal, for the pair-breaking analysis.
4. Disorder off the Ce site (for comparison), or La substitution under compensating pressure, to separate volume, dilution and scattering.
5. A measurement or calculation that discriminates itinerant from local phase I.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: lattice expands monotonically | established |
| A-07: about −0.3 GPa at x = 0.1 | established |
| B-02: Ce3+ local state preserved | established |
| B-06: non-Fermi-liquid behaviour persists | established |
| C-03: coherence maximum shifts down with x | established in part |
| C-04: Kondo scale suppressed by lattice expansion | established in part |
| C-05: Tc and T0 rapidly suppressed | established |
| D-05: rapid Tc decrease unexpected from pressure | established |
| D-06: disorder, not pressure, is primary | established |
| E-01: consistent with pair breaking by disorder | established |
| F-01: fragility implies itinerant phase I | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Single phase, CaBe2Ge2 type | 1 | Supported |  | Medium |
| A-02 | La content from EDX | 1 | Partially Supported | Cosmetic | High |
| A-03 | Uniform composition | 1 | Supported |  | Medium |
| A-04 | Monotonic lattice expansion | 1 | Supported |  | High |
| A-05 | Size of the expansion at x = 0.1 | 1 | Supported |  | High |
| A-06 | Larger expansion along c | 2 | Partially Supported | Minor | High |
| A-07 | Effective pressure of about -0.3 GPa | 1 | Supported |  | Medium |
| B-01 | Effective moment | 1 | Supported |  | Medium |
| B-02 | Ce3+ valence preserved | 1 | Supported |  | High |
| B-03 | Weiss temperatures | 1 | Contradicted | Minor | High |
| B-04 | CEF fit and intact local state | 2 | Supported |  | Medium |
| B-05 | 14 % and 16 % paramagnetic spins | 1 | Contradicted | Minor | High |
| B-06 | Non-Fermi-liquid behaviour persists | 2 | Supported |  | Medium |
| B-07 | C/T and exponent fall with x | 1 | Supported |  | Medium |
| B-08 | Weaker correlations | 2 | Partially Supported | Minor | Medium |
| B-09 | Entropy redistribution | 2 | Unsupported | Minor | Medium |
| C-01 | Room-temperature resistivity | 1 | Cannot Evaluate | Minor | High |
| C-02 | Residual normalized resistivity rises with x | 1 | Supported |  | Medium |
| C-03 | T*max shifts down with x | 2 | Partially Supported | Major | Medium |
| C-04 | Kondo scale suppressed by lattice expansion | 2 | Partially Supported | Major | Medium |
| C-05 | Tc and T0 rapidly suppressed | 2 | Supported |  | Medium |
| C-06 | Below 0.1 K for x > 0.05 | 1 | Unsupported | Minor | High |
| C-07 | T0 from the second derivative | 1 | Partially Supported | Minor | Medium |
| C-08 | Suppression rates | 1 | Contradicted | Minor | High |
| D-01 | T*max continuous across the pressure range | 1 | Partially Supported | Minor | High |
| D-02 | Steeper slope on the negative side | 2 | Unsupported | Minor | High |
| D-03 | Tc under negative and positive pressure | 1 | Supported |  | High |
| D-04 | Tc expected to rise on expansion | 2 | Contradicted | Minor | High |
| D-05 | The rapid decrease of Tc is unexpected from pressure | 2 | Supported |  | Medium |
| D-06 | Disorder, not pressure, is the primary cause | 2 | Supported |  | Medium |
| D-07 | T0 falls at a similar rate | 2 | Supported |  | Medium |
| D-08 | T0 insensitive to in-plane field | 1 | Partially Supported | Minor | High |
| E-01 | Consistent with disorder pair breaking | 2 | Supported |  | Medium |
| E-02 | Indicative of unconventional pairing | 2 | Partially Supported | Minor | Medium |
| E-03 | Factor of at least 2 at x = 0.1 | 1 | Contradicted | Minor | High |
| E-04 | Most sensitive of the three | 2 | Partially Supported | Minor | Medium |
| E-05 | Structural origin of the fragility | 3 | Unsupported | Minor | Medium |
| E-06 | AG analysis inconclusive | 1 | Supported |  | High |
| E-07 | Anisotropy range 0.71–0.99 | 2 | Unsupported | Minor | High |
| F-01 | Fragility implies itinerant origin | 3 | Partially Supported | Major | Medium |
| F-02 | Hc2 of 18 T | 1 | Contradicted | Minor | High |
| F-03 | Pressure-induced critical point | 1 | Supported |  | High |
| F-04 | Data openly available | 1 | Cannot Evaluate | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Khim et al., Science 373, 1012 (2021) | full_text | confirmed |
| C-002 | Pfeiffer et al., Phys. Rev. Lett. 133, 126506 (2024) | full_text | confirmed |
| C-003 | Semeniuk et al., Phys. Rev. B 107, L220504 (2023) | full_text | confirmed |
| C-004 | Petrovic et al., Phys. Rev. B 66, 054534 (2002) | full_text | confirmed |
| C-005 | Khanenko et al., Phys. Rev. B 111, 045162 (2025) | abstract | confirmed |
| C-006 | Hafner et al., Phys. Rev. X 12, 011023 (2022) | full_text | confirmed |
| C-007 | Christovam et al., Phys. Rev. Lett. 132, 046401 (2024) | abstract | confirmed |
| C-008 | Landaeta et al., Phys. Rev. B 106, 014506 (2022) | abstract | confirmed |
| C-009 | Ahlheim et al., J. Magn. Magn. Mater. 76-77, 520 (1988) | metadata | unverified |
| C-010 | Očko et al., Phys. Rev. B 64, 195106 (2001) | abstract | unverified |
| C-011 | Ali et al., Physica B 668, 415224 (2023) | metadata | unverified |
| C-012 | Ravi Sankar et al., Phys. Rev. B 114, 115129 (2026) | abstract | confirmed |

## Appendix C: Limits of this review

- The published version and its supplement were not opened (the publisher page served a bot check).
- The data deposit (edmond.mpg.de) was blocked by the network policy.
- [40], [39] and the lattice-parameter content of [35] are unverified; [10] and most background references were checked as records only, not for content. The plasma frequencies quoted for UPt3 and CeCu6 and the 31.7 eV value were not checked.
- Values read from figures carry the reading uncertainties given in the extraction; the refits use them.
- No expert has checked this review.
