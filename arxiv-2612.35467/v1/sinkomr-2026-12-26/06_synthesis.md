# Review of "Persistent spin dynamics in the disordered kagome lattice antiferromagnet K2Co2Mg3Si12O30"

| | |
|---|---|
| Paper | arXiv:2612.35467v1 |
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

The paper reports magnetization, specific heat and muon spin relaxation on powder K2Co2Mg3Si12O30 and argues for a diluted Co2+ kagome magnet with a dynamic, random-singlet-like ground state. The measurements show no sharp ordering anomaly, broad low-temperature maxima, no resolvable muon precession and relaxation that survives a 3000 Oe longitudinal field at 80 mK. The random-singlet argument does not hold. The muon relaxation rate is said to follow T^-0.299, but Fig. 4(b) shows it rising by only about 7% from 10 K to 80 mK, where that power law would give a factor of 4.2. Several arguments against spin freezing are weaker than stated: the dc data stop at 1.8 K, the ac temperature steps cannot resolve a small frequency shift, and two zero-field spectra at 80 mK imply different backgrounds. The site occupancies behind the kagome description are in a supplement that was not available.

**In plain language.** The material was cooled to less than a tenth of a degree above absolute zero and its tiny magnets did not line up in a regular pattern. They appear to keep fluctuating, at least in part. The data do not show the particular exotic state the paper suggests. More detail is needed about where the cobalt atoms sit.

## 2. What the paper establishes

- A hexagonal phase with the stated cell and little SiO2 (A-01, A-04); 2/3 is above the kagome percolation value if the site assignment holds (A-03).
- Curie-Weiss parameters θ = -13.5 K and µeff = 5.2 µB (B-03); field suppression of χ (B-06).
- No sharp anomaly down to 50 mK in χac and about 0.11 K in Cp, with broad maxima consistent with short-range correlations (C-03, D-01).
- Zeeman shift of the Cp maximum and the measured entropy (D-02, D-04).
- No muon precession down to 80 mK (E-01).
- Relaxation that persists in 3000 Oe, consistent with fluctuating fields at 80 mK (F-01, G-02). The longitudinal-field series and the measured Zn analogue for the lattice heat are well-chosen elements.

## 3. Main problems

### 3.1 Critical

#### I-1: The stated power law and random-singlet regime are not in the data (E-07, E-08, G-03)

Fig. 4(b) gives λfast ≈ 14.7 µs^-1 at 0.08 K and 13.8 µs^-1 at 10 K (reading about ±0.5). A pure T^-0.299 law requires (10/0.08)^0.299 = 4.2 between these. The data give an exponent of about 0.013, at most about 0.03. The line also labelled T^-0.299 on λslow (Fig. 4c) has a slope of about 0.016.

The likely explanation, reconstructed by this review, is a fit λ = λ0 + aT^-0.299: λ0 ≈ 13.5 and a ≈ 0.62 µs^-1 reproduce the green line. No offset is stated in the text, caption or equations. If that was the fit, the text's "follows a T^-0.299(8) power-law" still describes only about 8% of the rate, a change of about 1 µs^-1 against error bars of about 0.5, and neither the exponent nor its ±0.008 is determined. The dynamic exponent z = 2.85 follows arithmetically from 0.299 and has no other support; a pure power law through the data gives z ≈ 2.0. The relation λ ∝ T^-(1-2/z) is as the cited work derives it for S = 1/2 square-lattice compounds [C-001], without a constant term; the model study cited with it is also for S = 1/2 square lattices [C-002]. A nearly constant rate (z ≈ 2, the edge of the random-singlet phase there) is also what ordinary persistent spin dynamics gives. The susceptibility exponent (B-02) is over a narrow window and does not supply the missing evidence.

![Zero-field fast and slow relaxation rates against temperature](figures/fig4b.png)

