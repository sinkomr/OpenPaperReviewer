# Review of "Electronically driven ultrafast polarization in charge-ordered ferroelectric YbFe2O4"

| | |
|---|---|
| Paper | arXiv:2612.07065, version v1 (reviewed as v1; supplementary information inside the PDF) |
| Notices on the paper | none found (arXiv listing checked 2026-12-17: no correction, no published version, no ancillary files) |
| Review | standard; 2026-12-17 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0-dev |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial: 14 of 18 outside sources opened and confirmed or corrected in Phase 7, 4 unverified (C-003, C-015, C-017, C-018); the reference records of all 55 references were checked in Phase 1 |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper follows one charge-ordered YbFe2O4 film (about 100 nm on YSZ(111)) after 1.55 eV excitation with femtosecond x-ray diffraction at an XFEL, nanosecond x-ray diffraction at a synchrotron and time-resolved second-harmonic generation (SHG). It reports that the in-plane SHG and the charge-order superlattice intensity change within about 100 fs, that the c-axis lattice (the (0 0 9) peak position) responds over about 15 ps as a strain wave, that a 1.4 THz oscillation of the superlattice is an in-plane shear phonon launched by displacive excitation, and that the superlattice keeps decaying to about 1 ns by charge hopping between sheets. It concludes that the initial polarization response of this "electronic ferroelectric" is electronically driven and that the lattice cannot set the rate of charge-order melting. What holds: the fast (sub-picosecond) in-plane SHG and superlattice changes come before any resolvable c-axis lattice change, the lattice strain behaves like a thin-film acoustic transit, and a coherent 1.4 THz oscillation is present in the superlattice but not in the (0 0 9) position. What does not hold as stated: the interpretation of the superlattice as a pure valence-order measure, the exclusion of heating for the slow decay, the claim of an order-of-magnitude separation between lattice and charge order, and the specific mode, hopping and polarization-rotation pictures. The single most important reason is that the x-ray energies (10 and 15 keV) are far from the Fe K edge and no heating estimate is compared with the film's own static temperature dependence, so the data do not separate an electronic from a thermal or structural origin of the slower response.

**In plain language.** The authors hit a layered iron oxide with a very short laser pulse and watched how its electric polarization and its internal charge pattern changed, using x-rays and a laser technique. The earliest changes happen faster than the crystal can stretch, which is a real and useful result. Their further claims (which atomic motion causes the vibration they see, how the slow loss of charge order happens, and that the polarization rotates) are plausible pictures but were not tested, and simple heating of the film may explain part of the slow change.

## 2. What the paper establishes

- **Sample and setup (A-01, A-03, A-06, A-07, A-08, F-05).** The static film is a c-axis oriented charge-ordered YbFe2O4 film whose SHG pattern is consistent with the Cm symmetry of the bulk crystal [C-001]; the XFEL arrival-time monitoring gives a response of about 30 fs.
- **Fast response before the lattice (B-01, C-01, C-07).** In one film the in-plane d11 SHG falls by about 25-35% and the (1/3 1/3 14.5) intensity by about 9% within a few hundred femtoseconds, while the (0 0 9) peak does not shift by more than the 0.3e-3 inverse angstrom resolution for the first few picoseconds. This is the main result and it holds, with the narrower reading that the c-axis acoustic strain wave does not pace the first response.
- **Lattice response (B-02, B-03, B-05, B-06).** The (0 0 9) shift develops over about 15 ps with a size of about 0.05% in c (4.9e-4 recomputed) and its timescale is consistent with a thin-film strain wave crossing a 100 nm film (the transit time 17 ps against 15 ps); the synchrotron record reaches an extremum within about 200 ps and recovers over 100 ns.
- **Slow decay is real (E-01, E-02).** The superlattice intensity keeps decreasing after 15 ps, to about -0.65 at about 1 ns, and recovers to 100 ns.
- **Oscillation present and displacive model self-consistent (D-08).** The model free-energy expansion is internally consistent (the equilibrium shift follows from the stated coupling).
- **Context (F-06).** The earlier LuFe2O4 work [C-002] had itself asked for time-resolved crystallography to settle whether the dynamics are governed by charge order or lattice.
- **Methods done well.** Arrival-time monitoring at the XFEL with jitter reduced to about 7 fs; raw ROI intensities for the superlattice; three independent probes of related quantities; a linearity check for the fast amplitudes (Supp. Fig. 6); derived numbers (Δc/c, frequency, fluence scaling) reproduce; a complete supplement with the static characterization.

