# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that carry the headline: unpolarized and polarized single-crystal neutron diffraction with structural and magnetic refinement; x-ray diffraction; DFT. Ad hoc items were written for neutron refinement, DFT and the Peierls attribution, and critical-exponent analysis.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data and refinement inputs available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Sec. IV, App. H |
| P-3 | Do derived quantities carry uncertainties, including model and systematic ones? | C-UNCERTAINTY | Tables II, XII; Figs. 4, 10 |
| P-4 | Is temperature and intensity-scale calibration described? | C-UNCERTAINTY | Sec. III, App. F |
| P-5 | Is there a null case where the effect should be absent? | C-CONTROLS | Figs. 4, 5, 6, 8 |
| P-6 | Is each alternative interpretation tested by a measurement? | C-CONTROLS | Secs. IV, VI |
| P-7 | Are subtraction, normalization and fitting described and robust? | C-PROCESSING | Figs. 3, 4, 12, 14-16 |
| P-8 | Do headline claims have evidence in proportion, from more than one method? | C-EVIDENCE | abstract |
| P-9 | Do abstract and conclusions match the results? | C-EVIDENCE | abstract, Sec. VII |
| P-10 | Are the same samples and values given everywhere? | C-CONSISTENCY | whole paper |
| P-11 | Can derived numbers be recomputed, and do figures show what the text says? | C-CONSISTENCY | Secs. IV-VI |
| P-12 | Does the data scatter support the stated limits? | C-STATISTICS | Figs. 4, 12 |
| P-13 | Are model preferences tested against their uncertainty, and choices disclosed? | C-STATISTICS | Fig. 10, Tables VII-XI |
| P-14 | Is polarization analysis corrected and are SF/NSF intensities used consistently? (benchmark: Moon, Riste and Koehler, Phys. Rev. 181, 920 (1969)) | ad hoc | Fig. 8, Table XII |
| P-15 | Are the atom displacements behind the chosen irrep individually determined, with correlations and minima examined? (unverified judgement) | ad hoc | Tables II, VII-IX, XI |
| P-16 | Does the DFT for a Bi square net include spin-orbit coupling? (benchmark: Lee et al., arXiv:1301.1087) | ad hoc | Sec. V, App. I |
| P-17 | Is an electronic (Peierls) origin separated from an ordinary electron-phonon driven structural transition? (benchmark: Johannes and Mazin, arXiv:0708.1744) | ad hoc | Secs. V-VII |
| P-18 | Are exponents fitted near Tc and compared with the universality class the order parameter allows? (benchmark: Taroni et al., arXiv:0802.0480) | ad hoc | Fig. 5, App. C |

No core item was dropped. Randomization and blinding (part of C-CONTROLS) do not apply to diffraction.

## Part B: Reference triage

Records were checked on Crossref with `verify_citations.py` (72 identifiers, found by bibliographic search where the paper gives none). No retraction or correction notice was reported for any of them.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [7] Wang, SrMnBi2 (2011) | support for the canting attribution of the anomaly | IV C, VII | matches | high |
| [12], [13] Hoffmann and co-workers | theoretical basis | throughout | [12] matches; [13] DOI truncated by the lookup, record found on OpenAlex | high |
| [23] Yang et al. (2020) | source of the 10° canting claim tested | I, II, IV C | matches | high |
| [28] He et al. (2017) | support that CaMnBi2 shows no distortion | I | matches | high |
| [35] Bhoi et al., YbMnSb2 | comparison supporting the Peierls reading | I, VI | matches | high |
| [44] Lee et al. (2013) | Dirac dispersion of CaMnBi2 | II | matches | high |
| [17] Guo et al. (2014) | prior structure and moment; no T* anomaly | II, IV | matches | medium |
| [21], [22] transport | source of the T* anomaly | II | matches | medium |
| [47] Corasaniti et al. | Fermi-surface gapping; Na doping | II, VI | matches | medium |
| [52] Nandi et al. | comparison of the orthorhombic distortion | IV E | matches | medium |
| [59], [60] | basis for the 2D Ising mapping | IV F, VI | matches | medium |

Background, low priority: all other references. Incomplete or unmatched records: [36] and [73] are printed without year or page information ([36] also without article number); [27] and [45] (1981, 1980) could not be matched to a registry record and were not checked; [11], [51], [55], [56], [57], [58] are a book, a footnote, software, handbooks or unpublished work and were not checked. [46] and [66] showed an author mismatch in the automated check that traces to the lookup DOI or diacritics; not treated as a finding.

Placeholder citations: none.

Relevant work not cited:
- A. Wang et al., "Interlayer electronic transport in CaMnBi2 antiferromagnet", arXiv:1609.04003: a transport study (its own powder neutron pattern is at 300 K) that states, citing Guo et al. (ref. 17), that lattice parameters evolve smoothly from 310 K to 10 K and that the 50 K anomaly does not come from a change of the average structure. The underlying diffraction is on crystals without the anomaly.
- Johannes and Mazin, arXiv:0708.1744, on when a lattice transition can be called Peierls.
