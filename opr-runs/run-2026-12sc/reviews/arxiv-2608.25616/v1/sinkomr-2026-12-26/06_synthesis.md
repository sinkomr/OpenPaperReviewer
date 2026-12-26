# Review of "Nearly Isotropic Quantum-Critical Transport in Single-Crystal CeNiC2"

| | |
|---|---|
| Paper | arXiv:2608.25616, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports resistivity of CeNiC2 single crystals under pressure for currents along all three axes, with field sweeps near the superconducting dome. The pressure sequence (magnetic order rising and collapsing, a narrow dome, a peak in the extrapolated residual resistivity) is seen on all three axes and is well supported. The stronger statements are not. A refit of the plotted curves gives an exponent near 1.0 along a, 1.1-1.2 along b and about 1.2-1.5 along c, and no exponent values are printed. The curves said to be WHH fits of the upper critical field have a different functional form, and WHH on the same points gives 16.6 and 13.2 T, not 19.8 and 15.0 T. The inference that valence fluctuations lead the critical scattering rests on transport features that have other ordinary explanations, including disorder-assisted antiferromagnetic fluctuations, which are not discussed.

**In plain language.** The measurements show that squeezing this crystal destroys its magnetism and produces superconductivity in a narrow pressure range, whichever way the current flows. The claim that the electrical behaviour there is the same "linear" law in every direction is only partly borne out. The two quoted magnetic-field limits do not come from the method the paper names. The proposed cause is a reasonable idea that these data do not test.

## 2. What the paper establishes

- Ambient-pressure magnetic anomalies, Curie-Weiss moments, resistivity anisotropy and residual-resistivity ratios of 23-50 (A-01 to A-04, A-07).
- The dome of TICAF with a maximum near 7 GPa, the rise of room-temperature resistivity, and superconductivity appearing as magnetic order collapses (B-01, B-04, B-07).
- A common, narrow resistive superconducting dome for three current directions, from independent loadings (B-05).
- An enhancement of the extrapolated residual resistivity near 9.5 GPa to about three or more times its ambient value on every axis; a refit of the plotted curves reproduces the values (C-05).
- Lower ambient residual resistivity than the value quoted for the polycrystal, and maximum onsets slightly above its quoted range; the onset criterion is not stated (A-05).
- Monotonic field suppression of Tc down to 20 mK, and an upper critical field well above the weak-coupling Pauli value under any criterion tried (D-02, D-05).
- The valence-criticality literature does predict T-linear resistivity and a residual-resistivity peak (E-07), and the polycrystal superconductivity report is as described in its abstract (A-06).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: T-linearity is not shown on every axis (C-01, C-03)

No exponent, coefficient or fit window is printed. Refitting curves digitized from Fig. 2, from 5 K up to 15-30 K, gives n = 1.02-1.07 (a, 10 GPa), 1.10-1.12 (b, 10.4 GPa; 1.15-1.24 at 9.9 GPa) and 1.37-1.45 (c, 10 GPa; 1.22 at 9.7 GPa; 1.66-1.80 at 10.5 GPa). The statement that direct fits and the log-derivative method agree has no displayed direct-fit result. A table of n, A, ρ0 and windows would settle it.

#### I-2: T-linearity in field is not shown (D-03)

Field independence between about 2 and 4 K is shown. That window is too narrow to distinguish T-linear from T^1.5, and ρ(4 K) in the two field loadings (44, 51 μΩ cm) differs from the zero-field cubic-anvil curve at 10.4 GPa (32). The zero-field curve is near-linear from 5 K up, which does not show the law in field.

#### I-3: The mechanism is inferred without a test against the ordinary alternative (E-01, E-02, E-03, E-04, E-05, E-06)