## 3. Main problems

### 3.1 Critical

None. No headline claim is Unsupported or Contradicted.

### 3.2 Major

**M1. Heating is not excluded for the slow decay and for the lattice (E-04, E-03, F-02, B-07).** The superlattice change of about -0.65 at 1 ns corresponds, on the film's own static curve (Supp. Fig. 2b: about 11.5e3 at 300 K and about 4e3 at 350 K), to a rise of about 50 K; an energy-balance estimate (Dulong-Petit heat capacity 3.4 J cm^-3 K^-1, absorbed fraction not stated) gives an upper bound of the same order or larger (about 77-98 K for 70-90% absorbed; about 110 K if all is absorbed). The c-axis expansion of 5.8e-4 fits an assumed thermal expansion of about 1e-5 per kelvin (an assumption, not a sourced value). Thin-film strain and heating are linked by ordinary thermoelastic reasoning (the reviewer's own; the abstract of [C-010] does not state it). The paper compares neither the transient nor the static dependence and shows linearity only for the fast amplitudes (the nanosecond response is about 7 times the linear extrapolation, -0.65 against -0.089). What would resolve it: absorbed fluence, a fluence series at 1 ns, and transient against static intensity versus temperature.

**M2. The superlattice is not shown to measure valence order alone, and SHG and XRD amplitudes disagree (C-04, F-01, D-09).** The photon energies of 10 and 15 keV are far from the Fe K edge (7.11 keV); in the charge-ordered manganite and nickelate cases studied at the Mn and Ni K edges the off-resonant intensity was governed by structural distortion and the separation of charge from structure required resonant diffraction [C-006, C-013] (other compounds; the reasoning transfers by analogy, it is not shown for YbFe2O4). The initial slope of the SHG change is about 3.8 times that of the XRD change, SHG saturates (Fig. 2c, Supp. Fig. 6 is for XRD) while XRD is linear, and the pump-induced optical changes at the SHG wavelengths were not measured (C-03). What would resolve it: diffraction at and below the Fe K edge, SHG at a second wavelength and pump-induced reflectivity.

**M3. The separation between the lattice and charge-order maxima is overstated (B-07).** The XFEL record has a Δq minimum at 15 ps of -1.1e-3 inverse angstrom and about -0.75e-3 at 50 ps; the synchrotron record is about -1.3e-3 at about 0.2 ns and -1.15e-3 at 1 ns, so the lattice has not recovered when the charge order is at its maximum; the separation is 2.5 to 5, not "more than an order of magnitude". What would resolve it: an overlapping XFEL and synchrotron measurement at the same fluence and geometry.

**M4. The mode assignment rests on analogy and untested alternatives (D-04, D-05, D-07, D-09).** The 1.4 THz (46.6 cm-1) value is compared with van der Waals shear modes in graphite and MoS2 (the numbers are right [C-008, C-007]), but those are rigid layers with weak coupling [C-012], while the Fe sheets are bonded inside one W-layer. A collective charge-density excitation at 0.85-1.15 THz in LuFe2O4 [C-005], a zone-folded acoustic phonon (v/(2c) = 1.17 THz) and a breathing-type motion are not excluded; the (0 0 9) channels that are used to exclude breathing have no structure-factor calculation (my order-of-magnitude estimate, under equal phase sensitivity, is a response of about 1.9%, below the 2.5% per-point error) and are sampled at about 1-2 ps spacing, too coarsely for a 0.716 ps period. The fitted phase of 26.6° is equal to a time offset of about 53 ± 9 fs, so it depends on the background model, with τbg, amplitude and t0 not reported; resonant excitation allows intermediate phases [C-009]. What would resolve it: Raman or infrared data or a calculation for the mode, a structure-factor calculation, finer sampling of (0 0 9) and a phase-versus-background test.

