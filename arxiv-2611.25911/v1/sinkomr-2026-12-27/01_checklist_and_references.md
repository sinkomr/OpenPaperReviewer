# Phase 1: Checklist and reference triage

## Part A: Checklist

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available or described well enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Do strains, temperatures, lattice parameters, diameters and slope carry uncertainties with their origin? | C-UNCERTAINTY | p.3-4, Table 1, Fig. 7 |
| P-3 | Are uncertainties carried into cM/aM, εtr and the slope? | C-UNCERTAINTY | p.3-4 |
| P-4 | Are DMA temperature, length and force, XRD geometry and SEM scale calibrated? | C-UNCERTAINTY | p.2-3 |
| P-5 | Is there a comparison in which the effect should be absent (unstrained segment, zero or low load, holder background)? | C-CONTROLS | Figs. 1-7 |
| P-6 | Are ordinary alternatives for the strain and phases tested (γ phase, intermartensitic steps, thermal expansion, wire slip)? | C-CONTROLS | p.3-4 |
| P-7 | Are processing steps (pole-figure peak detection and interpolation, tangent construction, EBSD indexing) described? | C-PROCESSING | p.2-3 |
| P-8 | Are unprocessed data shown for headline results (diffraction frames, raw DMA)? | C-PROCESSING | Figs. 4-7 |
| P-9 | Do independent methods support each headline claim? | C-EVIDENCE | abstract |
| P-10 | Are conclusions no stronger than results, and are values within established limits? | C-EVIDENCE, C-CONSISTENCY | abstract, conclusion |
| P-11 | Are samples, values and labels the same everywhere, and do derived numbers recompute? | C-CONSISTENCY | whole paper |
| P-12 | Do figures show what the text says, and are separate panels separate data? | C-CONSISTENCY | Figs. 1-7 |
| P-13 | Is the number of wires and cycles stated, and is scatter consistent with it? | C-STATISTICS | Table 1, Fig. 7d |
| P-14 | Constant-load thermal cycling: are cycling rate, temperature limits, cycle count, loading order and strain reference given, and are start/finish temperatures and actuation and residual strain defined consistently? | ad hoc (ASTM E3097, not opened: unverified judgement) | p.2-4, Figs. 6-7 |
| P-15 | Lattice strain: is the calculated [001] tensile strain checked against literature lattice parameters and volume change? | ad hoc (Brown et al. 2007 [C-010]: volume change about 1 % in Ni54Fe19Ga27) | p.3-4 |
| P-16 | Clausius-Clapeyron slope: how many stresses, what fit and what uncertainty? | ad hoc (unverified judgement) | Fig. 7d |
| P-17 | EBSD: are the candidate phases offered to indexing, and are indexing quality figures given? | ad hoc (unverified judgement) | p.2, Fig. 3 |

Core-card items dropped: randomisation and blinding (C-CONTROLS 2) and statistical-threshold items (C-STATISTICS 2) do not apply to this single-specimen materials study. Ad hoc items were written for constant-load thermal cycling, XRD lattice-strain analysis, the stress-temperature slope and EBSD.

## Part B: Reference triage

Record check: all 22 references were looked up by DOI with `verify_citations.py`; all 22 matched first author, year and title (titles of [13] and [22] compared by hand; they match). No notice was reported for any. The page range "25–28" given for [19] does not match the record (article number 252504).

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [17] Pataky 2015 | number and comparison for the headline slope | p.1, p.4 | matches | high |
| [22] Brown 2007 | martensite structure and indexing parameters | p.2 | matches | high |
| [21] Sahariah 2013 | austenite indexing parameters | p.2 | matches | medium |
| [12] Efstathiou 2007 | fatigue number for background claim | p.1 | matches | medium |
| [19] Qian 2011 | background on anisotropy | p.2 | matches (page field wrong) | low |
| [4] Chen 2020 | one of three supports for microwire microstructure | p.1 | matches | medium |
| [3] Baranov 2017 | microwire process and dimensions | p.1 | matches | medium |
| [8] Frolova 2021 | background (apparently the source of the uncited 2 % sentence) | p.1 | matches | medium |

Background, low priority, records match: [1], [2], [5], [6], [7], [9], [10], [11], [13], [14], [15], [16], [18], [20].

Incomplete citations: the sentence reporting "2 %" transformation strain in Ni50Fe25Ga25 microwire (p.1-2) has no reference.

Relevant work not cited: none that would change a conclusion. An arXiv preprint on Ni-Fe-Ga microwire transition temperatures (arXiv:2611.24503 [C-012]) reports Ms of about 97 K for a Ni50Fe23Ga27 wire; it appeared at about the same time as this paper, so a reader would not expect it to be cited, but it bears on the absence of a zero-stress Ms here.