The argument is: T-linear on all axes, so not low-dimensional spin fluctuations, so a local channel, so valence fluctuations. The first step holds only in part (I-1). The directional prediction is not derived for CeNiC2: a directional imprint can arise but depends on ordering vectors and band structure [C-002], and the MnP and CrAs preprints, the two cited works read in full, support only the three-dimensional n = 3/2 half of the sentence. Weak disorder with three-dimensional antiferromagnetic fluctuations gives exponents from 1 to 1.5 [C-002], which covers the measured range and is not discussed. The regime is "isotropic" in its sequence, not in magnitude (ρ0 about 44, 16 and 7 μΩ cm along b, c and a) or exponent. Valence fluctuations remain a candidate; the drop of the A coefficient and spectroscopy would test it [C-003].

#### I-4: Sensitivity to disorder is not shown (E-08)

The paper infers it from a lower residual resistivity and a slightly higher onset than the polycrystal's. No disorder is varied in a controlled way, the onset criterion is not stated, and the difference is about 0.1 K over the top of the quoted polycrystal range. Crystals along the three axes, with fitted ρ0 from 7 to 44 μΩ cm under pressure, reach about the same maximum onset; part of that spread is intrinsic anisotropy, so this shows neither sensitivity nor insensitivity. The polycrystal figures could be checked only against an abstract [C-001], and the article carries a correction record whose content was not opened.

## 4. Minor and cosmetic points

**D-04: the quoted Hc2(0) values do not follow from the named formula.** The dotted curves of Fig. 3c match H0(1 - t²)/(1 + t²) to within 0.05 T at the five temperatures read, not the WHH shape [C-011]. A dirty-limit WHH fit to the paper's own points gives 16.6 T (H∥a) and 13.2 T (H∥c). The points use a near-onset criterion that is not stated; with midpoints the values are about 10 and 11 T and the a/c ratio falls from 1.3 to about 0.9. The qualitative statement (large, moderately anisotropic) survives.

![Upper critical field under different criteria and formulas](figures/hc2_criteria.png)

*Black: points read from Fig. 3c. Grey: the GL-type expression, which lies on the paper's dotted curve. Red: this review's WHH fit to the black points. Green and blue: 90 % and 50 % criteria read from Figs. 3a, b. Redrawn from Fig. 3 of Ma et al., arXiv:2608.25616v1, by digitization.*

**Other points.**

- B-02: the text says TK is above 300 K beyond 10 GPa; Fig. 4a plots about 190 K at 11 GPa.
- B-03: TICAF peaks near 7 GPa; TK shows no change there.
- B-06: TFL is not defined, and is about 6, 10 and 70 K on the three axes at 11 GPa.
- C-02: Fig. 3d gives 11.4 μΩ cm for the ambient b axis against 5.02 elsewhere; the ρ0 maxima come from fits inside the ordered state.
- C-04: upper fit limits are not stated.
- D-01: 9 T does not recover the normal state at low temperature: the lowest-temperature resistivity is about 11-13 μΩ cm against a normal value near 40.
- D-07: no correlation is shown that would link the normal state "directly" to unconventional superconductivity.
- D-06: the a/c ratio depends on criterion and is not a measure of the Fermi surface alone.
- E-09: the pairing candidate is a proposal that nothing here probes.
- [7] treats a related instability and does not derive the two transport laws it is cited with (E-07).

## 6. References

[4], [5], [6] and [12] support their use. [7] supports it in part. [20] and [21] support the three-dimensional n = 3/2 statement but not the directional one in the same sentence. [11], [13] and [14] could be read only as abstracts and could not be judged on the specific points. [19] was not opened. Not cited: Rosch, PRL 82, 4280 (1999).

## 7. Methods

The high-pressure design, three independent current directions, base temperature of 20 mK and ambient characterization are sound. Gaps: no uncertainties; no fit windows or exponent values; unstated Tc, Hc2 and TK criteria; an Hc2 formula that does not match the plot; unexplained offsets between pressure cells; no data statement.

## 8. What would settle the open questions

