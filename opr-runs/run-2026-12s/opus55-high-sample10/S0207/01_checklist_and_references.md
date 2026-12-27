# Phase 1: Checklist and reference triage

## Part A: Checklist

No user concerns (standard review, intake not asked: automated run).

### Core-card items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results (Figs. 3 and 4) available, with an identifier? | C-AVAILABILITY 1 | p. 10 data statement |
| P-2 | Is the analysis (spectral-position extraction, ΔE_M-O expression) described well enough to repeat? | C-AVAILABILITY 2 | p. 7; Fig. 3b |
| P-3 | Does each reported quantity (Δλ, 74 cm⁻¹, ΔE_M-O, ΔE_αβ, H_EB) carry an uncertainty, with its origin? | C-UNCERTAINTY 1 | Figs. 3, 4; p. 5, 7, 8 |
| P-4 | Are uncertainties carried into ΔE_M-O and ΔE_αβ, including the constants used? | C-UNCERTAINTY 2 | p. 5, 7 |
| P-5 | Are the spectrometer wavelength axis, the Raman wavenumber axis and the field calibrated, and how? | C-UNCERTAINTY 3 | p. 4–5, 8 |
| P-6 | Is there a control in which the field-induced shift should be absent (non-magnetic reference, NiO-only, Py-only, H reversed), and is it shown to be absent? | C-CONTROLS 1 | Figs. 3, 4 |
| P-7 | Were steps taken against expectation (ordering of field values, blind analysis), or is it stated that none were? | C-CONTROLS 2 | Figs. 3b, 4b |
| P-8 | For each headline interpretation, are ordinary alternatives (heating, drift, spot change, Py magneto-optics, instrument artefact) excluded by a measurement? | C-CONTROLS 3 | p. 7–9 |
| P-9 | Is each processing step between raw spectra and Figs. 3a, 3b, 4b described (background, normalisation, smoothing, peak finding)? | C-PROCESSING 1 | Figs. 3, 4 |
| P-10 | Are unprocessed spectra shown or available for the headline results? | C-PROCESSING 2 | Figs. 3, 4 |
| P-11 | Do the peak positions survive reasonable changes in processing (fit range, model)? | C-PROCESSING 3 | Fig. 3b |
| P-12 | Is the evidence for tier-3 claims (400 nm shift; 74 cm⁻¹ 2M shift at 0.5 T; field control of magnon energy) strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | Headline claims |
| P-13 | Does more than one independent kind of measurement support each headline claim, and are Figs. 3 and 4 independent? | C-EVIDENCE 2 | Figs. 3, 4 |
| P-14 | Does each conclusion in the abstract and summary match a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract; p. 9 |
| P-15 | Does any value lie beyond an established limit (10^7 eV; 9 meV shift from a 0.06 meV Zeeman energy; 400 nm shift), and is this acknowledged? | C-EVIDENCE 4 | p. 1, 5, 7, 8 |
| P-16 | Are the same samples, fields and values used everywhere (5 vs 5.2 kOe; 1.1 vs 1.6 × 10^7 eV; 74 vs plotted shift)? | C-CONSISTENCY 1 | p. 6–9 |
| P-17 | Can the derived numbers (ΔE_M-O, ΔE_αβ, 74 cm⁻¹ ↔ 400 nm, exp(−200/7)) be recomputed from the stated inputs? | C-CONSISTENCY 2 | p. 5, 7, 8 |
| P-18 | Does each figure show what the text says (axes, units, labels), in particular a "reflection" spectrum at 4–12 µm from a 532 nm source? | C-CONSISTENCY 3 | Figs. 2b, 3a |
| P-19 | Where Fig. 3 and Fig. 4 are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 3a, 4b |
| P-20 | Is the number of independent samples and of repeated measurements stated for each result? | C-STATISTICS 1 | all results |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | p. 7–9 |
| P-22 | Are the choices of which spectra are shown as "representative" disclosed? | C-STATISTICS 3 | Fig. 4a "representative" |
| P-23 | Is the scatter of the data what the measurement should give (Fig. 3b points vs Fig. 3a noise and width)? | C-STATISTICS 4 | Fig. 3b |

