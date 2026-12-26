# Phase 1: Checklist and reference triage

## Part A: Checklist

No user concerns (standard review, automated run). Techniques the paper uses: (i) quantum Hall transport of epitaxial-graphene p-n junction devices at 1.6 K, 9 T (Figs. 1, 2); (ii) Landauer-Büttiker (LB) network modelling, in Python and in LTspice; (iii) combinatorial enumeration of terminal configurations and a Shannon-entropy statistic (Fig. 4, Supplementary). Ad hoc items are written for all three.

### Core cards (all seven apply; none dropped)

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, with a stated location? | C-AVAILABILITY 1 | whole paper |
| P-2 | Are the code and the configuration lists available, or the analysis detailed enough to rewrite? | C-AVAILABILITY 2 | Python solver, Figs. 3–4 |
| P-3 | Does each reported quantity carry an uncertainty, and is its origin stated? | C-UNCERTAINTY 1 | Figs. 1(d), 2(d–g) plateaus |
| P-4 | Are uncertainties carried into derived quantities (e.g. deviation from predicted q)? | C-UNCERTAINTY 2 | plateau vs. prediction |
| P-5 | Is the calibration of the resistance and field measurements described? | C-UNCERTAINTY 3 | pp. 3, 6 |
| P-6 | Is there a control in which the effect should be absent, and is it shown? | C-CONTROLS 1 | validation of the solver |
| P-7 | Were steps taken against expectation bias (fixed analysis, choice of examples)? | C-CONTROLS 2 | choice of configurations shown |
| P-8 | Is every ordinary alternative to each interpretation tested, not only argued? | C-CONTROLS 3 | entropy hierarchy, mechanism |
| P-9 | Is each step from raw data to plotted trace described? | C-PROCESSING 1 | Figs. 1, 2 traces |
| P-10 | Is unprocessed data available beside the processed? | C-PROCESSING 2 | Figs. 1, 2 |
| P-11 | Do the features a claim rests on survive reasonable processing choices (here: choice of grids, N, counting rule)? | C-PROCESSING 3 | Fig. 4 |
| P-12 | Is the evidence proportioned to the size of each tier-3 claim? | C-EVIDENCE 1 | no tier-3 claims |
| P-13 | Does more than one independent line of evidence support each headline claim? | C-EVIDENCE 2 | headline claims |
| P-14 | Does each conclusion correspond to a result in the body, stated no more strongly? | C-EVIDENCE 3 | abstract, conclusions |
| P-15 | Does any value lie beyond established limits? | C-EVIDENCE 4 | "never go beyond an order of magnitude"; q values |
| P-16 | Are samples and values the same everywhere (text, captions, supplement)? | C-CONSISTENCY 1 | grid names and counts in Fig. 4 vs. Supplement |
| P-17 | Can quoted statistics be recomputed? | C-CONSISTENCY 2 | R_H fractions, entropies |
| P-18 | Do figures show what the text says, with labelled axes and units? | C-CONSISTENCY 3 | Figs. 1–4 |
| P-19 | Do separate panels show different data? | C-CONSISTENCY 4 | Fig. 1(d), Fig. 2(d–g) |
| P-20 | Is the number of independent samples/units stated for each result? | C-STATISTICS 1 | devices, configurations |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | plateau agreement; entropy differences |
| P-22 | Are analysis choices disclosed (exclusions, how examples were chosen, comparisons made)? | C-STATISTICS 3 | which grids, N compared |
| P-23 | Is the scatter what the measurement should give? | C-STATISTICS 4 | measured traces |

### Ad hoc items (technique-specific)

