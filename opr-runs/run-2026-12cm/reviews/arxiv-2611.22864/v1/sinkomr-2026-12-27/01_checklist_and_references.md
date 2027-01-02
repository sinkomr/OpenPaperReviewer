# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques used: resonant elastic x-ray scattering, cold triple-axis neutron elastic scattering, empirical peak and order-parameter fits, a structure-factor model. Ad hoc items were written for the neutron superlattice measurement and the structure-factor analysis, and for REXS. No core card was dropped entirely; the blinding item of C-CONTROLS does not apply to this kind of measurement.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data deposited with identifiers? | C-AVAILABILITY | data statement |
| P-2 | Is the analysis described well enough to redo? | C-AVAILABILITY | Eqs. 1–3, widths |
| P-3 | Are uncertainties stated and are fit-model systematics carried? | C-UNCERTAINTY | T_CO, widths, d/c |
| P-4 | Is instrument resolution or calibration given? | C-UNCERTAINTY | widths |
| P-5 | Is there a condition where the signal should be absent, and is it shown? | C-CONTROLS | Figs. 1, 3 |
| P-6 | Are ordinary alternatives (magnetic, multiple scattering, λ/2) tested? | C-CONTROLS | Fig. 3 |
| P-7 | Are processing steps (background, corrections) described and robust? | C-PROCESSING | Figs. 2, 3 |
| P-8 | Is each conclusion traceable to a shown result? | C-EVIDENCE | §5 |
| P-9 | Is there more than one independent line of evidence? | C-EVIDENCE | H3 |
| P-10 | Do values and statements agree across the paper and with cited work? | C-CONSISTENCY | abstract, §1–5 |
| P-11 | Can derived numbers be recomputed? | C-CONSISTENCY | ξc, d/c, T_CO |
| P-12 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1–3 |
| P-13 | Are the number of crystals and repeats stated? | C-STATISTICS | §2 |
| P-14 | Do the data scatter consistently with error bars, and are fit qualities given? | C-STATISTICS | Fig. 3 |
| P-15 | Is the superlattice intensity compared with a calculated nuclear structure factor using scattering lengths and displacements? | ad hoc (neutrons); benchmark: the refinement and CIF of Ref. [7] | §4 |
| P-16 | Are twin domains accounted for when odd and even L are compared? | ad hoc (neutrons); benchmark: Ref. [7], Fig. 4 and text | §3, §4 |
| P-17 | Are correlation lengths given with their definition and resolution deconvolution? | ad hoc (diffraction); unverified judgement | §4 |
| P-18 | Are resonant spectra separated from absorption and fluorescence before assigning them to site differences? | ad hoc (REXS); unverified judgement | §3, Fig. 2 |

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [7] Kim et al., PRL 127, 097203 (2021) | sole support for the prior charge order, space group and several numbers | abstract, §1–4 | matches | none found | high |
| [6] Gallagher et al., J. Chem. Phys. 45, 2466 (1966) | sole support for the 1960s observation | §1 | matches | none found | medium |
| [5] Kim et al., PRL 113, 147206 (2014) | MIT–magnetism link | §1 | matches | none found | medium |
| [1] Andriushin et al., PRB 108, 174420 (2023) | magnetic phases, q vector | §1 | matches | none found | medium |
| [2] Andriushin et al., npj QM 9, 84 (2024) | magnetic textures | §1 | matches | none found | medium |
| [11], [12] | crystal growth | §2 | matches | none found | low |

Background, low priority (records match, no notice seen): [3], [4], [8], [9], [10], [14], [15], [16]. [13] matches once the DOI is read as 10.1088/0034-4885/76/5/056502 (the printed text extracts without the hyphen, which broke across a line in text extraction). [17] and [18] are DataCite dataset DOIs; DataCite was not reachable from this session, so [17] is not checked; [18] is listed by OpenAlex as an OPARA record.

Incomplete or placeholder citations: none found. The statement that "we and other groups" had performed neutron and x-ray measurements cites nothing there (Ref. [7] cites them).

Uncited work a reader would expect: none that this review can name beyond works cited inside Ref. [7] (e.g. later Mössbauer studies of the charge disproportionation), which it did not open.
