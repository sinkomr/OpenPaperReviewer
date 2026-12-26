# Phase 1: Checklist and reference triage

Standard review; no user concerns. Phase 1 was done in the main agent (no sub-agent): the paper is short and the cards few.

## Part A: Checklist

### Cards selected

Core (always): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards whose "applies when" matches:

- T-QUANTUM-TRANSPORT, `references/checklists/physics/condensed-matter/quantum-transport.md` (Coulomb blockade, quantum dots; item 6 is central).
- T-CRYOGENICS-THERMOMETRY, `references/checklists/physics/methods/cryogenics-thermometry.md` (measurements at 20–50 mK; electron temperature).
- T-LOW-NOISE-ELECTRONICS, `references/checklists/physics/methods/low-noise-electronics.md` (small differential conductances; measurement chain unstated).
- T-MODEL-FITTING, `references/checklists/physics/methods/model-fitting.md` (straight-line fits to transition lines; "constant-interaction fit").
- T-REPRODUCIBILITY-ACROSS-SAMPLES, `references/checklists/physics/methods/reproducibility-across-samples.md` (each claim rests on one device).
- T-SCANNING-PROBE, `references/checklists/physics/condensed-matter/scanning-probe-microscopy.md` (c-AFM writing; island sizes stated; only item 8 applies).
- T-THIN-FILM-GROWTH, `references/checklists/physics/condensed-matter/thin-film-growth.md` (PLD-grown CZO film; only items 1 and 7 apply).

Not selected: T-SPIN-QUBITS (no qubit, readout or coherence is measured; relevance to qubits is only argued), T-FIELD-EFFECT-DEVICES (no transistor metrics extracted), T-SAMPLE-ENVIRONMENT (field values are not the basis of a claim beyond Fig. S2), CL-SUPERCONDUCTIVITY (superconductivity is background only).

Techniques with no card: double-quantum-dot charge-stability analysis and electron counting (covered in part by T-QUANTUM-TRANSPORT item 6; ad hoc items below).