*What to look at: the green line, labelled T^-0.299, is nearly flat over two decades on a linear axis. From Fig. 4(b),(c) of Barik et al., arXiv:2612.35467v1; cropped.*

Resolution: state the fit function, range and all parameters; test scaling of longitudinal-field polarization, specific heat and magnetization with one exponent.

### 3.2 Major

#### I-2: The arguments against freezing are weaker than stated (B-01, C-02, G-01)

The ZFC/FC overlap is a statement about temperatures above 1.8 K, while the correlation maxima are at 0.1-0.23 K. In χac the points near the maximum are about 40 mK apart; a typical glassy shift over 250 Hz-10 kHz at 0.1 K is about 1-33 mK, depending on the logarithm used to define it [C-006]. The amplitude near the maximum falls by roughly 30% with frequency (read ±10%), which is not discussed. The abstract also lists "an one-third tail" among the evidence against freezing, although p. 3 says no such tail is seen. What remains against complete static freezing is the muon field dependence. Resolution: sub-kelvin ZFC/FC and finely stepped χ' and χ''.

#### I-3: The µSR background is inconsistent between panels (E-03, E-04)

![Zero-field and longitudinal-field spectra](figures/fig4ad.jpg)

*What to look at: the 0.08 K zero-field data level near 0.097 in (a) and 0.066 in (d). From Fig. 4(a),(d) of Barik et al., arXiv:2612.35467v1; cropped and resized.*

The difference, about 0.03, is of the order of the one-third tail expected for static fields (about 0.05 with A0 ≈ 0.155). The zero-field argument against freezing needs the background to be known. The 3000 Oe data still show relaxation, so this does not remove the evidence for dynamics. Resolution: the calibration and background of each run.

#### I-4: Site occupancy and the moment (A-02, B-04)

The claim that Co is tetrahedral on 2/3 of the 6f kagome sites rests on a refinement that was not supplied. µeff = 5.2 µB is above the 4.4-4.8 µB estimated from µ = 3.89 − 1.559 λ/|Dq| [C-004] with assumed λ = -172 cm^-1 and Δ = 10|Dq| = 3000-5000 cm^-1. The cited Co kagome work concerns octahedral Jeff = 1/2 ions [C-009]. Co on the octahedral 4c site, which the paper itself raises on p. 4, would change the lattice. A-02 is judged Cannot Evaluate, not wrong. Resolution: occupancies with uncertainties.

#### I-5: The frustration parameter (B-05)

θ is fitted at 150-390 K, where crystal-field levels (the paper infers about 53 K and 224 K) contribute. The dipolar energy between nearest Co neighbours, about 0.12 K, is of the order of the observed low-temperature scale. θ/TN > 270 therefore does not measure frustration.

#### I-6: The dynamic ground state "down to 50 mK" (G-04)

Dynamics are probed to 80 mK, as the paper itself states (pp. 2, 6). The single ac temperature at 50 mK does not show fluctuations. The supported statement is: no ordering anomaly to 50 mK, and fluctuating fields at 80 mK.

## 4. Minor and cosmetic points

- B-02: the T^-0.89 curve covers about 2.6-3.7 K; the local exponent varies from about 1.2 to 0.9; [41] states it does not fit a simple random singlet.
- C-01: the plotted ac maximum is at 90-130 mK, not 150 mK.
- D-03: the Schottky curves miss the 3 T data below about 1 K.
- E-02: a pulsed source cannot see precession from fields above a few hundred gauss.
- E-05, E-06: activation energies without uncertainties or independent level spectroscopy.
- F-02: γµBloc/νe ≈ 0.25 rather than "≪ 1"; a 9 µs^-1 constant term is unexplained.
- F-03: no nucleus or field is calculated for the level-crossing peak; λslow at 10 Oe is twice its zero-field value.
- H-01 (cosmetic): [22] and [23] are copper compounds.

## 6. References

