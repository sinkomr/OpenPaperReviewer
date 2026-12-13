# Phase 1: Checklist and reference triage

Run in a single agent (no sub-agent tool was available in this session). Standard review: no user concerns, so no items tagged `user`.

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.

Technique and claim cards (paths relative to `references/checklists/`):

- `physics/condensed-matter/superconductivity.md` (CL-SUPERCONDUCTIVITY): the paper reports Tc values, transitions and critical currents.
- `physics/condensed-matter/thin-film-growth.md` (T-THIN-FILM-GROWTH): sputtered films with post-anneal.
- `physics/condensed-matter/xrd.md` (T-XRD): phase identification, FWHM, lattice parameters, phase percentages.
- `physics/condensed-matter/photoelectron-spectroscopy.md` (T-PHOTOELECTRON-SPECTROSCOPY): O 1s, Bi 4f, Cu 2p fits and lattice-oxygen fractions.
- `physics/condensed-matter/transport.md` (T-TRANSPORT): four-terminal R(T).
- `physics/condensed-matter/quantum-transport.md` (T-QUANTUM-TRANSPORT): only item 3 (interference oscillations), for Ic(B) of D3.
- `physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): one sample per condition; device yield; ageing.

Techniques without a card: Josephson weak links / Ic(B) interference in planar high-Tc devices (ad hoc items below); estimation of hole doping in cuprates (ad hoc items); SEM imaging is used qualitatively only (the electron-microscopy card was not opened because no quantitative EM claim is made); FIB patterning (no card; covered by device items).

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, with location and form? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is analysis (fitting of XRD, XPS, dR/dT, Presland) described well enough to repeat? | C-AVAILABILITY 2 | SI S2–S4, S9, S12, S16 |
| P-3 | Does each reported quantity carry an uncertainty, with its origin? | C-UNCERTAINTY 1 | Table 1, Tables S1–S2, Fig. 3 |
| P-4 | Are uncertainties carried into derived quantities (p, microstrain, Aeff)? | C-UNCERTAINTY 2 | SI S12, S2; Eq. 3 |
| P-5 | Is calibration described (XRD angle, XPS energy reference, thermometry)? | C-UNCERTAINTY 3 | SI S2, S9, S20 |
| P-6 | Is there a control comparison where the effect should be absent (bare substrate through anneal; un-patterned film vs device)? | C-CONTROLS 1 | XRD, XPS, devices |
| P-7 | Protection against expectation (selection of representative samples) stated? | C-CONTROLS 2 | Figs. 1–6 |
| P-8 | For each headline interpretation, are ordinary alternatives tested by measurement? | C-CONTROLS 3 | XPS→doping; Ic(B)→Josephson |
| P-9 | Every processing step described (normalization, Gaussian fits of dR/dT, XPS backgrounds)? | C-PROCESSING 1 | Figs. 3, 4, S14 |
| P-10 | Unprocessed data shown for headline results? | C-PROCESSING 2 | Fig. 3, Fig. 4, Fig. 5(d) |
| P-11 | Do features survive reasonable changes to processing (XPS fit model)? | C-PROCESSING 3 | Fig. 3 |
| P-12 | Is evidence in proportion to each claim? | C-EVIDENCE 1 | headline claims |
| P-13 | More than one independent line of evidence for each headline claim? | C-EVIDENCE 2 | oxygen–doping link; Josephson |
| P-14 | Does each abstract/conclusion statement match a body result in scope? | C-EVIDENCE 3 | abstract, p. 12 |
| P-15 | Any value beyond established limits, acknowledged? (Tc,max of Bi-2212) | C-EVIDENCE 4 | SI S12 |
| P-16 | Same quantity, same value across text, tables, figures, SI? | C-CONSISTENCY 1 | Table 1 vs Figs. 4, S14; Tables S1/S2 |
| P-17 | Can derived numbers be recomputed from the values given? | C-CONSISTENCY 2 | Eqs. 3–4; p values; c from 2θ |
| P-18 | Does each figure show what the text says? | C-CONSISTENCY 3 | Figs. 2–5 |
| P-19 | Separate measurements show separate data? | C-CONSISTENCY 4 | Figs. 4, 6, S14 |
| P-20 | Number of independent samples per result stated? | C-STATISTICS 1 | Table 1, devices |
| P-21 | Effect sizes with uncertainties, not only trends? | C-STATISTICS 2 | Tc, ΔTc, FWHM trends |
| P-22 | Choice of shown examples and exclusions disclosed? | C-STATISTICS 3 | Figs. 3(a,b), 4(b), 2(b) |
| P-23 | Scatter consistent with measurement? | C-STATISTICS 4 | Fig. 4(f) points on curve |
| P-24 | Zero resistance within stated resolution, residual given? | CL-SUPERCONDUCTIVITY 1 | Figs. 4, 5, 6 |
| P-25 | Shielding fraction / flux expulsion shown? | CL-SUPERCONDUCTIVITY 2 | whole paper (optional here) |
| P-26 | Thermodynamic signature? | CL-SUPERCONDUCTIVITY 3 | dropped: Bi-2212 superconductivity itself is not in question |
| P-27 | Criterion defining each Tc stated; probes agree? | CL-SUPERCONDUCTIVITY 4 | Table 1, Figs. 4, 6 |
| P-28 | Criterion for critical current stated; field response? | CL-SUPERCONDUCTIVITY 5 | Fig. 5(d), S16 |
| P-29 | Which phase superconducts (2212 vs 2201/Bi2O3)? | CL-SUPERCONDUCTIVITY 6 | p. 9; Table S1 |
| P-30 | Growth conditions complete enough to repeat? | T-THIN-FILM-GROWTH 1 | p. 4; SI S20 |
| P-31 | Thickness determined on the reported films? | T-THIN-FILM-GROWTH 2 | SI S1 |
| P-32 | Film composition (incl. oxygen) measured on the film by a suitable method? | T-THIN-FILM-GROWTH 4 | XPS; Bi volatility claims |
| P-33 | Strain state measured with in- and out-of-plane parameters? | T-THIN-FILM-GROWTH 5 | "tensile strain" claims |
| P-34 | Interdiffusion with substrate measured? | T-THIN-FILM-GROWTH 6 | interdiffusion invoked p. 3, p. 9 |
| P-35 | Substrate contribution excluded (bare STO through anneal)? | T-THIN-FILM-GROWTH 7 | XRD, XPS |
| P-36 | Every peak assigned, with reference patterns? | T-XRD 1 | Figs. 1(a), 2(a) |
| P-37 | Detection limit for phases stated? | T-XRD 2 | Table S1 |
| P-38 | Preferred orientation considered when using intensities? | T-XRD 3 | phase % (SI Eqs. 2–4) |
| P-39 | Angular scale calibrated for lattice parameters/shifts? | T-XRD 4 | Figs. 1(c), 2(c) |
| P-40 | Instrumental broadening removed; size vs strain separated? | T-XRD 5 | SI S2 |
| P-41 | Phase fractions' accuracy assessed? | T-XRD 7 | Tables S1, S2 |
| P-42 | Thin-film claims supported by more than a symmetric scan? | T-XRD 8 | "c-axis oriented", "texture" |
| P-43 | Charging control? | T-PES 1 | SI S9 |
| P-44 | Energy reference and calibration, checked independently? | T-PES 2 | SI S9 (C 1s after Ar⁺ etch) |
| P-45 | Physically constrained peak fits, shown with residuals? | T-PES 3 | Fig. 3, S8, S9 |
| P-46 | Basis of chemical-state assignments? | T-PES 4 | O 1s components, satellite |
| P-47 | Quantification method and homogeneity assumption? | T-PES 5 | lattice-O fraction |
| P-48 | Surface sensitivity and sputter artefacts addressed? | T-PES 6 | Ar⁺ etching |
| P-49 | Sample history and survey spectra? | T-PES 7 | SI S9 |
| P-50 | Terminal configuration and contacts stated? | T-TRANSPORT 1 | SI S20 |
| P-51 | Geometry and conversion to resistivity? | T-TRANSPORT 2 | "lowest normal-state resistance" |
| P-52 | Excitation current and heating checked? | T-TRANSPORT 6 | R(T), Ic(B) |
| P-53 | Interference period vs enclosed area, area stated with uncertainty; periodic vs aperiodic? | T-QUANTUM-TRANSPORT 3 | Fig. 5(d), Eqs. 1–4 |
| P-54 | Number of samples/devices made, measured, showing the effect; best vs typical? | T-REPRODUCIBILITY 1 | Table 1; D1–D6 |
| P-55 | Replicates from independent preparations? | T-REPRODUCIBILITY 2 | "reproducibly engineer" |
| P-56 | Spread related to measured sample properties? | T-REPRODUCIBILITY 3 | Tc vs XPS/XRD on same samples |
| P-57 | Ageing and storage stated? | T-REPRODUCIBILITY 5 | Fig. 6(b) |
| P-58 | For a Josephson weak link: is the I–V shown with a well-defined switching or critical current at the temperature of the Ic(B) data, with the criterion stated? | ad hoc; benchmark: Likharev, Rev. Mod. Phys. 51, 101 (1979) [C-001] | Fig. 5(d), S16 |
| P-59 | Does Ic(B) show the expected interference form (lobes, minima, central lobe twice the side-lobe width, symmetry in ±B) over repeated sweeps? | ad hoc; benchmark: Likharev (1979) [C-001] | Fig. 5(d) |
| P-60 | Is the effective area compared with the device geometry including flux focusing in planar thin-film junctions? | ad hoc; benchmark: Rosenthal et al., Appl. Phys. Lett. 59, 3482 (1991) [C-002] | Eqs. 3–4 |
| P-61 | Is hole concentration determined independently of Tc (e.g. Hall, thermopower, c-axis/oxygen content), or is the Tc-derived p used only as an estimate? | ad hoc; benchmark: Presland et al., Physica C 176, 95 (1991) [C-003]; Obertelli, Cooper and Tallon, Phys. Rev. B 46, 14928 (1992) [C-004] | Fig. 4(f), SI S12 |
| P-62 | Is Tc,max in the Presland relation the material's optimal-doping Tc, rather than the best Tc of the sample set? | ad hoc; benchmark: Presland et al. (1991) [C-003]; Eisaki et al., Phys. Rev. B 69, 064512 (2004) [C-005] | SI S12 Eq. 7 |

Card items dropped as not applicable: CL-SUPERCONDUCTIVITY 3 (kept as P-26 but marked dropped: superconductivity of Bi-2212 is established; no new-superconductor claim); T-THIN-FILM-GROWTH 3 (no in situ monitoring), 8 (no ALD); T-XRD 6 (no refinement); T-PES 8 (no UPS); T-TRANSPORT 3, 4, 5 (no Hall or magnetoresistance); T-QUANTUM-TRANSPORT 1, 2, 4–7 (no plateaus, dots, WL, nonlocal or noise); T-REPRODUCIBILITY 4 (covered by P-30), 6, 7 (no inter-lab comparison).

Ad hoc benchmarks C-001 to C-005 go through verification in Phase 7.

## Part B: Reference triage

Record checks were done with `scripts/verify_citations.py` on 53 references for which a DOI was found by Crossref bibliographic search (input and output kept in the run's scratch directory, not in the review). No correction or retraction notice was reported on any record.

### References the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [52] Presland et al., Physica C 176, 95 (1991) | basis of a method (p from Tc); SI ref (10) | p. 8; SI S12 | matches (full title "…in Bi and Tl superconductors") | none found | high |
| [11] Sterpetti et al., Nat. Commun. 8, 2060 (2017) | source of a number (popt = 0.16, SI ref (6)); comparison for gating; dome | p. 7, p. 8; SI S12 | matches | none found | high |
| [50] Nichols et al., J. Appl. Phys. 115 (2014) | sole support for assigning the 527 eV O 1s component to a Kα3,4 X-ray satellite | p. 7; SI S9 ref (5) | matches (subject: band gaps of low-k organosilicates) | none found | high |
| [49] Mark et al., Phys. Rev. Materials 7, 064803 (2023) | sole support for 2201 compressive / 2212 tensile strain on annealing | p. 5; SI ref (3) | matches; title as printed omits the compound ("Structure and equation of state of from x-ray diffraction…") | none found | medium |
| [48] Gayathri et al., PCCP 23, 12822 (2021) | source of numbers (c = 24.276 Å, 30.56 Å) / phase assignment | p. 4; SI ref (2) | matches | none found | medium |
| [31] Nane et al., J. Alloys Compd. 566, 175 (2013) | one of several supports: XRD/SEM evolution with anneal temperature | p. 4 | matches | none found | medium |
| [24] Eisaki et al., Phys. Rev. B 69, 064512 (2004) | background (multicomponent chemistry); also an outside benchmark for Bi-2212 Tc,max (P-62) | p. 2 | matches; cited title shortened ("…in cuprates" vs "…in bismuth-based copper oxide superconductors") | none found | high (as benchmark for P-62) |
| [53] Tallon et al., PRB 51, 12911 (1995) | comparison (dome) | p. 8; SI ref (14) | matches | none found | low |
| [14] Wang et al., Nat. Commun. 12, 2926 (2021); [51]; [54]; [55] | comparison (dome); SI refs for p method | p. 8; SI S12 | match | none found | low |
| [23] Balestrino et al., Supercond. Sci. Technol. 18, R1 (2005) | one of two supports: synthesis difficulty, Bi volatility | p. 2, p. 3 | not found (no Crossref record with these details) | – | low (background) |
| [33] Koster et al., Rev. Mod. Phys. 84, 253 (2012) | one of two supports: Bi volatility, roughening | p. 2, p. 3 | mismatch: the record at RMP 84, 253 is "Structure, physical properties, and applications of SrRuO3 thin films", not "Structure-property relations in oxide films" | none found | low (background) |
| [56] Uemura (1989); [57] Homes (2004) | background for "phase coherence" statement | p. 8 | match (cited titles paraphrased) | none found | low |

### Background references (low priority)

[1]–[10], [12], [13], [15]–[22], [26], [28]–[30], [32], [35]–[47]: background. Records match except: [25] mismatch (Science 258, 1766 (1992) is Eom et al., "Single-crystal epitaxial thin films of the isotropic metallic oxides Sr1−xCaxRuO3", not "High critical current density … superconducting thin films"); [26] mismatch (year 2001 in the record, 2002 as cited); [27] Krockenberger, Appl. Phys. Lett. 93, 092505 (2008), "Growth of cuprate thin films by MBE" not found as cited; [34] Deville et al., J. Mater. Res. 12, 1875 (1997) not found; [38], [39], [45], [47] mismatch of first author (records list Kishida, Kulakov, Fujiwara and Rajak as first authors). [2] and [29] are books (record matches for [2]; [29] not checked as a whole volume). Cited titles of [3], [9] are paraphrased but the records exist.

### Incomplete or placeholder citations

- [49] title is missing the compound name.
- Several entries use "e. a." or "others" in the author list ([3], [7], [9], [23]–[25], [27], [33], [34], [52], [53], [56], [57]).
- Main-text [see SI] pointers are all resolvable. No "[ref]" placeholders.

### Relevant work not cited

- Obertelli, Cooper and Tallon, Phys. Rev. B 46, 14928 (1992) [C-004]: room-temperature thermopower as an independent estimate of p in cuprates, used widely for thin films where titration is impossible. A reader would expect it because SI S12 states that independent determination of p in films is "experimentally challenging".
