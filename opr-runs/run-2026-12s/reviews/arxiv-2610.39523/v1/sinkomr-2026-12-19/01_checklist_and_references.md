# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: (1) DC current-voltage (I-V) transport and a "diode" parameter η derived from it; (2) resistance against temperature; (3) a 2D heat-transfer simulation (Energy2D); (4) GI-XRD, Raman and SEM; (5) magneto-transport in the CCR. I wrote ad hoc items for (1) and (2) together with the CCR-against-14 T comparison, for (3) and for (4), because the headline rests on them. Techniques (2) and (5) got no separate items beyond the core cards.

Dropped core items: C-CONTROLS 2 (randomized allocation, blinding), which does not apply to a transport measurement on one film.

### Core items

| Id | Question | Source | Where in paper |
|---|---|---|---|
| P-1 | Are the data behind Fig. 1–4 available, and does the paper say where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis (extraction of switching and return currents, η) and the measurement protocol described well enough to repeat: geometry, dwell time, sweep rate, repeats? | C-AVAILABILITY 2 | Sec. 2, Sec. 3.2.4 |
| P-3 | Does each reported quantity (Tc, I_sw, η, thickness) carry an uncertainty and a stated way of getting it? | C-UNCERTAINTY 1 | Figs. 1, 4; p. 7 |
| P-4 | Are uncertainties carried into η and the quoted percentage reduction? | C-UNCERTAINTY 2 | p. 7 |
| P-5 | Is the thermometry of the sample described in each cryostat, and the current source and voltmeter calibration? | C-UNCERTAINTY 3 | Sec. 2 |
| P-6 | Is there a comparison in which the claimed effect should be absent, and is it shown absent? | C-CONTROLS 1 | 14 T system, NbN film |
| P-7 | Is each ordinary alternative to the headline interpretation tested by a measurement and not only argued against? | C-CONTROLS 3 | Sec. 3.2.4 |
| P-8 | Is each step between the raw I-V data and the plotted trace described (are the traces the measured points)? | C-PROCESSING 1 | Figs. 1–4 |
| P-9 | Are raw data shown for the key results? | C-PROCESSING 2 | Figs. 1, 4 |
| P-10 | Do the switching and return currents and η survive reasonable choices of how they are read off (for example the current step)? | C-PROCESSING 3 | Fig. 4, p. 7 |
| P-11 | Is the evidence strong enough for each tier-3 claim? (No tier-3 claim was identified; this item is answered as "not applicable" unless Phase 2 finds one.) | C-EVIDENCE 1 | whole paper |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Abstract; Conclusion |
| P-13 | Does each conclusion in the abstract and conclusion correspond to a result in the body, stated no more strongly? | C-EVIDENCE 3 | Abstract; Conclusion |
| P-14 | Does a quoted value lie beyond an established limit (Tc = 5.8 K against the bulk 0.9 K), and is it accounted for? | C-EVIDENCE 4 | pp. 3–4 |
| P-15 | Are the same samples and values named consistently everywhere (number of films, temperatures, Tc, currents)? | C-CONSISTENCY 1 | Abstract; Sec. 2; Figs. |
| P-16 | Can η = 0.71, 0.16, 0.84 and the "77.5% (4.4-fold)" be recomputed from the figures and the text? | C-CONSISTENCY 2 | p. 7–8 |
| P-17 | Does each figure show what the text and caption say it shows (including legends and axes)? | C-CONSISTENCY 3 | Figs. 1–4, 6 |
| P-18 | Where panels are presented as separate measurements, do they show different data (Fig. 1b, 2b, 4a)? | C-CONSISTENCY 4 | Figs. 1b, 2b, 4a |
| P-19 | Is the number of independent samples stated and what counts as one? | C-STATISTICS 1 | whole paper |
| P-20 | Are effect sizes given with uncertainties? | C-STATISTICS 2 | p. 7 |
| P-21 | Are the choices that affect the result (which trace is shown as representative, which temperature, which sweep) disclosed? | C-STATISTICS 3 | Figs. 1, 4 |
| P-22 | Is the scatter in the data what the measurement should give? | C-STATISTICS 4 | Figs. 1, 4 |

