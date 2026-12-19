# Phase 1: Checklist and reference triage

## Part A: Checklist

All seven core cards apply (the paper reports measured quantities and shows processed data). No core item was dropped. No user concerns (standard review).

### Core items

| Id | Card | Question (short) | Where it applies |
|---|---|---|---|
| P-1 | C-AVAILABILITY | Are the data behind the main results available and where? | Data availability, p. 16 |
| P-2 | C-AVAILABILITY | Is the analysis code available or described precisely enough to repeat? | Pulse extraction (Exp. section, S3), network simulation (S6) |
| P-3 | C-UNCERTAINTY | Does each headline quantity carry an uncertainty and how was it obtained? | +38 %, -22 %, -30 %, levels, EQE, crossover energies, relaxation fractions |
| P-4 | C-UNCERTAINTY | Are uncertainties carried into derived quantities (levels, nu, MNIST)? | Table 1, Fig. 7, S6 |
| P-5 | C-UNCERTAINTY | Are LED flux, DMM, EQE and area calibrations described? | Exp. section; Table 1 |
| P-6 | C-CONTROLS | Is there a comparison in which the effect should be absent? | Figs 1, 3, 5, 6 |
| P-7 | C-CONTROLS | Are order, randomisation or blinding stated (order of trains, sequence of wavelengths and powers)? | Figs 1b, 2, 3, 6a |
| P-8 | C-CONTROLS | Is each ordinary alternative to the headline interpretations tested by measurement? | Secs 3.2, 3.3 |
| P-9 | C-PROCESSING | Is every step between raw samples and plotted values described? | Exp. section; S3 |
| P-10 | C-PROCESSING | Are unprocessed data shown or available for the headline results? | Fig. S3; p. 16 |
| P-11 | C-PROCESSING | Do the headline features survive reasonable changes to the processing rule? | Fig. 1b,c; Fig. S3 |
| P-12 | C-EVIDENCE | Is the evidence for each tier-3 claim strong enough to exclude ordinary explanations? | H2, H6, H8 |
| P-13 | C-EVIDENCE | Does more than one independent kind of measurement support each headline claim? | Sec. 3.2 |
| P-14 | C-EVIDENCE | Does each conclusion correspond to a result stated no more strongly? | Abstract; Conclusions |
| P-15 | C-EVIDENCE | Does any value lie beyond an established limit, and is that accounted for? | EQE, energies, retention |
| P-16 | C-CONSISTENCY | Does each quantity have the same value wherever it appears? | whole paper |
| P-17 | C-CONSISTENCY | Can quoted numbers be recomputed from stated inputs? | EQE, energies, levels, absorption fractions |
| P-18 | C-CONSISTENCY | Does each figure show what the text says? | Figs 1-7, S2-S4 |
| P-19 | C-CONSISTENCY | Where panels are presented as separate measurements, do they show different data? | Fig. 1b,c vs Fig. S3 vs Fig. 7a,b; Fig. 2b,d; Fig. S2 |
| P-20 | C-STATISTICS | Is the number of independent samples (devices, repeats) stated? | all |
| P-21 | C-STATISTICS | Are effect sizes given with uncertainties? | Table 1 |
| P-22 | C-STATISTICS | Are exclusions, selection of examples and comparisons disclosed? | Exp. section; S3 |
| P-23 | C-STATISTICS | Is the scatter consistent with the stated measurement? | Figs 1b, 2, S3 |

### User concerns

None (standard review).

### Ad hoc items

Techniques the paper uses: (T1) triggered multimeter sampling of the photocurrent during short LED pulses; (T2) light soaking and persistent photoconductivity interpreted as charge-state change of a point defect (oxygen vacancy); (T3) transfer-matrix optics (SOLEY) and drift-diffusion modelling (SCAPS-1D); (T4) neuromorphic synaptic-device metrics and network simulation with measured update curves (SYNAPSYS, NeuroSim nu, MNIST); (T5) mechanical bending of a thin-film device on PET; (T6) electrical reset by reverse bias at a read bias. Ad hoc items were written for T1, T2, T3 and T4, the techniques that carry the headline. T5 and T6 are covered by the core items (P-6, P-8, P-20). Benchmarks that I did not open are marked "unverified judgement".

