# Phase 1: Checklist and reference triage

Run as a single agent (no sub-agent tool was available in this session); the cards were selected and read by the main agent.

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.

Technique and claim cards:

- CL-SUPERCONDUCTIVITY, `references/checklists/physics/condensed-matter/superconductivity.md` (Tc, critical currents and fields).
- T-TRANSPORT, `physics/condensed-matter/transport.md` (four-terminal I–V, resistivity, excitation and heating).
- T-THIN-FILM-GROWTH, `physics/condensed-matter/thin-film-growth.md` (sputtered films and bilayers, thickness calibration, interface).
- T-ELECTRON-MICROSCOPY, `physics/condensed-matter/electron-microscopy.md` (SEM edges, STEM cross-section).
- T-SCANNING-PROBE, `physics/condensed-matter/scanning-probe-microscopy.md` (MFM of stripe domains).
- T-MAGNETOMETRY, `physics/condensed-matter/magnetometry.md` (in-plane M(H) loop).
- T-CRYOGENICS-THERMOMETRY, `physics/methods/cryogenics-thermometry.md` (measurements at 3–3.85 K in a cryocooler, temperature dependence).
- T-LOW-NOISE-ELECTRONICS, `physics/methods/low-noise-electronics.md` (2 µV criterion near the noise floor; only item 4 applies).
- T-SAMPLE-ENVIRONMENT, `physics/methods/sample-environment.md` (remanent-state preparation, residual field at zero applied field).
- T-REPRODUCIBILITY-ACROSS-SAMPLES, `physics/methods/reproducibility-across-samples.md` (one bridge per sample shown; "at least two microbridges").

Techniques used without a dedicated card: the superconducting diode effect / vortex rectification itself, and depairing-current estimation. Ad hoc items P-27 and P-28 cover these.

### Items

| # | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind Figs. 5–7 available, and where? | core/availability 1 | Data availability statement |
| P-2 | Is the analysis (Ic extraction by log–log extrapolation, error propagation) described well enough to repeat? | core/availability 2, core/processing 1 | Sec. 2, Fig. 6 caption |
| P-3 | Does each quoted Ic, η, Tc carry an uncertainty and its origin? | core/uncertainty 1–2 | Text values in Secs. 3.3–3.4; Fig. 6 error bars |
| P-4 | Is there a control in which the diode effect should be absent (single layers; θ = 0°/180°) and is it shown to be absent? | core/controls 1 | Fig. 4, Fig. 5 (III), Fig. 6 |
| P-5 | Are ordinary alternatives to a magnetic-texture origin (geometric/edge asymmetry, lead geometry, residual applied field, self-field, heating) tested by measurement? | core/controls 3 | Secs. 3.2–3.3 |
| P-6 | Does each abstract/conclusion statement correspond to a body result, no stronger? | core/evidence 3 | Abstract, Sec. 4 |
| P-7 | Is there more than one line of evidence for the vortex/stray-field mechanism? | core/evidence 2 | Sec. 3.3, Sec. 4 |
| P-8 | Do quoted values match across abstract, text, figures and Table 1? | core/consistency 1 | Throughout |
| P-9 | Can derived numbers (Hc2(0), ξ, D, Idep, Jdep, η, ΔI) be recomputed? | core/consistency 2 | Sec. 3.1, Table 1, Secs. 3.3–3.4 |
| P-10 | Do the figures show what the text says (e.g. polarity reversal, near symmetry)? | core/consistency 3 | Figs. 4–7 |
| P-11 | Do the features survive reasonable changes in processing choices, notably the Ic criterion? | core/processing 3 | Fig. 6, Eq. (1) |
| P-12 | Is the number of devices per condition stated, and what counts as a sample? | core/statistics 1, T-REPRO 1–2 | Sec. 2 reproducibility statement |
| P-13 | Are representative-curve choices disclosed (e.g. "curves not shown")? | core/statistics 3 | Sec. 3.2 |
| P-14 | Does the scatter of Ic vs θ fit the stated uncertainties? | core/statistics 4 | Fig. 6(b,e,h) |
| P-15 | Is Tc defined by a stated criterion, and does resistance fall to zero within a stated resolution? | CL-SUPERCONDUCTIVITY 1, 4 | Fig. 3, Sec. 3.1 |
| P-16 | Is the field and current response of the transition stated with criteria? | CL-SUPERCONDUCTIVITY 5 | Fig. 3 inset, Hc2 analysis |
| P-17 | Are contacts, terminal configuration and conversion to resistivity (thickness, width) stated? | T-TRANSPORT 1–2 | Sec. 2, Sec. 3.1 |
| P-18 | Are excitation (pulse width, repetition) and heating effects shown not to affect the result? | T-TRANSPORT 6 | Sec. 2, Sec. 3.4 (Ic*) |
| P-19 | Are growth conditions sufficient to repeat, and is thickness calibrated? | T-THIN-FILM-GROWTH 1–2 | Sec. 2, Fig. 1(b) |
| P-20 | Is the film composition/structure ("amorphous", N content) measured on these films or assumed from earlier work? | T-THIN-FILM-GROWTH 4 | Title, Sec. 1, Sec. 2 |
| P-21 | Is the W–N/FePt interface characterised (intermixing), given the proximity-effect interpretation of Tc suppression? | T-THIN-FILM-GROWTH 6 | Fig. 1(b), Sec. 3.1 |
| P-22 | Is the STEM/SEM specimen preparation and sampled area stated? | T-ELECTRON-MICROSCOPY 1, 5, 6 | Fig. 1 |
| P-23 | Is MFM shown with topography and lift height, and is the domain inference conditional on tip effects? | T-SCANNING-PROBE 3, 5 | Fig. 2 inset |
| P-24 | Is the M(H) normalisation (volume, background subtraction) stated? | T-MAGNETOMETRY 2, 5 | Fig. 2 |
| P-25 | Is the sample temperature known and stable at 3–3.85 K in the cryocooler? | T-CRYOGENICS 1–2 | Figs. 4–7 |
| P-26 | Is the field at the sample after the 0.5 T preparation known (remanent magnet field), and is the field history stated? | T-SAMPLE-ENVIRONMENT 1–2 | Sec. 2, Figs. 5–7 |
| P-27 | Is the noise floor of the voltage measurement stated and compared with the 2 µV criterion? | T-LOW-NOISE-ELECTRONICS 4 | Fig. 6(a,d,g), Fig. 7(a) |
| P-28 | (ad hoc, SDE) Is the diode efficiency reported with the criterion dependence and with both polarities and magnetization reversal for each device, as in standard SDE reports? Benchmark: Nadeem, Fuhrer, Wang, Nat. Rev. Phys. 5, 558 (2023), doi:10.1038/s42254-023-00632-w (ref. [2]). | ad hoc | Fig. 5, Fig. 6 |
| P-29 | (ad hoc, depairing) Is the depairing-current estimate applied within its validity (dirty limit, w vs Pearl length, Tc of the actual layer)? Benchmark: Clem & Kogan, Phys. Rev. B 86, 174521 (2012), doi:10.1103/PhysRevB.86.174521 (ref. [26]). | ad hoc | Sec. 3.1, Table 1, Sec. 3.3 |
| P-30 | Do results from three different thicknesses come from independent preparations, and is variation related to measured properties? | T-REPRO 2–3 | Samples |

