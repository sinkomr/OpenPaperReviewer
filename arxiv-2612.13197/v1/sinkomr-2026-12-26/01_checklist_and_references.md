# Checklist and reference triage

## Part A: Checklist

Techniques: SIS circuit design (simulation), Y-factor noise temperature, variable-load gain compression, shot-noise/Y-factor gain estimation, spectroradiometry. Ad hoc items are written for the noise-temperature and compression measurements.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available or described well enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Do samples and values agree across text, captions and figures? | C-CONSISTENCY | Fig. 7, Table 1 |
| P-3 | Can quoted numbers be recomputed? | C-CONSISTENCY | Table 1, Fig. 8, Fig. 9 |
| P-4 | Is there a control where compression should be absent, and are alternatives tested? | C-CONTROLS | Sec. 3–4 |
| P-5 | Is the evidence proportionate, with conclusions matched to results? | C-EVIDENCE | abstract, conclusions |
| P-6 | Are processing steps described and robust to choices (fit window, gain shift)? | C-PROCESSING | Fig. 8, Fig. 9 |
| P-7 | Are sample numbers and selection stated? | C-STATISTICS | Fig. 7, Fig. 9 |
| P-8 | Do headline quantities carry uncertainties that include systematics? | C-UNCERTAINTY | Trx, compression |
| P-9 | Are calibrations (load temperatures, gain) described? | C-UNCERTAINTY | Sec. 3.2, 4 |
| P-10 | For Y-factor Trx: are load radiation temperatures and their uncertainty stated, as in Nakajima et al. 2007 (C-002, Sec. 2.2)? | ad hoc | Sec. 4.1 |
| P-11 | Is the compression reference gain taken where compression is negligible, and measured and calculated compression defined the same way? | ad hoc; unverified judgement (Kerr 2002 memo could not be opened) | Sec. 4.2 |
| P-12 | Are all load temperatures presented through the same optical path? | ad hoc; unverified judgement | Fig. 8 |

No core card was dropped.

## Part B: Reference triage

The reference list gives no DOI or arXiv identifiers. Records below marked "matches" were checked against a copy opened in this run.

| Reference | Role; where cited | Record check | Notices | Priority |
|---|---|---|---|---|
| Nakajima et al. 2007, PASJ 59, 1005 | PCTJ performance and topology; Sec. 1, 2 | matches (arXiv:0706.1353) | none found | high |
| Nakajima et al. 2019, PASJ 71, S17 | basis of the circuit design; Sec. 2.2, 6 | matches (arXiv:1809.02304, preprint) | none found | high |
| Nakajima et al. 2020, J. IR mm THz Waves 41, 1530 | RF band choice, multiplexer; Sec. 2, 5 | matches by title and authors (arXiv:2008.10143); volume not confirmed | none found | medium |
| Tucker & Feldman 1985, Rev. Mod. Phys. 57, 1055 | N² scaling; Sec. 1, 2.3 | not checked | not checked | high |
| Kerr 2002, 13th ISSTT / ALMA Memo 401 | compression calculation; Sec. 3.1, 4.2 | not checked (host blocked) | not checked | high |
| Tong et al. 2009, IEEE TAS 19, 309 | measurement method; Sec. 3.1, 6 | title and pages seen in a search listing only | not checked | medium |
| Tong et al. 2013, IEEE TTST 3, 428 | interconnecting-line effect; Sec. 2.3 | not checked | not checked | medium |
| Kerr 1995, IEEE TMTT 43 | \|ρ\| ≤ 0.4 criterion; Sec. 2.3 | not checked (page number missing as cited) | not checked | medium |
| Kerr et al. 1998, 9th ISSTT | optimum source impedance; Sec. 2.3 | not checked | not checked | low |
| Kerr et al. 2003 | CW method, LN2 reflections; Sec. 3 | not checked | not checked | medium |
| Shan et al. 2004 | shot-noise IF gain; Sec. 4.2 | not checked | not checked | medium |
| Noguchi et al. 1995 | PCTJ structure; Sec. 1 | seen in a search listing only | not checked | medium |

Background, low priority, not checked: Tucker 1979; Adachi 2024; Asayama 2014; Baryshev 2008, 2015; Belitsky 2018; Claude 2008, 2014; Ediss 2004; Fujii 2013; Han 2018; Kotaka 2023; Lee 2012; Mahieu 2012; Nishimura 2020; Onishi 2013; Sakuma 2023; Satou 2008; Sekimoto 2008; Uzawa 2013; Watanabe 2021.

Incomplete citations: "Kerr, A. R. 1995, ... 43," has no page. The text cites "Lee et al. 2013" while the list has Lee 2012. "Kerr (1998)" is listed as Kerr, Pan, Lichtenberger & Huang 1998. The footnote "S. Asayama et al. 2003" (ALMA Memo 481) has no entry in the list.

Relevant work not cited: none named.
