# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: (T1) on-chip time-domain photocurrent sampling with an LT-GaAs photoconductive switch; (T2) spatially resolved and bias-dependent transient photocurrent with a bi-exponential decomposition; (T3) femtosecond pump–probe differential reflectance on exfoliated MoS2; (T4) thermally evaporated metal contacts classed as Ohmic or Schottky; (T5) a phonon-bottleneck/Klemens-decay argument. Ad hoc items were written for T1, T2, T3 and T5; T4 is covered by T2 and by core item P-8. No user concerns (standard review, automated run).

### Core cards (C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY, C-STATISTICS)

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data availability, p. 13 |
| P-2 | Is the analysis (deconvolution, FFT, bi-exponential fits, background subtraction) described precisely enough to repeat? | C-AVAILABILITY 2 | pp. 4, 12; Figs 1, 3, 4 |
| P-3 | Does each headline quantity (48.5 ps, 14.2 ps, 44.6 ps, 4.4 GHz, 7.5 GHz, τPTE, τph-ph) carry an uncertainty with its source stated? | C-UNCERTAINTY 1 | Abstract; Figs 1, 2, 4 |
| P-4 | Are uncertainties carried into derived quantities (bandwidth from lifetime or FFT; the τextraction ≈ τph-ph comparison)? | C-UNCERTAINTY 2 | Figs 1c, 4c |
| P-5 | Is the calibration of timing and of the current scale described (delay-line zero, spot size, power, lock-in/current calibration)? | C-UNCERTAINTY 3 | p. 12; Figs 1–3 |
| P-6 | Is there a control in which the claimed response should be absent (no TMDC; illumination on metal only; a device with no channel; the readout circuit alone)? | C-CONTROLS 1 | Figs 1–3 |
| P-7 | Were measures taken against expectation bias (ordering, which traces and devices are shown)? | C-CONTROLS 2 | Whole paper |
| P-8 | Is each ordinary alternative to hot-carrier super-diffusion tested by a measurement (circuit RC, PTE/Seebeck thermal diffusion, photoconductive gain, Au/substrate heating, defect trapping)? | C-CONTROLS 3 | pp. 5–6, 9 |
| P-9 | Is every processing step (background subtraction, FFT window, deconvolution, normalization, fit range) described? | C-PROCESSING 1 | Figs 1–4 |
| P-10 | Is unprocessed data shown next to processed data for the headline results? | C-PROCESSING 2 | Fig. 1b,c; Fig. 4a |
| P-11 | Do the headline numbers survive reasonable changes in processing (fit window, one vs two exponentials, deconvolution kernel)? | C-PROCESSING 3 | 48.5 ps; 14.2 ps; τph-ph |
| P-12 | Is the strength of evidence for each tier-3 claim (hot-carrier super-diffusion; phonon bottleneck control; "phonon engineering") enough to exclude ordinary explanations? | C-EVIDENCE 1 | pp. 6, 9–10 |
| P-13 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | H5–H9 |
| P-14 | Does each conclusion in the abstract and discussion match a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract; Discussion |
| P-15 | Does any quoted value lie beyond an established limit or the best values of others (response times, bandwidths, mobility limits)? | C-EVIDENCE 4 | pp. 2, 4 |
| P-16 | Are the same samples and the same values given everywhere (device list; 44.6 vs 48.5 ps; Ifast values in Fig. 3 vs text/Figs 1–2)? | C-CONSISTENCY 1 | Whole paper |
| P-17 | Can the quoted derived numbers (bandwidths from lifetimes) be recomputed? | C-CONSISTENCY 2 | Abstract; Fig. 1 |
| P-18 | Does each figure show what the text says (Fig. 2d; Fig. 3e; Fig. 4 panel references)? | C-CONSISTENCY 3 | Figs 2–4 |
| P-19 | Where panels are presented as separate measurements (Fig. 3a/3b; 3c/3d; τph-ph and τPTE), do they show different data? | C-CONSISTENCY 4 | Figs 3, 4 |
| P-20 | Is the number of independent devices stated for each result and the unit of replication named? | C-STATISTICS 1 | Whole paper |
| P-21 | Are conclusions based on effect sizes with uncertainties (lifetimes versus bias, position, thickness) and not on visual judgement? | C-STATISTICS 2 | Figs 2c, 3e, 4c |
| P-22 | Are the choices about which devices, traces and fits are shown disclosed? | C-STATISTICS 3 | Whole paper |
| P-23 | Does the scatter fit the measurement (Fig. 4c: two independent determinations agree within ≈5 ps with no error bars on one)? | C-STATISTICS 4 | Fig. 4c |