No core-card item was dropped. P-7 is optional for this kind of physics experiment (a missing blinding step is a note, not a reason to lower a verdict).

### Ad hoc items

Techniques used: (1) optical/magneto-optical spectroscopy in reflection ("magneto-optical magnetometry"); (2) Raman spectroscopy of phonons and two-magnon scattering under a magnetic field; (3) MOKE hysteresis and exchange bias; (4) XRD and SEM/EDS; (5) magnon/spin-transport arguments for NiO. Ad hoc items were written for (1), (2) and (5), the techniques the headline depends on. (3) and (4) are routine characterization and are covered by the core items.

| Item | Question | Source | Benchmark | Where it applies |
|---|---|---|---|---|
| P-24 | Does the detected spectral range correspond to the stated light source and detector, and is the spectrometer's wavelength axis what is plotted? | ad hoc (MO spectroscopy) | none that could be opened in this run: unverified judgement | p. 4–5; Fig. 3a |
| P-25 | Are magnon energies used in the analysis consistent with established NiO values (zone-centre modes ≈1.07 THz and ≈0.14 THz)? | ad hoc (magnons) | Satoh et al., PRL 105, 077402 (2010) [C-002] | p. 5; Fig. 2b |
| P-26 | Are Raman band positions consistent with established room-temperature NiO values (2M ≈ 1490 cm⁻¹; 2P ≈ 720, 894, 1084 cm⁻¹), and is the wavenumber axis calibrated? | ad hoc (Raman) | Kaur et al., arXiv:2412.03047 (2024) [C-005] | p. 8; Fig. 4 |
| P-27 | Is a field-induced shift of a magnetic excitation compared with the Zeeman energy scale (g μ_B H), using correct constants? | ad hoc (Raman/magnons) | CODATA 2022 [C-001] | p. 7, 8 |
| P-28 | Are spin-current decay lengths in NiO taken from a measurement in NiO, applied within its thickness range? | ad hoc (spin transport) | Wang et al., PRL 113, 097202 (2014) [C-003] | p. 5, 8 |

## Part B: Reference triage

Record checks were made with `scripts/verify_citations.py` on 35 references for which a DOI could be assigned (APS DOIs built from journal, volume and page; other DOIs found through Crossref and checked by the script). All 35 records match on first author and year; the script compares titles by hand only, and the record titles are given below where they bear on the use. No correction, expression of concern or retraction was reported for any of them.

