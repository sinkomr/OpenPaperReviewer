# Phase 1: Checklist and reference triage

Run in a single agent (no sub-agent tool was available in this session; see 07_verification.md).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique cards whose applies_when line matches:

- `references/checklists/physics/methods/low-noise-electronics.md` (T-LOW-NOISE-ELECTRONICS): noise spectra, lock-in, small currents.
- `references/checklists/physics/methods/cryogenics-thermometry.md` (T-CRYOGENICS-THERMOMETRY): measurements at 0.1–1.9 K; claims rest on a tip temperature (self-heating, 250 mK).
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): best-device values and comparisons with other laboratories.
- `references/checklists/physics/condensed-matter/electron-microscopy.md` (T-ELECTRON-MICROSCOPY): polycrystalline structure and grain size claimed from TEM/SEM.
- `references/checklists/physics/condensed-matter/scanning-probe-microscopy.md` (T-SCANNING-PROBE): AFM roughness.
- `references/checklists/physics/condensed-matter/thin-film-growth.md` (T-THIN-FILM-GROWTH): film properties and substrate temperature during deposition (thermal evaporation is not named in the card, but items 1, 2 and 7 apply).

Considered and not selected: T-MAGNETIC-IMAGING (the paper reports no images of samples), T-MAGNETOMETRY (no sample moment measured), T-MODEL-FITTING (only a linear Rq–T fit), CL-QUANTUM-SENSING (no claim beyond classical limits).