Core items not dropped. P-7 is noted as largely not applicable to a physical measurement but kept for the choice of devices shown.

### Ad hoc items (technique-specific)

| Item | Question | Technique | Benchmark | Applies to |
|---|---|---|---|---|
| P-24 | Is the instrument response (switch plus line plus pad) measured and its deconvolution shown, so the fitted lifetime and the rise time are not set by the readout? | T1 | [C-006] Massicotte et al., Nature Nanotechnology 11, 42 (2016) (time-resolved photocurrent with ps-scale response and the factors that set it); Smith et al. 1988 (ref. 18; not opened, unverified judgement) | Fig. 1b; p. 4 |
| P-25 | Is the response time shown to be independent of the circuit time constant R·C (for example by varying channel resistance with the gate, channel length or thickness)? | T1, T2 | [C-006]; [C-003] Wang et al., Nature Communications 6, 8831 (2015) (circuit-independent response time via a correlation technique) | pp. 4–6, 9 |
| P-26 | Is the photocurrent shown to be linear in pump power, and is the excitation density stated, since carrier recombination in TMDCs is Auger/annihilation-limited and density-dependent? | T1, T3 | [C-003] (fluence dependence of the recombination time) | p. 12; Figs 1–4 |
| P-27 | Is the photothermoelectric (Seebeck) mechanism discriminated from the claimed super-diffusive mechanism, with the gate-voltage dependence that distinguishes photovoltaic from hot-carrier PTE contributions? | T2, T4 | [C-005] Zhang et al., Scientific Reports 5, 7938 (2015) (gate-dependent PVE vs hot-carrier PTE in MoS2/metal) | Figs 2, 3 |
| P-28 | Is the contact classification (Ohmic or Schottky) supported by I–V characteristics or barrier measurements on the devices measured? | T4 | [C-004] Hong et al., Light: Science & Applications 12, 280 (2023) (contact deposition method and its effect on the interface); Allain et al. 2015 (ref. 16; not opened, unverified judgement) | pp. 4–5 |
| P-29 | Is the pump–probe signal identified with the quantity claimed (a carrier or exciton population, a lattice temperature, or an optical-phonon population), including the probe energy relative to the exciton and the pump photon energy? | T3 | Shi et al., ACS Nano 7, 1072 (2013) (ref. 26; not opened, unverified judgement) | Fig. 4a; p. 12 |
| P-30 | Is an optical-phonon decay time (Klemens channel) derived from the phonon dispersion with the energy-conservation condition (optical frequency ≤ twice the acoustic maximum) and shown to be the rate-limiting time? | T5 | [C-001] Kaasbjerg et al. (phonon dispersion of MoS2); Klemens 1966 (ref. 23; not opened, unverified judgement) | p. 9 |
| P-31 | Do the excitation conditions of the electrical and the optical experiments match (photon energy, density, spot), so that τextraction and τph-ph describe the same carriers? | T1, T3 | [C-003] | Fig. 4 |

## Part B: Reference triage

