# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that carry the headline: thin-film XRD and reciprocal-space mapping; ρ(T) and the Tc dome; Hall effect; high-field magnetotransport. Ad hoc items are written for the last three.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Are processing and analysis steps described well enough to repeat? | C-AVAILABILITY / C-PROCESSING | Figs. 3–5 |
| P-3 | Are the same samples and values given everywhere? | C-CONSISTENCY | abstract, Figs. 2, 4, 5 |
| P-4 | Can derived numbers be recomputed from the values given? | C-CONSISTENCY | Figs. 1–5 |
| P-5 | Do figures show what the text says, with correct labels and units? | C-CONSISTENCY | Figs. 1–5 |
| P-6 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 1–4 |
| P-7 | Is there a comparison where the claimed effect should be absent? | C-CONTROLS | Figs. 3, 4 |
| P-8 | Is each ordinary alternative tested by measurement? | C-CONTROLS | interpretations |
| P-9 | Is the number of independent films stated? | C-STATISTICS | all |
| P-10 | Is the scatter what the measurement should give? | C-STATISTICS | Figs. 2–4 |
| P-11 | Do headline quantities carry uncertainties, carried into derived ones? | C-UNCERTAINTY | Tc, Tc(H) |
| P-12 | Are instruments, thickness and thermometry calibrated or stated? | C-UNCERTAINTY | methods |
| P-13 | Are the unprocessed data shown for processed results? | C-PROCESSING | Figs. 3, 4 |
| P-14 | Do features survive other reasonable processing choices (Tc criterion, fit window)? | C-PROCESSING | Figs. 3, 4 |
| P-15 | Is evidence proportionate for the tier-3 claim, with independent support? | C-EVIDENCE | J-P claim |
| P-16 | Does each conclusion match a result in the body? | C-EVIDENCE | abstract, conclusion |
| P-17 | Does any value lie beyond established limits or best reports? | C-EVIDENCE | Tc, Jc, R_H |
| P-18 | Are onset, midpoint and zero-resistance criteria defined, and applied alike to compared data sets? | ad hoc (definitions as given by Han et al. [C-002]) | Figs. 2, 5 |
| P-19 | Is the anomalous Hall term separated from the ordinary one, and tested against magnetization? | ad hoc (Nagaosa et al. [C-012]) | Fig. 3 |
| P-20 | Is field-enhanced Tc tested against the known mechanisms, including suppression of magnetic-moment pair breaking by field? | ad hoc (Rogachev et al. [C-010]) | Fig. 4 |
| P-21 | Is the doping level (composition, Eu valence) measured? | ad hoc (Yang et al. report XAS mixed valence [C-005]) | dome |

Core-card items dropped: randomization and blinding (not applicable to a materials doping series); significance thresholds and stopping rules (no statistical tests are used).

## Part B: Reference triage

Records were checked with `verify_citations.py`. Ref. [29] matches at doi:10.1088/0953-8984/18/26/030. No notices were found on the records looked up.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [1] | source of Sr-doped Jc comparison | p. 4 | matches | high |
| [5] | source of "nearly 40 K" context | p. 1 | matches | low |
| [6] | SC at x = 0.06 in co-doped Sm films | p. 8 | not checked (no identifier in the list; preprint arXiv:2503.18346 read) | medium |
| [7] | magnetotransport comparison | pp. 2, 7, 8 | matches | medium |
| [10] | chemical-route dome; main comparison | pp. 2, 7, Fig. 5b | matches (arXiv; now in National Science Review per the preprint) | high |
| [11] | sputtered films; nonlinear Hall | pp. 2, 5, 8 | not checked (no identifier) | high |
| [17] | J-P limits, co-doped dome, hysteresis | pp. 2, 5, 8 | not checked (no identifier); same work as [8] | high |
| [18] | J-P context | p. 2 | matches; same work as [11] | low |
| [19] | MBE dome; main comparison | pp. 2, Fig. 5b | matches | high |
| [21] | Sr-doped strange-metal comparison | pp. 4, 7 | matches | medium |
| [22], [23] | Jc comparison | p. 4 | [22] matches; [23] not checked | medium |
| [29] | target synthesis route | p. 9 | matches | low |
| [2]–[4], [8], [9], [12]–[16], [20], [24]–[28] | background | — | [2], [4], [8], [9], [12], [13], [15], [16], [20], [25], [26] match; others not checked | low |

**Duplicate entries.** [8] (arXiv:2508.14666) and [17] (M. Yang et al., Nature 653, 1052) are one work: the arXiv page gives that journal reference. [11] (Varbaro et al., Nat. Commun. 2026) and [18] (arXiv:2601.19473) are one work by the publisher record found by search (title and authors).

**Missing citations.** "PLD-grown Sm0.8Eu0.2NiO2 film exhibits a Tc of only 7.8 K" (p. 2) has no reference.

**Uncited work.** Rogachev et al., Phys. Rev. Lett. 97, 137001 (2006) [C-010]: enhanced critical current in a magnetic field from suppression of magnetic-moment pair breaking, an alternative a reader would expect to see discussed beside Jaccarino–Peter.
