# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards kept: all seven. Dropped items: randomisation and blinding (C-CONTROLS 2) do not fit a single-sample high-pressure study. Techniques: high-pressure transport (ad hoc), powder XRD under pressure (ad hoc), Raman under pressure (ad hoc), DFT (no ad hoc items; it carries no headline).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data, code and supplement available? | C-AVAILABILITY | whole paper |
| P-2 | Are uncertainties given and propagated (P, Tc, lattice, B0, Hc2, DOS)? | C-UNCERTAINTY | Figs 2-4 |
| P-3 | Are instruments and pressure scale calibrated and described for each technique? | C-UNCERTAINTY | Methods |
| P-4 | Is there a control or null in which each effect should be absent? | C-CONTROLS | Figs 2-3 |
| P-5 | Are ordinary alternatives to each headline interpretation tested? | C-CONTROLS | Results |
| P-6 | Is every processing step (peak fits, Le Bail, criteria) described and robust? | C-PROCESSING | Figs 2-4 |
| P-7 | Does the evidence match the size of each claim, with independent lines? | C-EVIDENCE | abstract, summary |
| P-8 | Do conclusions match results? | C-EVIDENCE | abstract, summary |
| P-9 | Do values and pressures agree across text, figures and captions? | C-CONSISTENCY | whole paper |
| P-10 | Can derived numbers be recomputed? | C-CONSISTENCY | Fig 3c, Fig 2f |
| P-11 | Do figures show what the text says? | C-CONSISTENCY | Figs 2-4 |
| P-12 | How many samples or runs carry each result? | C-STATISTICS | Methods, Figs |
| P-13 | Transport: is superconductivity shown by zero resistance or field suppression, and is the onset pressure bracketed by low-temperature data? | ad hoc; unverified judgement | Fig 2d,e; Fig 4 |
| P-14 | Transport: is the normal-state change intrinsic (contacts, geometry, reproducibility, decompression)? | ad hoc; unverified judgement | Fig 2a-c |
| P-15 | All techniques: are pressure media stated and comparable, so onset pressures can be compared? Daphne 7373 solidifies at 2.2 GPa at room temperature. | ad hoc; C-014 | Methods |
| P-16 | XRD: is amorphization quantified (widths, fraction, onset), with fits shown and recovery on decompression? | ad hoc; unverified judgement | Fig 3a-c |
| P-17 | Raman: are intensity comparisons corrected for thermal and frequency factors before being read as vibrational density of states? | ad hoc; C-010 | Fig 3d,e |

## Part B: Reference triage

Records were looked up with `verify_citations.py` using DOIs reconstructed from the journal, volume and article number (the paper gives none). 39 of 42 matched at once. [40] matched after the DOI was found by search (10.1088/1361-648X/ad2159). [5] and [37] did not match the DOI first tried, because that DOI was a guess: [37] is the NbTe2 paper by first author Zhang et al. in the record found at 10.1088/0256-307X/36/5/057402, while the paper prints "Z. Xi et al." (author order not checked further); [5] was not resolved. [42] carries a publisher correction (2022), content not read.

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| [24] PdTeI | comparison for the novelty claim | p. 2, 3 | matches | high |
| [28] Pd3P2S8 | comparison for the novelty claim | p. 3 | matches | high |
| [29] PdPSe | comparison for the novelty claim | p. 3 | matches | high |
| [30] MoP4 | comparison for the novelty claim | p. 3 | matches | high |
| [25] Ta2Se8I | basis for choosing the material | p. 2 | matches | high |
| [26] (NbSe4)2I | basis for choosing the material | p. 2 | matches | high |
| [39] Baggioli et al. | theoretical basis for the mechanism | p. 7 | matches | high |
| [38] Shuker and Gammon | basis of the Raman density-of-states reading | p. 7 | matches | high |
| [27] Jiao et al. | crystals and topology | p. 2, 3, 7 | matches | medium |
| [12] In2Te5 | comparison, disorder and Tc | p. 1 | matches | medium |
| [9]-[11] Bi | motivating example | p. 1 | matches | medium |
| [42], [40], [41] | theory, mechanism | p. 7 | [42] has a correction | medium |

Background, low priority (records match): [1]-[4], [6]-[8], [13]-[23], [31]-[36]. [5] not checked. [37] see above.

**Incomplete or placeholder citations:** none found. The numbered list covers all in-text numbers.

**Relevant work not cited:** K. Yokogawa et al., on solidification of Daphne 7373 (C-014), relevant because the Raman pressure medium is not hydrostatic above 2.2 GPa.

**Notice on the paper:** none found on arXiv. A journal version exists (Science China Physics, Mechanics and Astronomy, doi:10.1007/s11433-026-3019-8; record confirmed). Its pages and supplement could not be opened from this session (publisher challenge page; hosts blocked). This review covers arXiv v1 only.
