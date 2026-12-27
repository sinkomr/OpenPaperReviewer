# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that carry the headline: optical-pump THz polarimetry; MIR-drive THz polarimetry with a two-pulse sequence; DC photovoltage on a Hall bar; deformation-potential rates and Monte Carlo. Ad hoc items were written for the first three and for the calculation. All core cards apply.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Data, code and SM available? | C-AVAILABILITY | whole paper |
| P-2 | Same values and conditions everywhere? | C-CONSISTENCY | p. 6, Fig. 3 |
| P-3 | Derived numbers reproducible? | C-CONSISTENCY | θani, aJ/µm3, theory curves |
| P-4 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2–4 |
| P-5 | Control where the effect should be absent? | C-CONTROLS | Figs. 2, 3, 4 |
| P-6 | Ordinary alternatives tested by measurement? | C-CONTROLS | holes, photovoltage artefacts, echoes |
| P-7 | Evidence in proportion; more than one technique? | C-EVIDENCE | headline claims |
| P-8 | Conclusions no stronger than results? | C-EVIDENCE | abstract, conclusion |
| P-9 | Processing steps described and robust? | C-PROCESSING | double-exponential fits, subtractions |
| P-10 | Sample count and scatter stated? | C-STATISTICS | one crystal |
| P-11 | Uncertainties on quoted values? | C-UNCERTAINTY | τ, Pv, energy |
| P-12 | Is a crystal/pump geometry used that nulls the electron valley signal and isolates holes? Benchmark: Configuration 2 of the Si study [C-001]. | ad hoc | Fig. 2 |
| P-13 | Is the two-pulse response checked against the single-pulse response (superposition)? Unverified judgement (linear-response logic). | ad hoc | Fig. 3(c,d) |
| P-14 | Is the photovoltage checked against zero bias, bias reversal and bias linearity? Unverified judgement. | ad hoc | Fig. 4 |
| P-15 | Do calculated rates use the thermal carrier distribution reached at 300 K? Unverified judgement. | ad hoc | Fig. 2(e) |

## Part B: Reference triage

Record checks were run with `verify_citations.py` on all reference-list entries with a DOI (58 of 60; [32] is the Supplemental Material placeholder and [38] a JETP URL, not checked). All match except [12], where the list prints the first author as "S. D. Conte" and the record is "Dal Conte" (the same form appears in [10]'s "S. D. Conte"). The lookup returned no correction or retraction notices.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [24] Shirai 2025, Si | sole support for Si comparison; method precedent | p. 2, 4, 5 | matches | high |
| [30] Weinreich 1959 | support for long lifetime | p. 3, 5 | matches | high |
| [12] Dal Conte 2015 | source of the 75 fs number | p. 2 | first author printed differently | medium |
| [26] Gindl 2025 | off-resonant mechanism and method | p. 3, 6 | matches | high |
| [25] Vasetskii 1993 | off-resonant birefringence in Ge | p. 3, 6 | matches | medium |
| [46], [47] | θH benchmarks | p. 5, 6 | matches | medium |
| [56] Tsai 2026 | energy benchmark | p. 7 | matches | high |
| [37] Jacoboni–Reggiani | basis and parameters of Eqs. (1)–(4) | p. 4, 17 | matches | medium |
| [31] Dash–Newman | pump range vs gaps | p. 3 | matches | low |
| [23] Kaplyanskii | valley pumping precedent | p. 3, 18 | matches | low |
| [44] Uddin | LA phonons dominate indirect transitions | p. 5 | matches | medium |

All other references are background, low priority: [1]–[11], [13]–[22], [27]–[29], [33]–[36], [39]–[43], [45], [48]–[55], [57]–[60].

- **Placeholders:** [32] "Supplemental Material at [link]".
- **Uncited but relevant:** none named beyond what is cited; [26] already reports sub-picosecond two-pulse valley switching in Si and diamond but the paper cites it for generation and measurement, not where it presents its own switching.
