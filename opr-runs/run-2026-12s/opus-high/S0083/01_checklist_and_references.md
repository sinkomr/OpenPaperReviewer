# Phase 1: Checklist and reference triage

## Part A: Checklist

### Core-card items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data statement p. 13; all figures |
| P-2 | Is the analysis code available, or the analysis described well enough to rewrite it (deconvolution, FFT, bi-exponential decomposition, pump-probe fits)? | C-AVAILABILITY 2 | p. 4, p. 12; Figs. 1–4 |
| P-3 | Does each reported quantity carry an uncertainty, and is its origin stated (48.5 ps, 14.2 ps, 4.4 GHz, 7.5 GHz, 44.6 ps, τph-ph)? | C-UNCERTAINTY 1 | Fig. 1, Fig. 2c, Fig. 4c |
| P-4 | Are uncertainties carried through deconvolution and fitting into the lifetimes and bandwidths? | C-UNCERTAINTY 2 | p. 4; Fig. 4c |
| P-5 | Is the time base and the system response of the sampling set-up calibrated and shown? | C-UNCERTAINTY 3 | p. 4, p. 11–12 |
| P-6 | Is there a control in which the claimed effect should be absent (a same-material Schottky device; illumination away from the junction; Ohmic vs non-Ohmic of the same flake)? | C-CONTROLS 1 | Fig. 2 |
| P-7 | Were steps taken against expectation bias (choice of representative traces, analysis fixed in advance)? | C-CONTROLS 2 | Figs. 1–4 |
| P-8 | For each headline interpretation (super-diffusion, phonon bottleneck), is every ordinary alternative tested by a measurement? | C-CONTROLS 3 | p. 6–10 |
| P-9 | Is each processing step described with its parameters (background subtraction, window, deconvolution, fit model and ranges)? | C-PROCESSING 1 | p. 4, p. 12 |
| P-10 | Are unprocessed traces shown or available for the headline results? | C-PROCESSING 2 | Figs. 1, 3, 4 |
| P-11 | Do the lifetimes, bandwidths and τph-ph survive reasonable changes of processing (window, background, fit model)? | C-PROCESSING 3 | Fig. 1c, Fig. 3, Fig. 4 |
| P-12 | For tier-3 claims (super-diffusion as mechanism; phonon bottleneck as rate-limiting step; phonon engineering paradigm), is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | p. 6–11 |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Fig. 4c |
| P-14 | Does each concluding statement correspond to a result, no more strongly worded? | C-EVIDENCE 3 | Abstract; Discussion p. 10–11 |
| P-15 | Does any value lie beyond established values without comment (hot-carrier lifetimes of tens of ps when cooling is sub-ps; phonon-decay times of 30–65 ps)? | C-EVIDENCE 4 | p. 8–9; Fig. 4c |
| P-16 | Are the same samples and values used throughout (devices, thicknesses, lifetimes)? | C-CONSISTENCY 1 | Abstract, p. 4, p. 6, p. 9, Figs. 1–4 |
| P-17 | Can the derived numbers be recomputed (lifetime → bandwidth; 3-dB point; fluence)? | C-CONSISTENCY 2 | p. 4; Fig. 1 |
| P-18 | Does each figure show what the text says (panel labels, axes, captions)? | C-CONSISTENCY 3 | Figs. 2–4 |
| P-19 | Where panels are separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 1b, 2b, 2c, 3 |
| P-20 | Is the number of independent devices behind each result stated? | C-STATISTICS 1 | Figs. 1–4 |
| P-21 | Are the choices of representative traces and of data shown disclosed? | C-STATISTICS 3 | Figs. 1–4 |
| P-22 | Is the scatter in Figs. 2c, 3e and 4c in keeping with the stated measurement? | C-STATISTICS 4 | Figs. 2c, 3e, 4c |

Dropped: C-STATISTICS 2 (effect sizes vs significance thresholds), because the paper uses no significance test.

### Ad hoc items

Techniques that carry the headline: (i) on-chip time-resolved photocurrent sampling with an LT-GaAs photoconductive switch; (ii) frequency-domain bandwidth from an FFT of the transient; (iii) scanning (position-dependent) photocurrent; (iv) bias-dependent decomposition of the transient; (v) transient reflectance pump-probe; (vi) contact engineering (Ohmic vs Schottky). Items were written for (i), (ii), (iii), (v) and (vi); (iv) is covered by P-9 and P-11.

