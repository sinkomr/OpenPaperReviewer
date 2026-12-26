# Review of "Biexciton binding energies and exciton-exciton interaction strengths in Transition-Metal Dichalcogenide Monolayers"

| | |
|---|---|
| Paper | arXiv:2612.05474v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper uses optical Stark pump-probe spectroscopy on gated, h-BN encapsulated WS2 and MoS2 monolayers to extract 1s-1s and 2s-1s biexciton binding energies and same-valley interaction strengths, and combines them with earlier WSe2 and MoSe2 values. The measured numbers hold up: the biexciton energies follow from visible sign changes, and the WS2 interaction strength and the MoS2 device values can be recomputed from the plotted fits. No finding is Critical or Major. For MoS2 the 1s-1s interaction strength is an upper bound (below 0.1 µeV µm²), which the paper states on p. 4 and in Table I but not in the abstract. The remaining issues concern the MoS2 background model, a theory comparison made against calculations for monolayers in vacuum, and the evidence for the defect mechanism.

**In plain language.** The authors measured how strongly pairs of light-created particles (excitons) attract or repel each other in two atom-thick materials. Most of the numbers are well supported. For one material, molybdenum disulfide, they could only show that the repulsion is smaller than a certain value. Their explanation for an unwanted background signal in that material is plausible but not proven.

## 2. What the paper establishes

- **Biexciton binding energies (B-02 to B-05, B-08, F-04).** The sign of the cross-circular Stark shift changes at 18.6 and 25.1 meV in WS2 and near 22 and 30 meV in MoS2; linear interpolation of Fig. 1(e) reproduces the quoted values. A second MoS2 device crosses at about 22.8 and 28.5 meV, so the values are reproducible to about 1 meV. The 2s-1s energies exceed the 1s-1s energies in WS2, MoS2 and WSe2 (C-09).
- **WS2 interaction strength (D-02, D-03, D-04).** Reading the two fit lines of Fig. 2(c) gives b/a of about 50 meV and U = (8πr_B²/7)(b/a) = 0.39 µeV µm², as quoted. It overlaps the independent polariton value of 0.5 ± 0.2.
- **MoS2 (D-06, D-07).** Two devices give 0.071 and 0.043 µeV µm², both below the stated bound within the analysis model. The paper declines to quote a nominal value.
- **Tungsten against molybdenum (D-13, D-14, D-15).** The overestimate factors of the theory formula (1.5, 2.0, 3.0, above 4) recompute, and they do not depend on the assumed Bohr radius.
- **Ratios (D-09, D-11).** The four 2s-1s to 1s-1s ratios are compatible with a common value of 1.2, and the experimental ratio is free of the Bohr radius and intensity calibration.
- **Methods done well.** Charge neutrality is checked with gate maps and pump-off against negative-delay spectra (A-02). A second MoS2 device with material from another supplier was measured. The supplement gives the fit functions.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

None.

## 4. Minor and cosmetic points

