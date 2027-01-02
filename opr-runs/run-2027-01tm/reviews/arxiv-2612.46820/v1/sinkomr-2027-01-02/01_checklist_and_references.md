# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: SQUID magnetometry, Hall transport with a normal/anomalous/topological decomposition, Nernst measurement with the same decomposition, single-crystal neutron diffraction. Ad hoc items are written for the last three.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data and supplement behind the main results available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis described well enough to repeat (fits, symmetrization, demagnetization)? | C-AVAILABILITY 2, C-PROCESSING 1 | p. 4, 8–10 |
| P-3 | Do headline quantities carry uncertainties, propagated through the fits? | C-UNCERTAINTY 1, 2 | ρT, ST |
| P-4 | Is calibration of thermometry and gradient described? | C-UNCERTAINTY 3 | Nernst |
| P-5 | Is there a state where the claimed effect should be absent, and is it shown to be? | C-CONTROLS 1 | T < Tl, high field |
| P-6 | Is every ordinary alternative to the chirality interpretation tested by a measurement? | C-CONTROLS 3 | pp. 10–15 |
| P-7 | Do features survive other processing choices (fit window, M scaling)? | C-PROCESSING 3 | Figs. 3, 4 |
| P-8 | Are raw data shown beside processed? | C-PROCESSING 2 | Figs. 3, 4 |
| P-9 | Do independent measurements support each headline claim? | C-EVIDENCE 2 | Figs. 1–5 |
| P-10 | Is each conclusion stated no more strongly than its result? | C-EVIDENCE 3 | abstract, conclusion |
| P-11 | Do values lie beyond established limits or the best earlier values? | C-EVIDENCE 4 | ρT, Syx |
| P-12 | Are samples and values the same everywhere, including text against figures? | C-CONSISTENCY 1, 2 | whole paper |
| P-13 | Do figures show what the text says, with correct units and labels? | C-CONSISTENCY 3 | Figs. 1–5 |
| P-14 | Do separate measurements show separate data? | C-CONSISTENCY 4 | Figs. 1–4 |
| P-15 | Is the number of crystals and the repeatability stated? | C-STATISTICS 1 | all |
| P-16 | Is the scatter consistent with measurement noise? | C-STATISTICS 4 | Figs. 2–4 |
| P-17 | Is the anomalous Hall term shown to be proportional to the measured M across all magnetic states used? Benchmark: Kimbell et al., Commun. Mater. 3, 19 (2022) [C-002]. | ad hoc (Hall) | Fig. 3 |
| P-18 | Are M(H) and ρyx(H) taken under matched geometry/demagnetization and history? Benchmark: same [C-002]; otherwise unverified judgement. | ad hoc (Hall) | Figs. 1, 3 |
| P-19 | Is the Nernst decomposition derived from the Berry-curvature/Mott relation, with both the Sxx and σxy terms? Benchmark: Xiao et al., PRL 97, 026603 (2006) [C-014]. | ad hoc (Nernst) | pp. 9–10 |
| P-20 | Do the Q range and resolution allow the excluded textures to be detected if present? Benchmark: Frontzek et al., Rev. Sci. Instrum. 89, 092801 (2018) [C-013]. | ad hoc (neutron) | p. 13 |
| P-21 | Are refined moments, fit quality and the alternative of coexisting phases reported? Unverified judgement. | ad hoc (neutron) | p. 12, Fig. 5 |

Dropped: C-CONTROLS 2 (blinding/randomization), C-STATISTICS 2 and 3 (no significance testing; no selection of subjects).

## Part B: Reference triage

Record checks were run on 62 references with a DOI or arXiv id (DOIs taken from the Crossref record of the published version, arXiv ids from the list itself).

| Ref | Role | Where | Record check | Priority |
|---|---|---|---|---|
| 27 | alternative Hall extraction; fluctuation mechanism | pp. 8, 10, 13 | matches | high |
| 28, 30 | THE magnitude comparison; TCS mechanism | pp. 9–11 | matches (title in math markup) | high |
| 29 | Nernst value for ErMn6Sn6; THE comparison | pp. 9–10 | matches | high |
| 32, 56, 25 | Nernst comparison values | p. 10 | matches | medium |
| 39 | Cr doping effects; hole doping | pp. 3, 5 | matches | high |
| 40 | intermediate phase and random Mn/Cr in earlier neutron work | p. 3 | matches | high (no open copy) |
| 41 | sister-compound THE and domain picture | pp. 3, 14, 15 | not resolved by lookup (HTTP 429); opened from arXiv | high |
| 34 | THE/skyrmions in TbMn6Sn6 | pp. 2–3, 13 | **mismatch**: cited as Adv. Funct. Mater., record is Adv. Mater.; author list repeated | medium |
| 43 | listed as support for hole-doping AHC calculations | p. 3 | matches | medium |
| 61 | SANS null result | p. 13 | opened from arXiv | medium |
| 63, 64 | DMI-induced chirality in collinear magnets | pp. 13–14 | matches / opened from arXiv | medium |
| 67, 68 | domain walls, other THE systems | p. 15 | matches / opened from arXiv | low |
| 11, 33, 42 | hole-doping calculations (one of several) | p. 3 | matches | low |
| 47 | cited for FullProf | p. 5 | record is FullProfAPP (2024), a graphical interface | low |

Other references: background, low priority. Record notes: ref. 3 year (cited 2016, record 2015); ref. 14 article number (cited L16115, record L161115); ref. 48 title printed "RMnSn" for RMn6Sn6; ref. 49 first-author form differs. No retraction or correction notice was seen on the records checked.

Incomplete citations in the text: none found. Refs. 35–38 are list-only background.

Relevant work not cited: G. Kimbell et al., Commun. Mater. 3, 19 (2022) [C-002], on anomalies that mimic a topological Hall signal when the anomalous Hall term is not proportional to M.