Techniques without a card: SQUID sensor characterization (transfer function, flux-noise calibration, 1/f flux noise of SQUIDs), and Josephson-junction I–V dynamics/self-heating. Ad hoc items P-28 to P-31 cover them.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | all figures |
| P-2 | Is the analysis (noise referral, transfer function, temperature extraction) described well enough to repeat? | C-AVAILABILITY 2 | Figs. 2–4 |
| P-3 | Does each quantity have the same value wherever it appears? | C-CONSISTENCY 1 | 1 Hz noise (abstract vs text), Ic in Fig. 4, knee frequency |
| P-4 | Can derived numbers be recomputed from given values? | C-CONSISTENCY 2 | period → diameter, nΦ0 ↔ nT conversions |
| P-5 | Does each figure show what the text says? | C-CONSISTENCY 3 | Figs. 1(e), 2(f), 3(c), 4(d,e) |
| P-6 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 2(d,e), 3(a,b), 4 |
| P-7 | Is there a comparison in which the effect should be absent, shown absent? | C-CONTROLS 1 | current-state noise (Fig. 3(a)); current-state step (Fig. 4(c)) |
| P-8 | Were steps taken against expectation shaping data/selection? | C-CONTROLS 2 | choice of sensors and working points |
| P-9 | Is each ordinary alternative to a headline interpretation tested by measurement? | C-CONTROLS 3 | self-heating; flux vs Ic noise; bandwidth roll-off |
| P-10 | Is evidence strong enough for any tier-3 claim? | C-EVIDENCE 1 | none tier 3 |
| P-11 | Does more than one independent kind of measurement support each headline? | C-EVIDENCE 2 | self-heating (time domain + bandwidth) |
| P-12 | Does each abstract/summary conclusion match a result, stated no more strongly? | C-EVIDENCE 3 | Abs-2, Abs-5, Abs-6, summary |
| P-13 | Does any value lie beyond established limits or best values, and is that accounted for? | C-EVIDENCE 4 | 25 nΦ0, 0.5 µΦ0 at 1 Hz |
| P-14 | Is each processing step described? | C-PROCESSING 1 | noise spectra, transfer function, Rq |
| P-15 | Is unprocessed data shown for headline results? | C-PROCESSING 2 | Fig. 3(a) vs 3(b); Fig. 4(f,g) vs 4(h) |
| P-16 | Do features survive reasonable processing changes? | C-PROCESSING 3 | 1 Hz value extraction; transient time 7.5 µs |
| P-17 | Is the number of independent samples stated for each result? | C-STATISTICS 1 | 47 sensors; 2 sensors at 1 Hz; 1 sensor for Fig. 4 |
| P-18 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | 1 Hz comparison; 250 mK |
| P-19 | Are choices of representative data/working points disclosed? | C-STATISTICS 3 | best values; Fig. 2(d,e) selection |
| P-20 | Is scatter consistent with the measurement? | C-STATISTICS 4 | Fig. 2(f) |
| P-21 | Does each quantity carry an uncertainty? | C-UNCERTAINTY 1 | all quantities |
| P-22 | Are uncertainties propagated (transfer-function calibration, area)? | C-UNCERTAINTY 2 | flux/field noise |
| P-23 | Is calibration described (field coil, wire field, thermometers)? | C-UNCERTAINTY 3 | B calibration; Bac; bath temperature |
| P-24 | Is the measurement-chain noise floor stated and compared with the signal? | T-LOW-NOISE-ELECTRONICS 4 | Fig. 3(a) current state; Fig. 2 |
| P-25 | Are amplifier bandwidths and filter/sampling settings stated? | T-LOW-NOISE-ELECTRONICS 3, 6 | 50 kHz instrument bandwidth; spectrum analyzer; lock-in at 1.5 kHz |
| P-26 | Is the gain chain calibrated at the frequency used (rms vs amplitude)? | T-LOW-NOISE-ELECTRONICS 8 | Fig. 4(f) transfer function vs frequency |
| P-27 | Pickup/background at the reference frequency excluded? | T-LOW-NOISE-ELECTRONICS 2 | Fig. 4(f) wire drive |
| P-28 | Which thermometer gives each temperature, and is the sensor (tip) at that temperature? | T-CRYOGENICS-THERMOMETRY 1, 2 | 1.59–1.85 K; 100 mK; apex 5–6 K; 114 K |
| P-29 | Is the device's own temperature measured rather than assumed equal to the bath? | T-CRYOGENICS-THERMOMETRY 3 | self-heating estimate |
| P-30 | Was settling time after temperature/power changes stated? | T-CRYOGENICS-THERMOMETRY 7 | transient curves at different T |
| P-31 | How many devices were made/measured, and are headline values best or typical? | T-REPRODUCIBILITY-ACROSS-SAMPLES 1 | 25 nΦ0; 1 Hz noise; Fig. 4 one sensor |
| P-32 | Do replicates come from independent fabrication rounds? | T-REPRODUCIBILITY-ACROSS-SAMPLES 2 | 47 sensors |
| P-33 | Is spread between sensors related to measured properties? | T-REPRODUCIBILITY-ACROSS-SAMPLES 3 | Fig. 2(f) scatter |
| P-34 | Are preparation details sufficient for another lab? | T-REPRODUCIBILITY-ACROSS-SAMPLES 4 | fabrication section |
| P-35 | Ageing/sample history (In oxidation, thermal cycling)? | T-REPRODUCIBILITY-ACROSS-SAMPLES 5 | sensors |
| P-36 | When improving on other labs' values, are differences in conditions stated and compared with the spread? | T-REPRODUCIBILITY-ACROSS-SAMPLES 6 | Fig. 2(f), Fig. 3(c) comparisons |
| P-37 | TEM specimen preparation described, artefacts excluded? | T-ELECTRON-MICROSCOPY 1 | Fig. 1(d) |
| P-38 | How much of the sample was examined for grain-size/morphology claims? | T-ELECTRON-MICROSCOPY 5 | Fig. 1(c,d) |
| P-39 | SEM conditions and charging? | T-ELECTRON-MICROSCOPY 6 | Fig. 1(c) |
| P-40 | AFM tip and imaging conditions for roughness? | T-SCANNING-PROBE 1, 2 | Fig. 1(e) |
| P-41 | Growth conditions incl. substrate temperature and how measured? | T-THIN-FILM-GROWTH 1 | 114 K; 5–6 K |
| P-42 | Film thickness determined on the films reported? | T-THIN-FILM-GROWTH 2 | In film |
| P-43 | Is the flux-to-signal transfer function calibrated at the frequency and working point at which noise is quoted, and is the effective area derived from the interference period? | ad hoc; benchmark Clarke & Braginski, The SQUID Handbook Vol. 1 (ref 1 of the paper; unverified judgement, not opened) | Figs. 2–4 |
| P-44 | Is input flux noise separated from critical-current (Ic) 1/f noise, e.g. by comparing working points with different ∂V/∂Φ and ∂V/∂I? | ad hoc; benchmark The SQUID Handbook Vol. 1 (unverified judgement, not opened) | Fig. 3 |
| P-45 | Are 1/f flux-noise comparisons made at matched temperature and with the spectral exponent stated, given that the noise depends on temperature? | ad hoc; benchmark Anton et al., PRL 110, 147002 (2013) [C-004] | Fig. 3(c) |
| P-46 | Is self-heating in weak-link (Dayem-bridge) SQUIDs related to the established hot-spot description? | ad hoc; benchmark Hazra et al., PRB 82, 184530 (2010) [C-007] | Fig. 4 |

Dropped card items (plainly not applicable): T-LOW-NOISE-ELECTRONICS 1 (grounding; partly relevant but no claim depends on it — kept implicitly under P-24), 5 (lock-in phase; only Fig. 2(f) uses a lock-in, magnitude only), 7 (harmonics); T-CRYOGENICS-THERMOMETRY 4, 5, 6; T-REPRODUCIBILITY 7 (round robin); T-ELECTRON-MICROSCOPY 2, 3, 4 (no atomic-resolution or diffraction claims); T-SCANNING-PROBE 3–8 (no MFM/KPFM/PFM/C-AFM); T-THIN-FILM-GROWTH 3–6, 8.

