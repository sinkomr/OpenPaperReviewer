# Review of "Electronically driven ultrafast polarization in charge-ordered ferroelectric YbFe2O4"

| | |
|---|---|
| Paper | arXiv:2612.07065, version v1 (R. Fukaya et al.) |
| Notices on the paper | none found (arXiv landing page and API checked 2026-12-17: one version, no withdrawal or correction) |
| Review | standard; 2026-12-17 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0-dev (commit 3f77e34, unmodified) |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper combines femtosecond and synchrotron time-resolved X-ray diffraction with time-resolved second-harmonic generation (SHG) on one 100 nm YbFe2O4 film pumped at 1.55 eV, and concludes that the initial polarization response of this electronic ferroelectric is electronic, with the lattice following on slower, hierarchical timescales. The measurements themselves are mostly sound as reported: the c-axis lattice response peaks near 15 ps and is of the size and timing expected for an acoustic strain wave, the superlattice and SHG signals fall faster than that, a near-1.4 THz oscillation appears in the superlattice intensity, and the superlattice keeps falling to about 1 ns. What does not hold is the step from these observations to the stated mechanisms and to the general conclusion. The single most important reason is that each interpretation (electronic polarization response, shear-mode assignment, "follows, not drives", charge hopping) rests on one in-plane SHG trace and one non-resonant superlattice reflection, with no control that separates the charge from the displacement contribution, no linear-optics control for the SHG, no heating estimate for the nanosecond decay, and one film. No claim is judged Critical: each headline claim has a narrower form that the data support (Major).

**In plain language.** The authors flashed a thin iron-oxide film with a laser and watched, with X-rays and with a nonlinear optical signal, how the electrical polarization and the atomic positions changed. The polarization-related signals begin to change within a fraction of a picosecond, before the film's atoms have had time to expand, which is a real and useful observation. The claims about what physical process causes each change, and that this is how electronic ferroelectrics work in general, go well beyond what one film and these two probes can show. A simple heating estimate, which the paper does not make, is enough to produce a change of the observed size at the longest times.

## 2. What the paper establishes

- **The lattice response is slow and acoustic in character.** B-01, B-02, B-03 and B-05 (headline) are Supported: no (0 0 9) shift at early times, a c-axis expansion of about 0.05% (B-07) maximal near 15 to 16 ps, consistent with a strain wave crossing the film. The agreement with the literature sound velocity (B-04) holds only to about 6 to 13% and the velocity could not be verified (Topic 1).
- **Early superlattice and SHG responses precede the strain wave.** C-05, C-06 and D-01 to D-02 are Supported: the superlattice falls over 3 to 50 ps while the lattice is flat early, the SHG settles to a plateau near -0.25 at 1 ps, the lattice peaks near 0.2 ns and the superlattice falls to about -0.6 at about 1 ns. C-01 (headline) is Partially Supported because the fast drop is partial (about 10% of the superlattice intensity) and the SHG drop saturates.
- **A 1.4 THz oscillation exists and is not acoustic.** E-01 and E-03 are Supported: a damped oscillation near 1.4 THz is fitted with quoted parameters that recompute, and acoustic film modes lie near 30 GHz.
- **Bookkeeping and precedent are accurate.** The Cm and bulk charge-order references (A-04, A-05), the displacive-excitation expression (E-07), the manganite precedent (E-11, ref. 48) and the LuFe2O4 SHG precedent (C-07, C-08, ref. 22) are used as described in the sources I could read. The instrument response (A-08) is consistent with its stated components.
- **Methods done well.** The static characterization is more complete than is usual for a pump-probe paper: SHG polarimetry on the film, a static temperature dependence of the superlattice (SI Fig. 2b), and the secondary phases and twin fraction are disclosed in the SI. The XFEL timing jitter is corrected and combined into an instrument response, and the linearity of the X-ray responses with fluence is tested over 0.5 to 5.1 mJ cm-2. The paper states its limits at several places (for example, that the superlattice intensity alone cannot decide between disordered and homogeneous Fe2.5+ at 1 ns, D-09).

