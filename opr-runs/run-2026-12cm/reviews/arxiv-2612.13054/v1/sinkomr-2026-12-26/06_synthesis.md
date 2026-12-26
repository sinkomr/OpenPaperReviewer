# Review of "Nanoconfinement and Surface Chemistry Shape the Hydrogen-Bond Network of Water in Nanoporous Titania"

| | |
|---|---|
| Paper | arXiv:2612.13054v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The supplementary figures and tables (S1-S17, S1-S2) were not available, and most cited sources were read as abstracts only.

## 1. Summary

The paper uses transmission FTIR on mesoporous TiO2 films (3 and 7 nm pores) and a ratio χ of fitted low-wavenumber to high-wavenumber OH band areas to follow water during drying, during UV degradation of cyanobenzoic acid (CB), and after applying solutions of different pH and salt. The drying trend holds: χ rises as the OH signal of a film falls, and the water left behind has more low-wavenumber weight, in line with the layered picture from earlier NMR and simulation work. The operando result (surface water re-adsorbs, orders, at a pore-size-dependent rate) is not established. It rests on subtracting CB from the water band; the corrected band peaks near 3050-3100 cm⁻¹, unlike the paper's other water spectra, in a region where carboxylic-acid O-H absorbs broadly, and the CB-free control was not available. The pH result shows a low χ at the pH 4 sample but no validated point of zero charge. Several statements disagree with the paper's own figures or numbers.

**In plain language.** The measurements show that water left in tiny pores after drying looks more tightly bonded than water filling the pores. The claim that water becomes more orderly while a pollutant is broken down by light may be an effect of how the pollutant's signal was removed from the data. The method for finding the surface's neutral pH has not been checked against another measurement.

## 2. What the paper establishes

- An OH band from adsorbed water on the dried films is detected (A-06).
- A strongly hydrogen-bonded surface layer remains after pore water leaves, read together with the cited NMR and simulation work (B-03) [C-005, C-007]; surface hydroxyl is not separated from water.
- χ, as defined, rises nonlinearly as the films dry (B-02), with the same trend for both pore sizes.
- The dried-film OH signal depends on the applied salt, ordered Li+ > Ca2+ > Na+ in peak height for both films (D-06).
- The general motivation that interfacial water structure matters for function is supported (E-04).
- Methods done well: pollutant and water are recorded in the same spectra at one spot; the film pores are imaged; the hygroscopicity of LiCl is raised as a competing explanation; a CB-free illumination control was run.

## 3. Main problems

### 3.1 Critical

#### I-1: The operando water result is not separated from the pollutant signal (C-01, C-03, C-04, C-05, C-06)

The OH bands of Fig. 3a,b peak near 3050-3100 cm⁻¹, whereas those of Figs. 1e, 2 and 4 peak near 3200-3400 cm⁻¹. CB was removed by subtracting a reference (CB on CaF2, Fig. S16) scaled to the CB remaining. Carboxylic acids have very broad O-H absorption across this range [C-003, shown for formic acid dimer, not CB]. Because the subtraction scales with the same CB signal that forms the x axis of Fig. 3c,d, too large a factor or reference would by itself make the band grow, and χ change linearly, as CB absorbance falls (too small a one would do the opposite). The paper states that CB absorbs only weakly here; this is a possible explanation, not a demonstrated one, because the reference spectrum, raw spectra and factor are not available. The growth of signal is about 10% near the maximum in the 3 nm film; the change in χ (0.3-0.4) is about the size of the UV-on/dark difference of the control (1.6 against 1.9, Fig. S17, not available), though that difference has the opposite sign, so lamp heating alone does not explain the rise. The pore-size rate difference is two slopes, from one displayed run per size. That CB is degraded photocatalytically is itself shown only by a 15% fall of the C=O band, without dark or catalyst-free runs. Resolution: raw and reference spectra with a sensitivity test, a repeat on D2O-exchanged films, and both missing controls.

### 3.2 Major

#### I-2: χ is a fitted band-area ratio, not yet a validated measure of water structure (B-00, B-01, E-01)

OH stretch intensity rises with hydrogen-bond strength [C-002], so LD area over HD area is not a ratio of molecules. The "calibration" compares χ with a filling factor computed from the same band. What stands: χ is an empirical indicator that tracks drying in these films. Resolution: independent water content (ellipsometry or mass), fit uncertainties, and a cross-section correction or isotopic dilution.

#### I-3: The pH series does not give a validated point of zero charge (D-01, D-04)

