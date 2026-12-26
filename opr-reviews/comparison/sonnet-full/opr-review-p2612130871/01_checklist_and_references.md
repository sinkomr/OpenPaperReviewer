# Phase 1: Checklist and reference triage

## Part A: Checklist

### Cards selected

Core cards (all seven): `core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.

Technique and claim cards, with paths relative to `references/checklists/`:

- `physics/condensed-matter/thin-film-growth.md` (T-THIN-FILM-GROWTH): the paper sputters a 30 nm film and attributes properties to it rather than to the substrate.
- `physics/condensed-matter/xrd.md` (T-XRD): phase identification and orientation rest on one XRD scan (Fig. 1b).
- `physics/condensed-matter/thermal-transport.md` (T-THERMAL-TRANSPORT): the paper attributes a transverse thermoelectric (Nernst) signal to a particular excitation. Only item 7 applies; the others concern steady-state Seebeck, 3-omega, laser flash and zT.
- `physics/methods/sample-environment.md` (T-SAMPLE-ENVIRONMENT): conclusions rest on the field at the sample, on hysteresis between sweep directions, on a coercive field and on a remanent state. Items 1 to 3 apply; strain and atmosphere do not.
- `physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): all results come from one film or a few. Items 1 to 3 apply.

Considered and not selected: CL-EXOTIC-GROUND-STATES (no new ground state is claimed; the octupole order is taken from the literature), T-ULTRAFAST-SPECTROSCOPY (it covers photoluminescence and pump-probe data, not THz emission), T-SPIN-RESONANCE (no inverse-spin-Hall voltage or spin-mixing conductance is derived), T-MAGNETOMETRY (no magnetometry is shown), pulse-characterization and nonlinear-optics (no pulse measurement or nonlinear coefficient is claimed).

Techniques used in the paper with no card: THz emission spectroscopy with electro-optic sampling (ad hoc items P-39 to P-43 below), and azimuthal symmetry analysis of the emitted field.