## 3. Main problems

### 3.1 Critical

None. Every headline claim has a narrower form that the evidence supports, so none is rated Critical.

### 3.2 Major

**F-03 and G-01 (headline conclusion and the "speed limit" statement).** The paper says its results "establish" that the initial polarization response in an electronic ferroelectric is electronic, and that an electronic ferroelectric "can circumvent the fundamental speed limit". What holds is narrower: in one film the in-plane SHG and superlattice begin to fall within about 0.1 to 0.25 ps, before the 15 ps strain wave. What does not: only the in-plane d11 SHG intensity was measured, and no linear optical control exists for it (C-02, Topic 2); the c-axis polarization is inferred, not measured (F-02); no switching was attempted (G-01); the paper's own reference (ref. 8, BaTiO3 [C-012]) reports the same early electronic polarization response in a conventional ferroelectric, which removes the contrast the conclusion needs; and the whole conclusion rests on one film. Would resolve it: ac-plane SHG, transient reflectivity at the probe and SH wavelengths, resonant diffraction to separate charge from displacement, a conventional-ferroelectric control under the same method, and a second film.

**D-05, D-06, D-07, D-08 (the nanosecond decay and "charge hopping").** The superlattice intensity falling to -0.6 at 1 ns is a measurement; the attribution to hopping between sheets, and the statement that the lattice "cannot rate-limit" it, are not tested. From the static temperature curve in SI Fig. 2b a drop of -0.6 corresponds to about 41 K and -0.27 to about 18 K; with an assumed heat capacity (3.4 × 10^6 J m-3 K-1), 41 K in 100 nm needs about 1.4 mJ cm-2, about 38% of the 3.7 mJ cm-2 delivered (my estimate, Topic 4). That shows heating at this scale is not excluded, not that it is the cause; the paper estimates neither absorbed energy nor temperature rise. The lattice also keeps growing from -0.75 × 10^-3 Å-1 at 50 ps (XFEL) to -1.3 × 10^-3 Å-1 at 0.2 ns (SR), so it is still near 88% of its maximum when the superlattice is at its minimum, which weakens "not correlated" (D-03, D-04). Would resolve it: absorbed fluence and a temperature-jump calculation, a base-temperature dependence of the 1 ns decay, and an overlay of the XFEL and SR data.

**E-04, E-05, E-08, E-09, E-10 (mode assignment and "follows, not drives").** The 1.4 THz oscillation is assigned to an interlayer shear of the Fe sheets on the strength of a frequency near the shear modes of graphite and MoS2 (46.6 cm-1 against 43 and 32 cm-1; refs. 44, 45, C-008, abstract level), layered van der Waals materials with different bonding. No calculation, Raman or THz spectrum, or symmetry argument is given, and a collective charge-density-wave mode at 0.85 to 1.15 THz is reported in bulk LuFe2O4 (ref. 46 [C-006]), which is an alternative that the paper cites but does not discuss against its assignment. The (0 0 9) null used to exclude breathing motion is shown only at about 2 ps sampling (SI Fig. 4), too coarse for a 0.72 ps period. The statement that η does not oscillate rests on the SHG, which was not analysed for the oscillation although it shows a dip at about 0.25 ps and a rebound of about 0.1 at the same delays as the superlattice minimum and maximum (Fig. 2c). The near-cosine phase (26.6 ± 4.6 degrees, equal to about 53 fs) is comparable to the 32 fs response, its time zero is not stated, and in Fig. 3a the positive first lobe exists only in the residual because the fitted background steps down faster than the data; τbg is never reported. In the manganite precedent (ref. 48 [C-003]) the lattice and charge parts were separated by resonant diffraction, which this paper lacks. Would resolve it: the SHG analysed with the same fit, the background model and its time constants, a fine-step (0 0 9) trace, resonant Fe K-edge diffraction, and a lattice-dynamics calculation or Raman/THz data for the mode.

