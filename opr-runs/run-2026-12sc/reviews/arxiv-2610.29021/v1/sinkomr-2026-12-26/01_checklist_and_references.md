# Checklist and reference triage

## Part A: Checklist

Techniques: DC Josephson transport (IcRn, Jc), Shapiro steps, Fraunhofer interference, twist-angle control, model calculation. Ad hoc items were written for the first four.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Are the analysis steps described well enough to repeat? | C-AVAILABILITY | pp. 5-13 |
| P-3 | Do headline quantities carry uncertainties, carried into derived ones? | C-UNCERTAINTY | IcRn, Jc, angles |
| P-4 | Are calibrations (field, microwave, geometry) described? | C-UNCERTAINTY | Figs. 1-3 |
| P-5 | Is there a control where the effect should be absent? | C-CONTROLS | junctions |
| P-6 | Are ordinary alternatives tested? | C-CONTROLS | diode, Fraunhofer, Jc(theta) |
| P-7 | Is every processing step from raw data described (FFT, fits)? | C-PROCESSING | Figs. 1g,h, 3c |
| P-8 | Do features survive other processing choices? | C-PROCESSING | Fig. 3c inset |
| P-9 | Is the evidence proportionate to each claim, with independent lines? | C-EVIDENCE | abstract claims |
| P-10 | Do conclusions match results? | C-EVIDENCE | abstract, pp. 12-15 |
| P-11 | Do values lie beyond established limits? | C-EVIDENCE | Delta0, field period |
| P-12 | Are samples and values the same everywhere? | C-CONSISTENCY | Table I, text, figures |
| P-13 | Can derived numbers be recomputed? | C-CONSISTENCY | IcRn, d, eta |
| P-14 | Do figures show what the text says, and are separate panels separate data? | C-CONSISTENCY | Figs. 1-4 |
| P-15 | Is the number of samples stated and enough; are exclusions disclosed? | C-STATISTICS | Table I |
| P-16 | Is scatter in keeping with the method; effect sizes against spread? | C-STATISTICS | Jc against angle |
| P-17 | Is Rn defined and measured in a way that isolates the junction? | ad hoc: Mößle 1999 (IcRN of Pb-Bi2212) | p. 6 |
| P-18 | Is the Fraunhofer period compared with a magnetic thickness that includes field penetration into both electrodes? | ad hoc: Yabuki 2016; Wang 2023 (twisted Bi2201) | p. 8 |
| P-19 | Is the absence of half-integer steps tested at low temperature and over drive? | ad hoc: Kleiner 1996 | Fig. 2 |
| P-20 | Is the twist angle measured with a stated uncertainty and crystal axes identified? | ad hoc: Wang 2023 | Table I |

No core item was dropped.

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 20 Mößle 1999 | comparison number (IcRn), Fraunhofer precedent | pp. 4, 6, 9 | matches | none found | high |
| 21 Kawayama 1999 | comparison number | pp. 4, 6 | not checked (no DOI confirmed) | not checked | high |
| 18 Kleiner 1996 | comparison, Pb-YBCO | pp. 4, 6 | matches | none found | high |
| 28 Ma 2025 | diode benchmark | p. 6 | matches (title, volume, article) | none found | medium |
| 29 Ren 2026 | diode benchmark | p. 6 | matches (title, volume, page) | none found | medium |
| 30 Lee 2026 | diode from disorder | p. 6 | matches (arXiv; listing year differs) | none found | medium |
| 13 Ghosh 2024 | diode background | p. 4 | arXiv copy matches title | none found | medium |
| 32 Volkov 2024 | diode requires second harmonic and TRSB | p. 8 | matches | none found | medium |
| 31 Seoane Souto 2024 | same | p. 8 | matches (first author printed as "Souto") | none found | medium |
| 8 Wang 2023 | La-doped Bi2201 robustness, s-wave | pp. 3, 12, 13 | matches | none found | medium |
| 6 Zhu 2021 | formula of Eq. (1) | p. 10 | matches | none found | medium |
| 2 Bille 2001 | formula of Eq. (1) | p. 10 | matches (title says "tunneling", cited "junctions") | none found | low |

Background, low priority: 1, 3, 4, 5, 7, 9, 10, 11, 12, 14, 15, 16, 17, 19, 22, 23-27, 33, 34. Those whose DOI I supplied for the lookup and found no registry record (4, 11, 12, 13, 14, 21, 24, 28) are a limit of the guessed identifier, not of the paper, which gives no DOIs; they were not treated as mismatches.

Incomplete citations: none found.

Relevant work not cited: Yabuki et al., Nat. Commun. 7, 10616 (2016), NbSe2 van der Waals Josephson junction, which gives the relation between field period and magnetic thickness that a reader would expect for Fig. 3.
