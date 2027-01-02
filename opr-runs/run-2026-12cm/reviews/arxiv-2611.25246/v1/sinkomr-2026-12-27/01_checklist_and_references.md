# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: wet release and polymer-supported transfer with optical microscopy; contact-angle surface-energy analysis; SFG vibrational spectroscopy; XRD/XRR/STEM; ellipsometry; magnetometry and transport. Ad hoc items are written for the first four. Those resting on the paper's own equation (2) or on a geometric cross-check need no outside benchmark; the others are unverified judgement.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data, code and supplements available? | C-AVAILABILITY | whole paper |
| P-2 | Are uncertainties stated and propagated, instruments calibrated? | C-UNCERTAINTY | Figs. 2-4; pp. 9-11 |
| P-3 | Is there a control that changes Mn alone (same cPC content and washing)? | C-CONTROLS | Figs. 2E, 3A-B |
| P-4 | Are alternative causes of fewer blisters (modulus, permeability, residue of synthesis) tested? | C-CONTROLS | pp. 7-8 |
| P-5 | Are processing steps (background subtraction, fits) described? | C-PROCESSING | Figs. 2F, 3E, 4 |
| P-6 | Is the evidence proportionate to "crack-free" and "centimetre-scale"? | C-EVIDENCE | abstract; Fig. 3B |
| P-7 | Do text, figures and captions agree in values and samples? | C-CONSISTENCY | whole paper |
| P-8 | Number of membranes and fields per condition; selection of images? | C-STATISTICS | Figs. 1, 2E, 3A-B |
| P-9 | Are blisters and cracks quantified (density, size, area fraction) on several samples? (unverified judgement) | ad hoc: transfer | Figs. 1, 2E, 3 |
| P-10 | Is adhesion evaluated for the medium in which delamination happens (water), not only in air? (basis: paper eq. 2) | ad hoc: surface energy | pp. 7-8 |
| P-11 | Are all resonances fitted and compared, on a surface representative of the membrane, with a blank? (unverified judgement) | ad hoc: SFG | Fig. 2F |
| P-12 | Do XRR, STEM and growth thickness agree? (geometric cross-check) | ad hoc: structure | Fig. 3E-G |

No core card was dropped. Randomization and blinding do not materially apply.

## Part B: Reference triage

Record check by identifier lookup (scripts/verify_citations.py); 38 listed DOIs matched, plus records for refs. 21-24, 42, 44, 45, 52.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 21 Moon 2026 | prior crack-free transfer with polymer support | p. 3 | matches | medium |
| 23 Zhang 2024 | basis of sacrificial layer | p. 5 | matches | high |
| 43 Kahlenberg 2001 | source of SAO-427 lattice constants | p. 5 | no identifier given; found by title (doi:10.1180/002646101750377551) | high (number) |
| 24 Lu 2016 | prolonged aqueous etching | p. 6 | matches | medium |
| 44, 45 Effendy, Berkelaar | theoretical basis of osmotic blistering | p. 6 | matches | high |
| 42 Kinoshita 2019 | residue after thermal removal | pp. 3, 8 | matches | medium |
| 52 Urushibara 1995 | benchmark moment | p. 11 | matches | medium |

Background, low priority (records match where a DOI is given; others not checked): 1-20, 22, 25-41, 46-51, 53-58. One background DOI lookup returned a correction notice (doi:10.1038/s41586-023-06576-6, from the Crossref record of ref. 2, Cao et al., "The future transistors"; the notice itself was not opened); no claim leans on it.

**Incomplete citations.** Several entries lack volume, pages or identifiers (for example refs. 3, 12, 46); no "[ref]" placeholders.

**Uncited work a reader would expect.** None named beyond what the paper cites.
