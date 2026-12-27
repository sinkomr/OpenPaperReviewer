# Phase 1: Checklist and reference triage

Single-agent run (no sub-agent tool was available), so Part A was written by the same agent that wrote Part B.

## Part A: Checklist

**Cards selected:** the seven core cards (core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md). Technique and claim cards: no technique cards installed (ablation). The techniques used in the paper, all of which count as techniques with no card: femtosecond THz emission spectroscopy with electro-optic sampling in a magnet cryostat (ultrafast thermoelectric/spintronic emitter physics); epitaxial film growth by magnetron sputtering with ICP composition analysis; X-ray diffraction texture analysis; field-sweep and azimuthal-angle symmetry analysis; temperature-dependent THz emission.

**User concerns:** none (standard review, intake stated in the request).

**Dropped card items (plainly not applicable):**
- core/controls item 2 (randomization and blinding): the work is a deterministic physical measurement on one film with no subjects or allocation; the analysis choices that could be affected are covered by P-20.
- core/evidence item 4 (values beyond established limits): the paper quotes no absolute values (all THz amplitudes are in arbitrary units) and none that approaches a theoretical limit; the temperatures, fields and ratios quoted are ordinary.

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where and in what form? | C-AVAILABILITY 1 | Data availability statement (p. 4: "on reasonable request") |
| P-2 | Is the analysis described well enough to write it again (odd/even decomposition, choice of peak time, fits)? | C-AVAILABILITY 2 | Figs. 2-4; p. 3 |
| P-3 | Does each reported quantity carry an uncertainty and a stated way of obtaining it (coercive field 0.4 T, remanence 34%, 24% and 16% retention, 190 K kink, 0.8 ps delay)? | C-UNCERTAINTY 1 | Figs. 2c, 4b; p. 3-4 |
| P-4 | Are uncertainties carried into derived quantities (ratios, retention fractions)? | C-UNCERTAINTY 2 | Fig. 4b; p. 4 |
| P-5 | Is the calibration of the instrument described (THz detection response for Ex versus Ey, amplitude scale, time zero, field calibration, thickness and composition calibration)? | C-UNCERTAINTY 3 | Methods p. 1-2; Figs. 1-4 |
| P-6 | Is there a comparison in which the effect should be absent, and is it absent there (bare substrate, nonmagnetic film, zero field, field-even part)? | C-CONTROLS 1 | Fig. 1c, Fig. 2c-d |
| P-7 | For each headline interpretation, is every ordinary alternative tested by a measurement and not only argued against (demagnetization dipole radiation, ordinary photo-Nernst, photo-induced AHE, interfacial effects, non-magnetic thermoelectric emission, weak net moment versus octupole)? | C-CONTROLS 3 | Claims C-02, C-05, D-05, E-06 |
| P-8 | Is each processing step between raw data and plotted result described (odd/even pairing, peak definition, FFT window, fits)? | C-PROCESSING 1 | Figs. 1d, 2, 3, 4 |
| P-9 | Is unprocessed data shown or available for the key results (raw Ey at both field signs for each configuration)? | C-PROCESSING 2 | Figs. 2-4 |
| P-10 | Do the features claimed survive reasonable changes of processing choices (peak time used; kink at 190 K; skewed Ex)? | C-PROCESSING 3 | Fig. 2c-d, Fig. 3b, Fig. 4b |
| P-11 | Is the evidence strong enough to exclude ordinary explanations for the exceptional-seeming headline claims (no claim is tier 3; applied to the tier-2 headline claims: octupole-driven ANE, octupole rather than net moment)? | C-EVIDENCE 1 | Headline claims H2, H5, H6, H8 |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Whole paper (single technique) |
| P-13 | Does each conclusion in the abstract and summary correspond to a specific result stated no more strongly than that result? | C-EVIDENCE 3 | Abstract; Summary p. 4 |
| P-14 | Does each quantity have the same value wherever it appears (Fig. 1c vs Fig. 2c vs Fig. 4a peak values; text vs figure)? | C-CONSISTENCY 1 | Figs. 1-4; text |
| P-15 | Can derived numbers be recomputed (24% and 16% retention, 34% remanence, expected minima in Fig. 3b from Fig. 2d)? | C-CONSISTENCY 2 | p. 3-4 |
| P-16 | Does each figure show what the text says (axes, units, labels, "peak amplitude" definition, "differ in amplitude" in Fig. 3b)? | C-CONSISTENCY 3 | Figs. 2-4 |
| P-17 | Do panels presented as separate measurements show different data (Fig. 1c/1e/1f, Fig. 2c vs 4b)? | C-CONSISTENCY 4 | Figs. 1, 2, 4 |
| P-18 | Is the number of independent samples (films, runs) stated for each result? | C-STATISTICS 1 | Whole paper (one film, one thickness) |
| P-19 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | Figs. 2c, 3, 4b |
| P-20 | Are analysis choices that affect the result disclosed (which waveforms and time points are shown, how phi-scan fits were chosen, field-sweep protocol)? | C-STATISTICS 3 | Figs. 2-3 |
| P-21 | Is the scatter what the measurement should give (Fig. 3 points follow smooth curves; no error bars)? | C-STATISTICS 4 | Fig. 3, Fig. 4b |
| P-22 | ad hoc: Does the paper separate bulk ANE from ultrafast-demagnetization dipole emission, photo-induced AHE and ISHE by the full set of symmetry tests used for single-film ANE emitters (sample flip, pump-direction reversal, thickness dependence)? Benchmark: C-003 (Feng et al., Nano Lett. 2023). | ad hoc | Claims B-06, B-07, C-05 |
| P-23 | ad hoc: Is the film thick enough, relative to its optical penetration depth at 800 nm, for the "bulk" thermal gradient to dominate, and is the gradient estimated (two-temperature or equivalent)? Benchmarks: C-003, C-004 (Matsuda et al., PRL 2023). | ad hoc | Claim B-07 |
| P-24 | ad hoc: Is a field-linear, field-odd contribution of ordinary (Lorentz) photo-Nernst origin bounded by a measurement (non-magnetic reference film, field along z, fluence dependence)? Benchmark: C-001 (Wang et al., arXiv:2603.21924, the authors' own photo-Nernst study). | ad hoc | Claims C-01, D-03, D-05 |
| P-25 | ad hoc: Is the magnetic and structural state of this film at the measurement temperatures (10 K, 190 K kink) characterized in the film itself (M-H, M-T, transport, XRD versus T) and consistent with the coplanar antichiral state assumed? Benchmarks: C-002 (Song et al., arXiv:2604.00482), C-010 (Liu et al., Sci. Rep. 2017). | ad hoc | Claims A-05, D-02, F-06 |
| P-26 | ad hoc: Is the THz amplitude put on an absolute scale and compared quantitatively with the film's dc anomalous Nernst or Hall response (consistency between techniques)? Benchmark: C-003 (quantitative separation of ANE and demagnetization contributions). | ad hoc | Claims C-03, C-05, F-04 |

Items P-22 to P-26 rest on benchmark sources that were opened in this run (access levels in the citations table); the judgement that these are the standard checks for a single-film thermoelectric THz emitter is the reviewer's.

## Part B: Reference triage

Record check method: `scripts/verify_citations.py` was run on all 44 references with an identifier (DOI found by a Crossref query on authors, journal, volume, page and year; arXiv id for [32] and [43]). Result: 44 of 44 `matches` (first author, year and, where determinable, venue agree; the paper's list gives no titles, so titles were compared by hand against the claims they are cited for). The script reported no correction or retraction notice on any record. Separately, a Crossref search returned an erratum to [11] (Phys. Rev. B 100, 169907 (2019), "Erratum: Large anomalous Nernst and spin Nernst effects in the noncollinear antiferromagnets Mn3X"); its content was not read. Opening of sources is recorded in `citations.json`.

### References with a role in the argument

| Ref | Short citation | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|---|
| [32] | Wang et al., arXiv:2603.21924 (2026) | source of a number and comparison (window background, order-of-magnitude quenching of photo-Nernst emission with temperature); basis for alternative-mechanism assessment | p. 2 (window background), p. 4 (temperature) | matches | none found | high |
| [35] | Feng et al., Nano Lett. 23, 8171 (2023) | basis of the sample-flip and thick-film argument | p. 2, p. 3 | matches | none found | high |
| [43] | Song et al., arXiv:2604.00482 (2026) | theoretical/empirical basis for the 190 K kink and distortion; related Mn3-xGa composition study | p. 3, p. 4 | matches | none found | high |
| [27] | Liu et al., Sci. Rep. 7, 515 (2017) | source for TN, net magnetization, distortion and kink | p. 1, p. 2, p. 4 | matches | none found | high |
| [28] | Song et al., Adv. Funct. Mater. 34, 2316588 (2024) | source for retained octupolar order, tiny net magnetization, Zeeman switching, anomalous-transport comparison | p. 1, p. 2, p. 3 | matches | none found | high |
| [40] | Li et al., Nat. Commun. 14, 1642 (2023) | sole theoretical support for the hard-axis canting mechanism (Mn3Sn) | p. 3 | matches | none found | high |
| [9] | Ikhlas et al., Nat. Phys. 13, 1085 (2017) | basis of octupole-driven ANE and Zeeman switching | p. 1, p. 2, p. 3 | matches | none found | high |
| [22] | Zhou et al., Appl. Phys. Lett. 115, 182402 (2019) | comparison/prior art (single-layer Mn3Sn emission) | p. 1 | matches | none found | high |
| [37] | Matsuda et al., Phys. Rev. Lett. 130, 126302 (2023) | source of a number (optical penetration depth of Mn3X at 800 nm) | p. 2 | matches | none found | medium |
| [29] | Raju et al., Phys. Rev. Mater. 8, 014204 (2024) | basis for out-of-plane kagome orientation and retained order | p. 1, p. 2 | matches | none found | medium |
| [24] | Hamara et al., Commun. Phys. 6, 320 (2023) | comparison (photon-drag emission in Mn3Sn) | p. 1, p. 2 | matches | none found | medium |
| [11] | Guo and Wang, Phys. Rev. B 96, 224415 (2017) | theoretical basis for ANE in Mn3X incl. Mn3Ga | p. 1, p. 2 | matches | erratum found on a separate record (content not read) | medium |
| [3] | Suzuki et al., Phys. Rev. B 95, 094406 (2017) | theoretical basis (cluster octupole) | p. 1, p. 2 | matches | none found | medium |
| [38], [39] | Beaurepaire et al., APL 84, 3465 (2004); Lan et al., Chin. Phys. Lett. 41, 044203 (2024) | support for "dipole radiation from demagnetization is negligible" (ferromagnetic-film works) | p. 2 | matches | none found | medium |
| [41] | Yordanov et al., Adv. Mater. 35, 2305622 (2023) | support for off-diagonal Seebeck explanation of Eeven | p. 3 | matches | none found | medium |
| [42] | Niida et al., J. Phys. Soc. Jpn. 52, 1512 (1983) | support for magnetoelastic distortion | p. 3, p. 4 | matches | none found | medium |
| [23] | Song et al., Adv. Opt. Mater. 13, 2500210 (2025) | prior art (heavy-metal bilayers with Mn3Ga) | p. 1 | matches | none found | medium |
| [25] | Sung et al., Appl. Phys. Lett. 112, 132406 (2018) | source for Mn3Sn helical phase below about 260 K | p. 1 | matches | none found | low |

### Background references (low priority)

[1], [2], [4], [5], [6], [7], [8], [10], [12], [13], [14], [15], [16], [17], [18], [19], [20], [21], [26], [30], [31], [33], [34], [36], [44]: background or standard-method citations; all records match, no notice found. Observation: [19] (Chin. Phys. Lett. 43, 090401) is titled as a review of strong-field THz generation, detection and ultrafast magnetization dynamics and is cited as a route to "broadband spintronic emitters"; the fit is loose but not wrong enough to matter for any claim. [32] and [43] are authors' own arXiv preprints, not peer-reviewed publications as far as could be seen.

### Incomplete or placeholder citations

None. All numbers [1] to [44] appear in the text and the list, and every entry is complete.

### Relevant work not cited

None named. (Searches for further single-layer THz studies of Mn3X turned up only works on ferromagnets or on Mn3Ga/Pt bilayers; no specific uncited source can be named with a reason that a reader would expect it.)