The 7 nm film has a clear low χ at pH 4; for 3 nm the difference from pH 2 and 6 is within the plotted bars. The grid is 2 pH units, no isoelectric point was measured, and literature values for titania span about 3 to 6.3 [C-001]. The statement that higher charge gives more water regardless of polarity is contradicted by Fig. 4a, where pH 10 and pH 4 coincide. Resolution: zeta potential on the same films, finer pH steps in liquid, replicates.

#### I-4: Ion-specific restructuring of adsorbed water is not isolated (D-09, E-02)

Salt solutions were dried on the films, so excess and hygroscopic salt contribute, and there is no χ uncertainty or replicate. What stands: dried-film spectra differ between salts. The pore-size order of χ also differs between experiments (dry films 7 nm higher; CB-loaded films 3 nm higher), so "how pore size shapes χ" holds for drying, not generally. Resolution: replicates, rinsed or in-liquid measurements.

## 4. Minor and cosmetic points

- A-01, A-02, A-04, A-05, B-04, B-06: evidence is in unsupplied figures (Cannot Evaluate).
- A-03: the ≈168 m²/g for the 3 nm film does not follow from the data: residual water per film volume (PFF × porosity, 0.147 against 0.143) and the Fig. 1e band areas are nearly equal, although the peak heights differ by 1.18. It is used only in normalisations; measure the area.
- A-07, A-09, A-10: area, crowding and SHG interpretations are weaker than written. A-08 (cosmetic): only ν3 is narrower (σ(ν1) 86 against 84 cm⁻¹).
- B-05: lower χ in dry 3 nm films is shown; the crowding cause is untested and the order reverses on CB-loaded and some salt-treated films.
- B-07: coordination number does not follow from χ. B-08: Fig. 2b shows a shift from about 1640 toward 1625 cm⁻¹ or lower; 1612 rests on unsupplied Fig. S14. B-09: no 1560 cm⁻¹ band visible; the citation should be ref 76, not 64. B-10: a quadratic χ(PFF) does not discriminate filling geometries.
- B-11: ref 48 reports activity rising above 60% RH [C-004], not falling.
- C-02: the 1700 cm⁻¹ band follows protonated CB only. C-09: the CB-free control has the opposite sign to the effect, but is in unsupplied Fig. S17 and gives end values only. C-07: the quoted fit formulas give about 0.7 where Fig. 3d shows χ above 2; they appear to fit the LD fraction. C-08, C-10: kinetic and coverage explanations are untested.
- D-02: ±0.01 is the pH-meter error of one sample, not an uncertainty on a point of zero charge. D-08: Fig. 4f puts Na+ (≈1.06) below Li+ (≈1.15) for 7 nm, against the stated order.
- D-03: 4.8 (rutile single crystal, source not opened) against 3.96 is not a validation. D-05, D-07, D-11, D-12: mechanisms weaker than stated. D-10: NO3− and Cl− χ differ by 0.5-0.8, not similar.
- E-03: the priority claim is not established; water in nanoporous TiO2 had been studied by Raman [C-009] and NMR [C-007]. Narrow it.
- Editorial: Fig. S17 is cited as both control and setup; refs 28 and 61 are duplicates; Fig. 4b lacks the pH 10 trace that Fig. 4c plots.

## 6. References

Velasco et al. (ref 51) and Gao et al. (ref 35) support their use. Baumgartner (42), González Solveyra (50) and Tunesi (91) support in part. Li et al. (48) contradicts the humidity statement; ref 78, cited with it, could not be opened. Fitts (84) and Kevorkyants (76) could not be read.

## 7. Methods

Decomposition: one model applied consistently, but no uncertainties or intensity correction. Subtraction: central and untested. Controls: one, unavailable. Replication: not stated. pH and salt series: drop-cast and dried, with uncontrolled salt. Characterisation: adequate apart from the 3 nm area. No data or code statement.

## 8. What would settle the open questions

The first three would resolve the Critical findings.