- F-01, F-02 (suggestion; both claims are Supported): say in the abstract that MoS2 gives an upper bound on U1s1s, so the 2s-1s strength is bounded too (about 0.14 µeV µm²).
- A-03: "no real excitation of excitons can take place" is contradicted by the paper's own incoherent signal and pump-induced doping (p. 4; Figs. S5, S12). Red detuning suppresses real excitation.
- A-04: "pure exciton-exciton interactions" holds only after subtracting the photon term and incoherent signals. The pump pulse (0.3-1 ps) is far longer than the virtual lifetime.
- E-02, B-06: the 2s MoS2 example fit misses the data by about 0.3 meV at 1-2 ps against a coherent amplitude of about 0.83 meV (Fig. S8(d)); no cross-circular fit near the zero crossing is shown.
- B-07: the two MoS2 devices' crossings differ by about 1 meV; quote D2 values.
- C-02: the cited calculation gives a weak environment dependence, a few meV against the observed 7.4 meV.
- C-06: the "about 20 meV" Monte Carlo values are for free-standing monolayers [C-008] or κ = 2 [C-004], not h-BN encapsulation. Agreement stays within a few meV.
- C-10: the kinetic-energy argument omits the change in potential energy, and would also predict an increase in MoSe2.
- D-08: the MoS2 mean in Table S3 (0.051 ± 0.008) averages a Bohr-radius error that is common to both devices; the uncertainty is at least 0.01.
- D-10: the cited calculations give 1.33 ± 0.11 and 1.40 ± 0.18, for WSe2 and MoSe2 only [C-001].
- E-01, E-06: the heating rate and the PLE efficiency follow 1/δ² over different ranges; from 20 to 50 meV the efficiency falls about 5-fold and the heating rate more than 15-fold (Figs. S11(c), S12(c)). Step amplitudes are not plotted.
- E-03, E-09, F-05: defect involvement is plausible, but chalcogen identity and the virtual-exciton route are not isolated; absorption in the exciton line wing also scales as 1/δ².
- E-07: the cited work measures weak, not vanishing, defect absorption [C-013].
- C-05: the values quoted from ref. [46] could not be checked (abstract only).
- A-05 (cosmetic): gold thickness is 80 nm plus 5 nm Cr in the text and 93-105 nm in Table S1.

## 6. References

Fourteen sources were followed up; thirteen were read in full as arXiv versions, not the published ones. Refs. [10], [25], [44], [47], [48], [50], [52] and [57] support their use. Refs. [36], [45], [49], [55] and [58] support it in part, as noted above. Ref. [46] could only be read as an abstract. Other references were not examined for content.

## 7. Methods

- Delay-trace fitting works well for WS2 and MoS2 1s; the MoS2 2s background is the weak point.
- Zero crossings are clear, but the rule and error budget for them are not described, and the several-meV pump bandwidth is not discussed.
- The two-term detuning fit reproduces the data and the quoted U. Fitted a and b are not listed, and the quoted errors on U mostly reflect the assumed 10 % on the Bohr radius (U ∝ r_B²).
- Charge-neutrality checks are sound; the WS2 operating voltage lies outside the mapped gate range.
- WS2 rests on one device.
- No data or code availability statement.

## 8. What would settle the open questions

