# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses for its headline: (1) vertical tunneling spectroscopy through an h-BN barrier into few-layer graphene (FLG), with simultaneous dual-gating (ad hoc items P-24, P-25); (2) dual-gate electrostatic calibration of moiré filling factor and displacement field (P-26); (3) identification of correlated and charge-ordered insulators from the T and B dependence of a conductance minimum (P-27); (4) continuum band-structure and Hubbard-parameter estimates (P-28). Items were written for all four. Dropped core items: none; every core card applies (the paper quotes derived quantities, processes data after acquisition and is empirical).

Core cards (every item of every card in `INDEX.md`):

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind Figs. 3–4 available, and does the paper say where? | C-AVAILABILITY.1 | Data statement (none); Figs. 3–4 |
| P-2 | Is the analysis (numerical differentiation, ν and D mapping, minimum tracking, Středa simulation) described precisely enough to repeat? | C-AVAILABILITY.2 | p. 2–4; S3, S4 unsupplied |
| P-3 | Does each headline quantity carry an uncertainty (k, d0, ε, ν and D positions, the 12 K scale, dip depth, angles)? | C-UNCERTAINTY.1 | p. 1–4 |
| P-4 | Are uncertainties of d0, ε and k carried into ν and D? | C-UNCERTAINTY.2 | p. 3 |
| P-5 | Is the calibration of ν = 0, ν = 1 and D = 0 described: reference, procedure, how it enters? | C-UNCERTAINTY.3 | p. 3; S3, S4 unsupplied |
| P-6 | Is there a control in which the effect should be absent (region without bilayer, no cutting layer, non-moiré bilayer, non-resonant bias sign)? | C-CONTROLS.1 | Figs. 2–4; S2 unsupplied |
| P-7 | Were steps taken against expectation shaping the data (feature selection, box placement, minimum tracking, choice of line cuts)? | C-CONTROLS.2 | Figs. 3b, 4a, 4c–e |
| P-8 | Is each ordinary alternative (single-particle band edges, resonant-tunnelling features, probe-FLG DOS, contact effects) tested by a measurement? | C-CONTROLS.3 | H2–H5, H8 |
| P-9 | Is each step from raw I–V to the plotted dI/dV described (differentiation, smoothing, offsets, a.u.)? | C-PROCESSING.1 | p. 2; Fig. 4a |
| P-10 | Are unprocessed I–V data shown for the ν = 3/4 feature? | C-PROCESSING.2 | Fig. 3b only |
| P-11 | Do the features survive reasonable changes of differentiation and ν-mapping parameters? | C-PROCESSING.3 | Fig. 3a, 4b |
| P-12 | Is the evidence for the tier-3 claim (H7, "establish ... as a tool") stronger than for a routine one? | C-EVIDENCE.1 | Abstract |
| P-13 | Does more than one independent kind of measurement support each headline claim (e.g. transport, compressibility, optics on the same states)? | C-EVIDENCE.2 | H2, H3, H6, H8 |
| P-14 | Does each conclusion in the abstract and conclusion trace to a result stated no more strongly? | C-EVIDENCE.3 | Abstract; p. 5 |
| P-15 | Does any value lie beyond a limit or far from reported values (W, U versus [20]; NDC; ν = 1 persisting to 100 K)? | C-EVIDENCE.4 | p. 1–2; Fig. 3b; Fig. 4a |
| P-16 | Are the same samples and values stated everywhere (angles, devices of Fig. 4a/d/e, D values, W)? | C-CONSISTENCY.1 | Abstract; p. 1, 3, 4; Fig. 1c |
| P-17 | Can quoted numbers be recomputed (moiré density from angle and capacitance, Středa slopes, temperature scale)? | C-CONSISTENCY.2 | p. 3; Fig. 4 |
| P-18 | Does each figure show what the text says (axis units, ν range, features named)? | C-CONSISTENCY.3 | Figs. 3b, 4 |
| P-19 | Do panels presented as separate measurements show different data? | C-CONSISTENCY.4 | Figs. 3b vs 4a; 4c vs 4d–e |
| P-20 | Is the number of independent samples stated, and its unit (devices, cooldowns, spots)? | C-STATISTICS.1 | Two devices |
| P-21 | Are effect sizes given with uncertainties (dip depths, T scale, slopes)? | C-STATISTICS.2 | Figs. 3b, 4b, 4d–e |
| P-22 | Are choices disclosed (which D for Fig. 4a, which line cuts, how markers were chosen, hand-drawn boxes)? | C-STATISTICS.3 | Figs. 3–4 |
| P-23 | Is the scatter in the data consistent with the stated measurement (Fig. 4b jitter versus the claimed turning point)? | C-STATISTICS.4 | Fig. 4b |

Ad hoc items (each with a benchmark that goes through verification):