**M5. The charge-hopping, interlayer-randomization and polarization-rotation pictures are proposals (E-05, E-07, E-08).** The statement that the continued decay needs interlayer randomization is not derived, and the static bulk result [C-001] points the other way: SHG falls when the c-axis coherence is lost and changes little between 300 and 400 K. The polarization rotation has no c-axis measurement in this film; the bulk LuFe2O4 result [C-002] is suggestive only. What would resolve it: diffuse scattering or resonant diffraction, c-axis SHG on this film.

**M6. The summary sentences go beyond the data (F-01, F-02, F-03, F-04).** "Electronically driven" and "the lattice cannot rate-limit" depend on M1 to M3, on in-plane ionic motion not being probed at sub-100 fs, and on one film of one compound; the claim of circumventing a speed limit (F-03) rests on a partial in-plane SHG change, with no switching or control, and the paper's own introduction states that conventional ferroelectrics also lose polarization faster than the ions move.

## 4. Minor and cosmetic points

- The film thickness has no stated measurement method (A-04); the twin fraction is called "minority" (A-02).
- The transit velocity of 6.7 nm/ps is said to "agree well" with 5.88 nm/ps (13% difference) with no uncertainties, and the number comes from the Lu compound at abstract level only (B-04, [C-003]).
- The fluence-linearity result is shown at two delays only (C-05); the scans of Fig. 2b and Supp. Fig. 7a at the same nominal fluence differ by 20-25%.
- The word "collapse" describes a 9% change in the superlattice (C-02).
- The SHG trace has an unanalyzed structure in 0.3-2 ps (D-02).
- Excitation "at the charge-transfer energy" is supported only by a broad absorption near 1.5 eV (A-05).
- The three experiments are not shown to share a time zero or absorbed fluence (F-07).
- The template statement for other electronic ferroelectrics is prospective (F-04).

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

Nine references were read as deep-dives (files in `04_references/`).

- **Supports:** ref. 47 (Zeiger; the cosine dependence for A1 modes), ref. 22 (Yu; the LuFe2O4 SHG results, read in the arXiv preprint version), refs. 44 and 45 (the 43 and 32 cm-1 values are right).
- **Supports in part:** ref. 25 (Fujiwara; supports the Cm state, but SHG there falls when c-axis coherence is lost, which cuts against its use in E-07), ref. 46 (Liu; the 0.85-1.15 THz mode is a collective charge-density excitation, a rival origin), ref. 48 (Rettig; its charge/lattice separation needed resonant diffraction), ref. 43 (Pizzi; the model is of rigid layers with weak coupling).
- **Could not access:** ref. 42 (Lee; abstract only, which does not state the 5.88 nm/ps).
- Record checks: all 55 reference records match; ref. 37 has a published erratum, refs. 31 and 51 publisher corrections, and ref. 11 a published Comment; none of these was opened except the abstract of the Comment, and none bears on a verdict here.

## 7. Methods

Eight topics (`05_methods.md`). Sound: the static characterization of the film, the XFEL timing system, raw-intensity presentation, the derived-number arithmetic, and a complete supplement. Gaps: heating and absorbed fluence (the main gap); non-resonant probing; the fit background and time zero; the 1-2 ps sampling of the (0 0 9) channels; no error bars on the superlattice and SHG traces; one film and scans that differ by 20-25%; data only on request; the XFEL and synchrotron records that do not agree at 50 ps to 1 ns.

