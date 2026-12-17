# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: (1) pump-probe time-resolved X-ray diffraction at an XFEL and at a synchrotron, tracking a fundamental reflection (peak shift) and a charge-order superlattice reflection (intensity); (2) time-resolved second-harmonic generation (SHG) in reflection; (3) coherent-oscillation fitting with a displacive-excitation (DECP) model; (4) acoustic strain-wave transit-time analysis in a thin film; (5) static X-ray diffraction and SHG polarimetry for sample characterization. Ad hoc items were written for techniques 1 to 4 (grouped below as X-ray pump-probe including strain waves, SHG, and coherent-phonon analysis). Technique 5 is routine and was not given ad hoc items. No user concerns (standard review).

### Core cards (all seven apply; none dropped)

| Item | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available and where? | C-AVAILABILITY 1 | Data Availability, p. 28 |
| P-2 | Is the analysis code available or the analysis described precisely enough to redo it? | C-AVAILABILITY 2 | Methods pp. 27-28 |
| P-3 | Does each reported quantity carry an uncertainty, with its method? | C-UNCERTAINTY 1 | T, tau, phi; Δq; ΔI/I; Vs; Δc/c |
| P-4 | Are uncertainties carried into derived quantities and assumptions? | C-UNCERTAINTY 2 | Vs, Δc/c, thickness |
| P-5 | Is the calibration (time zero, fluence, thickness) described? | C-UNCERTAINTY 3 | pp. 24-27 |
| P-6 | Is there a comparison in which the effect should be absent, shown absent? | C-CONTROLS 1 | all headline claims |
| P-7 | Were steps taken against expectation (blinding, fixed analysis)? | C-CONTROLS 2 | fits in Fig. 3 |
| P-8 | Is each ordinary alternative tested by measurement, not only argued against? | C-CONTROLS 3 | pp. 16-19, 21-23 |
| P-9 | Is every processing step described well enough to repeat? | C-PROCESSING 1 | Figs. 2, 3; p. 27-28 |
| P-10 | Are unprocessed data shown or available for the headline results? | C-PROCESSING 2 | Fig. 2b, 3a |
| P-11 | Do the features survive reasonable changes to processing parameters? | C-PROCESSING 3 | background form; FFT |
| P-12 | Is evidence for tier-3 claims strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | H5, H7, H8 |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | all |
| P-14 | Is each abstract/conclusion statement traceable to a result, at no greater strength? | C-EVIDENCE 3 | Abstract, p. 23 |
| P-15 | Does any value lie beyond established limits? | C-EVIDENCE 4 | Vs; Δc/c |
| P-16 | Same quantity, same value everywhere (abstract, text, figures, SI)? | C-CONSISTENCY 1 | fluence, ΔI/I, Δq |
| P-17 | Can quoted numbers be recomputed? | C-CONSISTENCY 2 | f = 1/T, Δc, Vs |
| P-18 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 2-3; text pp. 14-15, 21-23 |
| P-19 | Are separate measurements really separate data? | C-CONSISTENCY 4 | Fig. 2b vs 3a vs SI Fig. 7a |
| P-20 | Number of independent samples, unit of replication, and basis? | C-STATISTICS 1 | one film |
| P-21 | Effect sizes with uncertainties, not thresholds only? | C-STATISTICS 2 | Fig. 2, 3 |
| P-22 | Are analysis choices (data shown, exclusions, ranges) disclosed? | C-STATISTICS 3 | all traces |
| P-23 | Does the scatter fit the measurement (no smaller/larger than allowed)? | C-STATISTICS 4 | Figs. 2-3, SI Fig. 6 |

### Ad hoc items