## Part B: Reference triage

The paper's references were looked up with `scripts/verify_citations.py` (25 references with an identifier found via Crossref; all 25 records match). No retraction, correction or expression of concern was reported on any record. For ref 33 Crossref also holds a second record titled "DC SQUID series array amplifiers with 120 MHz bandwidth (corrected)" (doi:10.1109/77.947383), a corrected reprint; the paper cites the original record. This does not bear on any claim.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 4 Vasyukov 2013, Nat. Nanotechnol. | comparison/benchmark (nSOT literature in Fig. 2(f)); "commonly observed" NDC | p. 1, Fig. 2(f), p. 4 | matches (doi:10.1038/nnano.2013.169) | none found | high (benchmark for headline comparisons H4, H6) |
| 6 Anahory 2020, Nanoscale | source of number (prior art 42 nΦ0); method basis (cryogenic deposition, shunt); NDC commonly observed | p. 1, p. 2, p. 3, Fig. 2(f), p. 4 | matches (doi:10.1039/c9nr08578e) | none found | high (key number for H3) |
| 29 Sendelbach 2008, PRL | comparison/benchmark, 1 Hz noise | p. 3, Fig. 3(c) | matches | none found | high (H6) |
| 30 Bylander 2011, Nat. Phys. | comparison/benchmark, 1 Hz noise | p. 3, Fig. 3(c) | matches (doi:10.1038/nphys1994) | none found | high (H6) |
| 31 Anton 2013, PRL | comparison/benchmark, 1 Hz noise | p. 3, Fig. 3(c) | matches | none found | high (H6) |
| 32 Zakosarenko 2024, SUST | comparison/benchmark, 1 Hz noise | p. 3, Fig. 3(c) | matches | none found | high (H6) |
| 26 Nagel 2011, APL; 27 Weber 2025, PR Applied | comparison (planar literature in Fig. 2(f)) | Fig. 2(f) | matches | none found | medium |
| 34 Faoro & Ioffe 2008, PRL | theoretical basis for the "simple picture" of 1/f noise | p. 3 | matches | none found | medium |
| 35–37 Bialczak 2007, Sank 2012, Rower 2023 | one of several supports ("universal" bound in qubits) | p. 3 | matches | none found | low |
| 39 Steinbach 2001, PRL | theoretical basis (SQUID current-biased at Josephson frequency) | p. 4 | matches | none found | medium |
| 40 Gubankov 1972, Sov. Phys. Solid State | sole support for heating interpretation reference | p. 5 | not checked (no identifier) | not checked | medium |
| 28 Belevtsev 1981, Sov. J. Low Temp. Phys. | method basis (slow warm-up) | p. 2 | matches (doi:10.1063/10.0030571) | none found | medium |
| 38 Finkler 2012 (thesis, Springer) | basis of RCSJ analysis | p. 4 | not checked (no identifier) | not checked | low |
| 33 Huber 2001, IEEE TAS | method basis (SSAA) | p. 3 | matches | none found (corrected reprint exists, see above) | low |
| 41 Levenson-Falk 2016, SUST | outlook (dispersive readout) | p. 5 | matches | none found | low |

Background, low priority, one line: refs 1, 2 (SQUID Handbook; not checked, no identifier), 3, 5, 7, 8, 9–25 (application papers; refs 3, 5, 7, 8, 9, 18, 19, 24, 25 checked and match; refs 10–17, 20–23 not checked, no identifier given in the paper, background only).

### Incomplete or placeholder citations

None. Ref 5 lists a single author ("K. Bagani") for what Crossref records as a multi-author paper; the record otherwise matches (Cosmetic).

### Relevant work not cited

- Hazra et al., "Hysteresis in superconducting short weak links and µ-SQUIDs", PRB 82, 184530 (2010) (arXiv:1009.2829) and the hot-spot model of Skocpol, Beasley and Tinkham, J. Appl. Phys. 45, 4054 (1974) (doi:10.1063/1.1663912): thermal (self-heating) origin of hysteresis and I–V shape in Dayem-bridge SQUIDs. A reader would expect them alongside the paper's self-heating discussion and its first "implication" (heating-induced hysteresis). Hazra is checked in Phase 4 [C-007]; Skocpol is recorded at metadata level [C-008].
- For the 1 Hz comparison, ref 4 (Vasyukov 2013), which the paper cites elsewhere, reports 1/f noise of order 0.5 µΦ0 Hz−1/2 at 1 Hz in small Pb nSOTs; it is not included in Fig. 3(c). See Phase 4, ref_4.
