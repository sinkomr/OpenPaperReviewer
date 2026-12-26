# Review of "Structural determination of nematic order and its impact on transport in sulfur-doped FeSe"

| | |
|---|---|
| Paper | arXiv:2612.26478v1 |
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

The paper measures a, b and c of FeSe1−xSx crystals by low-temperature X-ray diffraction and compares the structural transition with the minimum in dρ/dT, then uses a tight-binding model to turn the orthorhombic distortion into a carrier density and a Drude scattering rate. The central experimental observations stand: the lattice splits at x = 0.127 and 0.152, no splitting is seen at x ≥ 0.166, and a resistive minimum survives there, so that the minimum alone cannot locate Ts near the end point. The quantitative statements around them need narrowing. The dρ/dT minimum and Ts differ by several kelvin; the mean-field and Ts ∝ δ² descriptions do not hold as stated for all crystals; the size of the carrier loss is a model output at odds in absolute terms with quantum oscillations; and carrier loss explains only about half of the computed fall in scattering rate. Two corrections that leave the conclusions standing should also be made: the carrier density and scattering rate are plotted a factor of 2 too low if the model occupancy is as stated (a four-Fe cell is treated as two-Fe), and the first-measurement statement is contradicted by earlier dilatometry. No finding was rated Critical.

**In plain language.** When this iron compound is cooled, its crystal stretches slightly in one direction, and the authors track that with X-rays as selenium is partly replaced by sulfur. They show well that a bump used in electrical measurements to find this change can also appear when no change happens. Their estimate of how many mobile electrons are lost comes from a model, contains a unit-cell mix-up in its absolute values, and has not been checked against a direct measurement.

## 2. What the paper establishes

- A clear a/b splitting below Ts for x = 0 (literature data), 0.127 and 0.152 (A-01).
- No resolvable splitting down to 2.6 K in three crystals with x = 0.166–0.170 (A-02).
- A minimum in dρ/dT near 30 K in those crystals, shallow in two (B-01), similar to that of the x = 0.152 crystal that does order, so that another probe is needed near the end point (B-02).
- The model's Fermi-surface topology matches the cited ARPES (C-02), and its use of a tetragonal reference surface has support in the cited work (C-01). Within the model the relative carrier drop shrinks with x (C-04).
- Methods that work well: diffraction and transport on the same S-doped crystals; dense temperature steps near Ts; a fit table from which δ(0) and β for x = 0 and 0.152 are reproduced; a Drude calculation that this review reproduced to 1 % from the plotted resistivity and density.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Ts and the dρ/dT minimum do not coincide as closely as stated (B-03, B-04)

The quoted pairs are 88.9/87, 56.1/52 and 31.0/35 K. For x = 0.127 Ts lies outside the plotted Tmin band (48.5–54.5 K), and differentiating the Fig. 7 curve puts the minimum at 47–50.5 K. The x = 0 comparison uses diffraction and resistivity from different crystals. The statement that resistivity alone is reliable for 0 ≤ x < 0.15 rests on one S-doped crystal below that limit. What holds: the minimum lies within several kelvin of the structural onset. To resolve: same-crystal data on several compositions with one calibrated thermometer.

#### I-2: Mean-field behaviour is assumed more than shown (A-06)

The paper gives β = √3 for true mean field and finds 1.89, 1.65 and 1.25 (it attributes the drift to doping spread and strain, which is not tested). With β held at √3 the x = 0.152 fit is visibly worse and δ(0) falls from 1.28 to 1.08×10⁻³. The square-root exponent near Ts is imposed, not fitted (A-05, Minor): refits of the points read from the PDF give 0.41–0.52 with Ts fixed at the tabulated values, and 0.43, 0.31 and 0.46–0.52 (x = 0, 0.127, 0.152) with Ts free. The curves do show a continuous onset with low-temperature saturation. What holds: roughly mean-field-like behaviour, less clearly in the S-doped crystals. To resolve: exponent fits with experimental errors and a fit of Eq. 1.