**C-01, C-02, C-03, C-09 (the SHG and superlattice "collapse" and their equivalence).** The two signals fall in different amounts (superlattice about -0.1 in the first step against SHG about -0.35), saturate differently (SHG flat above about 3 mJ cm-2, superlattice linear to 5.1 mJ cm-2), and are taken at 3.2 and 3.7 mJ cm-2 in different setups. Treating them as two readouts of the same η (C-03) is therefore asserted. The bulk SHG is tied by ref. 25 [C-002] to the c-axis correlation length, in tension with the paper's statement that c-axis randomization is invisible to in-plane SHG (F-04, D-08). Would resolve it: a model or measurement of how d11 SHG responds to the sheet displacement and to η, and the two observables at one fluence.

**F-01, F-02, F-04 (polarization direction and electronic origin).** The claim that the asymmetry between an oscillating superlattice and a non-oscillating SHG shows an electronic origin (F-01), that the polarization rotates toward c with unchanged magnitude (F-02), and that SHG is insensitive to the shear (F-04) are inferences without measurement of the c-axis component or a calculation. Would resolve it: ac-plane SHG as in ref. 22 [C-001] and a structure-factor and SHG calculation for the sheet displacement.

## 4. Minor and cosmetic points

- A-01, A-02, A-03, A-06, A-07: Cm symmetry fit statistics are modest (R2 0.77 to 0.82, d26 a third lower than bulk); the film is described as free of twin domains in the main text but a minority twin fraction and Fe3O4 and YbFeO3 secondary phases are in the SI; the thickness has no method or uncertainty (rated Unsupported, Minor, because the assertion is plausible and only the transit-time comparison depends on it); the pump energy is matched to the LuFe2O4 d-d band by analogy with no film spectrum; the film is on the steep part of the temperature curve of the superlattice at room temperature.
- B-04, C-04, E-02, E-06: the transit-time agreement is not quantified; linearity is shown for amplitudes only; the FFT width (Lorentzian 0.77 THz; window resolution about 0.29 THz) is comparable to the frequency, so "single, well-defined frequency" overstates what the transform shows; the LuFe2O4 mode is 0.85 THz at room temperature, 40% below 1.4 THz.
- D-09, G-02: a preference for a disordered arrangement at 1 ns is stated although the paper says the data cannot decide; "model system" rests on one film.
- Internal consistency points: Q-14 of Phase 0 (the Introduction says the response is "within our ~100-fs instrument response", Methods give 30 fs for the XFEL and 100 fs for the SHG); 15 ps in the text against 16 ps in the SI; Fig. 2b against SI Fig. 7a at the same nominal fluence (minimum -0.10 against -0.08, readings from the plots).
- Missing item that a reader would expect: Itoh et al. (J. Lumin. 133, 149, 2013 [C-015], metadata only) is an earlier ultrafast study of charge-order melting in LuFe2O4 that is cited in ref. 22 but not here; what it reports is unverified.
- Data are available only "upon reasonable request" from the corresponding authors.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Twelve references were read, three in full text and nine at abstract level (`04_references/`).