1. Repeat the CB run on D2O-exchanged films, following the O-D band.
2. Publish raw, reference and subtracted spectra with the factor varied over its uncertainty.
3. Dark-with-CB and UV-without-TiO2 runs, with CB-free time series, and replicates per pore size.
4. Zeta potential of each film and χ at fine pH steps in liquid.
5. Independent water content during drying, and surface area of the 3 nm film.
6. Fit uncertainties and an intensity correction for χ.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-00: decomposition gives ordering parameter | established in part |
| B-01: chi calibrated against pore filling | established in part |
| B-02: chi rises nonlinearly | established |
| B-03: persistent surface layer | established (with cited work) |
| C-04: surface water re-adsorbs | not established |
| C-05: water becomes progressively ordered | not established |
| C-06: rate depends on pore size | not established |
| D-01: chi minimum near the PZC | established in part |
| D-09: water responds to ion identity | established in part |
| E-01: operando descriptor | established in part |
| E-02: factors that shape chi | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | pore sizes | 1 | Cannot Evaluate | Minor | Medium |
| A-02 | BET area of 7 nm film | 1 | Cannot Evaluate | Minor | Medium |
| A-03 | 3 nm surface area | 2 | Contradicted | Minor | Medium |
| A-04 | porosities | 1 | Cannot Evaluate | Minor | Medium |
| A-05 | band gap | 1 | Cannot Evaluate | Minor | Medium |
| A-06 | surface water persists at 30% RH | 1 | Supported | none | High |
| A-07 | higher absorption for 3 nm | 2 | Partially Supported | Minor | Medium |
| A-08 | narrower modes for 3 nm | 1 | Contradicted | Cosmetic | High |
| A-09 | crowding narrows ν3 | 2 | Unsupported | Minor | Medium |
| A-10 | SHG shows more, more ordered water | 2 | Unsupported | Minor | Medium |
| B-00 | decomposition gives ordering parameter | 2 | Partially Supported | Major | High |
| B-01 | chi calibrated against pore filling | 2 | Partially Supported | Major | Medium |
| B-02 | chi rises nonlinearly | 1 | Supported | none | Medium |
| B-03 | persistent surface layer | 1 | Supported | none | Medium |
| B-04 | LD fractions of dry films | 2 | Cannot Evaluate | Minor | Medium |
| B-05 | small pores less ordered | 2 | Partially Supported | Minor | Medium |
| B-06 | identical filled-pore spectra | 1 | Cannot Evaluate | Minor | Medium |
| B-07 | surface water four-coordinated | 2 | Unsupported | Minor | Medium |
| B-08 | bending mode redshift | 1 | Partially Supported | Minor | Medium |
| B-09 | 1560 cm-1 agreement | 2 | Unsupported | Minor | Medium |
| B-10 | broken radial symmetry | 2 | Unsupported | Minor | High |
| B-11 | loss of activity at high humidity | 2 | Contradicted | Minor | Medium |
| C-01 | CB contribution subtracted from water band | 2 | Unsupported | Critical | Medium |
| C-02 | 1700 band measures total CB | 2 | Partially Supported | Minor | Medium |
| C-03 | CB degrades photocatalytically | 2 | Partially Supported | Major | High |
| C-04 | surface water re-adsorbs | 2 | Unsupported | Critical | Medium |
| C-05 | water becomes progressively ordered | 2 | Unsupported | Critical | Medium |
| C-06 | rate depends on pore size | 2 | Unsupported | Critical | Medium |
| C-07 | linear fit equations | 1 | Contradicted | Minor | High |
| C-08 | faster reaction in 3 nm film | 2 | Unsupported | Minor | Medium |
| C-09 | no-CB control | 2 | Cannot Evaluate | Minor | Medium |
| C-10 | larger pores restructure more | 2 | Unsupported | Minor | Medium |
| D-01 | chi minimum near the PZC | 2 | Partially Supported | Major | Medium |
| D-02 | PZC value and uncertainty | 2 | Unsupported | Minor | High |
| D-03 | agreement with rutile PZC | 2 | Unsupported | Minor | Medium |
| D-04 | charge raises water amount | 2 | Contradicted | Major | High |
| D-05 | confinement improves PZC visibility | 2 | Unsupported | Minor | Medium |
| D-06 | cation amplitude order | 1 | Supported | none | Medium |
| D-07 | cation water uptake explanation | 2 | Unsupported | Minor | Medium |
| D-08 | cation chi order | 2 | Contradicted | Minor | High |
| D-09 | water responds to ion identity | 2 | Partially Supported | Major | Medium |
| D-10 | nitrate and chloride similar | 2 | Contradicted | Minor | High |
| D-11 | more anion adsorption in small pores | 2 | Partially Supported | Minor | Medium |
| D-12 | nitrate blueshift | 1 | Partially Supported | Minor | Medium |
| E-01 | operando descriptor | 2 | Partially Supported | Major | Medium |
| E-02 | factors that shape chi | 2 | Partially Supported | Major | Medium |
| E-03 | first molecular-level insight | 2 | Unsupported | Minor | Medium |
| E-04 | background: water in pores | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | F. Borghi, V. Vyas, A. Podestà, P. Milani, Nanoscale roughness and morphology affect the IsoElectric Point of titania surfaces (arXiv, 2012) | full_text | confirmed |
| C-002 | B. Athokpam, S. G. Ramesh, R. H. McKenzie, Effect of hydrogen bonding on infrared absorption intensity (arXiv, 2016) | full_text | confirmed |
| C-003 | S. Käser, M. Meuwly, Transfer learned potential energy surfaces: accurate anharmonic vibrational dynamics and dissociation energies for the formic acid monomer and dimer (arXiv, 2021) | full_text | confirmed |
| C-004 | R. Li et al., Water Capillary Condensation Effect on the Photocatalytic Activity of Porous TiO2 in Air, J. Phys. Chem. C 118, 17710 (2014) | abstract | confirmed |
| C-005 | E. González Solveyra et al., Structure, Dynamics, and Phase Behavior of Water in TiO2 Nanopores, J. Phys. Chem. C 117, 3330 (2013) | abstract | confirmed |
| C-006 | B. Baumgartner et al., Pore Size-Dependent Structure of Confined Water in Mesoporous Silica Films, Langmuir 35, 11986 (2019) | abstract | confirmed |
| C-007 | M. I. Velasco et al., Water Confined in Mesoporous TiO2 Aerosols, J. Phys. Chem. C 121, 7533 (2017) | abstract | confirmed |
| C-008 | S. Tunesi, M. A. Anderson, Surface effects in photochemistry, Langmuir 8, 487 (1992) | abstract | confirmed |
| C-009 | X. Gao et al., Vibrational features of confined water in nanoporous TiO2 by Raman spectra, Chin. Phys. B 25, 026801 (2016) | abstract | confirmed |
| C-011 | J. P. Fitts et al., Second-harmonic generation and theoretical studies of protonation at the water/α-TiO2 (110) interface, Chem. Phys. Lett. 411, 399 (2005) | metadata | unverified |
| C-012 | R. Kevorkyants et al., The origin of 1560 cm-1 band in experimental IR spectra of water adsorbed on TiO2 surface, Chem. Phys. Lett. 662, 97 (2016) | metadata | unverified |
| C-014 | S. Hosseinpour et al., Chemisorbed and Physisorbed Water at the TiO2/Water Interface, J. Phys. Chem. Lett. 8, 2195 (2017) | abstract | confirmed |
| C-015 | Z. Lin et al., Positive and Negative Impacts of Interfacial Hydrogen Bonds on Photocatalytic Hydrogen Evolution, J. Am. Chem. Soc. 146, 22276 (2024) | abstract | confirmed |
| C-016 | B. I. Stefanov et al., Gas-phase photocatalytic activity of sputter-deposited anatase TiO2 films: Effect of 〈001〉 preferential orientation, surface temperature and humidity, Journal of Catalysis 335, 187 (2016) | metadata | unverified |
| C-017 | S. Roke, G. Gonella, Nonlinear light scattering and spectroscopy of particles and droplets in liquids, Annu. Rev. Phys. Chem. 63, 353 (2012) | metadata | unverified |
| C-018 | M. Bischoff et al., Second harmonic scattering reveals ion-specific effects at the SiO2 and TiO2 nanoparticle/aqueous interface, J. Phys. Chem. C 125, 25261 (2021) | metadata | unverified |
| C-019 | Y. R. Shen, Surface properties probed by second-harmonic and sum-frequency generation, Nature 337, 519 (1989) | metadata | unverified |
| C-020 | K. Hayamizu et al., Dynamic ionic radius of alkali metal ions in aqueous solution: a pulsed-field gradient NMR study, RSC Advances 11, 20252 (2021) | metadata | unverified |
| C-021 | E. Rigo et al., Measurements of the size and correlations between ions using an electrolytic point contact, Nature Communications 10, 2382 (2019) | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary figures and tables were not available; claims resting on them are Cannot Evaluate or carry that caveat.
- Full texts of most cited works were not read; several repository hosts were blocked by the session network. Kevorkyants (76) and Fitts (84) were confirmed only as records.
- Values were read from the embedded figure images (192 ppi native); no raw data are available.
- The overlap of CB O-H with the water band is argued from a related acid, not from a CB spectrum.
- The x-axis labels of Fig. 3a,b are unevenly spaced against the ticks, so the peak position is good to about ±50 cm⁻¹ (the paper's own text places the growth around 3100 cm⁻¹).
