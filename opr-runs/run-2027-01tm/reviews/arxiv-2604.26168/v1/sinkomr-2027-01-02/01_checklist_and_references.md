# Checklist and reference triage

## Part A: Checklist

Core cards (dropped: protection against expectation, as a single-operator transport measurement with no selection step described; image duplication beyond trace comparison).

| Id | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | whole paper |
| P-2 | Do values carry uncertainties, and are they carried through? | C-UNCERTAINTY | Tables I, II |
| P-3 | Are instruments, geometry and field orientation calibrated? | C-UNCERTAINTY | Sec. II C |
| P-4 | Is there a comparison where the effect should be absent? | C-CONTROLS | SnGe as control |
| P-5 | Is each ordinary alternative tested by measurement? | C-CONTROLS | Sec. III |
| P-6 | Are symmetrization, smoothing and other steps described? | C-PROCESSING | Figs. 2, 3, 7, 8 |
| P-7 | Is there more than one independent line of evidence? | C-EVIDENCE | headline claims |
| P-8 | Are conclusions no stronger than the results? | C-EVIDENCE | abstract, conclusion |
| P-9 | Are sample lists and values consistent everywhere? | C-CONSISTENCY | text, tables, figures |
| P-10 | Can derived numbers be recomputed? | C-CONSISTENCY | Tables I, II |
| P-11 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1–3, 7 |
| P-12 | Number of independent samples per conclusion? | C-STATISTICS | S1–S3 |
| P-13 | Is the scatter consistent with the measurement; are separate traces distinct? | C-STATISTICS, C-CONSISTENCY | Figs. 2, 3 |

Ad hoc items. Techniques used: MBE growth, HRXRD/RSM, photolithography, low-temperature magnetotransport. Items are written for magnetotransport only (the headline rests on it).

| Id | Question | Source | Benchmark |
|---|---|---|---|
| P-14 | Is current jetting or inhomogeneous current excluded (contact geometry, voltage-probe position)? | ad hoc | dos Reis et al., arXiv:1606.03389 (opened) |
| P-15 | Is the angle dependence of the longitudinal MR measured, and the alignment stated? | ad hoc | Alam et al. [12]; dos Reis et al. |
| P-16 | Is the Fermi level placed relative to the Dirac/Weyl nodes (carrier density, oscillation frequency)? | ad hoc | Huang and Liu [3] |
| P-17 | Are other known sources of negative longitudinal MR considered (weak localization, Berry-curvature and conventional-conductor mechanisms, field-created Weyl nodes)? | ad hoc | Dai et al., arXiv:1705.02724; Andreev and Spivak, arXiv:1705.01638; Cano et al., arXiv:1604.08601 |

## Part B: Reference triage

The paper gives no DOIs. Records were resolved by title search (Crossref, OpenAlex, arXiv).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [3] Huang, Liu 2017 | theory basis; listed among observations of bulk NMR | p. 1–2 | matches | none found | high |
| [11] Polaczyński 2024 | comparison | pp. 2, 4, 7 | matches | none found | high |
| [12] Alam 2024 | comparison | pp. 2, 4 | matches | none found | high |
| [13] Basnet 2024 | comparison; listed as attributing NMR to anomaly | pp. 2, 4, 7 | matches | none found | high |
| [14] Li 2025 | comparison | pp. 2, 4 | matches | none found | high |
| [17] Takita 1979 | main support of the HgTe argument | pp. 2, 5, 6 | matches | none found | high |
| [23] Takita 1974 | HgTe transverse MR | pp. 5–6 | matches | none found | medium |
| [24] Yoshizaki, Tanaka 1976 | "no Landau-level crossing" | pp. 5–6 | not checked (no DOI resolved; search rate-limited) | not checked | medium |
| [25] Khaetskii 1984; [26] Dyakonov, Khaetskii 2017 | alternative mechanism | p. 6 | [25] not checked; [26] matches | none found for [26] | high |
| [18] Polak 2017 | alloying negligible | p. 2 | matches | none found | medium |
| [9, 10] Burkov; Son, Spivak | theory of anomaly | p. 1 | matches | none found | medium |
| [15, 16] Tufte, Ewald; Hinkley, Ewald | NMR in bulk α-Sn | p. 2 | matches | none found | low |

Background, low priority, records checked where a DOI was resolved ([31], [53], [57], [69] match): [1, 2, 4–8, 19–22, 27–68 other than those above]. The others were not checked.

Placeholder: "doi:xxxxxxxxxxxx" on p. 1 (the paper's own DOI field). No citation without an entry was found.

Relevant work not cited: Cano et al. (field-created Weyl nodes, Phys. Rev. B 95, 161306), Dai et al. (negative MR without anomaly in TIs, Phys. Rev. Lett. 119, 166601), Andreev and Spivak (longitudinal negative MR in conventional conductors, Phys. Rev. Lett. 120, 026601), dos Reis et al. (current jetting and misalignment, New J. Phys. 18, 085006). A reader would expect them because the paper's argument is about which mechanisms can produce negative MR.