| Id | Question | Source | Where |
|---|---|---|---|
| P-24 | Are resonant-tunnelling and negative-differential-conductance features that arise in graphene/h-BN tunnelling devices (alignment of electrode spectra, in-plane momentum conservation) separated from density-of-states features of the channel? Benchmark: Britnell et al., Nat. Commun. 4, 1794 (2013), opened (C-005). | ad hoc | Fig. 3b; ν = 1 feature |
| P-25 | Is the energy window and the voltage actually dropped across the barrier stated, so that dI/dV can be read as a spectral quantity when V_Probe also changes the density? Benchmark: Jung et al., Nano Lett. 17, 206 (2017), abstract opened (C-003); a tunnelling device simulation is how that work validates its spectra. | ad hoc | p. 2–3 |
| P-26 | Is the filling factor calibrated independently of the feature assigned ν = 1 (moiré density from twist angle and capacitance, or a field-dependence check)? Benchmark: Wu et al. (ref. [20]) compute n0 = 1/A from the twist angle and compare it with the ν = 1 peak (C-001). | ad hoc | p. 3 |
| P-27 | For a charge-ordered fractional insulator, is there evidence beyond a conductance minimum: a thermal or incompressibility gap with its own T scale, candidate-lattice energetics, and a field dependence consistent with the proposed order? Benchmark: Xu et al., Nature 587, 214 (2020), preprint full text opened (C-004). | ad hoc | Fig. 4a–b, 4d–e; p. 5 |
| P-28 | Are the quoted W and U consistent with the plotted continuum bands and with the correlation energy scale reported for the same material? Benchmark: ref. [20] (C-001). | ad hoc | p. 1–2; Fig. 1c |

## Part B: Reference triage

Record check: the 17 references with a DOI that I could resolve were checked with `verify_citations.py` (Crossref): all 17 `matches` (first author and year). No reference in the paper gives a title, so titles were compared by hand against the found records. Notices: ref. [20] carries a publisher "Correction" dated 2025-07-25 (Crossref record of doi:10.1103/physrevlett.131.256201; the correction text could not be opened because aps.org returned a bot check); ref. [37] carries a Crossref correction (doi:10.1038/s41699-020-00163-3). Neither is relied on for a headline numerical value except [20] (see below). Titles of record: [3] "Correlated insulating states at fractional fillings of moiré superlattices"; [20] "Giant Correlated Gap and Possible Room-Temperature Correlated States in Twisted Bilayer MoS2"; [33] "Quantum capacitance devices"; [34] "Direct Probing of the Electronic Structures of Single-Layer and Bilayer Graphene with a Hexagonal Boron Nitride Tunneling Barrier".

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [20] Wu et al., PRL 131, 256201 (2023) | Basis of "rich correlated electron dynamics" in near-AB tMoS2; sole support that the ν = 1 feature is "the previously reported Mott insulating state" | p. 1 (intro), p. 3 | matches | publisher correction 2025-07-25, text not opened | high |
| [33] Luryi, APL 52, 501 (1988) and [34] Jung et al., Nano Lett. 17, 206 (2017) | Together the sole support for the "QWRTD architecture" | p. 2 | matches (both) | none found | high |
| [3] Xu et al., Nature 587, 214 (2020); [9] Regan et al., Nature 579, 359 (2020); [10] Li et al., Nature 597, 650 (2021) | Support for the generalized Wigner crystal interpretation | p. 3 | matches (all) | none found | medium ([3] read; [9], [10] not read) |
| [7] Wu et al., PRL 121, 026402 (2018) | Theoretical basis: single-band Hubbard model for TMD valence moiré bands | p. 1 | matches | none | low |
| [22]–[25] (Wang 2019 [22] resolved; [23]–[25] no identifier given) | Support that Schottky barriers at the TMD conduction band hinder planar transport | p. 2 | [22] matches | none | low |
| [26]–[29], [11], [30]–[32] | Twist-angle and D inhomogeneity in large devices; scanning probes cannot have top gates | p. 2 | [26], [28], [29] match | none | low |

Background and low priority, one line: [1], [2], [4]–[6], [8], [12]–[19], [23]–[25], [27], [31], [32] are background (some without an identifier I could resolve; marked not checked); [1], [2] match. Refs. [35]–[38] (Wang 2013, Lau 2022, Laturia 2018, Pierret 2022) match their records but are not cited in the main text; the TeX source comment says they are cited only in the Supplemental Material.

Incomplete or placeholder citations in the text:
- [21] reads "See Supplemental Material at [URL will be inserted by publisher]"; no supplementary material was supplied.
- [6], [13], [14] and [24] have no volume or page ("Nature, 1 (2023)", "Nature Electronics, 1 (2024)").
- Duplicate entries: [4]=[14] (Zeng et al.), [5]=[13] (Cai et al.), [16]=[32] (Foutty et al.), [28]=[30] (Wong et al.).
- The statement "we use a thin-h-BN relative permittivity of 3.3" has no citation in the main text, while two permittivity references ([37], [38]) are listed but cited only in the Supplemental Material.

Relevant work not cited: Britnell et al., "Resonant tunnelling and negative differential conductance in graphene transistors", Nat. Commun. 4, 1794 (2013), doi:10.1038/ncomms2817 (C-005). A reader would expect it because it shows that vertical graphene/h-BN/2D tunnelling devices produce a current peak followed by negative differential conductance from electrode-spectrum alignment and momentum conservation, which is the kind of feature in the paper's Fig. 3b.

Reading list for Phase 4 (fixed after Phase 2): [20], [33], [34], [3], and Britnell et al. (outside source for P-24).