Dropped card items: thin-film items 3 (RHEED; not used), 5 (strain; no strain claim), 6 (interface abruptness; no claim), 8 (atomic layer deposition); XRD items 4 to 7 (no lattice parameter, crystallite size, refinement or phase fraction is reported); sample-environment items 4 and 5; reproducibility items 4 to 7 are covered by P-24 and P-36; thermal-transport items 1 to 6 and 8.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY 1 | Data availability statement |
| P-2 | Is the analysis described well enough to repeat (odd/even decomposition, peak amplitude definition, fits)? | C-AVAILABILITY 2 | Figs. 2, 3, 4 |
| P-3 | Does each reported quantity carry an uncertainty (coercive field, 34% remanence, 24% and 16%, 190 K kink)? | C-UNCERTAINTY 1 | Figs. 2 to 4; text |
| P-4 | Are uncertainties carried into derived quantities and ratios? | C-UNCERTAINTY 2 | Remanence ratio, retained fractions |
| P-5 | Is each instrument calibrated and described (field, temperature, rotation stage zero, detector response)? | C-UNCERTAINTY 3 | Set-up paragraph |
| P-6 | Is there a comparison where the effect should be absent, and is it absent there (bare substrate, capped film, non-magnetic film)? | C-CONTROLS 1 | Fig. 1c |
| P-7 | Were steps taken against expectation shaping the data (blind analysis, fixed analysis)? | C-CONTROLS 2 | Figs. 3, 4 |
| P-8 | For each headline interpretation, is every ordinary alternative tested by a measurement? | C-CONTROLS 3 | Mechanism and octupole claims |
| P-9 | Is each processing step between raw data and plotted result described? | C-PROCESSING 1 | Peak amplitude, peak-to-peak, odd/even split |
| P-10 | Are unprocessed data shown alongside the processed ones for the headline results? | C-PROCESSING 2 | Figs. 3, 4b |
| P-11 | Do the features survive reasonable changes in processing (time point for the peak, sweep pairing)? | C-PROCESSING 3 | Figs. 2c, 2d, 3 |
| P-12 | For tier-3 claims, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | Mechanism, octupole-versus-moment |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | All headline claims |
| P-14 | Does each conclusion correspond to a specific result, stated no more strongly than that result? | C-EVIDENCE 3 | Abstract, summary |
| P-15 | Does any value lie beyond established limits or far beyond others' best values? | C-EVIDENCE 4 | Net moment, penetration depth |
| P-16 | Does each quantity have the same value wherever it appears? | C-CONSISTENCY 1 | Text against figures |
| P-17 | Can the quoted numbers be recomputed from the values given? | C-CONSISTENCY 2 | 34%, 24%, 16%, 90 degree phase |
| P-18 | Does each figure show what the text says? | C-CONSISTENCY 3 | Figs. 1f, 3b |
| P-19 | Where two panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 2a/2b, 3a/3b |
| P-20 | Is the number of independent samples stated? | C-STATISTICS 1 | Whole paper |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | Figs. 2 to 4 |
| P-22 | Are analysis choices disclosed (which scans are shown, representative data)? | C-STATISTICS 3 | Fig. 3 |
| P-23 | Is the scatter what the measurement should give? | C-STATISTICS 4 | Fig. 3 |
| P-24 | Are growth conditions given (temperature, pressure, rate, target, anneal) and was more than one growth run made? | T-THIN-FILM-GROWTH 1 | Sample paragraph |
| P-25 | How was the 30 nm thickness determined, on the films measured? | T-THIN-FILM-GROWTH 2 | Sample paragraph |
| P-26 | Was composition measured on the film by a method suited to a thin layer? | T-THIN-FILM-GROWTH 4 | ICP statement |
| P-27 | Is the signal shown to come from the film and not the substrate or caps? | T-THIN-FILM-GROWTH 7 | Fig. 1c, 1f |
| P-28 | Is every XRD peak assigned and compared with the reference pattern? | T-XRD 1 | Fig. 1b |
| P-29 | Is the claim of a single phase or of no secondary phase backed by a detection limit? | T-XRD 2 | Fig. 1b, tilted grains |
| P-30 | Where a conclusion rests on relative intensities, was texture accounted for? | T-XRD 3 | Fig. 1b |
| P-31 | Is the epitaxy and orientation claim supported by more than a symmetric 2-theta scan? | T-XRD 8 | Fig. 1b; "epitaxial" |
| P-32 | When a Nernst-type signal is attributed to one source, are other carriers and mechanisms estimated and excluded? | T-THERMAL-TRANSPORT 7 | ANE versus demagnetization, ordinary Nernst |
| P-33 | How was the field at the sample determined, and the remanent field of the magnet treated at 0 T? | T-SAMPLE-ENVIRONMENT 1 | 0 T data, Figs. 1c, 2c, 3a |
| P-34 | Is the field and thermal history stated for each data set (preparation of the remanent state)? | T-SAMPLE-ENVIRONMENT 2 | Fig. 3a, Fig. 4 |
| P-35 | Are sweep direction, range and rate stated and both directions shown? | T-SAMPLE-ENVIRONMENT 3 | Fig. 2c |
| P-36 | How many films were made and measured, and is the shown film the best or a typical one? | T-REPRODUCIBILITY 1 | Whole paper |
| P-37 | Do replicates come from independent growth runs? | T-REPRODUCIBILITY 2 | Whole paper |
| P-38 | Were characterisation data taken on the film that shows the effect? | T-REPRODUCIBILITY 3 | XRD, magnetic order |
| P-39 | Does the paper separate bulk ANE from ultrafast-demagnetization (magnetic dipole) emission, using pump-direction reversal as well as sample flipping, or a waveform or fluence analysis? Benchmark: Feng et al. [35] (C-001). | ad hoc | Mechanism claims B-10, B-11, B-12 |
| P-40 | Is the signal shown to be linear in fluence, with spot size, pump power and absorbed fluence stated? Benchmark: the authors' own measurement of saturation in [32] (C-007). | ad hoc | 0.25 mJ/cm2 statement |
| P-41 | Are the Ex and Ey channels calibrated relative to each other (electro-optic crystal orientation, polarizer response) so that amplitudes of the two can be compared? Benchmark: Seifert et al. [34] (C-014; unverified judgement). | ad hoc | Fig. 3 |
| P-42 | Is the magnetic state of these films (octupole order, weak moment, coercivity, Hall or Nernst response) shown by an independent measurement on the same films? Benchmark: Song et al. [28] (C-004). | ad hoc | Figs. 2, 3; A-03 |
| P-43 | Is the THz amplitude compared quantitatively with the dc anomalous Nernst coefficient and a thermal model? Benchmark: Ikhlas et al. [9] (C-010). | ad hoc | Eq. (1), Fig. 4 |

## Part B: Reference triage

