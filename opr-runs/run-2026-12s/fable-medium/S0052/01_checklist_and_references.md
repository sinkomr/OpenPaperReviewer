# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: (1) SAW delay-line transmission with a time-gated vector network analyzer; (2) SAW-driven ferromagnetic resonance detected through the SAW transmission; (3) conventional broadband FMR with a Kittel fit; (4) differential transmission against a bare-substrate reference. Ad hoc items were written for (1), (2) and (3); (4) is covered by the core cards on controls and processing.

No core card was dropped. C-CONTROLS item 2 (protection against expectation) applies only weakly to a bench measurement and is kept as a question about sweep order and selection of traces. There is no user concern (standard review).

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind Figs. 1 to 4 available, with a location? | C-AVAILABILITY 1 | Data statement, p. 10 |
| P-2 | Is the processing (gate, dB to linear, subtraction, back to dB) described well enough to repeat? | C-AVAILABILITY 2; C-PROCESSING 1 | p. 3, p. 6 |
| P-3 | Does each reported quantity (4πMeff, resonance field, harmonic frequencies, enhancement) carry an uncertainty? | C-UNCERTAINTY 1 | p. 5, Figs. 2, 4 |
| P-4 | Are uncertainties carried into the Kittel field predicted for each harmonic? | C-UNCERTAINTY 2 | p. 5, p. 8 |
| P-5 | Is the calibration of the network analyzer and the reference level of the dB axes described? | C-UNCERTAINTY 3 | Figs. 1b, 3 |
| P-6 | Is there a comparison in which the effect should be absent, shown to be absent? | C-CONTROLS 1 | Fig. 3b, Fig. 4 |
| P-7 | Were sweep order, trace selection and field ranges fixed in advance or disclosed? | C-CONTROLS 2; C-STATISTICS 3 | Figs. 3, 4 |
| P-8 | Is each ordinary alternative (electromagnetic crosstalk, inductive FMR of the Co film, device-to-device difference, gating artefact) tested by a measurement? | C-CONTROLS 3 | p. 6 to 8 |
| P-9 | Are raw S21 traces (magnitude and phase, gated and ungated) shown beside the differential map? | C-PROCESSING 2 | Fig. 3 |
| P-10 | Does the feature survive changes of gate position and width and of the reference used? | C-PROCESSING 3 | p. 3, Fig. 3c |
| P-11 | For the tier-3 claims, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | Abstract, p. 6 to 9 |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | whole paper |
| P-13 | Does each conclusion correspond to a result, stated no more strongly? | C-EVIDENCE 3 | Abstract, p. 9 to 10 |
| P-14 | Does any value lie beyond an established limit (transmission above that of the lossless reference; 4πMeff far from Co)? | C-EVIDENCE 4 | Fig. 4; p. 5 |
| P-15 | Are the same device dimensions and values given everywhere (film size, delay length, wavelength, harmonic frequency, peak heights)? | C-CONSISTENCY 1 | p. 3, Figs. 1, 3, 4 |
| P-16 | Can the derived numbers be recomputed (Kittel fields, SAW frequency from wavelength, transit time against gate)? | C-CONSISTENCY 2 | p. 3, 5, 8 |
| P-17 | Do the figures show what the text says, with readable axes and units? | C-CONSISTENCY 3 | Figs. 2b, 3, 4 |
| P-18 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 3a, 3b; Fig. 4 traces |
| P-19 | How many independent devices, films and sweeps are behind each result? | C-STATISTICS 1 | whole paper |
| P-20 | Is the size of the effect given with an uncertainty and a noise level? | C-STATISTICS 2 | Fig. 4 |
| P-21 | Is the scatter in the traces what the measurement should give? | C-STATISTICS 4 | Figs. 2b, 4 |
| P-22 | Does the time gate select the acoustic transit time of this delay line (length divided by SAW velocity)? Benchmark: Weiler et al. 2011 [C-001] use "a time domain window to cancel the contributions of electromagnetic crosstalk and triple transit interference"; Zhao et al. 2020 [C-004] give gate, delay length and velocity together. | ad hoc (1) | p. 3 |
| P-23 | Does the fundamental frequency equal the Rayleigh velocity divided by the stated wavelength? Benchmark: Zhao et al. 2020 [C-004] obtain 3912 m/s on 127.86° Y-X LiNbO3 from f0 and the wavelength. | ad hoc (1) | p. 3, Fig. 1b |
| P-24 | Is the dependence on the in-plane field angle measured? SAW-driven FMR by a Rayleigh wave has a characteristic angle dependence and vanishes for the field along or perpendicular to k_SAW. Benchmark: Weiler et al. 2011 [C-001]; Dreher et al. 2012 [C-002]; Zhao et al. 2020 [C-004]. | ad hoc (2) | p. 3, Fig. 1a |
| P-25 | Is the sign and size of the transmission change what magnetoelastic coupling gives? The established signature is absorption at resonance. Benchmark: Weiler et al. 2011 [C-001]; Dreher et al. 2012 [C-002]; Gowtham et al. 2016 [C-003]. | ad hoc (2) | Figs. 3, 4 |
| P-26 | Is the width of the SAW-FMR feature comparable with, or larger than, the FMR linewidth of the same film? Benchmark: Zhao et al. 2020 [C-004]. | ad hoc (2) | Fig. 2a, Fig. 4 |
| P-27 | Does the feature follow the Kittel curve over several frequencies (harmonics), each swept through its own resonance field? Benchmark: Weiler et al. 2011 [C-001]; Zhao et al. 2020 [C-004]. | ad hoc (2) | Fig. 4 |
| P-28 | Is the fitted 4πMeff compared with the saturation magnetization of the material, and is the gap explained? Benchmark: Beaujour et al. 2005 [C-007] for Co films. | ad hoc (3) | p. 5 |
| P-29 | Was the FMR measured on the same film, in the same field geometry, as the SAW experiment? | ad hoc (3), unverified judgement (no benchmark source) | p. 4 to 5 |