[57] supports the λ(T) law and, with [58], the 2D random-singlet framework, in other systems. [40], [38], [25], [33] support their use; so does the abstract of [34]. [41] reports a sub-Curie power law but says its data do not fit a simple random singlet. [22], [23] do not support the cobalt statement; [24] does. [61] could not be read; no finding rests on it. The others, except [34], were read as arXiv versions.

## 7. Methods

Sample: refinement details missing. Susceptibility: broad coverage, but freezing tests do not reach or resolve the low-temperature scale. Specific heat: a sound analogue subtraction. µSR: a good temperature and field series, with an unexplained background and limited time resolution. Fits: few uncertainties or ranges. Data: on request, plus a facility DOI that was not opened.

## 8. What would settle the open questions

1. Fit function, range and parameters for λ(T), and a scaling analysis (smallest set for I-1; needs no new data for the first part).
2. Calibration and background for each µSR run.
3. Refinement table with 4c and 6f occupancies.
4. ZFC/FC and finely stepped χ', χ'' below 0.5 K.
5. µSR or specific heat below 80 mK.
6. Inelastic neutron scattering of the crystal-field levels.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: tetrahedral Co on 2/3 of the kagome sites | not established |
| B-03: θ = -13.5 K, µeff = 5.2 µB | established |
| C-03: no order down to 50 mK / 109 mK | established |
| E-01: no precession down to 80 mK | established |
| D-01: short-range correlations suggested | established |
| G-01: evidence against static freezing | established in part |
| G-02: persistent dynamics at 80 mK | established |
| G-03: random-singlet state suggested | not established |
| G-04: dynamic ground state to 50 mK | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Unit cell | 1 | Supported | none | Medium |
| A-02 | Co distribution | 2 | Cannot Evaluate | Major | Medium |
| A-03 | Percolation threshold | 1 | Supported | none | High |
| A-04 | Impurity phase | 1 | Supported | none | Medium |
| B-01 | ZFC/FC | 2 | Unsupported | Major | High |
| B-02 | Susceptibility power law | 2 | Partially Supported | Minor | Medium |
| B-03 | Curie-Weiss fit | 1 | Supported | none | High |
| B-04 | Origin of the moment | 2 | Partially Supported | Major | Medium |
| B-05 | Frustration parameter | 2 | Unsupported | Major | Medium |
| B-06 | Field suppression | 1 | Supported | none | High |
| C-01 | ac maximum | 1 | Partially Supported | Minor | Medium |
| C-02 | Frequency independence | 2 | Unsupported | Major | Medium |
| C-03 | No transition in χac or Cp | 2 | Supported | none | Medium |
| D-01 | Short-range correlations | 2 | Supported | none | Medium |
| D-02 | Zeeman shift | 1 | Supported | none | High |
| D-03 | Schottky model | 2 | Partially Supported | Minor | High |
| D-04 | Entropy | 1 | Supported | none | High |
| E-01 | No oscillations | 1 | Supported | none | High |
| E-02 | Oscillations and order | 2 | Partially Supported | Minor | Medium |
| E-03 | One-third tail | 2 | Partially Supported | Major | Medium |
| E-04 | Background | 1 | Partially Supported | Major | Medium |
| E-05 | Fast activation energy | 2 | Partially Supported | Minor | Medium |
| E-06 | Slow activation energy | 2 | Unsupported | Minor | Medium |
| E-07 | Power-law exponent | 2 | Contradicted | Critical | High |
| E-08 | Dynamic exponent | 3 | Unsupported | Critical | High |
| F-01 | Longitudinal-field test | 2 | Supported | none | Medium |
| F-02 | Redfield parameters | 2 | Partially Supported | Minor | High |
| F-03 | Level-crossing resonance | 2 | Unsupported | Minor | Medium |
| G-01 | Against static freezing | 2 | Partially Supported | Major | Medium |
| G-02 | Persistent dynamics | 2 | Supported | none | Medium |
| G-03 | Random singlet | 3 | Unsupported | Critical | High |
| G-04 | Dynamic ground state | 2 | Partially Supported | Major | Medium |
| H-01 | Cobalt kagome citations | 1 | Partially Supported | Cosmetic | High |
| H-02 | Precedent compounds | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | W. Hong et al., Extreme suppression of antiferromagnetic order and critical scaling in a two-dimensional random quantum magnet, Phys. Rev. Lett. 126, 037201 (2021) | full_text | confirmed |
| C-002 | L. Liu et al., Random-singlet phase in disordered two-dimensional quantum magnets, Phys. Rev. X 8, 041040 (2018) | full_text | confirmed |
| C-003 | A. Keren et al., Magnetic dilution in the geometrically frustrated SrCr9pGa12-9pO19 and the role of local dynamics, Phys. Rev. Lett. 84, 3450 (2000) | full_text | confirmed |
| C-004 | C. Decaroli et al., (C4H12N2)[CoCl4]: tetrahedrally coordinated Co2+ without the orbital degeneracy, Acta Cryst. B 71, 20 (2015) | full_text | confirmed |
| C-005 | S. R. Giblin et al., Optimising a muon spectrometer for measurements at the ISIS pulsed muon source, arXiv:1404.4542 (2014) | full_text | confirmed |
| C-006 | L. D. Kulish et al., Cluster glass behavior of frustrated birnessites AxMnO2·yH2O (A = Na, K), arXiv:1912.05997 (2019) | full_text | confirmed |
| C-007 | B. Sana et al., Possible realization of a randomness-driven quantum disordered state in Sr3CuTa2O9, Phys. Rev. B 110, 134412 (2024) | full_text | confirmed |
| C-008 | U. Jena et al., Spin liquid state in the three dimensional pyrochlore-like frustrated magnet MgCrGaO4, Phys. Rev. B 113, L100404 (2026) | full_text | confirmed |
| C-009 | Y. Haraguchi et al., Perfect kagome-lattice antiferromagnets with Jeff = 1/2: the Co2+ analogs of the copper minerals volborthite and vesignieite, Phys. Rev. B 106, 214421 (2022) | full_text | confirmed |
| C-010 | M. Yoshida et al., Phase diagram and spin dynamics in volborthite with a distorted kagome lattice, Phys. Rev. Lett. 103, 077207 (2009) | full_text | confirmed |
| C-011 | D. Boldrin et al., Orbital frustration in the S = 1/2 kagome magnet vesignieite, J. Mater. Chem. C 4, 10315 (2016) | full_text | confirmed |
| C-012 | S. V. Streltsov and D. I. Khomskii, Jahn-Teller effect and spin-orbit coupling: friends or foes?, Phys. Rev. X 10, 031043 (2020) | full_text | confirmed |
| C-013 | J. R. Stewart et al., Spin dynamics, short-range order, and spin freezing in Y0.5Ca0.5BaCo4O7, Phys. Rev. B 83, 024405 (2011) | full_text | confirmed |
| C-014 | M. Valldor et al., Structure and properties of the kagome compound YBaCo3AlO7, Phys. Rev. B 78, 024408 (2008) | abstract | confirmed |
| C-015 | N. Nguyen, J. Choisnet and B. Raveau, Silicates synthétiques à structure milarite, J. Solid State Chem. 34, 1 (1980) | metadata | unverified |

## Appendix C: Limits of this review

- The supplementary material was not supplied: not in the PDF, and the listing has no ancillary files.
- C-001 to C-013 were read as arXiv versions; published versions were not opened. C-014 was read as an abstract only. C-015 was not read and no finding rests on it.
- The textbook [53], [35] and the other references of the paper that have no citation id here were not relied on. ISIS instrument pages and two mineralogy sites were blocked by the network policy.
- Values from figures were read by eye from raster panels; uncertainties are given where a finding rests on them. The raw data were not examined.
- The tetrahedral-moment range rests on assumed λ and Δ.