### Ad hoc items

| Id | Question | Source | Where in paper |
|---|---|---|---|
| P-23 | Is the diode (nonreciprocity) parameter defined as the difference between the critical currents of the two polarities, I_c+ against |I_c−|, each taken as the superconducting-to-resistive switching current (and likewise the return currents I_r+ against |I_r−|), so that it is zero for a reciprocal, merely hysteretic I-V? Benchmark: C-001 (compares I_c+ with |I_c−| and I_r+ with |I_r−|); C-002 (definition of η). | ad hoc | Eq. 1, p. 7–8 |
| P-24 | Is nonreciprocity tested by protocols that separate it from thermal and sweep-history effects: reversing the order of the sweep, starting each polarity from zero current, and, where a field is applied, reversing the field (a B-odd response)? Benchmark: C-001 (Methods, "Excluding the Joule heating effect"); C-002. | ad hoc | Secs. 3.1, 3.2.4 |
| P-25 | Is self-heating quantified (dissipated power at switching and at return, the thermal conductance to the bath it implies, the dependence on sweep rate or on pulse length, the temperature dependence of I_sw and I_r) and compared with a hot-spot model? Benchmark: C-005 (Skocpol, Beasley and Tinkham hot-spot model; unverified: not opened in this run). | ad hoc | Sec. 3.2.4 |
| P-26 | Is the comparison of the two cryostats like for like: the same film and contacts, the sample temperature calibrated in each (for example by the same Tc), the same current range and sweep protocol, the same electronics? Benchmark: none needed: this is a matter of logic. | ad hoc | Sec. 2, Fig. 4 |
| P-27 | Is the NbN reference characterized (growth, thickness, Tc, R(T), structure) and measured at the same reduced temperature and current range in the two cryostats? Benchmark: none needed: this is a matter of logic. | ad hoc | Sec. 3.2.4, Fig. 4c–d |
| P-28 | Does the thermal simulation use material constants and boundary conditions relevant at 4–12 K, include the Joule source and the film-substrate and sample-holder interfaces, and give a time scale comparable with the measurement? Benchmark: the paper's own [35], [36] (room-temperature and 15 K–RT conductivities); unverified judgement, since neither was opened. | ad hoc | Sec. 3.2.5, Fig. 6 |
| P-29 | Is the phase assignment traceable: X-ray wavelength and incidence angle stated, reference patterns used, Raman band positions compared with the oxide reference spectra? Benchmark: C-003 (MoO₃ bands at 820 and 1000 cm⁻¹, MoO₂ at 740 cm⁻¹). | ad hoc | Sec. 3.2.1–3.2.2, Fig. 3 |

## Part B: Reference triage

**Record check method.** Each of the 37 references was looked up on Crossref by its bibliographic text, the DOI found was compared with the entry by `scripts/verify_citations.py` (35 entries parsed from the text file; [8] and [26] were checked by the same Crossref lookup by hand), and the notices field of each record was read. All 37 records exist. Result: `matches` for all, with these remarks: [2] and [7] print no year, so the script reports a year mismatch that is only an omission; [15] has the article number 94907068 (DOI 10.26599/nr.2025.94907068); [21] is dated 2021 on its record (online) and 2022 in the paper (issue). Notices on the records: [23] (Jeon et al., Nature Materials) and [25] (Anwar et al., Communications Physics) each carry a correction notice (doi:10.1038/s41563-022-01340-z and doi:10.1038/s42005-023-01448-x); both are background references cited in the introduction and no claim rests on them. No reference record carries a retraction or an expression of concern. The notice check is limited to what Crossref reports. No reference was opened in this phase.