### Items

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind Figs. 1–4 available, and where? | C-AVAILABILITY 1 | Data availability statement p. 9 |
| P-2 | Is the analysis (derivatives, line fits, point selection in Fig. 4d, Table S1 extraction) described well enough to repeat? | C-AVAILABILITY 2, C-PROCESSING 1 | Figs. 2–4, Table S1 |
| P-3 | Does each quantity have the same value wherever it appears (orientation (100)/(001), slopes, temperatures, fields)? | C-CONSISTENCY 1 | Abstract, pp. 2–7 |
| P-4 | Can derived numbers be recomputed (Table S1 CΣ, α; lever-arm ratios from Fig. 2 labels; slopes in Fig. 4d)? | C-CONSISTENCY 2 | Table S1, Figs. 2, 4 |
| P-5 | Does each figure show what the text says (regions I/II in Fig. 3; (0,0) region in Fig. 4; "well-resolved" diamonds in Fig. 1)? | C-CONSISTENCY 3 | Figs. 1, 3, 4 |
| P-6 | Is there a comparison in which the claimed effect should be absent (e.g. a far gate showing negligible coupling, to show locality)? | C-CONTROLS 1 | Fig. 2, p. 5 |
| P-7 | Is each ordinary alternative tested by measurement: loss of transport signal vs empty dots; parallel or accidental dots vs intended series double dot; accidental dot for the zero-bias gap? | C-CONTROLS 3 | Figs. 1, 3, 4; p. 8 |
| P-8 | Does more than one independent kind of measurement support the headline claims (e.g. charge sensing plus transport for electron number)? | C-EVIDENCE 2 | Fig. 4 |
| P-9 | Does each conclusion in the abstract and final section correspond to a result in the body, stated no more strongly? | C-EVIDENCE 3 | Abstract, Discussion |
| P-10 | Is the unprocessed conductance shown alongside the derivative maps? | C-PROCESSING 2 | Figs. 2–4 |
| P-11 | Do features survive reasonable changes in processing (derivative, colour scale)? | C-PROCESSING 3 | Figs. 3, 4 |
| P-12 | How many devices and cooldowns were measured, and is each result from a typical or a best device? | C-STATISTICS 1, T-REPRODUCIBILITY-ACROSS-SAMPLES 1 | Whole paper; "across different cooldowns" p. 5 |
| P-13 | Are the representative data and excluded data disclosed? | C-STATISTICS 3 | Figs. 1–4 |
| P-14 | Does each reported quantity (slopes, lever-arm ratios, EC, capacitances) carry an uncertainty, with how it was obtained? | C-UNCERTAINTY 1–2 | Figs. 3, 4; Table S1 |
| P-15 | Are the conditions for Coulomb blockade shown (EC ≫ kT, tunnel resistances ≫ h/e²), with charging energy, lever arm, level spacing extracted, and transport shown to be through the intended dot? | T-QUANTUM-TRANSPORT 6 | Figs. 1, 3, 4; Table S1 |
| P-16 | Where the electron number is claimed, is it established by a charge sensor or other independent count, given that it cannot be read from transport alone when current becomes too small? | T-QUANTUM-TRANSPORT 6 | Fig. 4; abstract |
| P-17 | Is the electron temperature measured or assumed equal to the mixing-chamber temperature? | T-CRYOGENICS-THERMOMETRY 3 | pp. 3, 5, 7 |
| P-18 | Are filtering and thermalization of lines described? | T-CRYOGENICS-THERMOMETRY 5 | Methods |
| P-19 | Is the measurement chain (lock-in or dc, excitation, time constants, which output) stated? | T-LOW-NOISE-ELECTRONICS 5, 6 | Methods (absent) |
| P-20 | Is the fitted model (straight lines; "constant-interaction") stated and matched to what the data resolve, with fit uncertainties? | T-MODEL-FITTING 1, 7 | Figs. 3, 4 |
| P-21 | Are the preparation and handling details that drive device variation given (writing parameters, time between writing and cooldown, decay of written structures)? | T-REPRODUCIBILITY-ACROSS-SAMPLES 4, 5 | Methods |
| P-22 | For c-AFM writing, are tip, environment and the monitoring of the conductance during writing reported? | T-SCANNING-PROBE 8 | Methods |
| P-23 | Are the film growth conditions given or referenced in enough detail to repeat? | T-THIN-FILM-GROWTH 1 | p. 3 |
| P-24 | Is the conducting layer shown to be the CZO/KTO interface and not a substrate effect (e.g. reduced KTO)? | T-THIN-FILM-GROWTH 7 | p. 3 |
| P-25 | In a series double dot with weak interdot coupling, conductance appears only near triple points. Are the observed full-length line families consistent with a series double dot, and is the interdot coupling quantified? | ad hoc; benchmark: van der Wiel et al., Rev. Mod. Phys. 75, 1 (2002), arXiv:cond-mat/0205350 | Figs. 3, 4; p. 8 |
| P-26 | Are the addition energies of the first electrons (bias spectroscopy at the (0,0)→(1,0) and (0,0)→(0,1) transitions) shown, as is usual for a few-electron claim? | ad hoc; benchmark: Hanson et al., Rev. Mod. Phys. 79, 1217 (2007), arXiv:cond-mat/0610433 | Fig. 4 |
| P-27 | Is the relevance to singlet-triplet qubits supported by the needed ingredients (interdot tunnel coupling, (2,0) singlet-triplet splitting, Pauli spin blockade), and is the 12 T field compatible with it? | ad hoc; benchmark: Hanson et al. 2007 | p. 8; abstract |

Items dropped as not applicable: C-CONTROLS 2 (blinding; no allocation in a device experiment), C-STATISTICS 2 and 4 (no significance tests or counted statistics), C-UNCERTAINTY 3 except as P-17 (no instrument calibration claim beyond temperature), C-EVIDENCE 1 and 4 (no tier-3 claims and no value beyond established limits), C-CONSISTENCY 4 (all panels are different devices or conditions; checked visually, no duplication noticed), T-QUANTUM-TRANSPORT 1–5 and 7, T-CRYOGENICS-THERMOMETRY 1, 2, 4, 6, 7, T-LOW-NOISE-ELECTRONICS 1–4, 7, 8, T-MODEL-FITTING 2–6, 8, T-REPRODUCIBILITY-ACROSS-SAMPLES 2, 3, 6, 7, T-SCANNING-PROBE 1–7, T-THIN-FILM-GROWTH 2–6, 8.

## Part B: Reference triage