## Part B: Reference triage

Record checks were made with `verify_citations.py` against Crossref for the 22 references for which a DOI could be assigned in this run, and by a Crossref title search for [16] and [25]. The DOIs were supplied by this review, not by the paper, which prints none.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [1] Weiler et al., PRL 106, 117601 (2011) | Background; prior SAW-FMR transmission work that the novelty claim must be read against; one of [1-12] for the dB formula | p. 1, 2, 6 | not checked by script (Crossref returned HTTP 429); a Crossref title search found the record doi:10.1103/physrevlett.106.117601 with matching title, volume, article number and year | none found | high |
| [2] Dreher et al., PRB 86, 134415 (2012) | Background; theory and experiment of SAW-FMR | p. 1 | matches | none found | high |
| [4] Gowtham et al., PRB 94, 014436 (2016) | Background; back-action of the spin-wave resonance on the SAW | p. 1 | matches | none found | medium |
| [12] Zhao et al., PR Applied 13, 054032 (2020) | Cited for spin pumping and detection of magnetization dynamics "in paramagnetic/ferromagnetic heterostructures", and in [1-12]; by its title it is the closest prior work | p. 1, 6 | matches (last author printed "Hoffman"; record has more authors than listed) | none found | high |
| [13] Kapelrud and Brataas, PRL 111, 097602 (2013) | One of three supports for "spin pumping reduces damping" | p. 1 | matches (title printed "enhaced") | none found | medium |
| [14] Streib et al., PRL 121, 027202 (2018) | Same sentence as [13] | p. 1 | matches | none found | medium |
| [16] Cunha et al., APL 106, 192403 (2015) | Sole reference for the Kittel equation; also "microscopic" magnon–phonon studies | p. 1, 5 | matches (Crossref title search: doi:10.1063/1.4921002) [C-011, record only] | none found | medium |
| [17] same work as [16] | "phonon pumping ... control energy dissipation and access angular momentum" | p. 1 | duplicate of [16] | none found | low |
| [18] Holanda et al., J. Alloys Compd. 617, 639 (2014) | "transfer between electron spin angular momentum and phonon angular momentum" | p. 1 | not checked (no identifier) | — | low |
| [20] Mendes et al., PRB 104, 014408 (2021) | Einstein–de Haas effect | p. 2 | matches [C-010, record only] | none found | low |
| [25] Privorotskii et al., J. Appl. Phys. 50, 7732 (1979) | Interconversion of spin currents and phonons | p. 2 | mismatch: title printed "...in thin Ni films", record (doi:10.1063/1.326804) [C-008, record only] has "...in thick Ni films" | none found | low |
| [27]–[30] | Cited for 4πMeff = 6900 G | p. 5, Fig. 2 caption | [27], [28], [30] match; [29] not checked (no identifier; duplicate of [23]) | none found | medium |

Background, low priority: [3], [5]–[11], [15], [19], [21]–[24], [26]. Of these, [3], [5]–[11], [22], [24] match their records; [8] matches with the first author's name printed "Azovtesev" where the record has "Azovtsev" [C-009, record only]; [15], [19], [21], [23], [26] were not checked (no identifier assigned).

Observations on the list itself, from the titles as printed:

- [16] and [17] are the same work, as are [23] and [29].
- The titles of [16]–[24] and [26]–[30] do not concern the statements they are attached to: for example the Kittel equation is cited to a paper on three-magnon processes in yttrium iron garnet, the Einstein–de Haas effect to a paper on Rashba–Edelstein magnetoresistance, and the effective magnetization of Co to papers on Pt–Co permanent magnets and spin Hall angles. Only titles were seen for these; none was opened.
- The range "[1-12]" is attached to the dB-to-power conversion formula (p. 6).

Incomplete or placeholder citations: none found. Every number cited in the text has an entry.

Relevant work the paper does not cite: none that this review can name and verify beyond the paper's own list. The closest prior work, [12], is in the list but is not discussed.
