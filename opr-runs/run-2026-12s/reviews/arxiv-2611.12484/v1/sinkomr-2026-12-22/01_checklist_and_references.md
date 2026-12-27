# Checklist and reference triage

## A. Checklist

Techniques: two-terminal J–V(T) with thermionic-emission barrier extraction (ad hoc items), voltage-sweep resistive switching (ad hoc items), Raman/PL thickness and quality (ad hoc items), AFM, SPCM (supplement only), 1D Poisson–Boltzmann simulation (no ad hoc items).

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and analysis code available or reproducible from the text? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties that include model assumptions? | C-UNCERTAINTY | Fig. 3 |
| P-3 | Is there a control in which each claimed effect should be absent, and are alternatives measured? | C-CONTROLS | Figs. 2–4 |
| P-4 | Is every processing step (fit windows, excluded points, normalisation) stated? | C-PROCESSING | Figs. 2c, 3, 4d–f |
| P-5 | Does the strength of evidence match each headline claim, and do conclusions match results? | C-EVIDENCE | abstract, conclusions |
| P-6 | Do values and samples agree between text, figures and conclusions? | C-CONSISTENCY | whole paper |
| P-7 | How many independent devices lie behind each trend? | C-STATISTICS | Figs. 3, 4 |
| P-8 | Does the extraction account for two contacts in series and the channel resistance? | ad hoc (Grillo and Di Bartolomeo 2021, C-003) | Figs. 2, 3 |
| P-9 | Is the injection area or transfer length considered when normalising current? | ad hoc (Du et al., C-004) | Figs. 2–4 |
| P-10 | Is layer number from Raman mode separation consistent with AFM? | ad hoc (Lee et al. 2010, C-001) | Fig. 1 |
| P-11 | Is a PL quality claim backed by a stated metric? | ad hoc (McCreary et al. 2018, C-002) | Fig. 1d |
| P-12 | Are non-volatility and retention shown by time-domain reads, separately from cycling endurance? | ad hoc (Li et al. 2024 as example of both metrics, C-008) | Fig. 4 |

Dropped: protection against expectation (C-CONTROLS 2) and significance thresholds (C-STATISTICS 2) do not apply.

## B. Reference triage

Record checks used `verify_citations.py` on DOIs located through Crossref.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [9] | sole/shared support, retention and capacitive effects | p. 1, 4 | matches | medium |
| [16] | retention, endurance; FLP | p. 1, 3 | matches | medium |
| [17] | retention, endurance | p. 1 | matches | medium |
| [25] | source of Table 1 numbers | Table 1 | matches | high |
| [28] | Table 1 number | Table 1 | matches | medium |
| [29] | theoretical basis of mechanism argument | p. 2, 4, 5 | matches | high |
| [32] | conduction mechanisms | p. 2 | matches | medium |
| [33], [34] | tunneling neglected | p. 2 | matches | medium |
| [26], [27] | Table 1 numbers | Table 1 | matches | medium |

Background (low), all records matching where checked: [1]–[8], [10]–[15], [18]–[24], [30], [31], [35]–[37]. Printed years for [3], [33], [35] were checked by eye against the Crossref records (2012, 2017, 2025) and agree. No correction or retraction was reported by the script for any reference it matched.

Incomplete citations: none seen. Relevant uncited work: Grillo and Di Bartolomeo (two-barrier current model, C-003), which bears directly on the extraction used.