### References the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [32] Wadley et al., Science 351, 587 (2016) | Sole source of a number (NiO spin decay length ≈7 nm); also cited for NiO magnon non-degeneracy and for non-reciprocal optics | p. 5 (×3), p. 6 | matches; record title "Electrical switching of an antiferromagnet" | none found | high |
| [22] (= [14]) Arana et al., PRB 102, 104405 (2020) | Sole support for "finite magnon energy splitting exists even for n = k/km = 0" | p. 5 | matches; record title "Unraveling intricate properties of exchange-coupled bilayers by means of broadband ferromagnetic resonance an[d …]" | none found | high |
| [33] Satoh et al., Nat. Photon. 9, 25 (2014) | One of two supports for NiO mode non-degeneracy; cited for ultrafast dynamics | p. 2, 5 | matches; record title "Writing and reading of an arbitrary optical polarization state in an antiferromagnet" | none found | medium |
| [41]–[50] (range) | Sole support for the ΔE_M-O expression | p. 7 | see individual entries | — | high (as a set; see [44], [47], [49], [50]) |
| [44] Cheng, Xiao, Brataas, PRL 116, 207603 (2016) | Sole support for "NiO has been demonstrated to generate terahertz-frequency radiation in spin-torque nano-oscillators via magneto-optical interactions"; part of [44–50] | p. 3, 6, 7 | matches; record title "Terahertz Antiferromagnetic Spin Hall Nano-Oscillator" | none found | high |
| [47] Lin et al., PRL 116, 186601 (2016) | One of several supports for magnetoplasmonic analogy ([44–50], [47–50]) and the ΔE_M-O expression | p. 6, 7 | matches; record title "Enhancement of Thermally Injected Spin Current through an Antiferromagnetic Insulator" | none found | medium |
| [49] Hildever et al., Appl. Opt. 63, 4518 (2024) | Sole support for "the effect is purely of magnetonic origin and that its detection arises from magneto-optical interactions" | p. 6, 7, 9 | matches; record title "Transferring optical characteristics into magnetic matter through magneto-optical interactions" | none found | high |
| [50] Rezende et al., PRB 102, 054435 (2020) | Basis of the Raman method ("following the methodology described in Refs. [39] and [50]"); part of [44–50] | p. 6, 7, 8 | matches; record title "Magnon dispersion relations in the noncollinear antiferromagnet …" | none found | high |
| [39] Satoh et al., PRL 105, 077402 (2010) | Basis of the Raman method (with [50]); cited for THz dynamics and magnon modes | p. 2, 5, 8 | matches; record title "Spin Oscillations in Antiferromagnetic NiO Triggered by Circularly Polarized Light" | none found | medium |
| [51]–[54] | Raman band assignments; 2M origin in superexchange | p. 8 | [51] matches ("Effect of Dipolar Interaction on the Antiferromagnetic Resonance Spectra of NiO"); [52] matches ("Short-Range Magnon Excitation in NiO Nanoparticles"); [53], [54] not checked (Crossref query rate-limited) | none found | medium |
| [24]–[26] | Exchange bias indicates AF order (Fig. 1d) | p. 3 | [24] (= [12]) matches ("Thermal Control of the Intrinsic Magnetic Damping in a Ferromagnetic Metal"); [25] matches; [26] matches | none found | low |
| [21]–[30] (range) | Source of γ | p. 7 | individual entries match | none found | low (a constant; checked against CODATA instead) |

### Background references (low priority)

[1], [2], [5]–[11], [13], [15], [16], [20], [23], [25]–[28], [31], [34]–[36], [38], [40], [42], [51], [52]: records match. Not checked (no identifier given, Crossref match not found or not trusted): [17]/[48], [18], [19], [21], [30], [31], [37], [41], [43], [46], [53], [54], [55]. For [37] and [46] the Crossref best match was a different paper, so those records remain unconfirmed.

Record titles that do not fit their in-text use (metadata only; content not read): "[32–36]" for non-reciprocal optics points to [34] "Magnetic Structures of MnO, FeO, CoO, and NiO", [35] "Measurement of Spin-Wave Dispersion in NiO by Inelastic Neutron Scattering …", [36] "Ferromagnetic resonance linewidth in thin films coupled to NiO"; "[32, 34–41]" for NiO spin transport points mostly to works on magnetic structure and THz dynamics.

### Incomplete or placeholder citations

- References [3] and [4] are cited ("[1–11]", p. 2) but have no entry in the list.
- Duplicated entries under two numbers: [12] = [24]; [14] = [22]; [17] = [48]; [20] = [29]; [23] = [45].
- [23]/[45] gives volume "1" for Advanced Materials Interfaces 2202143 (2023); [17]/[48] and [46] give no page or article number.
- In-text numbering appears to follow a different reference list in places: "[32, 33]" and "[32–36]" (p. 5–6), "[29, 30]" for magnon-mode spin currents, "[21-30]" for γ.

### Relevant work not cited

- Established zone-centre magnon frequencies of NiO (≈1.07 THz and ≈0.14 THz), e.g. Satoh et al. 2010 — cited by the paper as [39] but not for these values, and not used to check ΔE_αβ [C-002].
- Room-temperature Raman positions of NiO 2P and 2M bands in thin films, e.g. Kaur et al. 2024 [C-005], against which the reported positions could be checked.
- A measured NiO spin-decay length, e.g. Wang et al. 2014 (cited as [25] but not for this number) [C-003].

## Reading list (fixed after Phase 2)

[32], [22], [44], [47], [49], [50], [39]; plus the review's own sources C-001 (CODATA 2022), C-003 (Wang et al.), C-005 (Kaur et al.).
