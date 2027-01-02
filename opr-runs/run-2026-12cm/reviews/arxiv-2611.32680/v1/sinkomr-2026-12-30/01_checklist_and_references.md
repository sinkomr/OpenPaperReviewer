# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: quantum-gas-microscope parity imaging; lattice-modulation spectroscopy; in-trap density analysis for compressibility; DMRG/TEBD numerics. Ad hoc items were written for the first three.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are numbers of runs and the unit of replication stated, and does scatter match error bars? | C-STATISTICS | Figs. 2-4 |
| P-2 | Are selection rules disclosed? | C-STATISTICS | Figs. 2, 3 |
| P-3 | Does every derived quantity carry a stated uncertainty and its origin? | C-UNCERTAINTY | T, resonances, κ |
| P-4 | Are model-data agreements quantified, with uncertainties carried through? | C-UNCERTAINTY | Figs. 2, 3; Sec. A III |
| P-5 | Is every processing step from image to number described? | C-PROCESSING | Secs. A I, A V |
| P-6 | Do text, captions, tables and figures agree? | C-CONSISTENCY | all |
| P-7 | Is there a comparison where the effect should be absent? | C-CONTROLS | J⊥/J∥ = 1; unmodulated reference |
| P-8 | Is there an independent line of evidence, and are alternatives tested? | C-EVIDENCE, C-CONTROLS | RMI identification, κ |
| P-9 | Do imperfection estimates agree with the values used in the modelling? | ad hoc (modulation spectroscopy); benchmark [34] | Fig. 3, Sec. A III |
| P-10 | Is parity projection included in the forward model for densities and temperature? | ad hoc (microscopy); benchmark [36] | Fig. S2, Fig. 4 |
| P-11 | Are all spectra shown with a baseline that identifies the initial state? | ad hoc (modulation spectroscopy); benchmark [34] | Fig. 3 |
| P-12 | Is the response checked against drive amplitude and duration? | ad hoc (modulation spectroscopy); benchmark [34] | Fig. 3 |
| P-13 | Are model parameters fixed independently of the data explained? | C-EVIDENCE | Fig. 3 band |
| P-14 | Does the differentiated density integrate back to the density? | ad hoc (density analysis); no outside benchmark needed, calculus | Fig. 4(b) |
| P-15 | Is incompressibility shown against a compressible background with a plateau or strong suppression? | ad hoc (density analysis); benchmark [36] | Fig. 4 |
| P-16 | Are data and code available? | C-AVAILABILITY | whole paper |

Core cards all apply; none dropped.

## Part B: Reference triage

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [20] | theoretical basis, DMRG method | pp. 1-3, SM B | matches | none reported by lookup | high |
| [36] | parity detection; sole support of the compressibility comparison | p. 2, p. 4, SM | matches | none reported | high |
| [27] | prior experimental work | p. 2 | matches | none reported | medium |
| [34] | basis of the modulation method | p. 3 | matches | none reported | medium |
| [38] | disorder definition, DMD algorithm | SM A III | matches | none reported | low |
| [16], [17], [22] | theory of the RMI | p. 2, p. 5 | matches | none reported | low |

Background, low priority: [2]-[15], [18], [19], [21], [23]-[26], [28]-[33], [37], [39]-[47], [49]-[51] matched their records in one lookup with no notice reported (title of some not comparable automatically because the reference list is abbreviated). [1], [35] and [48] were not checked: [1] is a book and [35] a thesis without identifier; [48] is the code release of [47].

Incomplete or placeholder citations: none. Missing citations: none that the review can name with confidence.
