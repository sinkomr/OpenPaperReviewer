# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: SHS and melt growth, XRD, Raman, SEM-EDS, Hall transport, chopped-light photoresponse and photodetector figures of merit. Ad hoc items are written for the photodetector analysis, Raman and entropy classification, which carry headline or interpretive claims.

| # | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available or described well enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties, propagated from power, area and current? | C-UNCERTAINTY | R, D, θ, EDS, Table S1 |
| P-3 | Are power meter, illuminated area and instrument offsets calibrated? | C-UNCERTAINTY | Figs. 2, 3 |
| P-4 | Is there a control in which the effect should be absent (masked device, contacts shaded, heating without light)? | C-CONTROLS | Fig. 2 |
| P-5 | Is each ordinary alternative for the signal (photothermoelectric, bolometric, offset drift) tested by a measurement? | C-CONTROLS | p. 4, p. 5 |
| P-6 | Are the net-current extraction and the dark value used for each point described? | C-PROCESSING | Figs. 2(b), 3 |
| P-7 | Does each conclusion match a result, with the same scope? | C-EVIDENCE | abstract, conclusion |
| P-8 | Does more than one kind of measurement support each headline claim? | C-EVIDENCE | H2, H4, H7, H9 |
| P-9 | Do values agree between abstract, text, figures, supplement and listing? | C-CONSISTENCY | whole paper |
| P-10 | Can R, D, ρ and the composition be recomputed from the stated inputs? | C-CONSISTENCY | pp. 4-8 |
| P-11 | Do figure labels and cross-references match the text? | C-CONSISTENCY | Figs. 1-3 |
| P-12 | How many devices and cycles stand behind each result? | C-STATISTICS | Figs. 2, 3 |
| P-13 | Is the scatter consistent with the noise visible in the raw trace? | C-STATISTICS | Figs. 2, 3 |
| P-14 | Is a zero-bias signal in a two-contact device shown to be photovoltaic (built-in field) rather than thermal? Benchmark: Buscema et al., Chem. Soc. Rev. 44, 3691 (2015), arXiv:1506.00679, §2. | ad hoc | H5, H7 |
| P-15 | Is D* based on measured noise, or is the shot-noise limit justified against Johnson noise of the device? Benchmark: same review, §3 (NEP and D*), with the Johnson-Nyquist formula i² = 4kT/R per Hz (textbook, unverified judgement). | ad hoc | H9 |
| P-16 | Is a power-law exponent near 1 used only for what it can discriminate? Benchmark: same review, §2. | ad hoc | p. 5 |
| P-17 | Are Raman modes assigned with the selection rules of the R-3m cell (2A1g + 2Eg)? Benchmark: Shahil et al., arXiv:1201.5678. | ad hoc | p. 4 |
| P-18 | Does the "high-entropy" label follow the site-resolved species count? Benchmark: the paper's own definition, p. 1. | ad hoc | H1 |

No core item was dropped; blinding and randomisation (C-CONTROLS 2) do not apply to a single-device materials measurement.

## Part B: Reference triage

Record check: `verify_citations.py` found all ten records matching; no correction or retraction notice was reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 1 Ando 2013 | TI applications; sole support for the 10^8-10^13 Jones range | pp. 1, 5 | matches | high |
| 3 Yang 2022 | TIs for photodetectors; with [9] source of comparison R values | pp. 1, 5 | matches | high |
| 7 Ivanov 2024 | sole support for TI character by analogy; cited for Bi2Te3-type structure | pp. 2, 3 | matches | high |
| 8 Sahu 2023 | 132 cm⁻¹ mode assignment | p. 4 | matches | medium |
| 9 Huang 2017 | comparison R values | p. 5 | matches | high |
| 10 Yaprintseva 2023 | Bi2Te3-based HEAs are thermoelectrics (D minimum) | p. 5 | matches | medium |
| 6 George 2019 | HEA properties | p. 1 | matches | medium |

Background, low priority, record matches: 2 (Luo 2022), 4 (Osmic 2024), 5 (Raphel 2020).

Incomplete or placeholder citations: none. Ref [8] lacks a page or article number.

Relevant work not cited: Buscema et al. (arXiv:1506.00679) for the separation of photovoltaic, photothermoelectric and bolometric photocurrents, which a zero-bias chopped-light claim needs. The abstract of ref [8] itself, which the paper cites only for a Raman mode, describes a self-biased Bi2SeTe2 photodetector "driven by the photothermoelectric effect"; the paper does not discuss this.