Record checks: every reference was matched to a DOI or arXiv identifier by a Crossref bibliographic query and then checked with `scripts/verify_citations.py` (59 of 59 `matches`: first author and year agree; titles agree or could not be compared automatically because of markup, and were compared by hand for the references below). Only notice found: ref. [5] (Burkard et al., Rev. Mod. Phys. 95, 025003) carries a Crossref "correction" relation; ref. [5] is background.

### References the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [27] Nethwewala et al., Adv. Mater. Interfaces 11, 2400223 (2024), doi:10.1002/admi.202400223 | Sole support for the claim that gates in sketched STO devices are non-local (17 and 23 µm gates need only ~10× more voltage than 2 µm gates); basis of the motivation for KTO | p. 2 | matches | none | high |
| [59] Meucci et al., arXiv:2611.27428 (2026) | Comparison: related oxide double quantum dot; bears on the novelty claim H7 | p. 9 (Notes) | matches | none | high |
| [52] Schleser et al., Phys. Rev. Lett. 94, 206805 (2005), doi:10.1103/physrevlett.94.206805 | Theoretical/experimental basis of the interpretation of lines inside the diamonds as cotunneling-populated excited states | p. 5 | matches | none | medium |
| [31] Fujii & Sakudo, J. Phys. Soc. Jpn. 41, 888 (1976), doi:10.1143/jpsj.41.888 | Source of a number: KTO permittivity ~5000 at low temperature | p. 2 | matches | none | medium |
| [37] Chen et al., ACS Nano 20, 11949 (2026), doi:10.1021/acsnano.6c01438 | Source of a number (Tc ~0.25 K at CZO/KTO(001)); background for the platform | pp. 2, 3 | matches (title by hand) | none | medium |
| [24] Prawiroatmodjo et al., Nat. Commun. 8, 395 (2017), doi:10.1038/s41467-017-00495-7 | Comparison: zero-bias gaps attributed to negative-U pairing in LAO/STO dots | pp. 2, 8 | matches | none | medium |
| [12] Cheng et al., Nature 521, 196 (2015), doi:10.1038/nature14398 | Comparison: pairing without superconductivity; diamond-doubling transition | pp. 2, 8 | matches | none | medium |
| [58] Geyer et al., J. Appl. Phys. 97 (2005), doi:10.1063/1.1905789 | Sole support for "low microwave loss of KTO" | p. 8 | matches (page/article number missing in the paper's entry) | none | medium |
| [33] Al-Tawhid et al., arXiv:2304.14426 (2023) | One of two supports for strong spin-orbit coupling from the Ta 5d band; title concerns superconducting critical field | p. 2 | matches | none | medium |
| [48] Noro et al., Phys. Rev. Applied 26 (2026), doi:10.1103/mnt5-s859 | Comparison: few-electron ZnO double dots (charge sensing) | p. 3 | matches (no article number in the paper's entry) | none | low |
| [51] De Franceschi et al., PRL 86, 878 (2001) | Basis: cotunneling | p. 4 | matches | none | low |
| [46] Sierant et al., arXiv:2606.06948 | Theory: SWAP in LAO/STO double dots | p. 3 | matches | none | low |

Phase 4 reading list: [27], [59], [52], [31], [37], [24], [58], [33].

### Background, low priority

[1]–[11], [13]–[23], [25], [26], [28]–[30], [32], [34]–[36], [38]–[45], [47], [49], [50], [53]–[57]: all records match. Ref. [5] carries a Crossref correction relation (not checked further; background). Refs. [16], [48], [58] lack page or article numbers in the paper's entries (citation form only).

### Incomplete or placeholder citations

- None of the form "[ref]". Refs. [16], [48], [58] lack page/article numbers; ref. [59] gives the arXiv DOI as URL. Ref. [33] (titled "Enhanced critical field of superconductivity at an oxide interface") is cited for spin-orbit coupling from the Ta 5d band; whether it supports that is checked in Phase 4.

### Relevant work not cited

- W. G. van der Wiel et al., "Electron transport through double quantum dots", Rev. Mod. Phys. 75, 1 (2002), arXiv:cond-mat/0205350. The standard reference for reading double-dot charge stability diagrams in transport (triple points, honeycomb, interdot coupling); a reader would expect it given the paper's interpretation of Figs. 3 and 4. To be verified in Phase 4/7.