Record checks were made against Crossref and the arXiv API (the script `verify_citations.py` on the 39 references that carry a DOI or arXiv identifier, plus manual searches for references whose title the list does not give). The paper's reference list prints no titles, so a "matches" below means that the first author, year, journal, volume and page or article number as printed agree with the record that Crossref returns for the same author and topic. References [16] (Chin. Phys. Lett. 41, 047502), [19], [21], [36] were found by search and match. Notices: none found for any record except [11] (an erratum, Phys. Rev. B 100, 169907 (2019), is listed by Crossref; not opened).

### References that carry an argument

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [35] Feng et al., Nano Lett. 23, 8171 (2023) | Basis of the gradient argument ("fixed by the pump propagation direction") and of the ferromagnet comparison | p. 2 (flipping, gradient), p. 3 (ferromagnet comparison) | matches | none found | high |
| [43] Song et al., arXiv:2604.00482 (2026) | Source for the kink near 190 K and magnetoelastic distortion; bears on the state of the film at 10 K | p. 3 (Eeven origin), p. 4 (kink) | matches | preprint, no notice | high |
| [27] Liu et al., Sci. Rep. 7, 515 (2017) | Source for TN and net magnetization; also magnetoelastic distortion | p. 1 (TN), p. 2 (net moment), p. 4 (kink) | matches | none found | high |
| [28] Song et al., Adv. Funct. Mater. 34, 2316588 (2024) | Source for octupolar order to low temperature, weak net moment, Zeeman switching | p. 1, p. 2, p. 3 | matches | none found | high |
| [37] Matsuda et al., Phys. Rev. Lett. 130, 126302 (2023) | Source of the 800 nm penetration depth used to claim a bulk gradient | p. 2 | matches | none found | high |
| [22] Zhou et al., Appl. Phys. Lett. 115, 182402 (2019) | Prior Mn3Sn THz emission attributed to magnetic-dipole radiation; the alternative this paper dismisses | p. 1 | matches | none found | high |
| [32] Wang et al., arXiv:2603.21924 (2026) | Window background; order-of-magnitude quenching in heavy metals | p. 2, p. 4 | matches | preprint, no notice | medium |
| [24] Hamara et al., Commun. Phys. 6, 320 (2023) | Photon-drag alternative, excluded by pump polarization | p. 1, p. 2 | matches | none found | medium |
| [40] Li et al., Nat. Commun. 14, 1642 (2023) | Basis of the spin-canting interpretation of the hard-axis response | p. 3 | matches (Mn3Sn) | none found | medium |
| [9] Ikhlas et al., Nat. Phys. 13, 1085 (2017) | Basis of the octupole-driven ANE and of 180 degree switching | p. 1, p. 3 | matches | none found | medium |
| [29] Raju et al., Phys. Rev. Mater. 8, 014204 (2024) | Source for the (0001)-normal film orientation and octupolar order | p. 1, p. 2 | matches | none found | medium |
| [38] Beaurepaire et al.; [39] Lan et al. | Dismissal of demagnetization radiation | p. 2 | match | none found | medium |
| [41] Yordanov et al.; [42] Niida et al. | Candidate origins of Eeven | p. 3 | match | none found | low |
| [33] Pettine et al. | Photogalvanic exclusion | p. 2 | matches | none found | low |

### Background references

[1], [2], [3], [4], [5], [6], [7], [8], [10], [12], [13], [14], [15], [16], [17], [18], [19], [20], [21], [23], [25], [26], [30], [31], [34], [36], [44]: background, low priority. All records match as described above. [11] matches; Crossref lists an erratum for it. [26] (Krén and Kádár, 1970) matches and was not opened. [30] and [31] match; [31] is the Surf. Sci. 605, 89 (2011) record "Formation of hydroxyl and water layers on MgO films studied with ambient pressure XPS" and was not opened.

### Incomplete or placeholder citations

None found. Two references are preprints that were posted shortly before this paper ([32], [43]). Reference [32] is printed with a category abbreviation "cond-mat.meshall", an apparent typesetting break of "cond-mat.mes-hall"; cosmetic.

### Relevant work not cited

None that I can name from sources I opened. In particular the review did not find an earlier terahertz emission study of Mn3Ga single layers (a four-query OpenAlex title search on 2026-12-14 returned none); the search was brief and does not establish that none exists.

### Reading list for Phase 4

[35], [43], [27], [28], [37], [22], [32], [24], [40], [9], [29] (the last at abstract level only, because its full text was not reachable).
