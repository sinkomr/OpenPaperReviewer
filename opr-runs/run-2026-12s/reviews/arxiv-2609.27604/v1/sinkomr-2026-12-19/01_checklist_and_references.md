# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: Joule-heated transverse (non-local-style) electrical detection of a thermally generated orbital or spin current with ferromagnetic electrodes; infrared thermography of the in-plane temperature profile; control devices (Cr in place of Ti, Ni81Fe19 in place of Ni, anomalous-Nernst geometry checks); calibration against the orbital Hall effect in the same device; first-principles calculation of the intrinsic spin and orbital Nernst conductivities (Mott relation). Ad hoc items were written for the electrical detection scheme with ferromagnetic electrodes and for the OHE-based calibration, the two techniques the headline depends on.

Core cards used: all seven in `references/checklists/INDEX.md`. No user concerns (standard review).

### Core items

| Item | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind the main results available and located? | C-AVAILABILITY 1 | Data availability, p. 9 |
| P-2 | Is the analysis described in enough detail to repeat (or code available)? | C-AVAILABILITY 2 | ΔV extraction, AHE correction, thermography fit |
| P-3 | Does each headline quantity carry an uncertainty and its derivation? | C-UNCERTAINTY 1 | ΔV, ⟨dT/dx⟩, ΔV_OHE, 0.4 nV, 60 nV |
| P-4 | Are uncertainties carried through to derived quantities? | C-UNCERTAINTY 2 | ΔV_OHE, ΔV_TE, V_ANE conversions |
| P-5 | Is the calibration of each instrument described? | C-UNCERTAINTY 3 | Thermography calibration, TDTR, voltage measurement |
| P-6 | Is there a control in which the effect should be absent, and is it absent? | C-CONTROLS 1 | Cr/Ni, H ∥ x, I_DC = 0 |
| P-7 | Were randomization, blinding or a fixed analysis plan used, or stated as not used? | C-CONTROLS 2 | Whole paper |
| P-8 | Is every ordinary alternative to each headline interpretation tested by a measurement? | C-CONTROLS 3 | ANE, spin Nernst, thermoelectric, other thermal sources |
| P-9 | Is every processing step described (background subtraction, averaging, plateau definition)? | C-PROCESSING 1 | ΔV definition, background subtraction, ±I_DC averaging |
| P-10 | Is unprocessed data shown or available for the key results? | C-PROCESSING 2 | Fig. 3a, 6 |
| P-11 | Do the features survive reasonable changes of the processing choices (plateau windows)? | C-PROCESSING 3 | ΔV (−60 to −20 mT, 20 to 60 mT) |
| P-12 | For tier-3 claims, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | H-1, H-3, H-5, H-6, H-7 |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | ONE attribution |
| P-14 | Does each conclusion in the abstract and conclusions correspond to a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract, p. 7 |
| P-15 | Does any value lie beyond established limits or best values reported by others, and does the paper say so? | C-EVIDENCE 4 | Size of ΔV against the calculated α_ONE |
| P-16 | Are the same samples and values stated everywhere? | C-CONSISTENCY 1 | Samples; ΔV 680 nV; ⟨dT/dx⟩ |
| P-17 | Can the quoted derived numbers be recomputed? | C-CONSISTENCY 2 | 320 nV, 0.4 nV, 60 nV |
| P-18 | Does each figure show what the text says? | C-CONSISTENCY 3 | Figs. 3 to 6 against text |
| P-19 | Do separate measurements show different data (no repeated traces)? | C-CONSISTENCY 4 | Figs. 3a, 4a, 5b, 5c, 6 |
| P-20 | Sample size and unit of replication stated per result? | C-STATISTICS 1 | Number of devices |
| P-21 | Effect sizes with uncertainties, not only thresholds? | C-STATISTICS 2 | Fig. 4c, 5d |
| P-22 | Analysis choices disclosed (which data, which sweeps)? | C-STATISTICS 3 | Averaging, plateau definitions, background |
| P-23 | Does the scatter fit the measurement (neither larger nor smaller than expected)? | C-STATISTICS 4 | Figs. 3b, 4c, 5d |

None dropped: each card applies to this experimental paper. C-PROCESSING is kept because background subtraction, averaging over ±I_DC and a plateau-difference definition of ΔV are all used.

### Ad hoc items (technique-specific)