| Item | Question | Source | Applies to | Benchmark status |
|---|---|---|---|---|
| P-24 | Are the pump reflectivity, absorption depth and absorbed fluence stated, and the excitation depth profile compared with the probe depth and film thickness, so that the strain-wave transit time can be interpreted? | ad hoc | pp. 13-14, 24-26 | Thomsen et al. 1986 (A1, doi:10.1103/PhysRevB.34.4129) and Schick et al. 2014 (A2, doi:10.1063/1.4901228); records matched, content to be read in Phase 4 where possible |
| P-25 | Is the heating of the film after energy equilibration estimated and compared with the static temperature dependence of the superlattice intensity and the c-axis lattice constant, before a decay to ~1 ns is assigned to a non-thermal charge-hopping process? | ad hoc | pp. 14-15, 21-23; SI Fig. 2b | A2 |
| P-26 | Are the XFEL and synchrotron traces (different pump angle, spot size, repetition rate, analysis) put on a common absorbed-excitation scale before they are joined into one hierarchy? | ad hoc | Fig. 2; pp. 25-26 | A2 |
| P-27 | Are time zero, the instrument response and the fit with the response deconvolved given for each experiment, for timescales that are quoted as shorter than the response? | ad hoc | pp. 14, 25-28 | none opened (see 07_verification.md) |
| P-28 | Is a pump-induced change of the linear optical response at the fundamental and second-harmonic wavelengths excluded as a cause of the SHG change? | ad hoc | Fig. 2c; p. 27 | Shen 1989 (A5, doi:10.1038/337519a0) |
| P-29 | Is the SHG signal unsaturated at the fluence used when it is used to judge whether a quantity oscillates, and is an intensity change related to a change of the second-order susceptibility by the square root? | ad hoc | Fig. 2c; SI Fig. 6c | A5 |
| P-30 | Is the frequency and symmetry of the coherent mode corroborated by an independent measurement or calculation (Raman, THz, lattice dynamics) of the same material? | ad hoc | pp. 16-18 | Merlin 1997 (A4, doi:10.1016/S0038-1098(96)00721-1); refs 43-46 |
| P-31 | Is the displacive versus impulsive assignment from the oscillation phase made with the dependence of the phase on time zero, the background form, and the absorbing nature of the medium considered? | ad hoc | p. 19; Fig. 3a | Zeiger 1992 [47]; Stevens et al. 2002 (A3, doi:10.1103/PhysRevB.65.144304) |
| P-32 | Is the oscillating observable (amplitude, position or width of the reflection) identified, when the traces are region-of-interest intensities at a fixed angle? | ad hoc | pp. 17, 27 | none opened (see 07_verification.md) |
| P-33 | Does the oscillation frequency, damping and phase survive a change of the background model and fit window, and is the spectral resolution of the Fourier transform stated? | ad hoc | Fig. 3a,b | unverified judgement (no single benchmark) |

## Part B: Reference triage

Record check was run with `scripts/verify_citations.py` on DOIs located through Crossref's bibliographic search (the paper prints none) and through arXiv for ref. 29. Result: 55 of 55 records match the reference text on first author, year and title (title comparison reads "not found" only where the record's title contains markup, and was then compared by hand). Ref. 8 first resolved to the preprint record (first author differs); the Nature Communications record, doi:10.1038/s41467-025-63045-6, matches. Ref. 16 first resolved to a ChemInform abstract; the Nature record, doi:10.1038/nature04039, matches. The DOIs are mine, not the paper's.

### High priority

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [42] Lee et al., Appl. Phys. Lett. 107, 042906 (2015) | source of a number (c-axis sound velocity 5.88 nm/ps for LuFe2O4, used to identify the 15-ps rise as a strain wave) | p. 14 | matches | none found | high |
| [22] Yu et al., Phys. Rev. Mater. 8, 064402 (2024) | basis of the excitation scheme; comparison (plateau of in-plane SHG over ~200 ps; sub-ps collapse); source of SHG geometry | pp. 7, 10-11, 14, 27 | matches | none found | high |
| [25] Fujiwara et al., Sci. Rep. 11, 4277 (2021) | basis of the Cm polar ground state; SHG-to-correlation-length link; high-temperature decorrelation analogue | pp. 7, 11, 16, 21-22 | matches | none found | high |
| [47] Zeiger et al., Phys. Rev. B 45, 768 (1992) | theoretical basis of the displacive (cosine-phase) assignment | pp. 18-19 | matches | none found | high |
| [46] Liu et al., Phys. Status Solidi RRL 11, 1700177 (2017) | support for a collective charge-density mode near 1 THz in LuFe2O4 | p. 18 | matches | none found | high (sole outside support for the mode assignment) |