### References a claim, number, method or argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [31] Wu et al., Small 14 (2018) 1802276 | sole support for the assignment of the 821 cm⁻¹ Raman band to MoO₃ | Sec. 3.2.2, p. 6 | matches (doi:10.1002/smll.201802276) | none | medium (sole support of a tier-1 or 2 claim; its title says MoO₂) |
| [32] Gurevich and Mints, Rev. Mod. Phys. 59 (1987) 941 | theoretical basis of the electrothermal argument ("known to produce abrupt current-driven transitions and hysteresis") | p. 8 | matches (doi:10.1103/revmodphys.59.941) | none | high (theoretical basis of the headline interpretation) |
| [33] Viña et al., Phys. Rev. B 68 (2003) 224506 | same, an example for YBa₂Cu₃O₇ films | p. 8 | matches (doi:10.1103/PhysRevB.68.224506) | none | high (same claim; one of two supports) |
| [34] Xie, The Physics Teacher 50 (2012) 237 | basis of the thermal simulation method (Energy2D) | Sec. 3.2.5, p. 9 | matches (doi:10.1119/1.3694080) | none | medium (basis of a method; the simulation supports headline H-8) |
| [35] Shanks et al., Phys. Rev. 130 (1963) 1743; [36] Zhu, Phys. Rev. B 50 (1994) 6053; [37] Firoz et al., Meas. Sci. Technol. 22 (2011) 024012 | source of the thermal constants (Si 300–1400 K; SiO₂ 15 K–RT; thin metal film on Si) | p. 9 | match (doi:10.1103/physrev.130.1743; 10.1103/physrevb.50.6053; 10.1088/0957-0233/22/2/024012) | none | medium (sources of the numbers in the simulation) |
| [13] Ando et al., Nature 584 (2020) 373 | definition of the diode signal and its B-odd character | Intro, p. 2 | matches (doi:10.1038/s41586-020-2590-4) | none | low (background; the claims here are about this paper's data) |
| [3] Nadeem, Fuhrer, Wang, Nat. Rev. Phys. 5 (2023) 558 | review; cited for nonreciprocal transport in general | Intro, p. 2 | matches (doi:10.1038/s42254-023-00632-w) | none | low (background) |

Other references, background in the introduction (low priority, listed on one line): [1], [2], [4]–[12], [14]–[30] all match; [2] and [7] have no year printed; [23] and [25] carry corrections.

### Incomplete or placeholder citations and misplaced citations

- No placeholder such as "[ref]" was found and every number in the text has an entry.
- Citations whose entries do not match the sentence by their titles (found from the reference list alone; none was opened): "In 2007, Hu et al. theoretically proposed an asymmetric Josephson supercurrent ... [15]" (p. 2): the 2007 Hu, Wu and Dai paper is [27]; [15] is a 2025 Fe₃GeTe₂/NbSe₂ experiment. "p-n junction ... conventional diode effect [4, 5]" (p. 2): [4] and [5] are about superconducting diode effects. "chiral conductors [9-11]" (p. 2): [11] is on spin-wave propagation. "[10, 15, 24-26]" for control by magnetic configuration (p. 3): [10] is a Rashba-disorder theory and [24] a chiral-nanotube theory. These are background and do not bear on a headline claim.
- [31] is cited for "characteristic vibrational modes of MoO₃" and is a paper about MoO₂ nanosheets as SERS substrates (by title).

### Relevant work not cited that a reader would expect

- A source for the standard protocol that separates a polarity asymmetry from thermal hysteresis in superconducting-diode measurements: C-001 (Wu et al., arXiv:2103.15809, "Realization of the field-free Josephson diode") describes comparing I_c+ with |I_c−| and I_r+ with |I_r−| and excluding Joule heating by the independence of the result of the sweep order. A reader would expect this because the paper's stated aim is to tell thermal switching from intrinsic nonreciprocity.
- The hot-spot treatment of the hysteresis of superconducting thin-film I-V curves, C-005 (Skocpol, Beasley and Tinkham, J. Appl. Phys. 45, 4054 (1974), doi:10.1063/1.1663912), because the paper's mechanism is that model; its record is not verified in this run (see Phase 4).
- A reference for MoO₃ and MoO₂ Raman bands, such as C-003 (de Melo et al., arXiv:2104.10245), in place of [31].