## 8. What would settle the open questions

The smallest set that would resolve the Major findings M1 to M3 comes first.

1. Absorbed fluence with the temperature rise, and the transient superlattice intensity compared with its static dependence on temperature, plus a fluence series at 1 ns (M1).
2. Time-resolved diffraction at and below the Fe K edge, and SHG at a second wavelength with the pump-induced reflectivity (M2).
3. An overlapping XFEL and synchrotron measurement at one fluence and geometry, with uncertainties (M3).
4. Raman, infrared or calculated phonon frequencies for the W-layer, structure-factor calculations for (0 0 9) and the superlattice, finer sampling of (0 0 9), and a phase-versus-background analysis (M4).
5. Diffuse scattering or resonant diffraction for the layer-randomization picture, and c-axis SHG on this film (M5).
6. A second film or compound, with error bars on every headline trace (M6, Topic 7).
7. Deposit of the traces and the fit parameters.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: the (0 0 9) shift develops over ~15 ps | established |
| B-03: the delayed expansion is a strain wave crossing the film | established |
| B-07: lattice maximum at ~15 ps, an order of magnitude before the charge-order maximum | established in part |
| C-01: superlattice and SHG change within ~100 fs | established |
| C-04: the SHG collapse is partial melting of the same charge order the superlattice tracks | established in part |
| D-05: the 1.4 THz oscillation is a phonon that follows, not drives, charge-order melting | established in part |
| E-04: the superlattice decay on ~1 ns is independent of the lattice | established in part |
| F-01: the initial polarization response is electronically driven, the lattice follows | established in part |
| F-02: the lattice cannot rate-limit charge-order melting | established in part |

## Citation verification