Dropped as not applicable: core/controls 2 (blinding; not customary here, noted only), CL-SUPERCONDUCTIVITY 2, 3, 6 (superconductivity of W–N is not the claim being made and is well established for these films), T-TRANSPORT 3–5 (Hall, current distribution in high-mobility samples), T-THIN-FILM-GROWTH 3, 5, 7, 8, T-ELECTRON-MICROSCOPY 2–4, T-SCANNING-PROBE 1, 2, 4, 6–8, T-MAGNETOMETRY 3, 4, 6, 7, T-CRYOGENICS 3–7, T-LOW-NOISE-ELECTRONICS 1–3, 5–8, T-SAMPLE-ENVIRONMENT 3–5, T-REPRO 4–7.

## Part B: Reference triage

The record of every reference with a DOI or arXiv identifier (25 of 27) was checked with `scripts/verify_citations.py` in this run: all 25 match; none carries a correction, expression of concern or retraction in the record returned. [24] (Tinkham textbook) and [27] (Larkin–Ovchinnikov, Sov. Phys. JETP 41, 960 (1975)) have no identifier and were not checked.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [20] Hofer et al., Mater. Adv. 4, 150 (2023) | Sole support for "amorphous" W–N and for the growth conditions; basis of the method | Secs. 1, 2, 3.1 | matches | none | high |
| [14] Cruz et al., arXiv:2610.16972 | Theoretical/phenomenological framework; source of stray-field numbers (160–365 mT); edge-entry picture | Secs. 1, 3.3, 4 | matches | none | high |
| [15] Zapata et al., arXiv:2610.30556 | Same as [14] (NbN/FePt); source of stray-field numbers | Secs. 1, 3.3, 4 | matches | none | high |
| [26] Clem & Kogan, PRB 86, 174521 (2012) | Source of the dirty-limit depairing-current formula | Sec. 3.1 | matches | none | high |
| [8] Porrati et al., Small Methods 9, e01430 (2025) | Basis of the single-layer edge-ratchet control | Secs. 1, 3.2 | matches | none | medium |
| [18] Álvarez et al., J. Phys. D 48, 405003 (2015) | Supports FePt stripe domains above ≈40 nm and orientation control by in-plane saturation | Secs. 1, 3.1 | matches | none | medium |
| [19] Blatter et al., SuST 37, 035007 (2024) | Supports FePt stripe threshold | Sec. 1 | matches | none | low |
| [23] WHH, Phys. Rev. 147, 295 (1966) | Hc2(0) extrapolation formula | Sec. 3.1 | matches (title truncated in record) | none | medium |
| [25] Buzdin, RMP 77, 935 (2005) | Proximity-effect interpretation of Tc suppression | Sec. 3.1 | matches | none | medium |
| [6] Hou et al., PRL 131, 027001 (2023) | SDE in SC/FM thin films; context for field-free rectification | Sec. 1 | matches | none | medium |
| [22] Zapata et al., Mater. Lett. 382, 137945 (2025) | Comparison for edge imperfections | Sec. 3.1 | matches | none | low |
| [27] Larkin & Ovchinnikov (1975) | Possible origin of Ic* switching | Sec. 3.4 | not checked (no identifier) | — | low |
| [24] Tinkham (1996) | Source of D formula | Sec. 3.1 | not checked (textbook) | — | low |
| [21] Hofer & Haberkorn, Thin Solid Films 685, 117 (2019) | W–N growth background; describes nanocrystalline films | Sec. 3.1 | matches | none | medium (bears on "amorphous") |

Background, low priority, records match, no notices: [1], [2], [3], [4], [5], [7], [9], [10], [11], [12], [13], [16], [17].

### Incomplete or placeholder citations

None. All in-text citations [1]–[27] have entries.

### Relevant work not cited

None named. (The paper's mechanism is phenomenological; we name no specific uncited source that a reader would need.)