#### I-3: The x = 0.152 point breaks Ts = αδ(0)² (A-07)

With α = 12.7 ± 0.8 the line gives 20.8 ± 1.3 K at δ(0) = 1.28×10⁻³; the measured Ts is 31.0 ± 0.1 K. The other two points agree with the line. The argument that the x = 0.167 kink is not structural (A-08, Minor) leans on this relation.

![Ts against δ(0)²](figures/ts_delta2.png)

*What to look at: the leftmost point, above the dashed line. From Fig. 2(c), inset, of Aldis et al., arXiv:2612.26478v1; cropped.*

#### I-4: The carrier loss is a model output not checked against measurement (C-03, D-01, D-03)

The 57 % drop for x = 0 is reproduced from the figures. The paper's reference [15] reports a quantum-oscillation hole density of 3.6×10²⁰ cm⁻³, about twice the model's corrected 1.77×10²⁰ per carrier type (four times the value implied by Fig. 5), and suggests that the drop in Hall-derived density may be apparent, from anisotropic scattering, with no change of Fermi volume. The model's own source [29] says its simulated areas are about 70–80 % of the quantum-oscillation ones. In the Drude analysis τ⁻¹ ∝ nρ: between Ts + 6 K and 20 K the density supplies about 41–51 % of the fall in ln τ⁻¹ and the resistivity the rest; ending at Ts/2 gives 55 and 60 % for x = 0 and 0.127. What holds: in this parametrization the summed pocket volume falls strongly in the nematic state, and if real it would matter for transport. To resolve: n(T) from Hall or optics, or agreement of the model with quantum-oscillation volumes, and a parameter sweep. The paper notes that the model could overestimate the loss (§3.3) and that a single-band Drude rate is insufficient (§3.4); the Abstract's "largely attributed" goes further than that.

## 4. Minor and cosmetic points

- **C-05, correct before reusing Fig. 5.** The measured a ≈ 5.32 Å belongs to the orthorhombic cell holding four Fe atoms (McQueen et al. give a = 3.77 Å for the two-Fe tetragonal cell), but §8.3 calls it the two-Fe cell. ne + nh = 2 × 0.0138 / 77.8 Å³ = 3.5×10²⁰ cm⁻³, against 1.72×10²⁰ plotted at 10 K. If the stated occupancy is right, all n in Fig. 5(a) and τ⁻¹ in Fig. 5(b) should be doubled. Percentage drops, and so the paper's conclusions, do not change.
- **E-01, priority statement.** L. Wang et al. (arXiv:1607.01288) plot δ(T) for x = 0, 0.08 and about 0.15 from capacitance dilatometry. The first-measurement statement should be limited to diffraction, if that is the intent, and the data sets compared (splitting ratio x = 0 to 0.15: about 3 there, 2.1 here).
- **A-03, end point.** Page 3 reports minority-phase signatures with a discernible Ts in some crystals with x ≥ 0.16 and does not show them, then says the location of xc is not obscured. What holds: most of the volume of the three crystals shows no resolvable splitting. Show those data, the phase fraction and the peak widths.
- A-05: the square-root exponent is imposed rather than fitted (see I-2).
- A-04: "no observable broadening above Ts" (p. 4) against "some indication of such tails" (p. 5).
- A-08: one temperature point (30 K) between 2.6 and 37 K decides the x = 0.167 kink.
- B-05: superconducting and quantum-critical origins of the 30 K minimum are untested; [23] gives about 20 K for x = 0.
- B-06: the 35 T statement could not be checked.
- D-02: [18] reports masses of about 1.7–7 mₑ by orbit, not a band average of 6 mₑ. This scales τ⁻¹ only.
- D-04: the cited pair-distribution studies give about 1–4 nm, not ~40 nm.
- D-05: saturation near room temperature is mentioned but the data end at 200 K.
- Cosmetic: the supplement cites [37] where [22] is meant; Khasanov is dated 2016 in the text and 2010 in the list; labels such as 0.12(7) read as uncertainties; no data availability statement.

