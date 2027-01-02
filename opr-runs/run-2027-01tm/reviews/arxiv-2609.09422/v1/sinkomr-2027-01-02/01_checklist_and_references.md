# Phase 1: Checklist and reference triage

## Part A: Checklist

All seven core cards apply. C-STATISTICS item 1 is read as "number of devices and of repeated cooldowns"; C-CONTROLS item 2 (blinding) is kept only as P-12.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available beyond "on request"? | C-AVAILABILITY | Data statement |
| P-2 | Do reported values carry uncertainties, carried into derived quantities (ρ, σ, Δ)? | C-UNCERTAINTY | Figs. 1-4 |
| P-3 | Are calibrations described (geometric factor, capacitances, thermometry, current)? | C-UNCERTAINTY | Methods |
| P-4 | Is there a control where each claimed effect should be absent? | C-CONTROLS | Figs. 1-3 |
| P-5 | Is each ordinary alternative tested by measurement? | C-CONTROLS | all headline claims |
| P-6 | Is every processing step (symmetrization, scaling, fitting) stated with its parameters? | C-PROCESSING | Methods |
| P-7 | Do features survive other reasonable processing and fitting choices? | C-PROCESSING | Figs. 1, 4 |
| P-8 | Do independent lines of evidence support each headline claim, and are conclusions no stronger than results? | C-EVIDENCE | abstract, conclusion |
| P-9 | Do values agree between text, captions, figures and tables? | C-CONSISTENCY | throughout |
| P-10 | Can derived numbers be recomputed? | C-CONSISTENCY | Figs. 3, 4; ED tables |
| P-11 | How many devices, cooldowns and repeats? | C-STATISTICS | Methods |
| P-12 | Are choices made after seeing the data (which states, which model, which scale) disclosed? | C-STATISTICS | Methods |
| P-13 | Is the resistance-to-resistivity factor fixed independently of the semicircle being tested? Benchmark: Hilke et al., Europhys. Lett. 46, 775 (1999). | ad hoc: semicircle analysis | Figs. 1-3 |
| P-14 | Is the conductivity semicircle counted separately from ρxy quantization, to which it is equivalent? Benchmark: Shahar et al., Science 274, 589 (1996). | ad hoc: semicircle analysis | Fig. 3 |
| P-15 | Is ρxy shown deep into the insulator at the lowest temperatures, with the ρxx admixture removed? Benchmark: Hilke et al., Nature 395, 675 (1998). | ad hoc: Hall insulator | Fig. 3d, ED Fig. 4 |
| P-16 | Is an activation gap stable against the background term and fit window? Benchmark: Polshyn et al., Phys. Rev. Lett. 121, 226801 (2018) for activation-gap measurement; the sensitivity criterion itself is unverified judgement. | ad hoc: activation analysis | Fig. 4 |

Techniques: magnetotransport with field (anti)symmetrization, geometric-factor simulation, semicircle-law analysis (P-13, P-14), Hall-insulator identification (P-15), activation fits (P-16), effective-medium simulation (none).

## Part B: Reference triage

Records of the references below were checked with `verify_citations.py` on 2027-01-02: all match; the script reports no notices.

| Ref | Role | Cited | Record | Priority |
|---|---|---|---|---|
| 16 Lu 2024 | same device's first report | intro, Methods | matches | high |
| 27 Lu 2025 | EQAH states, earlier same-device work | intro, Fig. 2, Methods | matches | high |
| 36 Hilke 1999 | FQHE semicircle, prior demonstration | intro, conclusion | matches | high |
| 76 Shahar 1996 | reflection symmetry, ρxy constancy | Fig. 3 text | matches | high |
| 34 Hilke 1998 | quantized Hall insulator | conclusion | matches | medium |
| 59 Xiao 2011 | dielectric constants | gap discussion | matches (article number 165404; the list prints "84, 16") | medium |
| 50 Polshyn 2018 | graphene FQH gaps | gap discussion | matches | medium |
| 32 Ruzin & Feng 1995 | semicircle theory | intro | matches | medium |
| 31 Dykhne & Ruzin 1994 | semicircle theory | intro, Fig. 3 text | matches | medium |
| 58 Kou 2014 | graphene FQH gaps | gap discussion | matches | low |
| 30 Stern & Fu 2024 | flux attachment in Chern bands | Fig. 3 text | matches | low |
| 33, 55, 67, 69 | semicircles, EMA, QHI theory, critical conductivity | various | matches | low |

Other references (background, low priority; those with identifiers 25 and 75 match; the rest not checked): 1-15, 17-24, 26, 28, 29, 35, 37-49, 51-54, 56, 57, 60-66, 68, 70-74.

Incomplete citations: refs 7, 9-11 are given without page or article numbers; none is a placeholder.

Work not cited that a reader would expect: B. P. Dolan, "Duality and the modular group in the quantum Hall effect", arXiv:cond-mat/9805171, which derives a selection rule, and semicircular flows with one extra assumption, for which Hall-to-Hall and Hall-to-insulator transitions are allowed.