Partial. Phase 7 was done by a separate agent that had the phase files but not the reasoning behind them. Of the 18 outside sources (C-001 to C-018), 14 were opened and are confirmed (C-001, C-002, C-004, C-005, C-007, C-008, C-011, C-012, C-014, C-016) or corrected (C-006, C-009, C-010, C-013). Four remain unverified: C-003 (Lee et al., abstract only, which does not state the 5.88 nm/ps sound velocity; B-04 rests on it and is labelled Low confidence for that reason) and the three correction notices C-015, C-017 and C-018 (record only; no verdict depends on them). Corrections made in Phase 7 (details in `07_verification.md`): the Thomsen source (C-010) is no longer credited with the heat-strain link or with propagation through the film; the Rettig and Buzzi statements on off-resonant intensity now name their compounds; the Stevens statement is narrowed; a wrong DOI (ref. 42) and a wrong article address (ref. 25) in the reference files were fixed; one arithmetic slip in the heating estimate (77-116 K) was corrected to 77-98 K. No verdict or severity changed.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Cm symmetry of the film from SHG polarimetry | 1 | Supported | none | Medium |
| A-02 | single-domain growth | 1 | Partially Supported | Minor | High |
| A-03 | polar W-layer structure preserved in the film | 1 | Supported | none | Medium |
| A-04 | film thickness | 1 | Partially Supported | Minor | Medium |
| A-05 | excitation at the intersite charge-transfer energy | 2 | Partially Supported | Minor | Medium |
| A-06 | instrument response of about 30 fs at the XFEL | 1 | Supported | none | Medium |
| A-07 | charge order below ~400 K, 12.9 μC cm^-2, 16.5° tilt (imported) | 1 | Supported | none | High |
| A-08 | polar Cm ground state established for YbFe2O4 (imported) | 1 | Supported | none | High |
| B-01 | no resolvable (0 0 9) shift in the first few picoseconds | 2 | Supported | none | Medium |
| B-02 | the (0 0 9) shift develops over ~15 ps (headline) | 2 | Supported | none | Medium |
| B-03 | the delayed expansion is a strain wave crossing the film (headline) | 2 | Supported | none | Medium |
| B-04 | transit-time velocity agrees with the bulk LuFe2O4 sound velocity | 2 | Partially Supported | Minor | Low |
| B-05 | Δc/c ≈ +0.05% | 1 | Supported | none | High |
| B-06 | SR extremum within ~200 ps and slow recovery | 1 | Supported | none | High |
| B-07 | lattice maximum at ~15 ps, an order of magnitude before the charge-order maximum (headline) | 2 | Partially Supported | Major | Medium |
| C-01 | superlattice and SHG change immediately, within ~100 fs (headline) | 2 | Supported | none | Medium |
| C-02 | "collapse" (extent of the fast changes) | 2 | Partially Supported | Minor | High |
| C-03 | SHG directly probes the in-plane polarization | 2 | Partially Supported | Minor | Medium |
| C-04 | SHG collapse is partial melting of the same charge order η the superlattice tracks (headline) | 2 | Partially Supported | Major | Medium |
| C-05 | X-ray responses scale linearly with fluence with unchanged dynamics | 2 | Partially Supported | Minor | High |
| C-06 | SHG saturation above ~3 mJ cm^-2 | 1 | Supported | none | Medium |
| C-07 | SHG plateau after the initial drop | 1 | Supported | none | High |
| D-01 | fitted period, decay time and phase | 2 | Partially Supported | Minor | Medium |
| D-02 | FFT shows a single well-defined frequency | 1 | Partially Supported | Minor | Medium |
| D-03 | acoustic deformations cannot account for 1.4 THz | 2 | Partially Supported | Minor | Medium |
| D-04 | in-plane anti-phase shear of the Fe sheets, by analogy with van der Waals shear modes | 3 | Unsupported | Major | Medium |
| D-05 | the 1.4 THz oscillation is consistent with a phonon that follows, not drives, charge-order melting (headline) | 3 | Partially Supported | Major | Medium |
| D-06 | no oscillation in the (0 0 9) reflection | 2 | Partially Supported | Minor | High |
| D-07 | (0 0 9) excludes breathing and identifies in-plane shear | 3 | Unsupported | Major | Medium |
| D-08 | displacive excitation model | 2 | Supported | none | Medium |
| D-09 | the oscillation is uIS alone, with no η oscillation | 3 | Partially Supported | Major | Medium |
| D-10 | phase close to the cosine limit supports the displacive assignment | 2 | Partially Supported | Minor | Medium |
| E-01 | superlattice keeps decaying over tens of ps, unlike the lattice | 2 | Supported | none | High |
| E-02 | maximum suppression at ~1 ns, recovery to 100 ns | 2 | Supported | none | Medium |
| E-03 | different timescales, not correlated | 2 | Partially Supported | Major | Medium |
| E-04 | superlattice decay on ~1 ns independent of the lattice (headline) | 3 | Partially Supported | Major | Medium |
| E-05 | charge hopping between the sheets | 3 | Unsupported | Major | Medium |
| E-06 | randomization of which sheet is Fe3+-rich, with local valence contrast retained | 3 | Unsupported | Minor | Medium |
| E-07 | the continued decay needs a degree of freedom to which in-plane SHG is insensitive, namely layer-to-layer randomization | 2 | Unsupported | Major | Medium |
| E-08 | polarization rotates toward c at unchanged magnitude, then decreases | 3 | Unsupported | Major | Medium |
| F-01 | the initial polarization response is electronically driven, lattice dynamics follow (headline) | 3 | Partially Supported | Major | Medium |
| F-02 | the lattice cannot rate-limit charge-order melting (headline) | 3 | Partially Supported | Major | Medium |
| F-03 | an electronic ferroelectric can circumvent the speed limit of displacive ferroelectrics | 3 | Partially Supported | Major | Medium |
| F-04 | template for the broader family | 2 | Partially Supported | Minor | Medium |
| F-05 | YbFe2O4 films as a model system | 1 | Supported | none | Medium |
| F-06 | whether the dynamics are governed by charge order or lattice was an open question | 1 | Supported | none | Medium |
| F-07 | same photoexcited state, single time frame | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