| Id | Question | Technique | Benchmark | Where it applies |
|---|---|---|---|---|
| P-24 | Is the per-pulse "photocurrent" a steady-state value on the plateau of each pulse (pulse long against the device response, sampling phase fixed), so that a change from pulse to pulse reflects a change in the current and not in the response kinetics or the sample timing? | T1 | Unverified judgement (standard practice in photodetector characterisation: report rise and fall time, and use pulses long against them); the paper's own Fig. S3 is the data to apply it to | Exp. section; Fig. 1b,c; Fig. 2; S3 |
| P-25 | Is the photocurrent shown to scale with flux (linearity) in the range used, so that "equal photon flux" and "higher flux" comparisons mean what they say? | T1 | Unverified judgement (linearity of a photodiode at short circuit with flux is a standard part of photodetector characterisation) | Exp. section; Fig. 1c; Fig. 2b,d; Fig. S2 |
| P-26 | For the persistent change, are the sign of the charge change and the site of the defect established by a measurement that discriminates (capacitance-voltage, admittance or deep-level spectroscopy, photoionisation spectra at fixed state), rather than by a model fitted to the photocurrent? | T2 | C-001 (the oxygen-vacancy model predicts photoionisation, VO0 to VO2+ plus 2e, with optical thresholds of about 2.4 to 2.8 eV in ZnO and a persistent increase of electron concentration) | Sec. 3.2; Fig. 3, 5; Fig. S5 |
| P-27 | Does the cited defect model apply to the material used (Mg-alloyed ZnO with a raised conduction band), and do its predicted optical thresholds and sign of conductivity change agree with the measured crossover and with the erasure by 1450 nm light? | T2 | C-001 | Sec. 3.2, p. 7-8 |
| P-28 | Is a thermal control given for light that is not absorbed in Se (1450 nm) before the erasure is called optical? | T2 | Unverified judgement | Fig. 3b; p. 7 |
| P-29 | Are the free parameters of the drift-diffusion model constrained independently, so that agreement with the measured x1.38 and x0.78 discriminates between mechanisms? | T3 | C-003 (parameter sources for Se) | S5, Table S1, Fig. S5 |
| P-30 | Are the Se and ZnMgO parameters of the model taken from the sources cited for them? | T3 | C-003 | Table S1 |
| P-31 | Is the update of a synaptic device characterised in both directions on one device in sequence (potentiation and depression from a common state), with the number of states, the asymmetry and the update noise reported, before a network accuracy is quoted? | T4 | C-004 (accuracy of training with resistive devices depends on balanced up and down changes and on the number of states) | Fig. 7; S6 |
| P-32 | Is the network accuracy compared with the floating-point baseline under the same training budget, and is the sensitivity to the choice of update size reported? | T4 | C-004 | Fig. 7h; Fig. S6; Table S2 |

## Part B: Reference triage

Record check: every DOI was looked up with `scripts/verify_citations.py` (Crossref), with the shared record cache. 43 of 44 records match the reference text (first author, year, title). Ref. [24] (a DataCite DOI, 10.48505/nims.5313) is not in Crossref; doi.org redirects it to a NIMS data repository page that the network policy of this run did not let me open. Refs [18] and [38] report "title not found" only because of markup or hyphenation (HTML subscript in the record; "piezophototronic" vs "piezo-phototronic"); the records are the cited works. No correction, expression of concern or retraction was reported for any record by the script. [26] (SYNAPSYS, GitHub, "n.d.") has no identifier to look up and is not opened (the run rules forbid searching GitHub). Main-text and SI reference lists are numbered separately; SI "[1,2,3]" in Table S1 refer to the SI list.

