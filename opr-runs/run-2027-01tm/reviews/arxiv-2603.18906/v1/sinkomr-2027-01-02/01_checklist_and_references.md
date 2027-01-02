# Phase 1: checklist and reference triage

## Part A: checklist

Techniques: scanning SQUID-on-lever magnetometry (ad hoc items), magnetization reconstruction from stray field (ad hoc), segmentation and domain-size statistics (ad hoc), micromagnetic simulation (ad hoc), magnetotransport (context only, no items).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Data for main results available? | C-AVAILABILITY | whole paper |
| P-2 | Code or analysis described well enough to repeat? | C-AVAILABILITY | reconstruction, segmentation |
| P-3 | Same samples and values everywhere? | C-CONSISTENCY | text, S |
| P-4 | Derived numbers reproducible from inputs? | C-CONSISTENCY | Msat, moment |
| P-5 | Figures show what the text says? | C-CONSISTENCY | Figs. 1–4 |
| P-6 | Separate measurements show separate data? | C-CONSISTENCY | Figs. 1, S3, S4 |
| P-7 | Control or null where the effect should be absent? | C-CONTROLS | domain size, growth |
| P-8 | Alternatives tested by measurement? | C-CONTROLS | headline interpretations |
| P-9 | Protection against expectation (analysis fixed in advance)? | C-CONTROLS | λM, thresholds |
| P-10 | Independent lines of evidence for each headline? | C-EVIDENCE | headline claims |
| P-11 | Conclusions no stronger than results? | C-EVIDENCE | abstract, conclusions |
| P-12 | Values beyond established limits or far from others? | C-EVIDENCE | moment per V |
| P-13 | Every processing step described? | C-PROCESSING | Figs. 2–4, S7 |
| P-14 | Unprocessed data shown for headline results? | C-PROCESSING | S3, S4 |
| P-15 | Features robust to processing parameters? | C-PROCESSING | λM, threshold |
| P-16 | Number of independent samples stated? | C-STATISTICS | mesa, field sweeps |
| P-17 | Effect sizes with uncertainties? | C-STATISTICS | histograms, adjacency |
| P-18 | Analysis choices and exclusions disclosed? | C-STATISTICS | S7 field pairs |
| P-19 | Uncertainties stated and carried through? | C-UNCERTAINTY | Hc, d, Msat, moment |
| P-20 | Instruments calibrated (height, amplitude)? | C-UNCERTAINTY | d, Bzac |
| P-21 | Is the spatial resolution (loop, height, filter) small compared with the structures claimed? | ad hoc (SQUID microscopy); Weber et al., ref. 23 [C-023] | Figs. 1–4 |
| P-22 | Is the transfer function of the reconstruction characterised, with its sensitivity to height, filter and non-uniqueness? | ad hoc (reconstruction); Broadway et al., ref. 24 [C-024] | Fig. 2, S IV |
| P-23 | Are size distributions compared between objects processed the same way, against a synthetic null? | ad hoc (segmentation); unverified judgement | Fig. 3, S6 |
| P-24 | Are simulation parameters stated with units, justified, and compared quantitatively with data through the instrument response? | ad hoc (micromagnetics); MuMax3, ref. 27, unverified judgement for the practice itself | S VII |

Dropped core items: none of the seven cards is dropped; scatter-versus-noise (C-STATISTICS 4) is folded into P-17.

## Part B: reference triage

Record checks were run with `verify_citations.py` on DOIs that the reviewer supplied (the paper's list has none). All 30 references match a registry record (refs. 12, 15 and 23 after correcting the reviewer's first DOI guesses); no retraction or correction notice was reported. For refs. 20, 21, 25, 26 and 28 the script could not compare titles containing markup; authors and year agree.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 3 | source for V moment and up/down anisotropy | p. 4 | matches | high |
| 11 | main support for Cr contrast | p. 1–2, 5 | matches | high |
| 12 | main support for Cr contrast | p. 1–2, 5 | matches | high |
| 14 | support for long-range FM and expansion precedent | p. 2, 5 | matches | high |
| 19 | grain-size/domain-size precedent; thermal switching time scale | p. 2, 5 | matches | high |
| 21 | growth, grain structure, lattice constants | p. 2, 4 | matches | high |
| 26 | source for V moment | p. 4 | matches | high |
| 10 | superparamagnetism; grain size | p. 1–2 | matches | medium |
| 13 | long-range FM in V-doped | p. 1 | matches | medium |
| 20 | twin grain sizes | p. 2, 4 | matches | medium |
| 23 | SQUID probe | p. 2 | matches | medium |
| 24 | reconstruction method | p. 2–3 | matches | medium |
| 25 | lattice constants | p. 4 | matches | medium |
| 9 | quantization accuracy number | p. 1 | matches | medium |
| 15 | long-range FM in V-doped | p. 1 | matches | medium |

Background, low priority (all match): 1, 2, 4–8, 16–18, 22, 27–30.

**Incomplete or placeholder citations:** none found.

**Uncited work:** none that the review needs beyond the reference list. The relevant precedent is already cited (refs. 13, 14), though what ref. 14 says about singly doped films is not mentioned (see Reference [14]).