Citation ids are those used in the claim blocks and reference files; the machine-readable table is `citations.json`.

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Fujiwara et al., Sci. Rep. 11, 4277 (2021) (ref. 25) | full text | confirmed |
| C-002 | Yu et al., arXiv:2405.06243 (preprint of ref. 22, PRMaterials 8, 064402) | full text | confirmed |
| C-003 | Lee et al., Appl. Phys. Lett. 107, 042906 (2015) (ref. 42) | abstract | unverified (abstract does not state the velocity) |
| C-004 | Zeiger et al., Phys. Rev. B 45, 768 (1992) (ref. 47) | abstract | confirmed |
| C-005 | Liu et al., Phys. Status Solidi RRL 11, 1700177 (2017) (ref. 46) | abstract | confirmed |
| C-006 | Rettig et al., arXiv:1808.00697 (preprint of ref. 48, Phys. Rev. B 99, 134302) | full text | corrected (statement now names its compound) |
| C-007 | Zhao et al., arXiv:1305.6990 (preprint of ref. 45) | full text | confirmed |
| C-008 | Tan et al., arXiv:1106.1146 (preprint of ref. 44) | full text | confirmed |
| C-009 | Stevens, Kuhl and Merlin, Phys. Rev. B 65, 144304 (2002) | abstract | corrected (statement narrowed to the abstract) |
| C-010 | Thomsen et al., Phys. Rev. B 34, 4129 (1986) | abstract | corrected (heat-strain link is the reviewer's own reasoning) |
| C-011 | Denev et al., J. Am. Ceram. Soc. 94, 2699 (2011) | abstract | confirmed |
| C-012 | Pizzi et al., arXiv:2011.14681 (preprint of ref. 43, ACS Nano 15, 12509) | full text | confirmed |
| C-013 | Buzzi et al., arXiv:1805.02376 (preprint of ref. 31) | full text | corrected (statement now names its compound) |
| C-014 | Kikkawa et al., arXiv:2607.09425 (ref. 29) | full text | confirmed |
| C-015 | Erratum to ref. 37 (J. Phys. Soc. Jpn. 94, 118001) | metadata only | unverified (record exists; content not opened) |
| C-016 | Durbin, Comment on ref. 11, Phys. Rev. B 97, 226101 | abstract | confirmed |
| C-017 | Publisher correction to ref. 31 | metadata only | unverified (record exists; content not opened) |
| C-018 | Publisher correction to ref. 51 | metadata only | unverified (record exists; content not opened) |

## Appendix C: Limits of this review

- Ref. 42 (Lee) was read at abstract level only; the 5.88 nm/ps sound velocity was not confirmed (B-04).
- Refs. 47, 46, 43 (journal versions), and the sources C-004, C-005, C-009, C-010, C-011 and C-016 were read at abstract level or in the arXiv preprint version, not in the publisher versions; the erratum to ref. 37 and the corrections to refs. 31 and 51 were not opened (publisher site not reachable).
- Ref. 8 (the speed-limit literature) was not opened; F-03 relies on the paper's own statement of it.
- No raw data or code were available; the review used values read from the figures, with the reading uncertainty of about 5% of the plotted range.
- My heating, structure-factor and sensitivity estimates (M1, M4) are reviewer calculations from numbers in the paper (for example the film's static intensity at 300 and 350 K, a Dulong-Petit heat capacity, and an assumed thermal expansion of 1e-5 per kelvin) and carry those assumptions.
- The registry is of 47 claims; the review is of this version (v1) only.
- Phase 7 was done by a separate agent; see `07_verification.md`. Ref. 42 (C-003), and the three correction notices (C-015, C-017, C-018) stay unverified.