| Id | Question | Source | Applies to | Benchmark |
|---|---|---|---|---|
| P-24 | Quantum Hall transport: is quantization demonstrated to the precision the claim needs (longitudinal resistance, contact resistance, current dependence, deviation from the nominal value)? | ad hoc | Figs. 1(c), 2(c) | none opened; unverified judgement (standard QHE metrology practice, e.g. Ref. [1] of the paper) |
| P-25 | p-n junction edge-channel model: is the ideal fully equilibrated LB picture established for these devices (junction sharpness, B range, plateau values), and are plateau offsets reported against it? | ad hoc | Eq. 2, Figs. 1(d), 2(d–g) | J. R. Williams et al., Science 317, 638 (2007), arXiv:0704.3487 (opened) |
| P-26 | LB/LTspice modelling: is the model validated independently of the code (an independent implementation or measured values for each topology), and are LTspice outputs shown? | ad hoc | Python solver, LTspice | M. Ortolano and L. Callegaro, Meas. Sci. Technol. 26, 085018 (2015) (abstract only); own recomputation (see Phase 3) |
| P-27 | Entropy statistic: is the logarithm base stated and used consistently, and is the enumeration (which configurations count, uniform weighting) defined? | ad hoc | Eq. 4, Fig. 4 | none; logic (unverified judgement) |
| P-28 | Entropy comparison across topologies: are the compared grids matched in the quantity that bounds the statistic (number of boundary contacts, hence number of configurations), so that the difference can be attributed to topology? | ad hoc | Fig. 4(a–g), Supplement | none; logic (unverified judgement) |

## Part B: Reference triage

Record checks were done with `verify_citations.py` on 29 references for which I found an identifier by a Crossref title search (the paper gives no DOIs), plus a hand check of reference 2; results below. The paper's reference list has no notices attached in the records seen. Reference 2 is printed without its first author's initial ("Tzalenchuk, S. Lara-Avila, …"), a Cosmetic point.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [13] Williams, DiCarlo, Marcus, Science 317, 638 (2007) | theoretical/experimental basis of the pn-junction edge-state picture; background for LB | p. 2 (pnJ devices) | matches (arXiv:0704.3487) | none found | medium |
| [14] Liu et al., J. Phys. D 53, 275301 (2020) | prior Corbino pnJ work | pp. 2 | matches | none found | low |
| [18] Rigosi et al., Physica B 582, 411971 (2020) | basis of Eq. 1 and of the validation devices (linear chain) | pp. 2–3 | matches | none found | high (basis of a method and of Fig. 1(d) prediction) |
| [19] Patel et al., AIP Adv. 10, 025112 (2020) | prior multi-terminal measurements validating LTspice/analytics | p. 2 | matches | none found | medium |
| [20] Patel et al., J. Phys. D 53, 345302 (2020) | prior checkerboard devices; "viability of scalable designs" | pp. 2, 4 | matches | none found | high (supports the claim that LB solver agrees with checkerboard data) |
| [21] Liu et al., AIP Adv. 10, 035205 (2020) | prior Corbino dartboard devices | pp. 2, 4 | matches | none found | high (only measured Corbino support) |
| [30] Ortolano and Callegaro, Meas. Sci. Technol. 26, 085018 (2015) | basis of the LTspice model | p. 3, 4 | matches | none found | medium |
| [9] Jarrett et al.; [10] Scaletta et al. | star-mesh networks; basis of the p. 10–11 statements | p. 10 | matches | none found | medium |
| [22]–[29] fabrication refs | method basis for fabrication and doping | p. 3 | all match (ref 27: Crossref record lacks authors and year, title matches) | none found | low |

Background, low priority: [1]–[8], [11], [12], [15]–[17]: records match, no notices found, and nothing in the claims leans on them beyond background. Reference 2 matched after a manual lookup (doi:10.1038/nnano.2009.474; my first automated lookup returned a different record, which was my search error, not the paper's).

Incomplete or placeholder citations in the text: none. The text cites [9, 22–29] for the functionalization sentence (p. 3), a range that includes a review on h-BN [29] and a photoresponse paper [28]; it is not a placeholder, but see claim A-01.

Relevant work not cited: none named. (No source was found that I could name and open.)
