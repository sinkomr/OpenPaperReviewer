# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: STM atom manipulation; dI/dV spectroscopy with a normal tip on magnetic chains on a superconductor; Green-function Bogoliubov–de Gennes impurity model; microwave-assisted tunnelling. Ad hoc items are written for the second, third and fourth.

Core items (all seven cards apply; none dropped. In C-CONTROLS 2, randomization and blinding do not apply).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do the headline quantities (Δtopo, δε, ξM) carry uncertainties with a stated origin? | C-UNCERTAINTY | p. 2–4, S4 |
| P-3 | Is there a control chain or condition in which end modes should be absent? | C-CONTROLS | Figs. 2, 4 |
| P-4 | Are trivial explanations of zero-bias end weight tested by measurement? | C-CONTROLS | p. 3–4 |
| P-5 | Are subtraction, interpolation, broadening and colour scaling described, and is raw data shown? | C-PROCESSING | Figs. 2, S1, S3 |
| P-6 | Is each tier-3 claim supported strongly enough, by independent lines of evidence? | C-EVIDENCE | abstract, p. 4 |
| P-7 | Do abstract and summary say no more than the results? | C-EVIDENCE | abstract, p. 4 |
| P-8 | Do derived numbers recompute from the stated inputs? | C-CONSISTENCY | Eq. (1), ξM, L, gap |
| P-9 | Do figures show what the text says, with consistent cross-references? | C-CONSISTENCY | Figs. 2–4, S1–S5 |
| P-10 | How many chains of each length, tips and repeats were measured? | C-STATISTICS | Methods |

Ad hoc items.

| Item | Question | Benchmark |
|---|---|---|
| P-11 | Is the effective energy resolution stated, and are the claimed gap closing and end-mode energies resolved by it? | unverified judgement |
| P-12 | Is chain length varied finely enough to separate a phase transition or suppressed splitting from a chance zero crossing? | L. Schneider et al., Nat. Nanotechnol. 17, 384 (2022), doi:10.1038/s41565-022-01078-4 |
| P-13 | Are end states tested against local perturbations or partially separated trivial states? | L. Schneider et al., Nat. Commun. 14, 2742 (2023), doi:10.1038/s41467-023-38369-w; Moore et al., arXiv:1711.06256 |
| P-14 | Is the splitting formula used within its assumptions (effective mass and Fermi wave vector of the low-energy band)? | Das Sarma, Sau, Stanescu, arXiv:1211.0539 |
| P-15 | Does the model agree with the data quantitatively (gap, peak energies, profile widths), and are fitted parameters and their variation reported? | unverified judgement |
| P-16 | Do the microwave data and their simulation show what is claimed (symmetry, broadening)? | Peters et al., arXiv:2001.09534 |

## Part B: Reference triage

Record checks were made with `verify_citations.py` (Crossref and arXiv), using identifiers supplied by the reviewer since the paper prints none. No correction or retraction notice was reported for any record.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 23 Mier 2021 (PRB 104, 045406) | basis of model; fitted parameters; prior prediction | p. 1, 2, S1 | matches | high |
| 20 Mier 2022 (PRResearch 4, L032010) | sole support: no moiré for Cr/Bi2Pd; cos(kF L) = 1 | p. 1, 3, 4, S3 | matches | high |
| 19 Aguado 2017 | source of Eq. (1) | p. 1, 3, S3 | matches (arXiv:1711.00011) | high |
| 32 Herrera 2015 | source of kF | p. 3, S3 | matches | high |
| 24 Peng 2015 | theoretical basis of short ξM | p. 2, 3, 4 | matches | high |
| 10, 11 Schneider 2021, 2022 | comparison (Nb-based chains) | p. 1, 4 | match | high (11), medium (10) |
| 31 Moore 2018 | interpretation of asymmetry | p. 3 | matches | medium |
| 18 Schneider 2023 | interpretation of asymmetry | p. 1, 3 | matches | medium |
| 37 Jeon 2017, 38 Palacio-Morales 2019 | criterion for gap reopening | S2 | match | medium |
| 22 Choi 2018 | no Cr d states at EF; ferromagnetic order | p. 1, S1 | matches | medium |
| 39, 41 | microwave method | p. 4, S4 | match | medium |
| 26, 28–30 | model and spin-texture basis | p. 2, S2 | match | medium |
| 13 | minigap localization | p. 2, 3 | matches | low |

Background, low priority, records match: 1–9, 12, 14–17, 21, 25, 27, 33–36, 40. Ref. 33 is the preprint of ref. 11, listed as a separate work (p. 4 cites "[11, 33]").

Incomplete or placeholder citations: none.

Uncited work a reader would expect: S. Das Sarma, J. D. Sau, T. D. Stanescu, Phys. Rev. B 86, 220506 (2012) (arXiv:1211.0539), which derives the splitting expression used in Eq. (1) and states that its mass and wave vector are those of the wire band.
