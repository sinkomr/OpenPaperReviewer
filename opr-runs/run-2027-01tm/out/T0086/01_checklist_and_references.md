# Phase 1: Checklist and reference triage

## Part A: Checklist

| No. | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data, code and supplementary material available? | C-AVAILABILITY | Data statement, SI |
| P-2 | Do derived numbers carry uncertainties, propagated and calibrated? | C-UNCERTAINTY | n_e, mu, sigma_AHE, E(B), F |
| P-3 | Is there a control where the exchange effect should be absent, and are alternatives measured? | C-CONTROLS | IR, MR, AMR |
| P-4 | Are processing steps (background, Hall subtraction, peak picking) described and robust? | C-PROCESSING | Figs. 2, 4 |
| P-5 | Is the evidence proportionate, independent and matched by the conclusions? | C-EVIDENCE | abstract, Sec. 4 |
| P-6 | Do text, figures and captions agree, and can numbers be recomputed? | C-CONSISTENCY | all |
| P-7 | Are the number of samples and the unit of replication stated? | C-STATISTICS | methods |
| P-8 | Is a fractional-magnetization state shown by a plateau or by a structure probe? | ad hoc (magnetometry); unverified judgement | Fig. 1 |
| P-9 | Do the Hall density and the Luttinger volume from SdH agree, with spin degeneracy stated? | ad hoc (quantum oscillations); benchmark: Jia et al., arXiv:2403.07637, which makes this comparison | p. 8 |
| P-10 | Is a Berry phase read from a fan diagram supported by a full phase analysis and orbit topology? | ad hoc (quantum oscillations); benchmark: Alexandradinata et al., PRX 8, 011027 | p. 8 |
| P-11 | Is the AHE saturating and robust to the ordinary-Hall model and tensor inversion? | ad hoc (Hall); benchmark: Burkov, PRL 113, 187202 | Fig. 4g, h |
| P-12 | Are optical transition energies obtained by modelling reflectivity, with selection rules respected? | ad hoc (magneto-optics); unverified judgement | Fig. 2 |
| P-13 | Are DFT+U topological predictions tested against U, functional and magnetic order? | ad hoc (DFT); benchmark: Yao et al., arXiv:2412.16998 | Sec. 2.1, 5.4 |

Techniques with ad hoc items: magnetometry, quantum oscillations, anomalous Hall transport, magneto-infrared spectroscopy, DFT+U. No core card was dropped. No user concerns.

## Part B: Reference triage

Records were checked with `verify_citations.py` on all 108 listed DOIs: 105 match, 1 year mismatch ([42], cited 2026, record 2025), 2 identifiers not found ([20], [75]), which are broken by line wrapping in this extraction and are not counted against the paper. Notices: corrections on [9], [23], [43]; none of these carries a claim of this paper's own results.

| Ref | Role | Cited | Record | Priority |
|---|---|---|---|---|
| [94] Jia et al., arXiv:2403.07637 | cited for crystal growth only; title reports Eu3In2As4 as a single-Weyl-pair semimetal | Sec. 5.1 | matches (opened) | high |
| [45] Zhao et al. | basis for AFM axion-insulator identification | Sec. 2.1 | matches | high |
| [46] Song et al. | nanowire synthesis and classification | Secs. 2.1, 4 | matches | high |
| [31] Balguri et al. | analogous sequential magnetization | p. 4 | matches | medium |
| [7] Burkov | AHE formula | p. 9 | matches | medium |
| [53] Santos-Cottin et al. | M-scaling of optical transitions; EuCd2As2 | pp. 5, 6, 11 | matches | medium |
| [54] Nasrallah et al. | Eq. 3, comparison | pp. 5, 6 | matches | medium |
| [55] Wu et al. | exchange Hamiltonian, Eq. 2 | p. 6 | matches | medium |

All other references ([1]-[6], [8]-[30], [32]-[44], [47]-[52], [56]-[93], [95]-[108]): background or comparison values, low priority; only [42] (year) differs.

Incomplete citations: none found in the text.

Relevant work not cited: J. Yao et al., arXiv:2412.16998, a DFT study of Eu3In2As4 that finds the unstrained antiferromagnetic state topologically trivial for the spin directions it computes and gives FM Weyl-node positions. A reader would expect it beside [45].