1. Tabulate n, A, ρ0 and windows for every axis and pressure, on a finer mesh between 9.5 and 10.5 GPa (C-01, C-03).
2. State the Hc2 formula and criterion, and show onset, midpoint and zero-resistance curves (D-04).
3. Show A(P) with TK scaling, and measure Ce L3 XAS or RIXS from 7 to 11 GPa (E-06).
4. Compare Δρ(T) anisotropy and a transport model with the ordering wave vector against disorder-assisted spin fluctuations (E-02, E-05).
5. Vary disorder in a controlled way, and measure polycrystal and crystal under the same pressures with one Tc criterion (E-08).
6. Correct or explain the ambient b-axis ρ0, TK at 11 GPa and the field-run offsets.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: Cleaner transport regime than the polycrystal | established |
| B-05: Common narrow dome | established |
| C-01: T-linear resistivity along every axis | established in part |
| C-05: Residual resistivity strongly enhanced (abstract) | established |
| D-03: Field-independent T-linear normal state | established in part |
| D-05: Large, moderately anisotropic Hc2 | established |
| E-04: Nearly isotropic quantum-critical transport | established in part |
| E-05: Inconsistency with low-dimensional spin fluctuations | established in part |
| E-06: Valence fluctuations as leading source | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Ambient magnetic anomalies | 1 | Supported | none | High |
| A-02 | Curie-Weiss moments and Weiss temperatures | 1 | Supported | none | High |
| A-03 | Ambient resistivity anisotropy | 1 | Supported | none | High |
| A-04 | Ambient residual resistivities | 1 | Supported | none | High |
| A-05 | Cleaner transport regime than the polycrystal | 2 | Supported | none | Medium |
| A-06 | Prior polycrystal result | 1 | Supported | none | Medium |
| A-07 | Single-crystal data along three axes | 1 | Supported | none | High |
| B-01 | Pressure dependence of TICAF | 1 | Supported | none | High |
| B-02 | TK above 300 K beyond 10 GPa | 1 | Contradicted | Minor | High |
| B-03 | Link to Ce-Ce bond reorganization | 2 | Partially Supported | Minor | High |
| B-04 | Superconductivity at the magnetic boundary | 1 | Supported | none | High |
| B-05 | Common narrow dome | 2 | Supported | none | High |
| B-06 | Same phase-diagram topology | 2 | Partially Supported | Minor | High |
| B-07 | Room-temperature resistivity | 1 | Supported | none | High |
| C-01 | T-linear resistivity along every axis | 2 | Partially Supported | Major | Medium |
| C-02 | Enhancement of the fitted residual resistivity | 2 | Partially Supported | Minor | High |
| C-03 | Two exponent analyses agree | 1 | Unsupported | Major | High |
| C-04 | Fit windows | 1 | Partially Supported | Minor | Medium |
| C-05 | Residual resistivity strongly enhanced (abstract) | 2 | Supported | none | High |
| D-01 | Normal state recovered by field | 1 | Contradicted | Minor | High |
| D-02 | Monotonic suppression of Tc | 1 | Supported | none | High |
| D-03 | Field-independent T-linear normal state | 2 | Partially Supported | Major | Medium |
| D-04 | WHH values of Hc2(0) | 2 | Contradicted | Minor | High |
| D-05 | Large, moderately anisotropic Hc2 | 2 | Supported | none | Medium |
| D-06 | Pauli excess and Fermi-surface anisotropy | 2 | Partially Supported | Minor | Medium |
| D-07 | Direct link to unconventional superconductivity | 2 | Unsupported | Minor | High |
| E-01 | Exponent as a fingerprint of dimensionality | 2 | Partially Supported | Major | High |
| E-02 | Directional test of the mechanism | 2 | Partially Supported | Major | Medium |
| E-03 | 2D scattering gives directional T-linearity | 2 | Unsupported | Major | Medium |
| E-04 | Nearly isotropic quantum-critical transport | 2 | Partially Supported | Major | High |
| E-05 | Inconsistency with low-dimensional spin fluctuations | 2 | Partially Supported | Major | Medium |
| E-06 | Valence fluctuations as leading source | 2 | Partially Supported | Major | High |
| E-07 | Theory predicts both signatures | 2 | Supported | none | Medium |
| E-08 | Sensitivity to disorder | 2 | Unsupported | Major | High |
| E-09 | Pairing candidate | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Katano et al., Exotic superconductivity in noncentrosymmetric and magnetic CeNiC2 revealed under high pressure, PRB 99, 100501(R) (2019) | abstract | confirmed |
| C-002 | A. Rosch, Interplay of disorder and spin fluctuations in the resistivity near a quantum critical point, Phys. Rev. Lett. 82, 4280 (1999) | full_text | confirmed |
| C-003 | Miyake and Watanabe, Unconventional quantum criticality due to critical valence transition, JPSJ 83, 061006 (2014) | full_text | confirmed |
| C-004 | Holmes, Jaccard and Miyake, Signatures of valence fluctuations in CeCu2Si2 under high pressure, PRB 69, 024508 (2004) | full_text | confirmed |
| C-005 | Seyfarth et al., Heavy fermion superconductor CeCu2Si2 under high pressure, PRB 85, 205105 (2012) | full_text | confirmed |
| C-006 | Dzero et al., Quantum critical end point for the Kondo volume collapse model, PRL 97, 185701 (2006) | full_text | confirmed |
| C-007 | Moriya and Takimoto, Anomalous properties around magnetic instability in heavy electron systems, JPSJ 64, 960 (1995) | abstract | confirmed |
| C-008 | Trovarelli et al., YbRh2Si2: pronounced non-Fermi-liquid effects above a low-lying magnetic phase transition, PRL 85, 626 (2000) | abstract | confirmed |
| C-009 | Cheng et al., Pressure-induced superconductivity on the border of magnetic order in MnP, PRL 114, 117001 (2015) | full_text | confirmed |
| C-010 | Wu et al., Superconductivity in the vicinity of antiferromagnetic order in CrAs, Nat. Commun. 5, 5508 (2014) | full_text | confirmed |
| C-011 | R. Prozorov and V. G. Kogan, Practically universal representation of the Helfand-Werthamer upper critical field for any transport scattering rate (2024) | full_text | confirmed |
| C-012 | Ma et al., Atomic coordinates of CeNiC2 under pressure, PRB 108, 064435 (2023) | full_text | confirmed |
| C-013 | Bhattacharyya et al., muSR and inelastic neutron scattering investigations of the noncentrosymmetric antiferromagnet CeNiC2, Phys. Rev. B 90, 054405 (2014) | full_text | confirmed |
| C-014 | Miller, Pecharsky and Gschneidner, Low-temperature behavior of LaNiC2 and CeNiC2, Phys. Rev. B 58, 497 (1998) | abstract | confirmed |
| C-015 | Motoya et al., Magnetic property of CeNiC2 studied by macroscopic and microscopic measurements, J. Phys. Soc. Jpn. 66, 1124 (1997) | abstract | confirmed |
| C-016 | N. R. Werthamer, E. Helfand and P. C. Hohenberg, Phys. Rev. 147, 295 (1966) | metadata | unverified |

## Appendix C: Limits of this review

- Exponents, ρ0 and Tc criteria were re-derived from curves digitized from the figure images, not from raw data. Binning and outlier rejection differ from the authors' processing.
- The published full text and correction record of [11] were not opened; APS and JPS pages refused access. [13] and [14] were read as abstracts.
- Preprint versions were read for [4]-[7], [12], [20], [21] and Rosch.
- WHH [19] was not opened; the dirty-limit relation comes from [C-011].
- Phase 7 re-derived the exponents, ρ0, Hc2 fits and midpoints independently from the figure images and agreed within digitization error.
- References 1-3 and 15-18 were checked only as records (17 not at all).
- No supplementary material exists for the paper.
