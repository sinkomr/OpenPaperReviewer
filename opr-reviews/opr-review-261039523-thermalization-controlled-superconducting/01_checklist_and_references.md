# Phase 1: Checklist and reference triage

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.

Technique and claim cards:

- T-TRANSPORT `references/checklists/physics/condensed-matter/transport.md` (four-probe R(T), I-V)
- CL-SUPERCONDUCTIVITY `references/checklists/physics/condensed-matter/superconductivity.md` (Tc enhancement, critical currents)
- T-XRD `references/checklists/physics/condensed-matter/xrd.md` (GI-XRD phase identification)
- T-VIBRATIONAL-SPECTROSCOPY `references/checklists/physics/condensed-matter/vibrational-spectroscopy.md` (Raman MoO₃ assignment)
- T-ELECTRON-MICROSCOPY `references/checklists/physics/condensed-matter/electron-microscopy.md` (SEM morphology, thickness)
- T-THIN-FILM-GROWTH `references/checklists/physics/condensed-matter/thin-film-growth.md` (sputtered films)
- T-CRYOGENICS-THERMOMETRY `references/checklists/physics/methods/cryogenics-thermometry.md` (sample vs sensor temperature in two cryostats; the headline depends on it)
- T-SAMPLE-ENVIRONMENT `references/checklists/physics/methods/sample-environment.md` (sweep history, remanent field, atmosphere)
- T-REPRODUCIBILITY-ACROSS-SAMPLES `references/checklists/physics/methods/reproducibility-across-samples.md` (one Mo and one NbN film)
- T-LARGE-FACILITIES `references/checklists/physics/methods/large-facilities.md` (synchrotron GI-XRD at RRCAT BL-2)

Techniques with no card: the superconducting-diode-effect measurement itself (diode efficiency from I-V; ad hoc items P-41 to P-44 below), and the Energy2D heat-transfer simulation (ad hoc item P-45).

No user concerns (standard review).

### Items

| # | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the I-V, R(T), XRD and Raman data available anywhere? | C-AVAILABILITY 1 | whole paper; no statement |
| P-2 | Is the η extraction (which crossing defines each current) and the simulation set-up described well enough to repeat? | C-AVAILABILITY 2 | Eq. 1, §3.2.5 |
| P-3 | Do η, switching currents and Tc carry uncertainties? | C-UNCERTAINTY 1 | p. 8; Fig. 1(a) |
| P-4 | How were the thermometers in both cryostats calibrated, and on the same scale? | C-UNCERTAINTY 3 | §2; Fig. 4 |
| P-5 | Is there a comparison in which the claimed effect should be absent, and is it absent? (NbN reference; 14 T system as control environment) | C-CONTROLS 1 | §3.2.4, Fig. 4 |
| P-6 | Is each ordinary alternative to "better thermalization" (different true sample temperature, different contacts or wiring, remanent field, sample ageing between runs) tested by measurement? | C-CONTROLS 3 | Fig. 4(a,b), (c,d) |
| P-7 | Is the heating interpretation supported by a second, independent kind of measurement (sweep-rate or dwell dependence, pulsed I-V, bath-temperature dependence, on-chip thermometry)? | C-EVIDENCE 2 | §3.2.4, Conclusion |
| P-8 | Does every concluding statement correspond to a result of the same strength? | C-EVIDENCE 3 | Abstract, Conclusion |
| P-9 | Do the same quantities agree between set-ups and sections (normal-state resistance, switching current, temperature)? | C-CONSISTENCY 1 | Fig. 1(a), 4(a), 4(b) |
| P-10 | Does each figure show what the text says (Fig. 4(d) both sweeps? XRD labels vs "prominent peaks attributed to crystalline Mo")? | C-CONSISTENCY 3 | Figs. 3(a), 4(d) |
| P-11 | Are Fig. 1(b), Fig. 2(b) and Fig. 4(a) the same measurement, and is that stated? | C-CONSISTENCY 4 | Figs. 1(b), 2(b), 4(a) |
| P-12 | Can 0.71, 0.16, 0.84, 0, 77.5% and 4.4-fold be recomputed from the plotted curves and from each other? | C-CONSISTENCY 2 | p. 8 |
| P-13 | How many independent samples and sweeps underlie each result? | C-STATISTICS 1 | whole paper |
| P-14 | How were the "representative" curves chosen? | C-STATISTICS 3 | Fig. 1(b) caption |
| P-15 | Are Raman background and XRD processing described? | C-PROCESSING 1 | Fig. 3(a,b) |
| P-16 | Which contacts carry current and sense voltage, and are they the same in both cryostats? | T-TRANSPORT 1 | §2 |
| P-17 | What are the sample width and length? "Critical current JC" and "Jsw" are used without geometry. | T-TRANSPORT 2 | §3.1, p. 8 |
| P-18 | What excitation and dwell time were used, and is the result shown to depend (or not) on them? | T-TRANSPORT 6 | §2, Fig. 4 |
| P-19 | Does R fall to zero within a stated resolution? | CL-SUPERCONDUCTIVITY 1 | Fig. 1(a) |
| P-20 | Which criterion defines Tc ≈ 5.8 K? | CL-SUPERCONDUCTIVITY 4 | Fig. 1(a) |
| P-21 | What voltage criterion defines each switching current? | CL-SUPERCONDUCTIVITY 5 | Eq. 1 |
| P-22 | Which phase carries the superconductivity, given a multiphase film? | CL-SUPERCONDUCTIVITY 6 | §3.1, Fig. 3(a) |
| P-23 | Is every XRD peak assigned against a stated reference pattern, with relative intensities accounted for? | T-XRD 1 | Fig. 3(a) |
| P-24 | Is the phase-content claim for a thin film supported beyond a single scan (incidence angle, depth)? | T-XRD 8 | Fig. 3(a) |
| P-25 | Are the beamline wavelength and geometry stated? | T-LARGE-FACILITIES 7 | §2, Fig. 3(a) |
| P-26 | Is the 821 cm⁻¹ band assigned by comparison with reference MoO₃ spectra, and are the other expected MoO₃ bands present? | T-VIBRATIONAL 4 | Fig. 3(b) |
| P-27 | How was the strongly rising background handled? | T-VIBRATIONAL 3 | Fig. 3(b) |
| P-28 | Laser power and possible laser-induced oxidation of Mo? | T-VIBRATIONAL 1 | Fig. 3(b) |
| P-29 | SEM conditions and how representative the imaged area is; are "grains" resolved at 100 nm scale? | T-ELECTRON-MICROSCOPY 5, 6 | Fig. 3(c) |
| P-30 | Are growth conditions complete (substrate temperature; any NbN growth details)? | T-THIN-FILM-GROWTH 1 | §2 |
| P-31 | Was oxygen content measured on the film? | T-THIN-FILM-GROWTH 4 | §3.2 |
| P-32 | Where is each thermometer relative to the sample, and is the sample shown to be at the stated temperature in each cryostat? | T-CRYOGENICS 2 | §2, Fig. 5 |
| P-33 | Are thermometers corrected for field (Fig. 1(c) up to 0.5 T)? | T-CRYOGENICS 6 | Fig. 1(c) |
| P-34 | How long was the system left at each current step? | T-CRYOGENICS 7 | §2 |
| P-35 | Was the remanent field of the 14 T magnet (and the CCR magnet) measured or nulled? | T-SAMPLE-ENVIRONMENT 1 | Fig. 4 |
| P-36 | Are sweep rate and both sweep directions shown, and is the hysteresis shown to depend on rate? | T-SAMPLE-ENVIRONMENT 3 | Fig. 4 |
| P-37 | In what atmosphere were samples stored between runs? | T-SAMPLE-ENVIRONMENT 5 | §3.2.1 |
| P-38 | How many films were made and measured? | T-REPRODUCIBILITY 1 | whole paper |
| P-39 | Is the NbN "reference" independently characterised? | T-REPRODUCIBILITY 3 | §3.2.4 |
| P-40 | How long between the CCR and 14 T measurements, and did the film change? | T-REPRODUCIBILITY 5 | Fig. 4(a,b) |
| P-41 | Is the diode efficiency computed from the switching currents of opposite polarity, both measured leaving the superconducting state, η = (Ic+ − abs(Ic−))/(Ic+ + abs(Ic−))? Benchmark: Nadeem, Fuhrer, Wang, arXiv:2301.13564, Eq. (7) [C-004]. | ad hoc | Eq. 1 |
| P-42 | Are retrapping (normal→superconducting) currents distinguished from critical currents, given that low retrapping currents are commonly attributed to self-heating? Benchmark: Hou et al., PRL 131, 027001 (2023) [C-005]; Skocpol, Beasley, Tinkham, J. Appl. Phys. 45, 4054 (1974) [C-006]. | ad hoc | Eq. 1, p. 8 |
| P-43 | Is the field-polarity (B-odd) dependence, or any zero-field polarity difference, tested? Benchmark: Ando et al. Nature 584, 373 (2020) [C-003]. | ad hoc | Fig. 1(c) |
| P-44 | Are the compared measurements at the same temperature (or reduced temperature) and over the same current range? Benchmark: Nadeem et al. [C-004] (diode efficiency depends on temperature). | ad hoc | Fig. 4(c,d) |
| P-45 | Does the heat-transfer simulation use cryogenic material properties and the time scale of the current sweep, so that it can bear on sample heating at 4–12 K? Benchmark: Skocpol et al. [C-006] (abstract only: unverified judgement on details). | ad hoc | §3.2.5, Fig. 6 |