Record check by Crossref lookup in Phase 1 (`verify_citations.py` on the 28 references for which a DOI could be resolved by searching the paper's reference text; the paper gives no DOIs). Where the resolved record disagrees with the paper's reference text, the line says so. "Notices": Crossref records show no correction or retraction notice on any of the references found.

### High and medium priority

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| [14] Block et al., "Observation of giant hot-carrier superdiffusion in semiconductors", Nat. Nanotechnol. 16, 631 (2021) | Theoretical basis and sole outside support for "hot-carrier super-diffusion" (the term and the ~10× higher D_hot) | pp. 3, 4, 6, 9, 10 (cited eight times) | not found: no record with this title or these pages; the closest "Block" Nature Nanotechnology item (16, 1195, 2021) has a different title (Dirac-fluid thermal diffusivity) | high |
| [7] Wang et al., Nat. Commun. 6, 8831 (2015) | Cited for µs–ms response times of TMDC photodetectors; for context of the speed limit | pp. 2, 11 | matches | high |
| [5] Kaasbjerg et al., Phys. Rev. B 85, 115317 (2012); [6] Li et al., Phys. Rev. B 87, 115418 (2013) | Source of room-temperature mobility "10–100", of the phonon-gap and of the "carrier-phonon scattering" premise | pp. 2, 4, 9, 11 | match | high |
| [12] Hong et al., Light Sci. Appl. 12, 280 (2023) | Cited for Ohmic contacts, for trap-assisted transients and for circumventing RC | pp. 2, 4, 11 | matches | high |
| [10] Zhang et al., Sci. Rep. 5, 7938 (2015) | Cited for the claim that Schottky devices give "nanosecond tails indicative of trap-assisted recombination" | pp. 2, 5 | matches | high |
| [15] Massicotte et al., Nat. Nanotechnol. 11, 42 (2016) | Cited for "purely optical techniques cannot probe the actual electrical extraction"; a prior electrical time-resolved measurement | p. 2 | matches | high |
| [21] Sung et al., "Long-range hot-carrier transport in two-dimensional semiconductor heterostructures", Nat. Mater. 19, 171 (2020) | Co-support for hot-carrier super-diffusion | pp. 3, 6, 10 | mismatch: the DOI nearest the author, journal, year and pages is Sung et al., "Long-range ballistic propagation of carriers in methylammonium lead iodide perovskite thin films", Nature Physics 16, 171–176 (2020); title and journal as cited do not match | high |
| [23] Klemens, Phys. Rev. 148, 845 (1966); [24] Ridley, Semicond. Sci. Technol. 4, 1142 (1989) | Theoretical basis of the phonon bottleneck | pp. 9–10 | [23] matches; [24] pages and year match "Hot phonons in high-field transport" (Ridley), the title cited ("The hot-phonon effect in low-dimensional semiconductors") does not | medium |
| [25] Nie et al., ACS Nano 8, 10931 (2014) | Electron–phonon thermalization in "monolayer MoS2" | p. 9 | mismatch: the record at these pages is "Ultrafast Carrier Thermalization and Cooling Dynamics in Few-Layer MoS2" (few-layer, not monolayer; title differs) | medium |
| [28] Wang et al., "Ultrafast hot-carrier cooling in single-layer MoSe2 and WSe2", ACS Photonics 5, 3105 (2018) | Sole support for faster hot-carrier cooling in MoSe2 | p. 9 | not found: no record with this title or at ACS Photonics 5, 3105 | high |
| [26] Shi et al., ACS Nano 7, 1072 (2013) | Basis of the ΔR/R pump–probe method on MoS2 | p. 9 | matches | medium |
| [11] Gabor et al., Science 334, 648 (2011); [9] Buscema et al., Nano Lett. 13, 358 (2013) | Hot-carrier PTE basis | pp. 2, 10 | match | medium |
| [16] Allain et al., Nat. Mater. 14, 1195 (2015); [20] Liu et al., Nature 557, 696 (2018) | Contacts to 2D semiconductors | pp. 3, 4 | match | medium |
| [18] Smith et al., IEEE J. Quantum Electron. 24, 255 (1988); [17] Auston et al., Appl. Phys. Lett. 26, 101 (1975) | Basis of the sampling technique | pp. 3, 4, 10 | match | medium |
| [22] Tielrooij et al., Nat. Nanotechnol. 10, 437 (2015) | Cited with [21] for "circumventing" mobility limits | p. 3 | partial: the record's title ends "on a femtosecond timescale through efficient carrier heating"; the paper writes "sub-picosecond ... thermalization" | low |

### Background, low priority (one line)

[1] Koppens, [2] Huo, [3] Radisavljevic, [4] Yin, [8] Kufer, [13] Guo, [19] Preu, [27] Lugli, [29] Brongersma: records match as cited, no notices; [30] Jariwala (Nano Lett. 16, 5482, 2016): record resolves to the same title and journal in the lookup but its page and DOI were not confirmed by `verify_citations.py` (not checked). Reference [28] and [14] do not resolve as cited; [21], [24], [25] resolve to a record whose title differs (listed above).

### Incomplete or placeholder citations

None. Fig. 4 is cited in the text with panel labels that do not exist (Fig. 4d) or that point at the wrong panel (Fig. 4a for the phonon dispersion, Fig. 4c for the pump–probe kinetics): see Q-11.

### Relevant work the paper does not cite

- Wang et al., Nat. Commun. 6, 8831 (2015), [7], is cited but its result (3 ps intrinsic response of MoS2, via correlation) is not used in the introduction's speed-limit framing; see Phase 4.
- Massicotte et al., [15], an electrical time-resolved photocurrent study of TMD heterostructures with ps resolution, is cited (p. 2) at the end of the sentence "purely optical techniques cannot probe the actual electrical extraction of carriers across metal-semiconductor interfaces"; see Phase 4.

Reading list for Phase 4 (high priority): [14], [7], [5] (with [6]), [12], [10], [15], [21], [28].
