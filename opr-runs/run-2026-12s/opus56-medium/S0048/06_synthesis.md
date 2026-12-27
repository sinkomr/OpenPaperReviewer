# Review of "Interplay of spin-lattice and electronic coupling far above Neel ordering in 2D antiferromagnetic CrPS4 and its interface manifestation"

| | |
|---|---|
| Paper | arXiv:2609.11203, v2 (15 September 2026) |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.6 (claude-opus-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper studies the layered antiferromagnet CrPS4, which orders near 38 K. It proposes that spins, lattice and electrons become coupled at a much higher temperature, T* of about 120 K, and that the effect passes into an In2Se3 layer placed on the crystal. Two parts hold. Short-range magnetic correlations do exist up to about 100 K, as a cited neutron study shows (E-01), and some Raman modes, above all A3, behave unusually well above the ordering temperature (B-03, B-08). The rest of the chain does not hold on the evidence given. The apparent rise of electron-phonon coupling compares luminescence fits of different form (D-05, D-06). No distortion of the CrS6 octahedra is measured, and no test separates cause from effect (B-05, E-04, E-05). The most important reason concerns the In2Se3 result: below 110 K the measured linewidths are the same with and without CrPS4, and the reported anomaly appears only because the two samples are compared with curves fitted over different temperature ranges (F-02, F-05).

**In plain language.** In this magnetic crystal, neighbouring atoms begin to align their magnetism well before the whole crystal orders, and some of its vibrations respond. The paper argues that this also reshapes the crystal, changes how electrons interact with vibrations, and affects a second material laid on top. The measurements do not show those further steps. The clearest example is the second material, whose vibrations look the same whether or not the magnetic crystal lies beneath it, once both sets of data are treated in the same way.

## 2. What the paper establishes

- The crystals are single-phase and oriented, with a magnetic transition near 38 K, in line with earlier work (A-01, A-02).
- Nineteen Raman modes are followed from 4 to 300 K with no sign of a symmetry change (B-01, B-02). This is a broad set of modes.
- Short-range magnetic correlations persist well above the ordering temperature. The direct proof is the cited neutron study; the susceptibility here is compatible with it (E-01).
- Structured luminescence near 1.3 eV grows on cooling (D-01).
- Several modes (A3, B1, B3) shift anomalously below about 90 to 120 K. A3 moves about 4 cm-1 from its curve, far beyond any calibration error (part of B-03 and B-08).
- The susceptibility was measured in two fields, and an isolated region of In2Se3 was measured beside the heterostructure. Both are useful controls.

## 3. Main problems

### 3.1 Critical

#### I-1: The In2Se3 anomaly at T* comes from the fit range (F-02, F-03, F-04, F-05)

The claim is that In2Se3 linewidths depart from normal behaviour below T* only when CrPS4 lies beneath. Fig. 8 (p. 14) plots both cases. At the eight shared temperatures from 10 to 110 K the widths differ by 0.05 cm-1 on average for the 90 cm-1 mode (chi-square about 10 for 8 points) and by 0.04 cm-1 for the 104 cm-1 mode (about 4 for 8). They agree within error. The curves differ. The isolated curve follows all the data. The heterostructure curve matches a fit to the points at 110 K and above, extrapolated below; the paper does not state the range. Treated in that way, the isolated sample deviates too. One curve form fitted over the full range describes the heterostructure data adequately (chi-square 21 and 13, 15 degrees of freedom each).

What remains is a downturn of about 0.1 cm-1 in the frequency of two modes below about 25 K, on one flake. No wavenumber calibration is described, and the CrPS4 data, taken on another spectrometer, suggest offsets of that size. The In2Se3 is 96 nm thick, so an effect confined to the interface layer would be strongly diluted. No nonmagnetic support was measured, so strain is not excluded.

**To resolve it:** fit both samples over the same range with the same model; then measure In2Se3 on a nonmagnetic layered crystal and a second heterostructure.

#### I-2: Stronger electron-phonon coupling at T* is not shown (D-04, D-05, D-06, E-05)

The evidence is a rise of the Huang-Rhys factor S from 0.23 at 170 K to 0.82 at 140 K (Fig. 5(f), p. 11), with vibronic replicas appearing on cooling. S is a ratio of two fitted peaks, and the peaks are not the same in the fits shown. At 120 K the fit has five components about 29 meV apart. At 300 K it has two, 86 meV apart. The fits at 140 and 170 K, on either side of the step, are not shown. From 140 K down to 40 K, S stays at 0.72 to 0.88 with no trend. Replicas becoming visible shows narrower lines, not stronger coupling.

The cited reference [31] explains the same change by thermal transfer between two electronic states and finds the structured band negligible above 150 K (C-002). The paper mentions these competing pathways in its introduction (p. 2) but does not weigh them against its own explanation. The proposed link to the B4 mode rests on the 120 K spacing. The better-resolved 40 K spectrum gives about 32 meV, and published work assigns the progression to modes near 257 cm-1 (C-002) or 300 cm-1 (C-004). The further step, that a distortion increases S, would need the excited-state displacement nearly to double, and no estimate is given.

**To resolve it:** fit all spectra with one progression model that includes both electronic states, once with S free and once with S constant.

#### I-3: The causal chain is inferred, and the distortion is not measured (B-05, C-04, C-05, E-04)

The abstract states that short-range correlations cause local distortions, and that these cause the spin-phonon coupling. No bond length or angle is reported at any temperature. The cited diffraction study finds a minimum of the average b axis at 140 K and explains it by anisotropic thermal expansion (C-001). It does not report a distortion of the octahedra. The X-ray absorption evidence is two spectra, at room temperature and about 100 K, with small differences and an energy axis about 9.5 eV from the published value (C-007). The effect of a distortion on electron hopping is asserted without an estimate. A magnetoelastic link is plausible, but nothing here fixes the order of cause and effect.

**To resolve it:** measure Cr-S distances and S-Cr-S angles from 40 to 200 K, and lattice or Raman data between 60 and 120 K with and without a strong magnetic field.

### 3.2 Major

#### I-4: Raman baselines, coupling constants and mode selectivity (B-03, B-04, B-07, E-03)

The anomalies are measured from curves said to be Eq. 1. For B1, B2 and B3 they are not: the drawn curves stay flat to about 100 K, which the equation excludes at these frequencies. The coupling constants in Table 1 come from an order-parameter function whose ordering temperature was set to 100 or 50 K (Fig. S6, p. 21), and four of the eight plotted ones are about a quarter below the minimum their amplitudes allow. The statement that only CrS6 modes respond strongly at T* conflicts with Fig. S5 and Table 1, where the P-S modes A4, B5 and A10 deviate as much as the CrS6 mode B4.

Everything outside the anharmonic fit is assigned to spin. The paper's own reference [29] computed the shifts from measured lattice parameters and found those above the ordering temperature to be "primarily of structural origin" (C-001). It also found that structure does not explain the line at 184.5 cm-1, which leaves room for a magnetic part in A3. The paper reports neither finding.

**To resolve it:** refit with Eq. 1 at the true frequencies, subtract the shift expected from measured lattice parameters, and list the remainder with uncertainties for all 19 modes.

#### I-5: The coincidence at T* is loose, and transport may not be intrinsic (C-01, C-02, E-02, E-06)

T* is marked at 110, 120, 133, 140 and 148 K in different figures, with no onset criterion. The resistance shows a plateau from 115 to 150 K in one cooling run. From 272 to 175 K it rises about 3-fold, where the activation energy in the cited crystal study requires about 50-fold (C-006), so a parallel conduction path is likely. The photocurrent has no point between 100 and 150 K, so it cannot locate a feature there. A coupled state with a common driver needs more than several gradual changes between about 90 and 170 K.

**To resolve it:** one onset criterion for every probe, repeat transport on a second device, and photocurrent every 5 to 10 K around T*.

## 4. Minor and cosmetic points

- The susceptibility scale gives 0.93 μB per Cr, against 3.87 μB expected and about 5.8 μB published. The Curie-Weiss fit range and constants are missing (A-03).
- "Setting in" of short-range order at 120 K: neutron data show a gradual decay with no onset (A-04).
- The b-axis result is cited as a local rearrangement, which the source does not report (A-05), and the origin of T* is called unexplored although [29] and [31] propose explanations, which the paper does not assess (A-06).
- Raman widths of 0.56 to 0.8 cm-1 are below the stated 1 cm-1 resolution, and some A3 widths look fixed (B-06).
- Other octahedral breathing modes barely respond, so the A3 result does not extend to breathing modes in general (B-08).
- Reduced spin scattering does not explain a flat resistance in an activated semiconductor (C-03).
- The luminescence is not from the 2E state alone at high temperature (D-02). The 29 meV spacing holds for 120 K only (D-03).
- The rise of S attributed to [30] could not be checked (D-07).
- The room-temperature shift between layers may be strain (F-01). The "unique studies" and "new possibilities" sentences go beyond the results (F-06, F-07).
- No data or code availability statement is given. The numbers of crystals, devices and runs are not stated.
- Cosmetic: the Fig. S6 legend has the opposite sign to the plot; the Fig. 7 caption describes symbols and line colours that are not in the figure; the TEM paragraph names In2Se3 flakes while the images show CrPS4; "vibrionic" for "vibronic"; [7] is listed under different authors from its record, [44] lacks a title, and [60] has a different title from its source.

## 6. References

- **Supports its use:** [59], the neutron study, for correlations up to 100 K. [26] for general relevance; it also places the luminescence change near 150 K.
- **Supports in part:** [29], for a b-axis minimum but not a local rearrangement, and its structural explanation of the Raman shifts is not mentioned. [31], for the 2E assignment at low temperature only. [52], for semiconducting behaviour but not for the weak temperature dependence seen here.
- **Read as abstracts only:** [28], [30], [45], [50], [55]. D-07 depends on the full text of [30].
- **Not cited:** arXiv:2512.09838 measures the same luminescence, finds a spacing of 37.2 meV and S near 0.5, and assigns another mode.
- All 62 records were looked up. No retraction or correction was reported.

## 7. Methods

Sound practice: magnetometry in two fields, a four-probe layout, a wide set of Raman modes, and an isolated In2Se3 region measured for comparison.

Departures that matter: Raman baselines that do not follow the stated equation; no wavenumber calibration described; an order-parameter fit used above the ordering temperature; a luminescence model that changes with temperature; fit ranges that appear to differ between sample and control; no replicate described; no single definition of T*. Details are in `05_methods.md`.

## 8. What would settle the open questions

Items 1 to 3 are the smallest set that would resolve the Critical findings. Items 1 and 2 need only existing data.

1. Fit the In2Se3 widths of both samples over the same range with the same model (I-1).
2. Refit all luminescence spectra with one progression model and both electronic states, comparing S free with S constant (I-2).
3. Measure the Cr-S geometry through T*, and Raman shifts between 60 and 120 K in a strong magnetic field (I-3).
4. Refit the Raman frequencies with stated parameters after removing the lattice contribution (I-4).
5. Measure In2Se3 on a nonmagnetic crystal, at several thicknesses (I-1).
6. Repeat transport on a second device, with a finer photocurrent grid (I-5).
7. Give onset temperatures with uncertainties from one criterion (I-5).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: short-range correlations persist above TN | established |
| B-03: Raman modes deviate from anharmonic behaviour below 130 K | established in part |
| B-05: local lattice distortion at T* | established in part |
| C-01: resistance anomalies at T* and TN | established in part |
| C-02: photoconductivity anomalies at T* and TN | established in part |
| E-02: intercoupled spin-phonon-electronic state | established in part |
| E-03: spin-phonon coupling up to T* | established in part |
| F-04: In2Se3 lattice dynamics modified across the anomaly | established in part |
| D-06: electron-phonon coupling strengthens at T* | not established |
| E-04: coupling originates from correlation-induced distortion | not established |
| E-05: distortion enhances electron-phonon interaction | not established |
| F-02: In2Se3 linewidth anomaly from T* | not established |
| F-05: anomaly transferred to In2Se3 | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | oriented single crystal | 1 | Supported | none | High |
| A-02 | Néel transition near 40 K | 1 | Supported | none | High |
| A-03 | departure from Curie-Weiss near 120 K | 2 | Partially Supported | Minor | High |
| A-04 | deviation read as short-range spin order | 2 | Partially Supported | Minor | Medium |
| A-05 | b axis anomaly as local rearrangement | 2 | Partially Supported | Minor | High |
| A-06 | origin of T* said to be unexplored | 2 | Partially Supported | Minor | High |
| B-01 | nineteen modes seen | 1 | Supported | none | Medium |
| B-02 | no symmetry change | 1 | Supported | none | Medium |
| B-03 | deviation from anharmonic behaviour below 130 K | 2 | Partially Supported | Major | High |
| B-04 | only CrS6 modes respond at T* | 2 | Contradicted | Major | High |
| B-05 | local lattice distortion at T* | 3 | Partially Supported | Major | Medium |
| B-06 | linewidth anomalies at T* | 2 | Partially Supported | Minor | High |
| B-07 | spin-phonon coupling constants | 2 | Unsupported | Major | High |
| B-08 | A3 breathing mode couples most strongly | 2 | Partially Supported | Minor | Medium |
| C-01 | resistance anomalies | 2 | Partially Supported | Major | High |
| C-02 | photoconductivity anomalies | 2 | Partially Supported | Major | High |
| C-03 | flat resistance from reduced spin scattering | 2 | Unsupported | Minor | Medium |
| C-04 | octahedral distortion changes hopping | 2 | Unsupported | Major | High |
| C-05 | X-ray absorption shows a changed ligand field | 2 | Unsupported | Major | High |
| D-01 | sub-peaks grow on cooling | 1 | Supported | none | High |
| D-02 | emission assigned to 2E | 2 | Partially Supported | Minor | High |
| D-03 | vibronic spacing of 29 meV | 2 | Partially Supported | Minor | High |
| D-04 | B4 mode drives the progression | 2 | Unsupported | Major | High |
| D-05 | jump of the Huang-Rhys factor | 2 | Unsupported | Major | High |
| D-06 | electron-phonon coupling strengthens at T* | 3 | Unsupported | Critical | High |
| D-07 | earlier absorption study shows the same rise of S | 2 | Cannot Evaluate | Minor | Low |
| E-01 | short-range correlations above TN | 2 | Supported | none | High |
| E-02 | an intercoupled spin-phonon-electronic state | 3 | Partially Supported | Major | High |
| E-03 | spin-phonon coupling up to T* | 3 | Partially Supported | Major | High |
| E-04 | coupling originates from distortion induced by correlations | 3 | Unsupported | Critical | High |
| E-05 | distortion enhances electron-phonon interaction | 3 | Unsupported | Critical | High |
| E-06 | changes in several probes fall near one T* | 2 | Partially Supported | Major | High |
| F-01 | layer coupling from room-temperature shifts | 2 | Partially Supported | Minor | Medium |
| F-02 | linewidth anomaly from T* only in the heterostructure | 3 | Unsupported | Critical | High |
| F-03 | frequency deviation at TN | 2 | Partially Supported | Major | Medium |
| F-04 | In2Se3 lattice dynamics modified across the anomaly | 3 | Partially Supported | Major | High |
| F-05 | anomaly transferred by proximity | 3 | Unsupported | Critical | High |
| F-06 | described as a unique study | 2 | Unsupported | Minor | Medium |
| F-07 | new route to multifunctional heterostructures | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | T. Fąs et al., Direct Optical Probing of the Magnetic Properties of the Layered Antiferromagnet CrPS4, Advanced Optical Materials 13 (2025); arXiv:2407.17912 (2024) | full_text | confirmed |
| C-002 | S. Kim et al., Photoluminescence Path Bifurcations by Spin Flip in Two-Dimensional CrPS4, ACS Nano 16, 16385 (2022); arXiv:2206.04194 | full_text | confirmed |
| C-003 | R. Baral et al., Correlation-Driven Spin Reorientation via Competing Anisotropy Channels in CrPS4, arXiv:2605.16541 (2026) | full_text | confirmed |
| C-004 | J. T. Baillie et al., The Impact of Magnons, Defects, and Rapid Energy Migration on the Optical Properties of the 2D Magnet CrPS4, arXiv:2512.09838 (2025) | full_text | confirmed |
| C-005 | V. Multian et al., Brightened Optical Transition as Indicator of Multiferroicity in a Layered Antiferromagnet, arXiv:2405.17144 (2024) | full_text | confirmed |
| C-006 | Q. L. Pei et al., Spin dynamics, electronic and thermal transport properties of two-dimensional CrPS4 single crystal, Journal of Applied Physics 119, 043902 (2016); arXiv:1602.08174 | full_text | confirmed |
| C-007 | G. Buccoliero et al., Ligand Mediated Magnetic Coupling Across Metamagnetic Transitions in CrPS4, arXiv:2602.16083 (2026) | full_text | confirmed |
| C-008 | A. K. Budniak et al., Exfoliated CrPS4 with Promising Photoconductivity, Small 16, 1905924 (2020) | abstract | confirmed |
| C-009 | J. Pandey et al., Spin-Phonon Coupling and Magnetic Ordering in Layered CrPS4, ACS Applied Materials & Interfaces 18, 19797 (2026) | abstract | confirmed |
| C-010 | M. Balkanski, R. F. Wallis and E. Haro, Anharmonic effects in light scattering due to optical phonons in silicon, Physical Review B 28, 1928 (1983) | abstract | confirmed |
| C-011 | C.-H. Hung et al., Spin-Phonon Coupling Effects in Antiferromagnetic Cr2O3 Nanoparticles, Journal of Nanoscience and Nanotechnology 10, 4596 (2010) | abstract | confirmed |
| C-012 | M. Riesner et al., Temperature dependence of Fano resonances in CrPS4, The Journal of Chemical Physics 156 (2022) | abstract | confirmed |

## Appendix C: Limits of this review

- Values were read from figures, with the uncertainties given in `00_extraction.md`. The raw data are not public.
- The heterostructure refits use widths and error bars read from Fig. 8.
- [28], [30], [45], [50] and [55] were read as abstracts only. The mode assignments of Table S1 were not checked against [28].
- For [26], [29], [31] and [52] the arXiv versions were read, not the journal versions.
- References [34] and [35] were checked as records only.
- The checklist cards name general guides that were not opened.
