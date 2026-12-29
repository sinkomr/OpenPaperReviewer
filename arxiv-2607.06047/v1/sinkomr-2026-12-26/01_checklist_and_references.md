# Checklist

Techniques: FDTD simulation, reflection spectroscopy, SNSPD photon counting, polarization-state tomography with a multi-pixel detector. Ad hoc items written for tomography, plasmonic mechanism and SNSPD counting. No core card dropped.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Scatter in keeping with measurement noise? | C-STATISTICS | Fig. 3, 4b |
| P-2 | Quoted numbers recomputable from the paper's values? | C-CONSISTENCY | throughout |
| P-3 | Figures show what text says; separate measurements separate data? | C-CONSISTENCY | Fig. 2, 4c |
| P-4 | Uncertainty stated and carried through; calibration described? | C-UNCERTAINTY | Fig. 3 |
| P-5 | Every processing step from counts to result described? | C-PROCESSING | p. 5, Fig. 4b |
| P-6 | Control where the effect should be absent; ordinary alternatives tested? | C-CONTROLS | Fig. 2, 3 |
| P-7 | Choice of shown examples and data disclosed; independent units stated? | C-STATISTICS | Fig. 4 |
| P-8 | Test states independent of calibration; prepared-state uncertainty propagated? (benchmark: James et al., C-011) | ad hoc | p. 5 |
| P-9 | Instrument matrix / detector POVM reported? (benchmark: Lundeen et al., C-012) | ad hoc | p. 5 |
| P-10 | Pixel crosstalk and beam-position dependence checked? (unverified judgement) | ad hoc | Fig. 4 |
| P-11 | Incomplete-measurement analysis consistent with the reconstruction equations? (benchmark: James et al., C-011) | ad hoc | Fig. 5c |
| P-12 | Plasmonic mechanism tested with and without gold; absorption measured? (unverified judgement) | ad hoc | Fig. 2 |
| P-13 | SNSPD figures of merit: dark rate in Hz, maximum count rate, efficiency? (benchmark: Sun et al., C-001) | ad hoc | Fig. 3 |
| P-14 | Data, code and supplementary material available? | C-AVAILABILITY | end matter |
| P-15 | Conclusions and framing matched to results and sources? | C-EVIDENCE | abstract, Main, Discussion |

# Reference triage

| Ref | Role | Where | Record check | Priority |
|---|---|---|---|---|
| [7-11] | sole support: SNSPD linear polarimetry | Main p. 1 | matches ([10] looked up by title: doi:10.1364/PRJ.502849) | medium |
| [16,17] | sole support: earlier metamaterial-on-detector work | Main p. 2 | matches | high |
| [12] | basis: informationally complete tomography | p. 5 | matches | medium |
| [20] | background: chiral metamaterials | p. 2 | mismatch: cited as Nano Lett. 10, 3596 (2010); record is Science 325, 1513 (2009) | low |
| [23] | support: U-motif preferential coupling | p. 3 | matches | medium |
| [24] | method: NbTiN sputtering | p. 3 | matches | low |
| [25] | basis: electrical model | p. 4 | matches | low |
| [26] | background: waveplate tomography is slow | p. 4 | matches | low |

Background, low priority (records match, no notice reported by the lookup): [1]-[6], [13], [14], [18], [19], [21], [22], [27], [28]. [15] is a book chapter with no identifier: not checked.

Incomplete citations: none.

Relevant uncited work: X. Q. Sun et al., a four-pixel superconducting nanowire linear polarimeter (arXiv:2005.09820; published as Opt. Express 29, 11021, 2021), C-001. A reader would expect it because the paper's novelty framing concerns exactly this capability.
