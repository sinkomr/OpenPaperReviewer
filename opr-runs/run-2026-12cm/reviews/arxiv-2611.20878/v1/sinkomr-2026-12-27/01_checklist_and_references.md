# Phase 1: Checklist and reference triage

Techniques central to the headline: magneto-optical imaging of all-optical switching, Fresnel-mode Lorentz TEM with simulation, asymmetric domain-wall creep for DMI. Ad hoc items are written for all three.

## A. Checklist

| P | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do measured and derived values carry uncertainties, carried through? | C-UNCERTAINTY | Eq. 1, Fig. S3 |
| P-3 | Is there a control in which the effect should be absent (linear or opposite helicity; film without DMI)? | C-CONTROLS | Figs. 1, 2, 4 |
| P-4 | Are ordinary alternatives tested (pinned bubble domain; hybrid or Bloch wall; non-DMI asymmetry)? | C-CONTROLS, C-EVIDENCE | pp. 3–6 |
| P-5 | Are background subtraction and filtering described and do features survive them? | C-PROCESSING | Figs. 1–4 |
| P-6 | Does the strength of evidence match "solely DMI" and "defect-free"? | C-EVIDENCE | abstract, p. 6 |
| P-7 | Are samples, fluences, fields and values the same everywhere? | C-CONSISTENCY | whole paper |
| P-8 | Can derived numbers be recomputed from the inputs? | C-CONSISTENCY | p. 6, Fig. S3 |
| P-9 | How many independent domains or spots stand behind each statement? | C-STATISTICS | Figs. 1–4, S2 |
| P-10 | Is the DMI field taken from the symmetry axis of speed against Hx, measured for both field signs and both walls? | ad hoc (creep DMI; benchmark Je et al. 2013, doi:10.1103/PhysRevB.88.214401) | Fig. S3 |
| P-11 | Are non-DMI contributions to the velocity asymmetry considered? | ad hoc (benchmark Lavrijsen et al. 2015, doi:10.1103/PhysRevB.91.104414) | Fig. S3 |
| P-12 | Is Néel assignment based on untilted and tilted Fresnel images with the sensitivity to a Bloch component stated? | ad hoc (LTEM; benchmarks Benitez et al. 2015, doi:10.1038/ncomms9957; Pöllath et al. 2020, doi:10.1016/j.ultramic.2020.112973) | Figs. 2, 3 |
| P-13 | Do the image simulations use the experimental imaging conditions? | ad hoc (LTEM; matter of logic) | Methods |
| P-14 | Are deterministic and stochastic switching defined by repeated exposures from the same initial state? | ad hoc (AO-HDS; matter of logic) | Figs. 1b, S2 |

No core card was dropped. Blinding and randomization (part of C-CONTROLS) do not apply in a meaningful way.

## B. Reference triage

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| 50 Metaxas 2007 | source of Ms, Δ, D (key numbers) | p. 6, p. 7 | matches | high |
| 48 Je 2013 | basis of the DMI method | pp. 5, 19 | matches | high |
| 19 Thiaville 2012 | theory, Eq. 1 | pp. 1, 6 | matches | high |
| 49 Lemesh 2017 | theory, Eq. 1 | p. 6 | matches | high |
| 4 (= 26) Je 2018 | prior laser writing; background for novelty | pp. 1 | matches | high (bears on novelty) |
| 7 Li 2024 | prior laser-writable Néel skyrmions | p. 1 | matches | high (bears on novelty) |
| 33 Khusyainov 2026 | support for four states | p. 1–2 | matches | medium |
| 35 Benitez 2015 | LTEM contrast of Néel walls | p. 3 | matches | medium |
| 44 Pöllath 2020 | Bloch contrast stronger | p. 4 | matches | medium |
| 46 Lavrijsen 2015; 47 Hrabec 2014 | DMI method | p. 5 | matches | medium |
| 51 Legrand 2018 | thick multilayers give hybrid walls | p. 6 | matches | medium |
| 21 Boulle 2016 | naming of Néel skyrmions | p. 1 | matches | low |

References 1–3, 5, 6, 8–18, 20, 22–25, 27–32, 34, 36–43, 45, 52: background or tool, low priority. All have a DOI or arXiv id and were looked up with `verify_citations.py`. Year "mismatch" flags on 3, 8, 11, 22, 23, 25, 27, 28, 38 come from the reference text being cut off before the year in the lookup list; none is a real mismatch in the records seen. No correction or retraction notice was reported.

**Incomplete or duplicate citations:** refs 4 and 26 are the same paper. The supplement has its own reference list.

**Relevant uncited work:** none named beyond what the paper already cites.