## 6. References

[33], [31] support their use. [5] is consistent with the introduction and shows the cell error of §8.3. [15] supports in part (drop in fitted n, which its authors suggest may be apparent). [28], [35], [38], [39], [16], [23] support in part. [18] does not give the quoted 6 mₑ average. [29] supports the method for x = 0. [17] could not be accessed. The reference records of 45 of 46 entries were confirmed; [41] was checked against its preprint only. [44] carries an erratum that no finding depends on.

## 7. Methods

Diffraction resolves the splitting well where it is large, but no peak profiles, reflection indices or detection limit are given. Tmin is an intersection of linear fits, without a stated derivative window or temperature cross-calibration. The fits are reproducible from Table 2 for x = 0 and 0.152, but the α line is unweighted. The model section lacks a sensitivity analysis and uses the wrong cell. The Drude step is arithmetically sound and its limits are partly stated. There is one crystal per composition and no data or code statement.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Compare model volumes with quantum oscillations, or measure n(T) by Hall or optics across Ts, and show sensitivity to µ and the nematic terms (I-4).
2. Same-crystal diffraction and transport with a shared thermometer on more compositions, especially x = 0.13–0.16 (I-1, I-3).
3. Fit the order-parameter exponent and Eq. 1 (I-2).
4. Recompute Fig. 5 with the two-Fe cell (C-05).
5. Show diffraction profiles, resolution and the minority-phase data (A-03).
6. Cite and compare the dilatometry data (E-01).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: a and b split below Ts | established |
| A-06: mean-field form for all crystals with Ts | established in part |
| B-01: minimum persists beyond xc | established |
| B-02: another method needed near xc | established |
| B-03: Ts coincides with Tmin | established in part |
| C-03: ~60 % carrier loss in the model | established in part |
| D-01: scattering loss largely from deformation | established in part |
| D-03: scattering-only analyses over-simplistic | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | a/b bifurcation | 1 | Supported | none | High |
| A-02 | No splitting for x ≥ 0.16 | 2 | Supported | none | Medium |
| A-03 | xc not obscured by inhomogeneity | 2 | Partially Supported | Minor | Medium |
| A-04 | No broadening above Ts | 1 | Contradicted | Minor | High |
| A-05 | Square-root law near Ts | 2 | Partially Supported | Minor | Medium |
| A-06 | Mean-field form for all samples | 2 | Partially Supported | Major | Medium |
| A-07 | Ts ∝ δ(0)² | 2 | Contradicted | Major | High |
| A-08 | Kink in x = 0.167 not structural | 2 | Partially Supported | Minor | Medium |
| B-01 | Minimum persists beyond xc | 2 | Supported | none | Medium |
| B-02 | Another method needed near xc | 2 | Supported | none | High |
| B-03 | Ts coincides with Tmin | 2 | Partially Supported | Major | High |
| B-04 | Resistivity suffices for x < 0.15 | 2 | Partially Supported | Major | Medium |
| B-05 | Fluctuations obscure the minimum | 2 | Partially Supported | Minor | Medium |
| B-06 | Minimum persists at 35 T | 2 | Cannot Evaluate | Minor | Low |
| C-01 | Tetragonal surface unchanged with doping | 1 | Supported | none | Medium |
| C-02 | Model topology matches experiment | 2 | Supported | none | Medium |
| C-03 | 60 % carrier loss | 2 | Partially Supported | Major | Medium |
| C-04 | Carrier drop shrinks with doping | 2 | Supported | none | Medium |
| C-05 | Wrong unit cell in the density conversion | 1 | Contradicted | Minor | High |
| D-01 | Scattering loss from deformation | 2 | Partially Supported | Major | Medium |
| D-02 | m* = 6 mₑ from quantum oscillations | 1 | Unsupported | Minor | Medium |
| D-03 | Scattering-only analyses over-simplistic | 2 | Partially Supported | Major | Medium |
| D-04 | Length scale of local distortions | 1 | Partially Supported | Minor | High |
| D-05 | Electron–phonon candidate | 2 | Partially Supported | Minor | Medium |
| E-01 | First measurement of δ(T) | 2 | Contradicted | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | L. Wang et al., Superconductivity-enhanced nematicity and s+d gap symmetry in Fe(Se1-xSx), arXiv:1607.01288 | full_text | confirmed |
| C-002 | M. D. Watson et al., Dichotomy between the hole and electron behavior in multiband superconductor FeSe probed by ultrahigh magnetic fields, PRL 115, 027006 (2015) | full_text | confirmed |
| C-003 | L. C. Rhodes et al., Non-local dxy nematicity and the missing electron pocket in FeSe, npj Quantum Materials 6, 45 (2021) | full_text | confirmed |
| C-004 | L. C. Rhodes et al., Strongly enhanced temperature dependence of the chemical potential in FeSe, PRB 95, 195111 (2017) | full_text | confirmed |
| C-005 | A. I. Coldea et al., Evolution of the low-temperature Fermi surface of superconducting FeSe1-xSx across a nematic phase transition, npj Quantum Materials 4, 2 (2019) | full_text | confirmed |
| C-006 | P. Reiss et al., Suppression of electronic correlations by chemical pressure from FeSe to FeS, PRB 96, 121103 (2017) | full_text | confirmed |
| C-007 | S. Licciardello et al., Electrical resistivity across a nematic quantum critical point, Nature 567, 213 (2019) | metadata | unverified |
| C-008 | M. Chinotti et al., Ingredients for the electronic nematic phase in FeSe revealed by its anisotropic optical response, PRB 98, 094506 (2018) | full_text | confirmed |
| C-009 | S. Kasahara et al., Giant superconducting fluctuations in the compensated semimetal FeSe at the BCS-BEC crossover, Nat. Commun. 7, 12843 (2016) | full_text | confirmed |
| C-010 | S. Hosoi et al., Nematic quantum critical point without magnetism in FeSe1-xSx superconductors, PNAS 113, 8139 (2016) | full_text | confirmed |
| C-011 | M. D. Watson et al., Electronic anisotropies revealed by detwinned angle-resolved photo-emission spectroscopy measurements of FeSe, New J. Phys. 19, 103021 (2017) | full_text | confirmed |
| C-012 | R. J. Koch et al., Room temperature local nematicity in FeSe superconductor, PRB 100, 020501 (2019) | full_text | confirmed |
| C-013 | B. A. Frandsen et al., Quantitative characterization of short-range orthorhombic fluctuations in FeSe through pair distribution function analysis, PRB 100, 020504 (2019) | full_text | confirmed |
| C-014 | J. Blagojević et al., Fluctuation-enhanced electron-phonon coupling in FeSe, arXiv:2602.20756 | full_text | confirmed |
| C-015 | S. Mandal, R. E. Cohen and K. Haule, Strong pressure-dependent electron-phonon coupling in FeSe, PRB 89, 220502 (2014) | full_text | confirmed |
| C-016 | T. M. McQueen et al., Tetragonal-to-orthorhombic structural phase transition at 90 K in the superconductor Fe1.01Se, PRL 103, 057002 (2009) | full_text | confirmed |

## Appendix C: Limits of this review

- [17] was not read (publisher HTTP 503 twice, no open copy listed, repository blocked by network policy); B-06 is Cannot Evaluate.
- Sources other than the OSTI manuscript of [35] were read as arXiv preprints; published versions were not compared. The I-4 density comparison and the E-01 finding rest on preprints.
- Background references were checked for their records only, not their content. [32], [36], [42] and [19] bear on minor statements; [32], [36] and [19] were not assessed.
- No raw data are available. Values "read from the vector graphics" come from the plotted points, which may differ from the authors' fit inputs (errors, weights).
- The thermometry, peak fitting and tight-binding calculation were not repeated.
