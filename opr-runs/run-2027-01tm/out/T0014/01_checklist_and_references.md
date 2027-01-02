# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all apply):

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind the transport results available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis (SdH, mobility, MR fits) described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | §3.2 |
| P-3 | Do σ0, a, μ, densities and mobilities carry uncertainties, propagated? | C-UNCERTAINTY | §3.2, Fig. 6 |
| P-4 | Are contacts, geometry and field alignment calibrated or described? | C-UNCERTAINTY | §2.2 |
| P-5 | Is there a control where the effect is absent, and is it absent there? | C-CONTROLS | Fig. 4 |
| P-6 | Is each ordinary alternative for negative parallel-field MR tested by measurement? | C-CONTROLS | §3.2 |
| P-7 | Were background removal and fit ranges shown to be harmless? | C-PROCESSING | Figs. 3, 6 |
| P-8 | Is the evidence strong enough for a tier-3 claim, with independent lines? | C-EVIDENCE | abstract, §4 |
| P-9 | Do abstract and conclusion match results in strength? | C-EVIDENCE | abstract, §4 |
| P-10 | Do any values exceed established limits? | C-EVIDENCE | Figs. 3, 6 |
| P-11 | Do samples, values and units agree across text and figures; can numbers be recomputed? | C-CONSISTENCY | Figs. 2, 6; §3.2 |
| P-12 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3–6 |
| P-13 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 1, 3 |
| P-14 | How many samples of each type; is the unit of replication stated? | C-STATISTICS | §2 |
| P-15 | Is the scatter consistent with the noise; are all choices disclosed? | C-STATISTICS | Figs. 3, 4, 6 |

Items about randomization and blinding were dropped as not applicable to this kind of measurement.

Ad hoc items. Techniques: epitaxial intercalation with RHEED/GIXRD, longitudinal magnetotransport, SdH analysis, DFT, Raman. Ad hoc items were written for the first three. None for DFT or Raman, which do not carry the headline.

| Id | Question | Benchmark | Where |
|---|---|---|---|
| P-16 | Is current jetting or non-uniform current excluded (bar geometry, contact or squeeze test)? | Liang et al., PRX 8, 031002 (2018), arXiv:1802.01544 | Fig. 4 |
| P-17 | Is the MR shown as a function of the angle between B and J, with the narrow maximum at B ∥ J expected for the anomaly? | Ong and Liang [7] | §3.2 |
| P-18 | Is the fitted T and B dependence that of the chiral-anomaly conductivity, with the parameters meaning what they are said to mean? | Li et al. [10] | Fig. 6 |
| P-19 | Are parallel-field interference effects (weak localization, random vector potential from roughness) considered? | Lundeberg and Folk, PRL 105, 146804 (2010), arXiv:0910.4413 | §3.2 |
| P-20 | Is the claimed crystal structure consistent with the diffraction selection rules, and the thickness measured? | crystallography of fcc (derivation; unverified judgement where no source) | §3.1 |
| P-21 | Is the SdH analysis (amplitude, frequency, Dingle mobility) self-consistent? | Novoselov et al., Nature 438, 197 (2005), arXiv:cond-mat/0509330 | Fig. 3 |

## Part B: Reference triage

Record checks: all 68 references were looked up by DOI or arXiv identifier (identifiers found through Crossref; `verify_citations.py`). 67 match. [2] differs only in year (online 2021, volume 2022). [56] carries a publisher correction (doi:10.1038/s41586-026-11528-x, 11 Dec 2026); it is cited as background only.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [10] Li et al., ZrTe5 | basis of the fit function, quadratic form, μ benchmark | §1, §3.2 | matches | high |
| [61] Son and Spivak | theoretical basis of B² | §3.2 | matches | high |
| [62] Burkov | theoretical basis of B² | §3.2 | matches | high |
| [7] Ong and Liang | signatures of the anomaly; precedent for "signature" wording | §1, §4 | matches | high |
| [44] Sokolov et al. | SrC6 monolayer structure, DFT energy, GIXRD comparison | §1, §3.1 | matches | medium |
| [21] Parfenov et al. | thickness suppression; CA plus WAL precedent | §1, §3.2 | matches | medium |
| [63] Zhang et al. | CA plus WAL precedent | §3.2 | matches | medium |
| [64] Zhao et al. | CA plus WAL precedent | §3.2 | matches | medium |
| [16] Chen et al., PtSe2 | thickness limit of CA | §1 | matches | medium |
| [17] Chen et al., Te | thickness limit of CA | §1 | matches | medium |
| [19] Rylands et al. | odd dimensions | §1 | matches | medium |
| [54] Silotia et al. | precedent: 2DEG with CA | §1 | matches | medium |
| [35] Hong et al. | in-plane MR positive in modified graphene | §1 | matches | medium |
| [36] Zhang et al. | in-plane MR positive | §1 | matches | medium |

Background, low priority, records checked and matching except as noted above: [1]–[6], [8], [9], [11]–[15], [18], [20], [22]–[34], [37]–[43], [45]–[53], [55]–[60], [65]–[68].

Incomplete or placeholder citations: none found.

Relevant work not cited:
- Lundeberg and Folk, PRL 105, 146804 (2010): parallel-field magnetoresistance of rippled graphene, the obvious competing mechanism.
- Liang et al., PRX 8, 031002 (2018): current-jetting test for negative longitudinal MR.
- Goswami, Pixley and Das Sarma, PRB 92, 075205 (2015): negative longitudinal MR in metals without Weyl nodes (shown for the quantum limit).
- Hirayama et al., Nat. Commun. 8, 14022 (2017): predicts Dirac nodal lines in fcc alkaline-earth metals, including Sr; relevant in the paper's favour.
