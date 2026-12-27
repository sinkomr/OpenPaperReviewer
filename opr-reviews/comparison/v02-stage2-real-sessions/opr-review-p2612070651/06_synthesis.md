# Review of "Electronically driven ultrafast polarization in charge-ordered ferroelectric YbFe2O4"

| | |
|---|---|
| Paper | arXiv:2612.07065, v1 (submitted 4 Dec 2026), main text and Supplementary Information in one PDF |
| Notices on the paper | none found (arXiv listing opened in this run: no journal reference, no correction, no retraction) |
| Review | standard; 2026-12-16 to 2026-12-17 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0-dev (commit 90b5089), unmodified |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.351 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

`citations.json` records 27 outside sources: 19 confirmed (opened in full text or as an abstract and supporting what the review says), 2 corrected (refs. 22 and 8, which the first pass had partly misdescribed; see `07_verification.md`), 1 removed (a standard the review named but did not open and no longer cites) and 5 unverified, which were not opened beyond their bibliographic records (ref. 37 and its erratum, ref. 42, and the named benchmarks Merlin 1997 and Dhar et al. 1994 = ref. 49); see Appendices B and C. Several confirmations rest on abstracts only (Appendix B gives the access level of each). No Contradicted verdict and no Critical severity rests on an outside source.

## 1. Summary