| Item | Question | Source (benchmark) | Where it applies |
|---|---|---|---|
| P-23 | Time-resolved photocurrent: is the device's own RC (contact/channel resistance × electrode capacitance) estimated and shown to be shorter than the measured decay, and is the system impulse response measured? | ad hoc; benchmark: Wang et al. [7], which estimates device RC time constants (C-003) | p. 4; Fig. 1 |
| P-24 | Excitation density: is the pump fluence stated, and are amplitude and decay time measured vs pump power (linearity; density-dependent hot-carrier / hot-phonon effects)? | ad hoc; benchmarks: Wang et al. [7] used 1–16 µJ cm⁻² and report fluence dependence (C-003); Nie et al. [25] use fluence dependence to identify hot phonons (C-006) | Methods p. 11–12; Figs. 1–4 |
| P-25 | Bandwidth: is "3-dB" the half-power point of the photocurrent spectrum (current ratio 1/√2), and is the FFT window long enough to define the low-frequency reference? | ad hoc; benchmark: standard detector-bandwidth definition, S. M. Sze and K. K. Ng, Physics of Semiconductor Devices, 3rd ed. (Wiley, 2007), photodetector chapter (C-018) — unverified judgement | Fig. 1c; p. 4 |
| P-26 | Contacts: is the Ohmic/Schottky character established by I–V linearity, temperature-dependent barrier extraction or transfer-length measurements on the devices used? | ad hoc; benchmark: Allain et al. [16], review of contacts to 2D semiconductors (C-017) — unverified judgement (record only) | p. 4, p. 6, p. 11 |
| P-27 | Scanning photocurrent: are the spot size and the reflection map stated so that the photocurrent profile can be separated from the beam profile? | ad hoc; benchmark: Zhang et al. [10], scanning photocurrent microscopy of multilayer MoS2 (C-005) | Fig. 2c–d |
| P-28 | Pump-probe: is each fitted decay component assigned to a physical process by a supporting dependence (fluence, temperature, probe energy, thickness model), and is the component identity kept the same across samples? | ad hoc; benchmarks: Nie et al. [25] (C-006); Shi et al. [26] (C-007) | Fig. 4; p. 9, p. 12 |

## Part B: Reference triage