| Item | Question | Benchmark source | Applies to |
|---|---|---|---|
| P-24 | Is the magnitude of the measured orbital Nernst signal compared with the calculated α_ONE, calibrated through the orbital Hall effect in the same device? | Salemi and Oppeneer 2022 (ref. 30, opened); Choi et al. 2023 (ref. 35, opened) for the orbital Hall conductivity of Ti | Fig. 6, pp. 6–7 |
| P-25 | Is it shown that the ferromagnetic electrode itself (Ni, including its interface) produces no magnetization-dependent thermal voltage that depends on the stack, e.g. with a non-orbital underlayer or a single Ni layer? | Liu and Zhu 2025 (ref. 49, opened), who find a large self-induced symmetric ST-FMR signal in Ni single layers and who test, and exclude in their devices, an anomalous Nernst voltage from a vertical gradient | Figs. 4, 5 |
| P-26 | Does the ferromagnet dependence (Ni vs Ni81Fe19) separate orbital from spin sources and from any property of the detector layer? | Gao et al. 2025 (ref. 54, opened), where the dependence is used as evidence of orbital origin | Fig. 5c,d; Eq. (1) |
| P-27 | Is the sign of the signal compared with the prediction, and is the two-electrode symmetry argument tested (relative magnetization of the two Ni wires, or heating one junction only)? | unverified judgement (no source named) | Figs. 2b, 3a, 6 |
| P-28 | Are the in-plane gradient, the out-of-plane gradient and the total temperature rise separated, given that every Joule-heating effect scales as I_DC²? | unverified judgement (no source named) | Figs. 3b, 4c |

## Part B: Reference triage

The paper's reference list (64 references) carries no DOIs or arXiv numbers. Records for those the argument leans on were looked up in Crossref and arXiv, and run through `verify_citations.py` (6 records: all match; one record carries a correction notice).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 30 Salemi and Oppeneer, Phys. Rev. Mater. 6, 095001 (2022) | Theoretical basis: ONE predicted significant in Ti and negligible SNE; Mott-relation α_ONE^T; OHE conductivity of Cr comparable to Ti | pp. 1–2, 6, 7 | matches (arXiv:2203.17037) | none found | high |
| 14 Bose et al., Appl. Phys. Lett. 112, 162401 (2018) | Basis of Eq. (1), the argument that the NiFe suppression rules out a spin Nernst origin | p. 5 | matches (doi:10.1063/1.5021731) | none found | high |
| 54 Gao et al., Nat. Commun. 16, 6380 (2025) | Precedent for FM-detector dependence as evidence of orbital origin | p. 5 | matches (doi:10.1038/s41467-025-61602-7) | none found | high |
| 35 Choi et al., Nature 619, 52 (2023) | Ti as an orbital Hall metal; context for σ_OHE(Ti) | p. 1 (in refs 31–48) | matches (doi:10.1038/s41586-023-06101-9) | none found | medium; read because the calibration check in Phase 3 needs σ_OHE(Ti) |
| 49 Liu and Zhu, Nat. Commun. 16, 8660 (2025) | "possible self-induced signals in Ni" and anomalous Nernst voltages | p. 4 | matches (doi:10.1038/s41467-025-63809-0) | none found | medium; read because it bears on P-25 |
| 61 Alasli et al., Sci. Technol. Adv. Mater. Methods 1, 162 (2021) | Source of S(Ti) = 7.6 µV/K | p. 7 | matches (doi:10.1080/27660400.2021.1963642) | correction (doi:10.1080/27660400.2022.2088171), content not reached | medium |
| 62 Rowe, CRC Handbook of Thermoelectrics (1995) | Source of S(Cr) = 21.8 µV/K | p. 7 | not checked (book, no identifier) | n/a | low |
| 32 Lee et al., Nat. Commun. 12, 6710 (2021) | "Ni is predicted to exhibit the strongest orbital-to-spin conversion" | p. 5 | not checked (no identifier given; Crossref lookup returned no clean match) | n/a | medium |
| 55, 56 Go and Lee 2020; Lee and Lee 2024 | Orbital-to-spin conversion governed by spin-orbit correlation; Fe doping suppresses it | p. 5 | not checked | n/a | medium |
| 51, 52, 53 Dolan 2025; Ko and Choi 2020; Jedema 2003 | Spin diffusion lengths of Ni, Ni81Fe19; spin polarization | p. 5 | not checked | n/a | medium |
| 59, 60 Ma 2010; Tauber 2012 | Thermal vs thermoelectric decomposition of the spin Nernst conductivity | p. 6 | not checked | n/a | medium |

Background (low priority, record not checked beyond the above, none known to mismatch): refs 1–13, 15–29, 31, 33, 34, 36–48, 50, 57, 58, 63, 64. Refs 36–48 are cited together as experimental observations of orbital phenomena and none is leaned on for a specific number.

Incomplete or placeholder citations: none seen. Relevant work not cited, where a specific source can be named: none added.
