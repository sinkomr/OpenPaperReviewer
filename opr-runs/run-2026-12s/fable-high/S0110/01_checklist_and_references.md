# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: DC four-probe R(T) and I-V measurements in two cryostats, with switching-current analysis (Eq. 1); grazing-incidence X-ray diffraction; Raman spectroscopy; SEM; a two-dimensional heat-transfer simulation (Energy2D). Ad hoc items were written for the I-V/switching-current analysis (P-19 to P-22), the diffraction and Raman phase identification (P-23, P-24) and the simulation (P-25). No ad hoc items were written for SEM, which carries no headline claim.

### Core items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY 1 | whole paper; Figs. 1, 4 |
| P-2 | Is the analysis (extraction of switching currents, η, indexing, simulation set-up) described well enough to repeat? | C-AVAILABILITY 2 | Eq. 1, p. 8; Fig. 3a; Sec. 3.2.5 |
| P-3 | Does each reported quantity (Tc, η, thickness, cooling capacities) carry an uncertainty? | C-UNCERTAINTY 1 | abstract; pp. 4, 6, 8 |
| P-4 | Are uncertainties carried into derived quantities (η, the "77.5%" reduction)? | C-UNCERTAINTY 2 | p. 8 |
| P-5 | Is calibration described: thermometry and sensor position in each cryostat, X-ray wavelength, Raman calibration? | C-UNCERTAINTY 3 | pp. 3-4; Fig. 3 |
| P-6 | Is there a comparison in which the claimed effect should be absent, and is it shown absent there? | C-CONTROLS 1 | Fig. 4 (two cryostats, NbN) |
| P-7 | Is each ordinary alternative to the headline interpretation tested by a measurement? | C-CONTROLS 3 | Sec. 3.2.4 |
| P-8 | Is each step from raw I-V to the quoted η described (which points define Ic+ and Ic−)? | C-PROCESSING 1 | Eq. 1, p. 8 |
| P-9 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | headline claims |
| P-10 | Does each conclusion in the abstract and final section match a specific result, stated no more strongly? | C-EVIDENCE 3 | abstract; conclusion |
| P-11 | Does any value lie far outside established values (Tc of 5.8 K for a film described as Mo, bulk 0.9 K), and is it accounted for? | C-EVIDENCE 4 | pp. 3-4 |
| P-12 | Are the same samples, conditions and values given everywhere (film counts, temperatures, sweep protocol)? | C-CONSISTENCY 1 | abstract, methods, Figs. 1, 4 |
| P-13 | Can the derived numbers (η values, percentage reduction) be recomputed from the figures? | C-CONSISTENCY 2 | p. 8; Figs. 1b, 4 |
| P-14 | Does each figure show what the text says it shows? | C-CONSISTENCY 3 | Figs. 1 to 4, 6 |
| P-15 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 1b, 2b, 4a |
| P-16 | Is the number of independent samples and repeats stated for each result? | C-STATISTICS 1 | whole paper |
| P-17 | Are the choices that affect the result disclosed (which curves are "representative", why 10 K and 12 K, why ±4 mA)? | C-STATISTICS 3 | Figs. 1b, 2b, 4 |
| P-18 | Is the scatter in the data what the measurement should give? | C-STATISTICS 4 | Figs. 1, 4 |

Core-card items dropped as plainly not applicable: C-CONTROLS 2 (randomisation and blinding; there is no allocation of subjects or scoring by an observer here); C-PROCESSING 2 and 3 (the I-V curves shown are the unprocessed data and no filtering or fitting is applied); C-EVIDENCE 1 (no tier-3 claim); C-STATISTICS 2 (no significance test is used).

### Ad hoc items

| Item | Question | Source | Benchmark | Where it applies |
|---|---|---|---|---|
| P-19 | Is the diode asymmetry computed from two critical currents of the same kind, the superconducting-to-normal current for each polarity, with return currents treated separately? | ad hoc | [C-001] Eq. 7 and Fig. 1 caption; [C-002] | Eq. 1, Figs. 1b, 1c, 4 |
| P-20 | Is a polarity asymmetry checked against sweep order and magnetic-field reversal, so that sweep history cannot be mistaken for nonreciprocity? | ad hoc | [C-001] (η changes sign with field polarity); [C-002] | Figs. 1b, 1c |
| P-21 | Is switching/retrapping hysteresis recognised as the ordinary signature of self-heating, and is the heat balance quantified (return current against temperature, dissipated power, sample thermometry, pulsed or slow sweeps)? | ad hoc | [C-003]; [C-004] (abstract only); [C-009] | Sec. 3.2.4 |
| P-22 | When two cryostats are compared, is it shown that the sample is in the same state in both: same contacts and geometry, same normal resistance, same Tc and switching current where no heating is involved? | ad hoc | none found; unverified judgement (a matter of experimental logic) | Fig. 4a, b |
| P-23 | For the diffraction pattern: is the wavelength given, and do the indexed reflections agree with the reference cells of the phases named? | ad hoc | [C-008] (MoO₂ cell); [C-005] (cubic Mo₂N films) | Fig. 3a |
| P-24 | For the Raman assignment: are the characteristic lines of the named phase present with their expected sharpness, and does the cited source give the assignment? | ad hoc | [C-007] (α-MoO₃ lines at 820 and 996 cm⁻¹) | Fig. 3b |
| P-25 | Does the simulation use material properties at the operating temperature, the real geometry, and a heat source like the experiment's? | ad hoc | none found; unverified judgement. The Energy2D record [C-015] was confirmed but its text was not read | Sec. 3.2.5, Fig. 6 |