The paper reports pump-probe X-ray diffraction (XFEL and synchrotron) and second-harmonic generation on a ~100-nm YbFe2O4 film excited at 1.55 eV, and concludes that the initial polarization response of an "electronic ferroelectric" is electronic and that the lattice follows on slower, hierarchical timescales. What holds: within ≈ 0.3 ps the superlattice intensity falls by about 9% and the in-plane SHG intensity by a quarter to a third, while the film-averaged c-axis lattice constant changes only after ≈ 3 ps and peaks at ≈ 16 ps, as a surface-launched strain wave crossing the film would; a damped ≈ 1.4-THz modulation of the superlattice intensity is reproducible across fluences; the superlattice then decays further over ≈ 0.4-1 ns. What does not hold as written: the SHG intensity is a proxy for, not a measurement of, polarization, and it is not shown to track the same order parameter as the superlattice (different size and fluence dependence, no linear-optics control); the "lattice" tracked is the film-averaged acoustic strain, which cannot be faster than the sound transit and is not the ionic motion that defines polarization in a displacive ferroelectric; the slow decay is not separated from heating (my estimate: the paper's own static temperature curve matches its size to a +41-46 K rise, and a single-pass absorption estimate for a 100-nm film gives +21-42 K), and at the same nominal fluence the XFEL and synchrotron lattice traces disagree between 50 ps and 1 ns, which undermines "the lattice begins to relax within ~15 ps"; the in-plane-shear assignment of the 1.4-THz mode and the claim that the charge order itself does not oscillate rest on a frequency analogy and on the SHG proxy; and the claimed circumvention of the speed limit of conventional ferroelectrics has no switching, rotation or displacive reference behind it. The single most important reason is that the headline conclusion treats a prompt, partial, proxy-measured electronic response, compared with the acoustic strain only, as establishing a general property of electronic ferroelectrics.

**In plain language.** The authors flash a thin film with a very short laser pulse and watch two things: how an electron pattern in the crystal (and a related optical signal) changes, and how the crystal itself stretches. The electron-pattern signals start to change within a fraction of a picosecond, while the crystal's overall stretching is only seen after several picoseconds, so the electronic response comes first. This part is convincing. What is not shown is that the optical signal really measures the polarization, that heating does not explain the slower changes, or that this behaviour is general or fast enough to beat conventional ferroelectrics.

## 2. What the paper establishes

- **The sequence of the early responses (C-03, B-01, D-01).** The superlattice and in-plane SHG intensities change within ≈ 0.3 ps, well before the film-averaged c-axis peak shift (starting after ≈ 3 ps, maximum ≈ 16 ps, Δc/c ≈ +0.05%, B-04, recomputed). This is a clear, directly shown result for the quantities measured. A ≈ 1.4-THz damped modulation of the superlattice intensity is visible in the raw trace and reproducible across three fluences (D-01), and acoustic modes cannot explain it (D-04: ≈ 29 GHz for a 100-nm film).
- **Several measurements are done well.** The (0 0 9) position, height and width are all shown, with fit-propagated uncertainties (SI Fig. 4); the superlattice amplitude and Δq are linear in fluence at 150 fs and +15 ps (SI Fig. 6); the lattice-constant arithmetic and the frequency conversions recompute; the sample's polar in-plane symmetry and epitaxial relation are documented (A-01), and the limitations of the SHG and mode assignments are partly stated by the authors (E-05).
- **Consistent with the literature.** The quoted YbFe2O4 charge-order numbers match the cited study (A-06, A-07); the prompt in-plane SHG reduction resembles the earlier bulk LuFe2O4 result (C-06, A-08, with a more modest amplitude than "collapse"); the van der Waals shear-mode frequencies quoted are right (D-10); the charge-order/lattice separation has a precedent in a manganite (D-07).
- **A hedged interpretation that is consistent with the data (D-07).** A cosine-phase oscillation after a prompt electronic drop is consistent with a displacively excited mode.

## 3. Main problems

### 3.1 Critical

None. No headline claim was found not to stand in any form that the evidence supports.

### 3.2 Major

**M-1. The SHG signal is not shown to measure the polarization or the charge order tracked by the superlattice (C-05 headline; C-04; E-04; F-01).** The abstract says the SHG "directly probes the in-plane polarization"; the text says its drop reflects partial melting of the in-plane charge order, "rather than a loss of the polarization as a whole" (p. 14). The SHG intensity falls by 0.26-0.32 and saturates above ≈ 3 mJ cm-2, while the superlattice falls by ≈ 0.09 and is linear to 4-5 mJ cm-2 (SI Fig. 6); no transient reflectivity at 650 and 1300 nm is shown; refs. 22 and 8 both use I_SH ∝ |P|² as a working assumption (the authors' best reply), but ref. 8 adds that χ(2) is mostly set by the electronic susceptibility and found a 7% reflectivity change at the probe within 350 fs, and ref. 22 checked the probe reflectance for its bulk crystal. The rotation of the polarization toward c with unchanged magnitude is inferred with no out-of-plane measurement. Resolution: transient reflectivity at the SHG wavelengths, SHG and superlattice at matched fluence and depth with a stated relation to η, and the c-axis SHG component.

**M-2. "Lattice dynamics" is film-averaged acoustic strain, and the headline conclusion and the speed-limit claim outrun it (F-01 headline; F-03; F-04).** The (0 0 9) peak shift cannot develop faster than the sound transit time of a ~100-nm film, whatever the mechanism, and is not the ionic displacement that defines polarization in a displacive ferroelectric. A prompt partial SHG reduction is also found in a conventional ferroelectric (BaTiO3, ≈ -10% within 350 fs, before significant atomic motion; ref. 8, read in full); the paper itself concedes that carriers can reduce the polarization magnitude faster than ions move (p. 4, p. 23) and places the speed limit on the evolution of the polar distortion, but its own measurement is also a partial reduction of an intensity, and a 100-fs response does not exclude fast optical phonons. No switching, rotation or displacive reference is measured, so "can circumvent the fundamental speed limit" is not supported and the general statement for "an electronic ferroelectric" rests on one film. Resolution: SHG with finer time resolution and an out-of-plane component, an optical-phonon-sensitive probe, a displacive reference, and a second sample.

**M-3. The slow superlattice decay is not separated from heating, its linearity is untested, and the XFEL and synchrotron lattice traces disagree (E-02 headline; E-03 headline; F-02 headline; A-05; F-03).** Fluence-independence is shown only for amplitudes at 150 fs and 15 ps and for delay scans to 3 ps; nothing is shown for the 0.1-100 ns data, which carry the "independent" ~1-ns decay. No absorbed fluence, penetration depth or temperature rise is given. From the paper's SI Fig. 2b (digitised) a ΔI/I of -0.60 to -0.65 matches a static temperature 41-46 K above 300 K; for 3.7 mJ cm-2 in a 100-nm film that needs an absorbed fraction of 0.31-0.42 (heat capacity 2.8-3.4 J cm-3 K-1, Dulong-Petit-like), against my single-pass estimate of 0.19-0.32 from the bulk optical conductivity at 1.55 eV (penetration depth 0.22-0.33 µm), i.e. a rise of 21-42 K (central ≈ 27 K, which accounts for about two thirds of the suppression). Heating is therefore plausible as the main or a large part of the slow decay, not proven; the paper's SI itself mentions lattice heating at nanosecond delays for the (0 0 9) intensity. The c-axis plateau (Δc/c = 5.3e-4) gives an ordinary expansion coefficient of 1.3e-5 K-1 for that ΔT, and Δq and ΔI/I recover similarly between 1 and 100 ns. The observation offered as evidence of independence, loss of superlattice intensity at constant SHG, is what the static data of the cited bulk study suggest for a modest temperature rise. Charge hopping (E-03) is therefore one hypothesis among others and is not tested. The same data raise a second problem (F-02, E-06): at the same nominal fluence the XFEL Δq has fallen to ≈ -0.7e-3 Å-1 by 50 ps whereas the synchrotron Δq is ≈ -1.2e-3 Å-1 from 0.2 to 1 ns, so the claim that the lattice distortion "begins to relax within ~15 ps" is not seen in the nanosecond data, and the order-of-magnitude separation of the lattice and charge-order extrema holds only if the two data sets are read as one process. Resolution: an SR fluence series and a base-temperature series (~100 K, where the static intensity is flat), with the absorbed fluence and ΔT reported.

**M-4. The oscillation's decomposition, mode assignment and "η does not oscillate" rest on a model and a proxy (D-05; D-06; D-08; C-02; D-02).** The sub-100-fs step and the cosine phase come from a fit with one monotonic exponential background whose time constant is not reported, while the SHG trace itself shows a partial recovery within ≈ 1 ps; the in-plane anti-phase shear assignment rests on a frequency coincidence with van der Waals shear modes (graphite 43.5 cm-1, bulk MoS2 32 cm-1 vs 46.6 cm-1) that any low-frequency optical mode of a 7-atom primitive cell could match; the (0 0 9) null is not translated into an amplitude limit with a structure-factor calculation, so it neither excludes breathing nor identifies shear (D-06, rated Major in Phase 7 because the sentence asserts that identification); and η is inferred, not measured, to be constant. Resolution: τbg and its uncertainty and a fit allowing partial recovery; Raman/DFT or the Q-dependence of the oscillation; Fe K-edge resonant diffraction.

## 4. Minor and cosmetic points

- A-03: the film thickness (~100 nm) has no stated method or uncertainty and enters the sound-velocity comparison (B-02: 6.7 vs 5.88 nm ps-1 with no uncertainties; the 5.88 value from bulk LuFe2O4 could not be verified).
- A-02, F-05: the main text says the growth gives films free of 60° twins; the SI shows a minority twin fraction and Fe3O4 and YbFeO3 phases, unquantified.
- A-04: the 1.55-eV pump is described as the Fe2+ → Fe3+ intersite charge-transfer energy; ref. 53 places that feature at ≈ 1.1 eV and ref. 22 at ≈ 1.5 eV (both bulk LuFe2O4); no spectrum of this film is given.
- A-08: ref. 22 shows a ≈ 29% in-plane SHG intensity reduction (not a collapse); its out-of-plane increase, which begins at ≈ 0.2 ps, is described fairly.
- A-09: "deep within the charge-ordered phase" at 300 K, where the superlattice intensity is ≈ 38% of its low-temperature value (SI Fig. 2b).
- C-01/C-02: "collapse" is a 25-33% (SHG) and ≈ 9% (superlattice) reduction; the ~100-fs superlattice step is a fit output with an unreported time constant; the raw first minimum is at ≈ 0.3 ps.
- D-03: the FFT is broad (≈ 0.8 THz FWHM expected for τ = 0.41 ps) and is computed on a residual of a single-sinusoid fit; (D-06, the (0 0 9) sensitivity, is under M-4.)
- D-09: the 0.85-1.15 THz collective mode (ref. 46, abstract read) is as quoted, but "similar" to 1.4 THz is generous (the range gives ≈ 0.85 THz at room temperature; 1.4 THz is 65% above that and 22% above the 40-K value).
- E-06/E-07: the XFEL Δq at 50 ps (≈ -0.72e-3 Å-1) and the SR Δq at 0.2-1 ns (≈ -1.2e-3 Å-1) are not consistent (F-02, Major, is discussed in M-3); "not correlated" is untested.
- F-06: the three measurements differ in fluence, geometry, repetition rate and time reference; "the same photoexcited state within a single self-consistent time frame" is nominal.
- Data are available "upon reasonable request"; the SHG data have no error bars; the number of scans or shots is not stated.
- Ref. 37 has an erratum, not cited by the paper; its scope could not be read. Ref. 36 and ref. 37 were not opened beyond abstracts or records.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns were given.

## 6. References

Opened in full (arXiv versions where the published version was paywalled): refs. 8, 22, 25, 43, 44, 45, 48, 53 and Buzzi et al. (31; an 8-page author preprint). Of these, 48 supports its use; 8 supports it but was misdescribed on one point by the first pass (it treats I_SH ∝ |P|² as \"direct access\" to the polarization magnitude while noting that χ(2) is mostly electronic); 22 supports it in part (the in-plane change is a ≈ 29% intensity reduction, not a collapse; the out-of-plane timing is as the paper says); 25 supports it in part (400 K is a 3D-2D crossover; bulk SHG ratio 1:-1.1:1.2; SHG \"minor change\" between 300 and 400 K); 53 supports it in part (places the intersite transfer at ≈ 1.1 eV); 43-45 give the right numbers for van der Waals materials only; 31 does not discuss heating or penetration depth in the preprint. Abstract only: refs. 35, 36, 46 (0.85-1.15 THz confirmed), 47, 51, 55, 29 (in part) and the benchmarks Stevens-Kuhl-Merlin 2002, Thomsen 1986 and Fiebig et al. 2005. Not opened beyond a record: ref. 42 (the 5.88 nm ps-1 value is unverified), ref. 37 and its erratum, ref. 49, and the benchmark Merlin 1997. Records of all 55 references match (re-checked in Phase 7 against Crossref and arXiv); notices on records: refs. 31, 37, 51 (corrections/erratum; the correction to ref. 31 was opened and is irrelevant here, the others were not read).

## 7. Methods

The quantities measured are shown clearly, with raw channels for (0 0 9), and the arithmetic recomputes. Gaps: no thickness measurement, no absorbed fluence or heating estimate, fluence dependence only on short timescales, no SHG error bars or linear-optics control, an unreported background time constant, no structure-factor calculation, no independent mode assignment, a single film, data on request. Datasets from three different experiments are compared; where they overlap they disagree (E-06). See `05_methods.md`.

## 8. What would settle the open questions

1. (Smallest set that would resolve M-3 and the main part of M-2.) An SR delay scan to 100 ns at several fluences and base temperatures, with the absorbed fluence, penetration depth and estimated ΔT reported.
2. Transient reflectivity at 650 and 1300 nm under the SHG pump, SHG with error bars, and a stated relation between I_SH and η; the c-axis SHG component.
3. The fitted background time constant and a fit with a background allowing partial recovery; a t0 calibration; the structure-factor calculation for (0 0 9) and the superlattice.
4. Raman/THz spectra with a phonon calculation, or the oscillation amplitude over several (h k l) reflections; resonant diffraction at the Fe K edge to measure η.
5. Film thickness (X-ray reflectivity), twin and secondary-phase fractions, a second film.
6. A displacive-ferroelectric reference or a measured switching/rotation of the polarization if a speed-limit statement is to stand.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: lattice distortion (film-averaged c-axis shift) develops over ~15 ps | established |
| C-03: both electronic responses occur well before the (0 0 9) shift | established |
| C-05: SHG "directly probes the in-plane polarization" | established in part |
| D-01: coherent ~1.4-THz oscillation in the superlattice reflection | established |
| D-07: oscillation consistent with a phonon that follows, not drives, charge-order melting | established |
| E-02: the superlattice intensity continues to decay independently over ~1 ns | established in part |
| E-03: suggesting charge hopping between the Fe3+- and Fe2+-rich sheets | established in part |
| F-01: the initial polarization response of an electronic ferroelectric is electronically driven; lattice follows | established in part |
| F-02: lattice maximum within ~15 ps, more than an order of magnitude before the charge-order maximum at ~1 ns | established in part (changed from established in Phase 7: the XFEL and SR lattice traces disagree between 50 ps and 1 ns) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | SHG polarimetry confirms Cm symmetry | 1 | Supported | none | Medium |
| A-02 | Growth process gives single-domain films free of 60°-rotated twins | 1 | Partially Supported | Minor | Medium |
| A-03 | Film thickness ~100 nm | 1 | Unsupported | Minor | Medium |
| A-04 | Pump at the Fe2+ → Fe3+ intersite charge-transfer energy | 2 | Partially Supported | Minor | Medium |
| A-05 | Linear fluence scaling "without any accompanying change in their dynamics" | 2 | Partially Supported | Major | High |
| A-06 | Charge order below ~400 K; 12.9 μC cm-2 tilted 16.5° | 1 | Supported | none | Medium |
| A-07 | SHG polarimetry and neutron diffraction establish a polar Cm ground state | 1 | Supported | none | Medium |
| A-08 | Prior fs SHG results on bulk LuFe2O4 | 1 | Partially Supported | Minor | Medium |
| A-09 | Film "deep within the charge-ordered phase" at room temperature | 1 | Partially Supported | Minor | High |
| B-01 | Lattice peak shift develops over ~15 ps | 2 | Supported | none | High |
| B-02 | Strain velocity agrees with the bulk sound velocity | 2 | Partially Supported | Minor | Medium |
| B-03 | The delayed rise is a strain wave | 1 | Supported | none | Medium |
| B-04 | Δc/c ≈ +0.05% | 1 | Supported | none | High |
| C-01 | SHG falls within ~100 fs | 2 | Supported | none | Medium |
| C-02 | The superlattice collapses within ~100 fs (after removing the oscillation) | 2 | Partially Supported | Minor | Medium |
| C-03 | The electronic responses precede the lattice shift | 2 | Supported | none | High |
| C-04 | The SHG collapse is the partial melting of the same in-plane charge order tracked by the superlattice | 2 | Partially Supported | Major | Medium |
| C-05 | The SHG signal "directly probes the in-plane polarization" | 2 | Partially Supported | Major | Medium |
| C-06 | SHG plateau consistent with the persistent in-plane suppression in bulk LuFe2O4 | 1 | Supported | none | Medium |
| D-01 | A damped ~1.4 THz oscillation with the stated parameters | 2 | Supported | none | Medium |
| D-02 | The phase is close to cosine, supporting the displacive assignment | 2 | Partially Supported | Minor | Medium |
| D-03 | The FFT is "dominated by a single, well-defined frequency" | 1 | Partially Supported | Minor | High |
| D-04 | Acoustic deformations cannot account for the oscillation | 1 | Supported | none | High |
| D-05 | The mode is an in-plane anti-phase shear of the Fe2+- and Fe3+-rich sheets | 2 | Unsupported | Major | Medium |
| D-06 | The (0 0 9) null excludes breathing and identifies in-plane shear | 2 | Partially Supported | Major | Medium |
| D-07 | The oscillation is consistent with a phonon that follows, not drives, charge-order melting | 2 | Supported | none | Medium |
| D-08 | The oscillation reflects u_IS alone, without oscillation of η | 2 | Unsupported | Major | Medium |
| D-09 | THz collective mode of LuFe2O4 at 0.85-1.15 THz | 1 | Supported | none | Medium |
| D-10 | 1.4 THz lies close to van der Waals interlayer shear modes (<100 cm-1) | 1 | Supported | none | High |
| E-01 | The superlattice decay continues for hundreds of ps, peaks near ~1 ns and then recovers | 2 | Supported | none | Medium |
| E-02 | The superlattice intensity "continues to independently decay over ~1 ns" | 2 | Partially Supported | Major | Medium |
| E-03 | Charge hopping between the Fe3+-rich and Fe2+-rich sheets | 2 | Partially Supported | Major | Medium |
| E-04 | The polarization rotates toward c with its magnitude unchanged | 2 | Unsupported | Major | Medium |
| E-05 | Disordered arrangement more likely than homogeneous Fe2.5+ | 2 | Supported | none | Medium |
| E-06 | Δq "has already entered the relaxation regime" and recovers gradually | 1 | Partially Supported | Minor | Medium |
| E-07 | Different timescales, "not correlated with one another" | 2 | Partially Supported | Minor | Medium |
| F-01 | The initial polarization response is electronically driven; the lattice follows | 2 | Partially Supported | Major | Medium |
| F-02 | The lattice peaks ~15 ps, more than an order of magnitude before the charge order peaks at ~1 ns | 2 | Partially Supported | Major | Medium |
| F-03 | The lattice cannot rate-limit charge-order melting | 2 | Partially Supported | Major | Medium |
| F-04 | An electronic ferroelectric can circumvent the speed limit of displacive ferroelectrics | 3 | Unsupported | Major | Medium |
| F-05 | YbFe2O4 films as a model system | 1 | Partially Supported | Minor | Medium |
| F-06 | The combined approach tracks the same photoexcited state in a single time frame | 2 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Yu, Fukada, Nishida, Takubo, Ishikawa, Koshihara, Ikeda, Okimoto, Ultrafast anisotropic polariz | full_text | corrected |
| C-002 | Xu et al., Charge order, dynamics, and magnetostructural transition in multiferroic LuFe2O4, Ph | full_text | confirmed |
| C-010 | Fujiwara et al., Direct evidence of electronic ferroelectricity in YbFe2O4 using neutron diffra | full_text | confirmed |
| C-011 | Yu et al., Nonlinear Optical Properties in an Epitaxial YbFe2O4 Film Probed by Second Harmonic  | abstract | confirmed |
| C-012 | Wang et al., Polarization Structure Probed by Incident Angle Dependence of Second Harmonic Gene | metadata | unverified |
| C-013 | Wang et al., Erratum: Polarization Structure Probed by Incident Angle Dependence of Second Harm | metadata | unverified |
| C-014 | Sakagami, Ota, Kano, Ikeda, Fujii, Single domain growth and charge ordering of epitaxial YbFe2O | abstract | confirmed |
| C-020 | Lee, Trugman, Zhang, Talbayev, Xu, Cheong, Yarotski, Taylor, Prasankumar, The influence of char | abstract | unverified |
| C-021 | Liu, Jin, Cheng, Lin, Balakrishnan, Ma, Terahertz spectra revealing the collective excitation m | abstract | confirmed |
| C-030 | Pizzi, Milana, Ferrari, Marzari, Gibertini, Shear and breathing modes of layered materials, ACS | full_text | confirmed |
| C-031 | Tan et al., The shear mode of multilayer graphene, Nat. Mater. 11, 294-300 (2012) | full_text | confirmed |
| C-032 | Zhao et al., Interlayer breathing and shear modes in few-trilayer MoS2 and WSe2, Nano Lett. 13, | full_text | confirmed |
| C-040 | H. J. Zeiger, J. Vidal, T. K. Cheng, E. P. Ippen, G. Dresselhaus, M. S. Dresselhaus, Theory for | abstract | confirmed |
| C-041 | L. Rettig et al., Disentangling transient charge order from structural dynamics contributions d | full_text | confirmed |
| C-042 | T. Stevens, J. Kuhl, R. Merlin, Coherent phonon generation and the two stimulated Raman tensors | abstract | confirmed |
| C-043 | C. Thomsen, H. T. Grahn, H. J. Maris, J. Tauc, Surface generation and detection of phonons by p | abstract | confirmed |
| C-050 | Hoang et al., Ultrafast decoupling of polarization and strain in ferroelectric BaTiO3, Nat. Com | full_text | corrected |
| C-051 | Buzzi, Forst, Mankowsky, Cavalleri, Probing dynamics in quantum materials with femtosecond X-ra | abstract | confirmed |
| C-052 | Buzzi, Forst, Mankowsky, Cavalleri, Probing dynamics in quantum materials with femtosecond x-ra | full_text | confirmed |
| C-053 | Publisher Correction: Probing dynamics in quantum materials with femtosecond X-rays, Nat. Rev.  | full_text | confirmed |
| C-054 | Fiebig, Pavlov, Pisarev, Second-harmonic generation as a tool for studying electronic and magne | abstract | confirmed |
| C-055 | Amano et al., Propagation of insulator-to-metal transition driven by photoinduced strain waves  | abstract | confirmed |
| C-056 | Katayama et al., A beam branching method for timing and spectral characterization of hard X-ray | abstract | confirmed |
| C-057 | Kikkawa et al., Electronic manipulation of polar order in electron crystal, arXiv:2607.09425 (2 | abstract | confirmed |
| C-058 | Merlin, Generating coherent THz phonons with light pulses, Solid State Commun. 102, 207-220 (19 | metadata | unverified |
| C-059 | Dhar, Rogers, Nelson, Time-resolved vibrational spectroscopy in the impulsive limit, Chem. Rev. | metadata | unverified |
| C-060 | JCGM 100:2008, Evaluation of measurement data - Guide to the expression of uncertainty in measu | none | removed |

## Appendix C: Limits of this review

- Not opened beyond a record: ref. 42 (the 5.88 nm ps-1 sound velocity is unverified; its abstract does not give it), ref. 37 and its erratum (what the erratum corrects is unknown), ref. 49 (Dhar et al.; its use for the impulsive limit is unchecked) and the benchmark Merlin 1997. Abstract only (statements beyond the abstract are not checked): refs. 35, 36, 46, 47, 51, 55 and 29, and the benchmarks Stevens et al. 2002, Thomsen 1986 and Fiebig et al. 2005. The published versions of refs. 22, 53, 43-45, 48 and 31 were not read; the arXiv versions were (the preprint of ref. 31 is an 8-page author version). Publisher hosts (APS pages for abstracts aside; Wiley, MDPI, PMC, JPS, RSC, OSA, AIP) were refused by the session proxy; no workaround was used.
- The ad hoc checklist benchmarks for P-23, P-24, P-25 and P-26 stay unverified judgements (the review of pump-probe practice that was opened does not discuss heating or penetration depth).
- No data were available beyond the figures: all values read from plots carry the reading uncertainty stated in `00_extraction.md` (several were re-read by digitising the page images in Phase 7); the temperature-rise estimate depends on the film's thickness, an assumed heat capacity, optical constants taken from bulk LuFe2O4 and the 300-K reading of SI Fig. 2b.
- The statements about ref. 25's static SHG-versus-temperature behaviour are from the text of that bulk-crystal study ("a minor change between 300 and 400 K"), not from a re-measurement of its figure.
- No supplementary material referred to in the main text was missing.
- Sub-agents ran on the same model as the lead (reported by the tool as a shared session record, so the sub-agent's own model was not independently confirmed); Phase 7 was done by a separate sub-agent in a fresh context.