### Medium priority

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [48] Rettig et al., Phys. Rev. B 99, 134302 (2019) | comparison: coherent lattice mode without charge-order oscillation in a manganite | pp. 18-19 | matches | none found | medium |
| [43] Pizzi et al., ACS Nano 15, 12509 (2021); [44] Tan et al., Nat. Mater. 11, 294 (2012); [45] Zhao et al., Nano Lett. 13, 1007 (2013) | frequency analogy: interlayer shear modes of layered van der Waals crystals | p. 17 | match | none found | medium |
| [51] Amano et al., Nat. Phys. 20, 1778 (2024) | comparison: strain-wave-paced insulator-metal transition in V2O3 | p. 23 | matches | Publisher Correction, doi:10.1038/s41567-024-02699-3 (Crossref title only; reason not read) | medium |
| [35] Sakagami et al., CrystEngComm 23, 6163 (2021); [36] Yu et al., Materials 16, 1989 (2023); [37] Wang et al., J. Phys. Soc. Jpn. 94, 094802 (2025) | basis of film growth and of SHG sample characterization | pp. 10, 24; SI | match | none found | medium |
| [53] Xu et al., Phys. Rev. Lett. 101, 227602 (2008) | basis for the excitation photon energy | p. 25 | matches | none found | medium |
| [31] Buzzi et al., Nat. Rev. Mater. 3, 299 (2018) | claim that X-ray diffraction resolves electronic order melting ahead of the lattice | p. 8 | matches | Publisher Correction, doi:10.1038/s41578-018-0028-5 (Crossref title only) | medium |
| [32] de Jong et al., Nat. Mater. 12, 882 (2013); [33] Beaud et al., Nat. Mater. 13, 923 (2014) | comparisons from other charge-ordered systems | p. 8 | match | none found | medium |
| [8]-[15] ferroelectric ultrafast studies | background for the "lattice-limited" contrast (ref. 8 also cited for photoexcited carriers reducing polarization) | pp. 4-5, 23 | match (see above for ref. 8) | none found | medium for [8] and [9], low for the rest |

### Background (low priority; records match unless stated)

[1]-[7], [10]-[21], [23], [24], [26]-[30], [34], [38]-[41], [49], [50], [52], [54], [55]: background, instrument or facility references, or prior work cited for context. All records match; none carries a notice. Ref. [29] is a preprint (arXiv:2607.09425); record matches, content not read. Refs [26], [27] (competing non-polar charge-order models for LuFe2O4) are cited accurately as to the existence of the debate; not a basis of any claim.

### Incomplete or placeholder citations

None found in the text. Supplementary references 1-4 duplicate main references 35, 25, 36, 37.

### Relevant work not cited

- Stevens, Kuhl and Merlin, Phys. Rev. B 65, 144304 (2002) (doi:10.1103/PhysRevB.65.144304; record matched): treats the phase of coherent phonons generated in absorbing media and the relation between displacive and impulsive mechanisms; a reader would expect it where the phase alone is used to assign the mechanism (p. 19). Unverified content until read.
- Schick et al., Struct. Dyn. 1, 064501 (2014) (doi:10.1063/1.4901228; record matched): ultrafast lattice response of photoexcited thin films by X-ray diffraction, including thermal expansion following the strain pulse; a reader would expect it for the 15-ps strain wave and the later thermal expansion.