## Part B: Reference triage

The reference list prints no DOIs. For the references the argument leans on, DOIs were supplied by the reviewer and looked up with `verify_citations.py` (Crossref); all 15 records looked up match the entries as cited (first author, year, title or venue).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [3] Nadeem, Fuhrer, Wang, Nat. Rev. Phys. 5, 558 (2023) | background and definition of the diode effect; one of several supports | p. 1 | matches | none found | high (defines the quantity the headline is about) |
| [13] Ando et al., Nature 584, 373 (2020) | defines ΔIc and the field-odd diode effect; also cited for the fluctuation regime | pp. 1-2 | matches | none found | medium |
| [32] Gurevich and Mints, Rev. Mod. Phys. 59, 941 (1987) | one of two supports for "electrothermal feedback is known to produce … hysteresis" | p. 8 | matches | none found | high |
| [33] Viña et al., Phys. Rev. B 68, 224506 (2003) | second support for the same sentence | p. 8 | matches | none found | high |
| [31] Wu et al., Small 14, 1802276 (2018) | sole support for assigning the 821 cm⁻¹ hump to MoO₃ | p. 6 | matches | none found | medium (the title concerns MoO₂ nanosheets as SERS substrates) |
| [27] Hu, Wu, Dai, Phys. Rev. Lett. 99, 067004 (2007) | the 2007 Josephson-diode proposal; the text cites it as [15] | pp. 1-3 | matches | none found | medium (numbering) |
| [15] G. Hu et al., Nano Research 18, 94907068 (2025) | cited for the 2007 proposal and for zero-field effects | pp. 1-3 | matches | none found | medium (numbering) |
| [16] Carapella et al., Phys. Rev. B 81, 054503 (2010) | vortex-diode example ("observed in 2009") | pp. 1-2 | matches (year 2010) | none found | low |
| [17] Gutfreund et al., Nat. Commun. 14, 1630 (2023) | vortex-diode mechanism | pp. 1-2 | matches | none found | low |
| [34] Xie, Phys. Teach. 50, 237 (2012) | basis of the simulation method | p. 9 | matches | none found | medium |
| [35] Shanks et al., Phys. Rev. 130, 1743 (1963); [36] Zhu, Phys. Rev. B 50, 6053 (1994); [37] Firoz et al., Meas. Sci. Technol. 22, 024012 (2011) | sources of the thermal constants used in the simulation | p. 9 | matches (all three) | none found | medium |
| [2] Wakatsuki et al., Sci. Adv. 3, e1602390 (2017); [6] Rikken and Raupach, Nature 390, 493 (1997) | background | p. 1 | matches | none found | low |

Background, low priority, records not checked (no identifier in the list): [1], [4], [5], [7] to [12], [14], [18] to [26], [28] to [30].

### Incomplete, misnumbered or ill-fitting citations

- "[15]" for "In 2007, Hu et al. theoretically proposed an asymmetric Josephson supercurrent" (pp. 1-2): entry [15] is G. Hu et al. (2025), on an Fe₃GeTe₂/NbSe₂ heterostructure; the 2007 proposal is entry [27]. Conversely "[15, 27]" is cited for "zero-field and B-even SDEs" (p. 2), where [27] is the 2007 proposal. The two numbers appear to be exchanged in places.
- "[13, 14]" for nonreciprocal transport "in the superconducting fluctuation regime" (p. 1): [13] is the critical-current diode paper; [2], on nonreciprocal charge transport in noncentrosymmetric superconductors, looks like the intended entry. Not checked further.
- "[6-8]" for magneto-chiral anisotropy "in superconducting systems with broken inversion symmetry" (p. 1): [6] is titled "Observation of magneto-chiral dichroism" (an optical effect); [8] is on Josephson junctions with a single magnetic atom. Judged from titles only.
- "[7]" after "B even" (p. 3) and "[10, 15, 24-26]" for control "through magnetic configuration" (p. 2): [10] is a theory paper on Rashba superconductors with disorder. Judged from titles only.
- [2] and [7] are printed without a year.
- "[31]" for a MoO₃ Raman mode: the entry is on MoO₂ nanosheets (see the deep-dive).
- "(Oxford Instruments, Model RDK-101D)": no source is given for its cooling capacity (p. 8).

### Relevant work the paper does not cite

- W. J. Skocpol, M. R. Beasley, M. Tinkham, J. Appl. Phys. 45, 4054 (1974) [C-004]: the standard account of hysteresis in I-V curves of superconducting thin-film bridges as a self-heating hotspot. A reader would expect it where the paper explains switching and return currents (p. 8).
- H. Courtois et al., Phys. Rev. Lett. 101, 067002 (2008) [C-003]: a direct measurement showing that hysteresis between switching and retrapping is thermal. Same place.
- Y. Hou et al., Phys. Rev. Lett. 131, 027001 (2023) [C-002]: diode effect in plain superconducting films, with switching and retrapping currents separated and the latter set aside as self-heating. A reader would expect it where the paper asks whether a plain film can show a diode effect (p. 3).
- N. Haberkorn et al., Mater. Lett. 215, 15 (2018) [C-005]: room-temperature DC-sputtered cubic Mo nitride films with Tc of 4 to 8 K and residual resistance ratio below 1. A reader would expect a discussion of nitride or other impurity phases where a film described as Mo shows Tc = 5.8 K (pp. 3-4).