Record checks were made with `verify_citations.py` on the 27 references whose DOI could be found (Crossref record lookup), and by Crossref bibliographic search, OpenAlex journal-volume scans and a web search for the three that could not be matched. No correction, expression of concern or retraction was found on any record.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [14] Block et al., "Observation of giant hot-carrier superdiffusion in semiconductors", Nat. Nanotechnol. 16, 631–636 (2021) | Main support for the super-diffusion mechanism and for Dhot ≫ Dcold | p. 3, 5, 6, 7, 9, 10 | not found (no article at Nat. Nanotechnol. vol. 16 p. 631 in OpenAlex's 227 records of the volume; no Crossref match by title; no web match) | — | high |
| [21] Sung et al., "Long-range hot-carrier transport in two-dimensional semiconductor heterostructures", Nat. Mater. 19, 171–176 (2020) | Support for Dhot ≫ Dcold and duration of super-diffusion | p. 3, 7, 9, 10 | not found (no article at Nat. Mater. vol. 19 p. 171 in 278 OpenAlex records; nearest record by first author, volume and page: Sung et al., Nat. Phys. 16, 171 (2020), on perovskite films) | — | high |
| [28] Wang, Q. et al., "Ultrafast hot-carrier cooling in single-layer MoSe2 and WSe2", ACS Photonics 5, 3105–3112 (2018) | Sole support for faster hot-carrier cooling in MoSe2 | p. 10 | not found (no article at ACS Photonics vol. 5 p. 3105 in 687 OpenAlex records; no Crossref or web match) | — | high |
| [5] Kaasbjerg et al., PRB 85, 115317 (2012) | Source of the acoustic–optical phonon gap (MoS2) and, with [6], of the MoSe2 gap-narrowing statement; also cited for transit scaling and mobility | p. 2, 4, 6, 9, 10, 11 | matches (doi:10.1103/PhysRevB.85.115317; title differs only in markup) | none | high |
| [6] Li et al., PRB 87, 115418 (2013) | Same as [5] | p. 2, 9, 10, 11 | matches (doi:10.1103/PhysRevB.87.115418) | none | high |
| [23] Klemens, Phys. Rev. 148, 845 (1966) | Theoretical basis: Klemens decay | p. 3, 9, 11 | mismatch (authors): cited "et al." but single-author; title, venue, volume, pages, year match (doi:10.1103/PhysRev.148.845) | none | high |
| [24] Ridley, Semicond. Sci. Technol. 4, 1142 (1989) | Theoretical basis: hot-phonon bottleneck | p. 3, 9, 11 | mismatch: title cited as "The hot-phonon effect in low-dimensional semiconductors"; record title "Hot phonons in high-field transport"; single author cited "et al." | none | high |
| [27] Lugli et al., PRB 39, 7852 (1989) | Theoretical basis: phonon re-absorption reservoir | p. 9, 11 | matches (doi:10.1103/PhysRevB.39.7852) | none | high |
| [26] Shi et al., ACS Nano 7, 1072 (2013) | Basis of the pump-probe comparison | p. 9 | matches (doi:10.1021/nn303973r) | none | high |
| [25] Nie et al., ACS Nano 8, 10931 (2014) | Electron–phonon thermalization | p. 9 | mismatch: title cited as "Ultrafast carrier relaxation by intra- and intervalley electron-phonon scattering in monolayer MoS2"; record title "Ultrafast Carrier Thermalization and Cooling Dynamics in Few-Layer MoS2" (authors, venue, volume, pages, year agree) | none | medium |
| [7] Wang, H. et al., Nat. Commun. 6, 8831 (2015) | Cited for µs–ms TMDC response times; prior ultrafast TMDC photoresponse | p. 2, 11 | matches (doi:10.1038/ncomms9831) | none | high (novelty and framing claims lean on it; its title reports the opposite of the use) |
| [15] Massicotte et al., Nat. Nanotechnol. 11, 42 (2016) | Cited for "purely optical techniques cannot probe" electrical extraction; prior ps photoresponse | p. 3 | matches (doi:10.1038/nnano.2015.227) | none | medium |
| [10] Zhang, Y. W. et al., Sci. Rep. 5, 7938 (2015) | Cited for ns tails in Schottky devices; PTE+PV coexistence | p. 3, 6 | matches (doi:10.1038/srep07938) | none | medium |
| [12] Hong et al., Light Sci. Appl. 12, 280 (2023) | Cited for evaporated Ohmic contacts; trap-assisted transients | p. 3, 4, 10, 11 | matches (doi:10.1038/s41377-023-01308-x) | none | medium |
| [16] Allain et al., Nat. Mater. 14, 1195 (2015) | Cited for Ohmic contacts, Schottky barriers | p. 3, 4, 6 | matches (doi:10.1038/nmat4452) | none | medium |
| [17] Auston (1975); [18] Smith et al. (1988) | Basis of the LT-GaAs sampling method and its resolution | p. 3, 4, 10 | match (doi:10.1063/1.88079; doi:10.1109/3.121); [17] cited "et al." but single-author (minor author mismatch) | none | medium |
| [22] Tielrooij et al., Nat. Nanotechnol. 10, 437 (2015) | Hot-carrier photovoltage in graphene | p. 3 | mismatch (title): cited "on a sub-picosecond timescale through efficient carrier thermalization"; record "on a femtosecond timescale through efficient carrier heating" | none | low |
| [19] Preu et al., JAP 109, 061301 (2011) | Cited for zero-bias THz sampling | p. 3 | matches; record title adds "and applications" | none | low |
| [20] Liu et al., Nature 557, 696 (2018) | Cited for zero-bias THz sampling | p. 3 | matches | none | low |

Background, low priority, records match with no notices: [1], [2], [3], [4], [8], [9], [11], [13], [29], [30].

### Incomplete or placeholder citations

- None of the form "[ref]". Several citations are attached to statements they do not obviously concern: [19,20] (a cw photomixer review and a vdW-contact paper) for on-chip THz sampling at zero bias (p. 3); [5] (a mobility calculation) for the distance scaling of transit delays (p. 6); [5,6] (MoS2-only calculations) for MoSe2 (p. 9). These are examined in Phases 3–4.

### Relevant work not cited

- Najafi et al., "Super-diffusion of excited carriers in semiconductors", Nat. Commun. 8, 15177 (2017) (C-015): the directly relevant prior observation of transient carrier super-diffusion (in silicon), with a measured transient diffusivity; a reader would expect it next to [14].
- Added in Phase 7: Zhou et al., "Transient superdiffusion of energetic carriers in transition metal dichalcogenides visualized by ultrafast pump-probe microscopy", Ultrafast Sci. 2022, 0002 (C-019), and Lo Gerfo Morganti et al., "Transient ultrafast and negative diffusion of charge carriers in suspended MoSe2 from multilayer to monolayer", Nat. Commun. 16, 5184 (2025) (C-020): transient super-diffusion of energetic carriers imaged in TMDCs, lasting ≲ 1.5 ps.

## Reading list for Phase 4 (provisional; fixed in Phase 2)

[5], [6], [7], [14], [21], [23], [24], [26], [27], [28].