### Key references

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [29] Lany and Zunger, PRB 72 (2005) | Theoretical basis of the oxygen-vacancy mechanism; support for "anion vacancies ... persistent photoconductivity" | Sec. 3.1, Sec. 3.2 (p. 7) | matches | none reported | high |
| [10] Lany and Zunger, J. Appl. Phys. 100 (2006) | Basis for light soaking in thin-film PV; "metastable defects ... known to accumulate" at interfaces | Introduction; Sec. 3.1; Sec. 3.2 | matches | none reported | high |
| [22] Fujimura et al., Nano Energy 99 (2022) | Source of the whole device fabrication ("full fabrication details are given in Ref. [22]"), the bending stage, the piezopotential statement and ITO cracking | Exp. section; Sec. 3.3 | matches | none reported | high |
| [20] Zeng et al., Adv. Opt. Mater. 14 (2026) | Closest prior art for zero-bias wavelength-dependent sign; novelty claim | Introduction; Table 2 | matches | none reported | high (novelty is a headline claim) |
| [21] Wang et al., Appl. Phys. Lett. 128 (2026) | Closest prior art, photovoltaic/photothermoelectric sign reversal; novelty claim | Introduction; Table 2 | matches | none reported | high |
| [31] Janotti and Van de Walle, PRB 76 (2007), [32] Rep. Prog. Phys. 72 (2009) | Source of "(2+/0) transition level about 1 eV below the conduction band" and large lattice relaxations | Sec. 3.2 (p. 7) | matches | none reported | medium (the paper calls the identification a hypothesis) |
| [S1] Todorov et al., Nat. Commun. 8 (2017) | Se band gap, mobility, affinity for Table S1; device architecture | Table S1 | matches | none reported | medium |
| [S2] Nielsen, PRX Energy 5 (2026) | Se permittivity, Nc, Nv, acceptor density, ZnMgO electron mobility | Table S1 | matches | none reported | medium |
| [24] Kozuka, optical constants of MgxZn1-xO (2025) | Source of optical constants for the optical simulation | Exp. section | not found in Crossref (DataCite DOI; resolves at doi.org to a NIMS repository page I could not open) | none known | medium |
| [23] Jehl Li-Kao, SOLEY, Solar RRL 9 (2025) | Basis of the transfer-matrix calculation | Exp. section | matches | none reported | medium |
| [25] Burgelman et al., Thin Solid Films (2000) | Basis of SCAPS-1D | Exp. section | matches | none reported | medium |
| [27] Chen, Peng, Yu, IEEE TCAD 37 (2018) | Basis of the nonlinearity parameter nu | Exp. section; Table 1 | matches | none reported | medium |
| [26] SYNAPSYS (GitHub, n.d.) | Basis of the soft-bound fits and network simulation (code by the authors, partly written with an AI model, p. 16) | Exp. section | not checked (no identifier) | not checked | medium |
| [S3] Yin et al., Sci. Rep. 7 (2017) | ZnMgO electron affinity | Table S1 | matches | none reported | medium |
| [37] Sierros et al., Thin Solid Films 517 (2009) | Support for ITO cracking on PET under bending | Sec. 3.3 | matches | none reported | medium |
| [15] Li et al., Research 7 (2024) | Comparison: optical erasing by direction of illumination | Introduction; Table 2 | matches | none reported | medium |
| [16]-[19] | Comparison group "AOB under applied read voltage" | Introduction; Table 2 | matches (title of [18] has markup) | none reported | medium (Table 2 entries) |
| [11]-[14] | Comparison group zero-bias, unidirectional | Introduction; Table 2 | matches | none reported | low |
| [38]-[42] | Comparison group mechanical modulation | Table 2 | matches | none reported | low |
| [33], [34] Bao; Yin | Alternative mechanism (photodesorption) dismissed | Sec. 3.2 (p. 8) | matches | none reported | low (dismissal rests on the geometry argument) |

Background, low priority, record matches and no notice reported: [1]-[9], [28], [30], [35], [36].

### Incomplete or placeholder citations

- [26] "(n.d.)" with a GitHub URL and no version or date; the exact code state used is not identified.
- The SI reference list reuses [1]-[3] while the main list also has [1]-[3]; Table S1 "[1,2]" etc. are ambiguous unless read as SI references.
- Figures S3 and S4 are not cited from the main text.
- No unresolved "[ref]" placeholders found.

### Relevant uncited work

None named. I did not find a specific source that I could name and open in this run.
