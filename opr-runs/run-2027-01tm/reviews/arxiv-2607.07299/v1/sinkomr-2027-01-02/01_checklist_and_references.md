# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: anomalous Hall readout of magnetic order; SOT current switching; polarized neutron reflectometry (PNR); spin Hall magnetoresistance (SMR) and exchange bias; tunnel magnetoresistance (MTJ); DFT and macrospin modelling. Ad hoc items were written for the first five. DFT and macrospin details are in the supplement, so no items were written for them.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available and the analysis reproducible? | C-AVAILABILITY | whole paper |
| P-2 | Do quantities carry uncertainties, propagated and calibrated? | C-UNCERTAINTY | AHC, TN, TC, TMR, moments, figure of merit |
| P-3 | Is there a control where each effect should be absent? | C-CONTROLS | AHE, switching, TMR |
| P-4 | Are ordinary alternatives to each headline interpretation tested by measurement? | C-CONTROLS | Néel readout and switching |
| P-5 | Are processing steps described and robust? | C-PROCESSING | m_i decomposition, Fig. 2g; offsets; PNR model |
| P-6 | Is the evidence for tier-3 claims strong and independent? | C-EVIDENCE | B-05, G-02 |
| P-7 | Do conclusions match results in scope? | C-EVIDENCE | abstract, conclusion |
| P-8 | Do samples, values and figures agree throughout, and can numbers be recomputed? | C-CONSISTENCY | Figs. 2–4 |
| P-9 | Are numbers of samples/devices and selection rules stated? | C-STATISTICS | all measurements |
| P-10 | Is the Néel vector itself probed, or is it inferred only from a signal an uncompensated moment would also give? | ad hoc, Néel readout; benchmark: He et al. (C-002) switch an exchange-coupled ferrimagnet to confirm Néel switching | Figs. 2f, 4 |
| P-11 | Is the switched fraction of the field-sweep AHE reported? | ad hoc, SOT; benchmark: full-reversal criterion in He et al. (C-002) | Fig. 4b,c |
| P-12 | Are thermal and ferromagnetic-like switching explanations excluded (H_x dependence against anisotropy field; temperature rise)? | ad hoc, SOT; benchmarks: Lee et al. (C-014), Chiang et al. (C-017) | Fig. 4 |
| P-13 | Does the PNR geometry measure the moment component the claim is about? | ad hoc, PNR; benchmark: Singh (C-016) | Fig. 3a–c |
| P-14 | Is a negative SMR from the antiferromagnet possible at the field used (does L follow H)? | ad hoc, SMR; benchmark: Hoogeboom et al. (C-015) | Fig. 2d,e |
| P-15 | Is exchange bias evaluated as (H_c+ + H_c−)/2, with training and field-alignment controls? | ad hoc, exchange bias; benchmark: definition as used in He et al. (C-002) | Fig. 3d |
| P-16 | Is the TMR step assigned to a layer by a measurement? | ad hoc, MTJ; unverified judgement | Fig. 3e |

Core cards: none dropped.

## Part B: Reference triage

Record check by DOI or arXiv identifier (verify_citations.py): 50 of 54 match. Mismatches are all in the first author's name as printed: [14] printed "Yutaro T.", record Takeuchi; [26] "Olena F.", record Fedchenko; [43] "Miriam G., F.", record Fischer; [48] "Gennzst, P.-G. D.", record de Gennes. Notice: [24] has an Author Correction (doi:10.1038/s41928-022-00852-5); only background claims lean on it.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [22] | comparison; basis of figure of merit and field-insensitivity argument | pp.2, 6, 9 | matches | none | high |
| [5] | comparison: J_c vs H_c; switching criterion | pp.7–9 | matches | none | high |
| [32] | theoretical basis (h = 0 in CrSb) | pp.2, 3 | matches | none | high |
| [34],[35] | basis of "altermagnetic proximity" | p.3 | matches | none | high |
| [42] | support for SMR sign reading | p.5 | matches | none | high |
| [37],[38] | source of "~1.2 eV" splitting | p.3 | matches | none | medium |
| [40] | source of PtTe2 spin Hall conductivity | pp.4, 8 | matches | none | medium |
| [41] | Pt proximity magnetism | p.4 | matches | none | medium |
| [36] | "lower symmetries" at interfaces | p.3 | matches | none | medium |
| [46] | PNR transitional layer | p.7 | matches | none | medium |
| [47] | interfacial exchange | pp.7, 9 | matches | none | medium |
| [51] | strain-induced spin current for TMR | p.8 | matches | none | medium |
| [54] | theory of altermagnet switching | p.10 | matches | none | medium |

Background, low priority: [1]–[4], [6]–[21], [23]–[31], [33], [39], [43]–[45], [48]–[50], [52], [53] (mismatches [14], [26], [43], [48] and the correction on [24] noted above).

**Incomplete citations:** none with a missing entry. The text cites "Fig. 2e" for the TMR that is in Fig. 3e.
**Relevant work not cited:** none named.