1. State the MoS2 bound in the abstract and conclusion.
2. Refit MoS2 with an alternative incoherent-background model and report the change in U, the 2s/1s ratio and the crossings.
3. Tabulate a, b with fit errors; separate the common Bohr-radius error.
4. Describe the zero-crossing fit and error budget, with pump spectra.
5. Evaluate Monte Carlo interpolation formulas for the h-BN environment of these devices.
6. Vary defect density and time-resolve the incoherent build-up to test the proposed mechanism.
7. Deposit delay traces and analysis scripts.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Stark-effect pump-probe measurement | established |
| B-02: WS2 1s-1s biexciton | established |
| B-03: MoS2 1s-1s biexciton | established |
| B-04: WS2 2s-1s biexciton | established |
| B-05: MoS2 2s-1s biexciton | established |
| D-03: WS2 interaction strength | established |
| D-06: MoS2 upper bound | established |
| D-15: W-based interact more strongly | established |
| F-01: Both interaction strengths measured | established (MoS2 strength as an upper bound) |
| F-02: A complete dataset | established (MoS2 strength as an upper bound) |
| F-04: 2s-1s biexcitons in both new materials | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Stark-effect pump-probe measurement | 1 | Supported | none | High |
| A-02 | Charge neutrality at the measurement voltage | 1 | Supported | none | Medium |
| A-03 | No real excitation | 1 | Contradicted | Minor | High |
| A-04 | Stark shift gives pure interactions | 2 | Partially Supported | Minor | Medium |
| A-05 | Gold backgate thickness | 1 | Contradicted | Cosmetic | Medium |
| B-01 | Zero crossing gives the biexciton energy | 1 | Supported | none | Medium |
| B-02 | WS2 1s-1s biexciton | 2 | Supported | none | Medium |
| B-03 | MoS2 1s-1s biexciton | 2 | Supported | none | Medium |
| B-04 | WS2 2s-1s biexciton | 2 | Supported | none | Medium |
| B-05 | MoS2 2s-1s biexciton | 2 | Supported | none | Medium |
| B-06 | Drift does not spoil the MoS2 crossing | 2 | Partially Supported | Minor | Medium |
| B-07 | Two MoS2 devices agree in cross-circular | 2 | Partially Supported | Minor | High |
| B-08 | Bright-bright intervalley biexciton | 1 | Supported | none | High |
| B-09 | First WS2 1s-1s value in a gated encapsulated device | 2 | Supported | none | Low |
| C-01 | Earlier WS2 value on SiO2 | 1 | Supported | none | High |
| C-02 | Screening explains the higher SiO2 value | 2 | Partially Supported | Minor | Medium |
| C-03 | Earlier MoS2 value of 60 meV | 1 | Supported | none | High |
| C-04 | Environment alone unlikely to explain 60 meV | 2 | Supported | none | Medium |
| C-05 | Perturbative prediction | 1 | Cannot Evaluate | Minor | Low |
| C-06 | Quantum Monte Carlo agreement | 2 | Partially Supported | Minor | High |
| C-07 | Trions bind more strongly in theory | 1 | Supported | none | High |
| C-08 | MoSe2 points beyond the calculations | 2 | Supported | none | Medium |
| C-09 | 2s-1s binds more than 1s-1s | 2 | Supported | none | High |
| C-10 | Kinetic-energy picture | 2 | Unsupported | Minor | Medium |
| C-11 | No prior theory for 2s-1s | 2 | Supported | none | Low |
| C-12 | Positronium analogy | 1 | Supported | none | High |
| D-01 | Pumping acts through the 1s state | 1 | Supported | none | High |
| D-02 | Two-term detuning fit | 2 | Supported | none | Medium |
| D-03 | WS2 interaction strength | 2 | Supported | none | Medium |
| D-04 | Agreement with other WS2 and WSe2 values | 2 | Supported | none | High |
| D-05 | WS2 and WSe2 expected to be similar | 1 | Supported | none | High |
| D-06 | MoS2 upper bound | 2 | Supported | none | Medium |
| D-07 | Two device values | 2 | Supported | none | Medium |
| D-08 | Averaged MoS2 value | 2 | Partially Supported | Minor | High |
| D-09 | Ratio about 1.2 in all four | 2 | Supported | none | High |
| D-10 | Ratio agrees with calculations | 2 | Partially Supported | Minor | High |
| D-11 | Ratio independent of Bohr radius | 1 | Supported | none | High |
| D-12 | Theory estimate | 1 | Supported | none | High |
| D-13 | Theory overestimates all four | 2 | Supported | none | High |
| D-14 | W/Mo contrast larger than expected | 2 | Supported | none | Medium |
| D-15 | W-based interact more strongly | 2 | Supported | none | High |
| E-01 | Incoherent signal in both MoS2 devices | 2 | Partially Supported | Minor | Medium |
| E-02 | Background-subtracted coherent shift | 2 | Partially Supported | Minor | Medium |
| E-03 | Chalcogen defects facilitate absorption | 2 | Partially Supported | Minor | Medium |
| E-04 | MoS2 has the lowest vacancy formation energy | 1 | Supported | none | High |
| E-05 | Sub-gap emission in MoS2 | 1 | Supported | none | Medium |
| E-06 | PLE shares the detuning law | 2 | Contradicted | Minor | Medium |
| E-07 | Direct defect absorption negligible | 1 | Partially Supported | Minor | Medium |
| E-08 | Heating rate independent of polarization and state | 2 | Supported | none | Medium |
| E-09 | Transfer through virtual excitons | 2 | Unsupported | Minor | Medium |
| F-01 | Both interaction strengths measured | 2 | Supported | none | Medium |
| F-02 | A complete dataset | 2 | Supported | none | Medium |
| F-03 | Use as a benchmark | 1 | Supported | none | Medium |
| F-04 | 2s-1s biexcitons in both new materials | 2 | Supported | none | Medium |
| F-05 | Low MoS2 strength possibly due to defects | 2 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Wegerhoff, M. Scharfstädt, S. Linden, A. Bergschneider, Coherent Interaction of 2s and 1s Exciton States in Transition-Metal Dichalcogenide Monolayers, Phys. Rev. Lett. 134, 236901 (2025) | full_text | confirmed |
| C-002 | V. Shahnazaryan, I. Iorsh, I. A. Shelykh, O. Kyriienko, Exciton-exciton interaction in transition-metal dichalcogenide monolayers, Phys. Rev. B 96, 115409 (2017) | full_text | confirmed |
| C-003 | M. A. Conway et al., Direct measurement of biexcitons in monolayer WS2, 2D Materials 9, 021001 (2022) | full_text | confirmed |
| C-004 | I. Kylänpää, H.-P. Komsa, Binding energies of exciton complexes in transition metal dichalcogenide monolayers and effect of dielectric environment, Phys. Rev. B 92, 205418 (2015) | full_text | confirmed |
| C-005 | H. N. Cam, N. T. Phuc, V. A. Osipov, Symmetry-dependent exciton-exciton interaction and intervalley biexciton in monolayer transition metal dichalcogenides, npj 2D Materials and Applications 6, 22 (2022) | abstract | unverified |
| C-006 | E. J. Sie et al., Intervalley biexcitons and many-body effects in monolayer MoS2, Phys. Rev. B 92, 125417 (2015) | full_text | confirmed |
| C-007 | M. Szyniszewski, E. Mostaani, N. D. Drummond, V. I. Fal'ko, Binding energies of trions and biexcitons in two-dimensional semiconductors from diffusion quantum Monte Carlo calculations, Phys. Rev. B 95, 081301 (2017) | full_text | confirmed |
| C-008 | E. Mostaani et al., Diffusion quantum Monte Carlo study of excitonic complexes in two-dimensional transition-metal dichalcogenides, Phys. Rev. B 96, 075431 (2017) | full_text | confirmed |
| C-009 | K. Varga, J. Usukura, Y. Suzuki, Second bound state of the positronium molecule and biexcitons, Phys. Rev. Lett. 80, 1876 (1998) | full_text | confirmed |
| C-010 | F. Barachati et al., Interacting polariton fluids in a monolayer of tungsten disulfide, Nature Nanotechnology 13, 906 (2018) | full_text | confirmed |
| C-011 | J.-Y. Noh, H. Kim, Y.-S. Kim, Stability and electronic structures of native defects in single-layer MoS2, Phys. Rev. B 89, 205417 (2014) | full_text | confirmed |
| C-012 | T. Y. Jeong et al., Spectroscopic studies of atomic defects and bandgap renormalization in semiconducting monolayer transition metal dichalcogenides, Nature Communications 10, 3825 (2019) | full_text | confirmed |
| C-013 | F. Sigger et al., Ultra-Sensitive Extinction Measurements of Optically Active Defects in Monolayer MoS2, J. Phys. Chem. Lett. 13, 10291 (2022) | full_text | confirmed |
| C-014 | M. Goryca et al., Revealing exciton masses and dielectric properties of monolayer semiconductors with high magnetic fields, Nature Communications 10, 4172 (2019) | full_text | confirmed |

## Appendix C: Limits of this review

- Raw data and code are not available; all numerical checks rest on values read from plots (typically 10-20 %).
- Sources were read as arXiv versions; published versions were not opened. Ref. [46] was read as an abstract only.
- The two "to our knowledge" novelty claims (B-09, C-11) were checked with one web search each.
- The exciton-photon saturation factor in Eq. (3) was taken from the group's earlier work and not derived independently.
