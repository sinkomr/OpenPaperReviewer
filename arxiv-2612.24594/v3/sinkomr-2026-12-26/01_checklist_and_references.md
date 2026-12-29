# Phase 1: Checklist and reference triage

## Part A: Checklist
| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data, code, supplement and fit parameters available? | C-AVAILABILITY | whole paper, Figs. S1-S8, Table S1 |
| P-2 | Are calibrations and uncertainties given and carried into densities, R_y, E_a? | C-UNCERTAINTY | Figs. 2-4 |
| P-3 | Are there controls and nulls (static spectrum, probe-field and fluence dependence, second sample)? | C-CONTROLS | Figs. 2, 4 |
| P-4 | Are processing steps (fits, normalisation, thickness/profile model) stated and justified? | C-PROCESSING | Eqs. 2-3, Fig. 2d |
| P-5 | Is the evidence in proportion to each claim; are alternatives excluded? | C-EVIDENCE | abstract claims |
| P-6 | Do values agree between text, figures and captions? | C-CONSISTENCY | p. 5, Figs. 2-4 |
| P-7 | Are fit degrees of freedom and goodness of fit adequate? | C-STATISTICS | Figs. 3c, 4b, 4d |
| P-8 | Is the 1s-2p line position compared with independent exciton spectroscopy, within uncertainty? | ad hoc (THz intra-excitonic spectroscopy) [C-001, C-002, C-003] | p. 6 |
| P-9 | Is a two-component (Drude plus intra-excitonic) analysis checked against a sum rule or an independent equilibrium limit? | ad hoc [C-004] | Eqs. 2-3 |
| P-10 | Is probe-field ionisation excluded by a field-dependence series? | ad hoc [C-009; theory for 2D materials, so a benchmark of mechanism only] | Fig. S4 |
| P-11 | Is Saha/detailed balance applied with stated masses, binding energy and carrier temperature? | ad hoc [C-004] | Fig. 4e |
| P-12 | Is the Mott density stated with its criterion and screening model? | ad hoc [C-006] | p. 8, Fig. 4e |

Techniques: optical-pump THz-probe spectroscopy (items P-8 to P-10), kinetic and thermodynamic modelling of e-h gases (P-11, P-12). No core card dropped.

## Part B: Reference triage
Records were looked up by DOI with verify_citations.py; DOIs for refs. 2, 15, 30, 31, 33, 39 were supplied by the reviewer. Ref. 8 showed a first-author mismatch attributable to text extraction; all other identified records match. Ref. 32 is a book (not checked).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 20 | 1s-2p energy and R_y from absorption; darkness; weak binding | p. 2, 6 | matches | none found | high |
| 21 | 2 cm^-1 absorption; ~3 meV gap; R_y; darkness | p. 2-4, 6 | matches | none found | high |
| 23 | 1s dipole-forbidden; ~3 meV gap | p. 3-4 | matches | none found | high |
| 25 | effective masses; investigations of excitons | p. 2, 7 | matches | none found | high (independent 1s/2p energies) |
| 16 | Mott transition at low density; anatase contrast | p. 4, 6, 12 | matches | none found | medium |
| 19 | no self-trapping in rutile | p. 2 | matches | none found | medium |
| 22 | darkness; weak binding | p. 2, 3 | matches | none found | medium |
| 29 | Lorentz oscillator signature; Mott transition | p. 4, 6 | matches | none found | medium |
| 27 | anatase dynamics; thermal ionisation | p. 2, 6 | matches | none found | medium |
| 33-35 | Drude-Lorentz model for intra-excitonic response | p. 7 | matches | none found | medium |

Background, low priority: refs. 1-15, 17, 18, 24, 26, 28, 30-32, 36-41. Notices among them: ref. 2 has an erratum (doi:10.1038/nmat1756); ref. 12 has a correction (doi:10.1126/science.adz0178). No claim leans on either.

Placeholders: none. The text's "Fig. 3c" for dashed fit curves (p. 7) is an internal cross-reference slip.

Relevant work not cited: a two-component THz analysis with a Saha comparison in GaAs quantum wells by Kaindl et al. [C-004] (the authors cite an earlier paper of that group, ref. 33).