Dropped card items: C-CONTROLS 2 (blinding; not reported and not decisive for an instrumental comparison of this kind; noted only), C-EVIDENCE 1 and 4 (no tier-3 claim; no value beyond an established limit), C-STATISTICS 2 and 4 (no statistical tests; single curves), C-PROCESSING 2–3, C-UNCERTAINTY 2; T-TRANSPORT 3–5 (no Hall, no high-mobility MR); CL-SUPERCONDUCTIVITY 2–3 (no magnetisation or heat capacity; the claim of superconductivity is routine for Mo films and not the headline); T-XRD 2–7 (no purity claim, lattice parameters, sizes or refinement); T-VIBRATIONAL 2, 5–8; T-ELECTRON-MICROSCOPY 1–4; T-THIN-FILM-GROWTH 2–3, 5–8; T-CRYOGENICS 1, 3–5; T-SAMPLE-ENVIRONMENT 2, 4; T-REPRODUCIBILITY 2, 4, 6–7; T-LARGE-FACILITIES 1–6.

## Part B: Reference triage

`scripts/verify_citations.py` was run on all 37 references, with DOIs found by Crossref bibliographic search (output kept in the run's scratch directory). 35 match; 2 are flagged mismatched only because the reference omits the year.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [32] Gurevich & Mints, RMP 59, 941 (1987) | theoretical basis of the electrothermal-hysteresis argument (one of two supports) | p. 8 | matches (doi:10.1103/RevModPhys.59.941) | none | high |
| [33] Viña et al., PRB 68, 224506 (2003) | theoretical/experimental basis of the same argument | p. 8 | matches (doi:10.1103/PhysRevB.68.224506) | none | high |
| [13] Ando et al., Nature 584, 373 (2020) | defines the SDE the paper distinguishes itself from; also cited for fluctuation-regime nonreciprocity | pp. 1–2 | matches | none | medium |
| [3] Nadeem, Fuhrer, Wang, Nat. Rev. Phys. 5, 558 (2023) | background; standard definition of diode efficiency | p. 1 | matches | none | medium |
| [31] Wu et al., Small 14, 1802276 (2018) | sole support for MoO₃ Raman assignment | §3.2.2 | matches | none | medium |
| [34] Xie, Phys. Teach. 50, 237 (2012) | basis of the simulation method (Energy2D) | §3.2.5 | matches | none | medium |
| [35] Shanks et al., Phys. Rev. 130, 1743 (1963) | source of Si thermal constant (300–1400 K) | §3.2.5 | matches | none | medium |
| [36] Zhu, PRB 50, 6053 (1994) | source of SiO₂ constants | §3.2.5 | matches | none | low |
| [37] Firoz et al., Meas. Sci. Technol. 22, 024012 (2011) | source of thin-film constants | §3.2.5 | matches (online 2010) | none | low |

Background, low priority: [1], [2], [4]–[12], [14]–[30]. Of these: [2] record lacks the year (2017) — mismatch on year only; [7] lacks the year (2024) — mismatch on year only; [20] page range printed "13791380" (1379–1380); [23] carries a correction (doi:10.1038/s41563-022-01340-z); [25] carries a correction (doi:10.1038/s42005-023-01448-x). Neither corrected paper is used for any claim this review assesses.

### Citation problems in the text

- "In 2007, Hu et al. theoretically proposed an asymmetric Josephson supercurrent … [15]" (p. 1–2): [15] is G. Hu et al., Nano Research 2025 (Fe₃GeTe₂/NbSe₂); the 2007 proposal is [27] (Hu, Wu, Dai, PRL 99, 067004). Misnumbered.
- "observed in 2009 in Py/Nb … bilayers [16]": [16] (Carapella et al.) is PRB 81, 054503 (2010).
- "magneto-chiral anisotropy [6-8]" in superconductors: [6] is optical magneto-chiral dichroism (Rikken & Raupach, 1997), not superconducting transport.
- "semiconductor p-n junction … [4, 5]": [4] is an SDE review and [5] a vdW Josephson barrier paper.
- "Nonreciprocal transport has been observed in the superconducting fluctuation regime … [13, 14]": [13] (Ando) reports the SDE; [2] (Wakatsuki) would be the fluctuation-regime source.
- "chiral conductors [9-11]": [11] is spin-wave propagation in a chiral ferromagnet.
- "Zero-field and B even [7] responses" and "[15, 27]" for zero-field SDE: [27] is the 2007 Josephson-diode design, not zero-field/B-even SDE.
- Raman MoO₃ assignment cited to [31], a paper on MoO₂ nanosheets (see ref_31).
- Cooling capacities of the RDK-101D (1–1.5 W at 4.2 K) and of the 14 T system (0.2–0.5 W) carry no citation.

No "[ref]" placeholders and no citation without an entry were found.

### Relevant work not cited

- W. J. Skocpol, M. R. Beasley, M. Tinkham, "Self-heating hotspots in superconducting thin-film microbridges", J. Appl. Phys. 45, 4054 (1974), doi:10.1063/1.1663912 — the standard account of heating-induced hysteresis (switching vs retrapping) in superconducting film I-V curves, the mechanism the paper invokes.
- Y. Hou et al., "Ubiquitous Superconducting Diode Effect in Superconductor Thin Films", PRL 131, 027001 (2023), doi:10.1103/PhysRevLett.131.027001 — demonstrates field-induced SDE in plain Nb and V films from edge/Meissner-screening asymmetry at fields of ~1 Oe, and distinguishes Ic from self-heating-limited retrapping currents; directly relevant to diode-like signals in plain films and to remanent fields.
- J. Moosburger-Will et al., PRB 79, 115113 (2009), doi:10.1103/PhysRevB.79.115113 — MoO₂ is metallic, relevant to the "insulating" oxide-matrix picture.

### Reading list for Phase 4 (fixed at end of Phase 2)

[32], [33] (high); [13], [3], [31], [34] (medium, supporting a headline definition, a sole-support assignment or the method); plus the uncited Skocpol 1974 and Hou 2023 as the main outside sources against which the headline interpretation is weighed.
