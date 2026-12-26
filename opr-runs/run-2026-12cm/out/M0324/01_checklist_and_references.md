# Checklist and reference triage

## Part A: Checklist

Techniques: FTIR transmission spectroscopy (ad hoc items), line-shape fitting (ad hoc), Kronig–Penney plasmonic-crystal modelling (ad hoc), cyclotron-resonance mass used as input (ad hoc), calculated scattering rates (covered by core cards).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are uncertainties given on νr, Δ, Q and carried into comparisons? | C-UNCERTAINTY | Table I, Fig. 3b |
| P-2 | Are spectrometer resolution and calibration stated and respected? | C-UNCERTAINTY | p. 2 |
| P-3 | Is there a reference measurement isolating the grating-coupled signal? | C-CONTROLS | Fig. 2 |
| P-4 | Are ordinary alternatives for the T-dependent shift (density change, unresolved line) tested? | C-CONTROLS | pp. 3–4 |
| P-5 | Are processing steps (Fourier filtering, fitting) described and robust? | C-PROCESSING | p. 2, Table I |
| P-6 | Are raw spectra or data available? | C-AVAILABILITY, C-PROCESSING | whole paper |
| P-7 | Are conclusions stated no more strongly than the results? | C-EVIDENCE | abstract, conclusion |
| P-8 | Do abstract, text, tables, figures and conclusion agree? | C-CONSISTENCY | whole paper |
| P-9 | Can derived numbers be recomputed? | C-CONSISTENCY | Tables I, II; Fig. 4 |
| P-10 | How many samples, cool-downs and repeats? | C-STATISTICS | p. 2 |
| P-11 | Does a resonance assigned at high T exceed the residual baseline ripple? | ad hoc (FTIR); unverified judgement | Fig. 2 |
| P-12 | Are linewidth and depth consistent with γ + Γ and γ²/(γ+Γ)²? | ad hoc; benchmark Mikhailov, Phys. Rev. B 58, 1517 (1998) | Eqs. (1), (11) |
| P-13 | Are model inputs (m*, h, n) fixed independently, and how sensitive is the agreement? | ad hoc; benchmark Khisameeva et al., Phys. Rev. Research 7, 033224 (2025) | Table II, Fig. 3 |
| P-14 | Is the T dependence of m* used consistent with prior GaAs 2DEG cyclotron data? | ad hoc; benchmark Hopkins et al., Phys. Rev. B 36, 4789 (1987) | Fig. 3a |

Core-card items dropped: blinding and randomization (a single-sample spectroscopy study); image-duplication checks (no images); significance thresholds (none used).

## Part B: Reference triage

Record checks were run with `verify_citations.py` on all references with a DOI or arXiv identifier. The script's "mismatch" flags for [11] and [17]–[25] come from diacritics and from the placeholder reference strings typed for the run; authors, venue and year agree on comparison with the paper's list. No correction or retraction notice was reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [4] Mikhailov 1998 | basis of line shape, Eq. (11), Γe scaling | pp. 2, 4 | matches | high |
| [28] Khisameeva 2025 | same sample; model validity; τe at 5 K; prior-work limit | pp. 1–3 | matches | high |
| [37] = [14] Dzhikirba 2023 | source of m*(T) and measured τe | pp. 3–5 | matches | high |
| [40] Dub 2026 | comparison of T shift; m*(T) in AlGaN/GaN | pp. 3–4 | matches | medium |
| [43] Armakavicius 2024 | basis of polaron-effect interpretation | p. 4 | matches | medium |
| [27] Muravjov 2010 | 170 K benchmark | p. 1 | matches | medium |
| [7] Boubanga-Tombet 2020 | 300 K graphene benchmark | p. 1 | matches | medium |
| [29] Sai 2023 | AlGaN/GaN τe; model validity | pp. 1, 3 | matches | medium |
| [39] Dub 2024 | model validity | p. 3 | matches | medium |
| [44] Lee 1983 | scattering models | p. 4 | matches | medium |
| [13] Muravev 2022 | background; counter-evidence on temperature | p. 1 | matches | low |

All other references: background, low priority. [38] is a web page and [35], [36] have no DOI: not checked.

**Incomplete or placeholder citations:** none found. References [14] and [37] are the same work listed twice.

**Relevant work not cited:** Shaner et al., "Electronically tunable plasmonic grating-gate terahertz detectors" (Sandia report SAND2007-6573C), grating-gate plasmon resonances in GaAs/AlGaAs at 20 K, which bears on the statement that earlier work stopped at 10 K.