- **Support their use:** ref. 22 (Yu 2024, full text: in-plane SHG falls, c-axis SHG rises about 3% after 0.2 ps in LuFe2O4); ref. 48 (Rettig 2019, full text: lattice mode launched by charge-order suppression, separated by resonant diffraction); ref. 47 (Zeiger 1992: cosine dependence in DECP); ref. 44 (graphite shear mode about 43 cm-1); ref. 8 (BaTiO3 decoupling, which supports the paper's wording but also limits its uniqueness argument); ref. 51 (V2O3 strain-wave-paced transition); ref. 35 (twin-free growth, abstract).
- **Support in part:** ref. 25 (Fujiwara 2021, full text: Cm state and SHG tracking the c-axis correlation length; the use for in-plane η is a stretch); ref. 46 (the range is correct but it is a collective mode at 0.85 THz at room temperature).
- **Could not be verified at abstract level:** ref. 42 (the 5.88 nm/ps velocity), ref. 43 (the 100 cm-1 boundary), ref. 45 (the 32 cm-1 value). No reference was found to contradict the paper's use.
- All 55 references match a record by first author, year and title. Corrections exist for refs. 31 and 51, an erratum for ref. 37 (content not opened) and a published Comment on ref. 11; nothing was found that retracts a cited result.

## 7. Methods

Eight topics (`05_methods.md`). Sound or mostly sound: the static film characterization and the fluence-linearity test of the X-ray responses; the numbers recompute. Gaps: time zero, thickness and absorbed fluence are not stated (Topic 1); no linear-optics control for the SHG, and the SHG trace was not analysed for the oscillation (Topic 2); the background model, its time constant and the fit window of the oscillation analysis are not reported, and the (0 0 9) null is undersampled (Topic 3); no heating estimate (Topic 4); one film with disclosed secondary phases (Topic 5); the XFEL and SR lattice amplitudes differ by about 1.7 in the overlap and the fluence-independence of the dynamics is shown only to 3 ps (Topic 6); no error bars on the main traces and no replicate film (Topic 7); data on request only (Topic 8). Of the 28 checklist items, 3 comply, 3 give not enough detail to tell, and 22 depart.

## 8. What would settle the open questions

Most decisive first. The smallest set that would test the headline conclusions is items 1 to 3. (No Critical finding exists; these address the Major findings.)

1. A heating estimate (absorbed fluence from measured optical constants, temperature jump against SI Fig. 2b) and a base-temperature dependence of the 1 ns decay.
2. Resonant Fe K-edge diffraction, or equivalent, separating charge and displacement contributions in the superlattice reflection.
3. Transient reflectivity at 1300 nm and 650 nm and ac-plane SHG on this film, with the SHG trace analysed with the same oscillation fit.
4. The background model, time constant, fit-window dependence, time zero and the FFT window for the oscillation, and a fine-step (0 0 9) trace.
5. A lattice-dynamics calculation, or Raman or THz data, fixing the character and frequency of the mode.
6. Thickness with uncertainty and the pump penetration depth.
7. A second film and a conventional-ferroelectric control measured with the same method, and an overlay of XFEL and SR data in the shared delay range.
8. A data deposit including the fit parameters.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: superlattice and SHG collapse within about 100 fs | established in part |
| B-05: lattice distortion is an acoustic strain wave over about 15 ps | established |
| E-10: 1.4 THz oscillation is a phonon mode that follows, not drives, charge-order melting | established in part |
| D-05: superlattice intensity continues to independently decay over about 1 ns | established in part |
| F-03: the initial polarization response is driven by electronic processes | established in part |

G-01 (the "speed limit" sentence) is not flagged as headline in the registry because the abstract's operative conclusion is F-03, on which it depends; it is rated Unsupported, Major, which is also the severity it would take as a headline claim with a narrower form standing (the early response, F-03).

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | SHG polarimetry confirms Cm symmetry of the film | 1 | Partially Supported | Minor | Medium |
| A-02 | growth process yields single-domain film | 1 | Partially Supported | Minor | Medium |
| A-03 | film thickness about 100 nm | 1 | Unsupported | Minor | Medium |
| A-04 | bulk charge order below about 400 K, polarization value | 1 | Supported | none | High |
| A-05 | polar Cm state from SHG and neutron diffraction | 1 | Supported | none | Medium |
| A-06 | 1.55 eV pump at the Fe2+ to Fe3+ transfer band | 2 | Partially Supported | Minor | Medium |
| A-07 | film is charge ordered at room temperature | 1 | Partially Supported | Minor | High |
| A-08 | instrument response limited by 30 fs pump pulse | 1 | Supported | none | Medium |
| B-01 | no early (0 0 9) shift | 1 | Supported | none | High |
| B-02 | (0 0 9) shift maximum near 15 ps | 1 | Supported | none | High |
| B-03 | delayed rise consistent with an acoustic strain wave | 1 | Supported | none | Medium |
| B-04 | transit-time velocity agrees with literature sound velocity | 1 | Partially Supported | Minor | Medium |
| B-05 | lattice response is an acoustic strain wave over about 15 ps | 1 | Supported | none | Medium |
| B-06 | no oscillation, intensity or width change in (0 0 9) | 2 | Partially Supported | Major | Medium |
| B-07 | c-axis elongation of 0.05% | 1 | Supported | none | High |
| C-01 | superlattice and SHG collapse within about 100 fs | 2 | Partially Supported | Major | Medium |
| C-02 | SHG directly probes the in-plane polarization | 2 | Partially Supported | Major | Medium |
| C-03 | SHG and superlattice reflect the same in-plane charge order | 2 | Unsupported | Major | Medium |
| C-04 | responses scale linearly with fluence | 1 | Partially Supported | Minor | High |
| C-05 | superlattice keeps decaying while lattice is flat early | 1 | Supported | none | High |
| C-06 | SHG plateau after 1 ps | 1 | Supported | none | Medium |
| C-07 | bulk LuFe2O4 SHG suppression persists | 1 | Supported | none | Medium |
| C-08 | bulk LuFe2O4 time-resolved SHG precedent | 1 | Supported | none | Medium |
| C-09 | charge order, lattice and polarization tracked in one time frame | 2 | Partially Supported | Major | Medium |
| D-01 | synchrotron Δq extremum near 0.2 ns | 1 | Supported | none | High |
| D-02 | superlattice suppression maximum near 1 ns | 1 | Supported | none | High |
| D-03 | charge-order and lattice responses are not correlated | 2 | Partially Supported | Major | Medium |
| D-04 | lattice maximum at 15 ps, charge order at 1 ns | 2 | Partially Supported | Major | Medium |
| D-05 | superlattice continues to independently decay over about 1 ns | 2 | Partially Supported | Major | Medium |
| D-06 | lattice cannot rate-limit charge-order melting | 2 | Partially Supported | Major | Medium |
| D-07 | charge hopping between the Fe sheets | 2 | Unsupported | Major | Medium |
| D-08 | decay must involve a degree of freedom invisible to in-plane SHG | 2 | Unsupported | Major | Medium |
| D-09 | disordered rather than homogeneous Fe2.5+ at 1 ns | 2 | Unsupported | Minor | Medium |
| E-01 | fit parameters of the oscillation | 1 | Supported | none | Medium |
| E-02 | single well-defined frequency | 1 | Partially Supported | Minor | Medium |
| E-03 | acoustic deformations cannot give 1.4 THz | 1 | Supported | none | High |
| E-04 | assignment to an interlayer-shear-like mode | 2 | Unsupported | Major | Medium |
| E-05 | breathing excluded, in-plane shear identified | 2 | Partially Supported | Major | Medium |
| E-06 | THz collective mode in LuFe2O4 at similar frequency | 1 | Partially Supported | Minor | Medium |
| E-07 | displacive-excitation expression | 1 | Supported | none | Medium |
| E-08 | only uIS oscillates, not η | 2 | Unsupported | Major | Medium |
| E-09 | near-cosine phase supports displacive excitation | 2 | Partially Supported | Major | Medium |
| E-10 | mode follows, not drives, charge-order melting | 2 | Partially Supported | Major | Medium |
| E-11 | manganite precedent for a launched lattice mode | 1 | Supported | none | Medium |
| F-01 | asymmetry shows an electronic, not ionic, response | 2 | Unsupported | Major | Medium |
| F-02 | polarization rotates toward c, magnitude unchanged | 2 | Unsupported | Major | Medium |
| F-03 | initial polarization response is electronically driven | 3 | Partially Supported | Major | Medium |
| F-04 | SHG insensitive to uIS | 2 | Unsupported | Major | Medium |
| G-01 | circumvents the fundamental speed limit | 3 | Unsupported | Major | Medium |
| G-02 | YbFe2O4 films as a model system | 2 | Unsupported | Minor | Medium |
| G-03 | relation of polarization to lattice dynamics remains unclear | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Yu et al., Phys. Rev. Mater. 8, 064402 (2024), ref. 22 | full text | confirmed |
| C-002 | Fujiwara et al., Sci. Rep. 11, 4277 (2021), ref. 25 | full text | confirmed |
| C-003 | Rettig et al., Phys. Rev. B 99, 134302 (2019), ref. 48 | full text | confirmed |
| C-004 | Lee et al., Appl. Phys. Lett. 107, 042906 (2015), ref. 42 | abstract | confirmed (the velocity value is not in the abstract) |
| C-005 | Zeiger et al., Phys. Rev. B 45, 768 (1992), ref. 47 | abstract | confirmed |
| C-006 | Liu et al., Phys. Status Solidi RRL 11, 1700177 (2017), ref. 46 | abstract | confirmed |
| C-007 | Pizzi et al., ACS Nano 15 (2021), ref. 43 | abstract | confirmed (the 100 cm-1 boundary is not in the abstract) |
| C-008 | Tan et al., Nat. Mater. 11, 294 (2012), ref. 44 | abstract | confirmed |
| C-009 | Zhao et al., Nano Lett. 13, 1007 (2013), ref. 45 | abstract | confirmed (the 32 cm-1 value is not in the abstract) |
| C-010 | Amano et al., Nat. Phys. (2024), ref. 51 | abstract | confirmed |
| C-011 | Sakagami et al., CrystEngComm 23, 6163 (2021), ref. 35 | abstract | confirmed |
| C-012 | Hoang et al., Nat. Commun. 16, 7966 (2025), ref. 8 | abstract | confirmed |
| C-013 | Thomsen et al., Phys. Rev. B 34, 4129 (1986) | abstract | confirmed (benchmark for P-26) |
| C-014 | Fiebig et al., J. Opt. Soc. Am. B 22, 96 (2005) | abstract | confirmed (benchmark for P-27) |
| C-015 | Itoh et al., J. Lumin. 133, 149 (2013) | metadata | unverified |
| C-016 | Erratum to ref. 37 (Wang 2025), doi:10.7566/jpsj.94.118001 | metadata | unverified |
| C-017 | Durbin, Comment on ref. 11, Phys. Rev. B 97, 226101 (2018) | abstract | confirmed |
| C-018 | Kikkawa et al., arXiv:2607.09425 (ref. 29) | abstract | confirmed |
| C-019 | Publisher Correction to ref. 51, doi:10.1038/s41567-024-02699-3 | metadata | unverified |
| C-020 | Publisher Correction to ref. 31, doi:10.1038/s41578-018-0028-5 | metadata | unverified |

Statements resting on unverified sources: the existence of an earlier ultrafast LuFe2O4 charge-order study (C-015), its content not opened; the existence of corrections to refs. 31, 37 and 51 (C-016, C-019, C-020), their content not opened. No verdict rests on them.

## Appendix C: Limits of this review

- The paper's Supplementary Information was available and was read in full; no raw data were available. Figure values are my readings of rendered plots and carry reading uncertainty.
- Nine of the twelve deep-dive references (and C-013, C-014, C-017, C-018) were read at abstract level only; the 5.88 nm/ps velocity (ref. 42), the 100 cm-1 boundary (ref. 43) and the 32 cm-1 value (ref. 45) were not seen. The erratum to ref. 37, the correction notices and the Itoh paper were not opened (proxy refusals or metadata only); some publisher pages could not be reached.
- The thermal estimate in Topic 4 and the findings that depend on it use an assumed heat capacity (7 atoms per formula unit at 3R) and no measured absorption; it shows that a thermal account is not excluded, not that it is correct.
- No resonant diffraction, spectroscopic or lattice-dynamics data on YbFe2O4 were available to the review, so the mode assignment was assessed for its evidence, not tested.
- The review was done by a single agent in one context with no sub-agent: Phase 7 was not done in a fresh context.
