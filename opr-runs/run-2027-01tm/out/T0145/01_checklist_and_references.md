# Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: MBE growth with post-growth Te deposition (ad hoc items written), Hall and quantum Hall transport (ad hoc), SdH/Lifshitz–Kosevich analysis (ad hoc), XRD (no ad hoc items). No core card was dropped.

| Item | Source | Question | Where |
|---|---|---|---|
| P-1 | C-AVAILABILITY | Data and analysis available? | whole paper |
| P-2 | C-AVAILABILITY | Supplementary items supplied? | Notes S1–S12 |
| P-3 | C-UNCERTAINTY | Uncertainties stated and carried through? | Figs. 2–4 |
| P-4 | C-UNCERTAINTY | Resistance and geometry calibration described? | Methods |
| P-5 | C-CONTROLS | Control comparison (uncapped, over-capped)? | Figs. 1–2 |
| P-6 | C-CONTROLS | Ordinary alternatives tested by measurement? | mechanism, Dirac |
| P-7 | C-CONTROLS | Protection against expectation (assignment of ν, choice of fields)? | Fig. 4 |
| P-8 | C-PROCESSING | Every processing step described? | Figs. 3–4 |
| P-9 | C-PROCESSING | Results robust to processing choices; raw data shown? | Figs. 3–4 |
| P-10 | C-EVIDENCE | Independent lines of evidence for each headline? | abstract |
| P-11 | C-EVIDENCE | Conclusions no stronger than results? | abstract, conclusion |
| P-12 | C-EVIDENCE | Values beyond established limits? | µ, v_F |
| P-13 | C-CONSISTENCY | Same values everywhere; recomputable? | v_F, n2D, E |
| P-14 | C-CONSISTENCY | Figures show what the text says? | Figs. 2, 4 |
| P-15 | C-CONSISTENCY | Separate measurements show different data? | Figs. 1–3 |
| P-16 | C-STATISTICS | Sample counts and selection disclosed? | Fig. 4 |
| P-17 | C-STATISTICS | Scatter consistent with the measurement; drawn curves marked as fits? | Fig. 4(f) |
| P-18 | ad hoc (SdH) | Massless carriers: does the cyclotron mass scale as √n2D down to low n? Benchmark: Novoselov et al. 2005 [C-002] | Fig. 4(b) |
| P-19 | ad hoc (QHE) | Is quantization and zero Rxx shown quantitatively, and top/bottom surface filling identified? Benchmark: Yoshimi et al. 2015 [C-003] | Figs. 2, 4 |
| P-20 | ad hoc (transport) | Are mobility exponents compared with Boltzmann-theory predictions for the named scatterer? Benchmark: Das Sarma et al. 2011 [C-001] | Fig. 2(e) |
| P-21 | ad hoc (growth) | Is a claimed stoichiometry change measured by a composition probe? Unverified judgement (no benchmark source opened) | Fig. 1 |

## Part B: Reference triage

Record checks were run with `verify_citations.py` on 2027-01-02 where a DOI was available. No notices were reported for any record checked.

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| [32] | sole support for the statement that bulk prevented full quantization; gap value | pp.3–4, 9 | matches | high |
| [45] | sole support for the "half the thickness" comparison; prior films | pp.4 | matches (title of journal version differs slightly in wording) | high |
| [48, 49] | theoretical basis of both mobility exponents | p.7 | matches | high ([49]) |
| [29] | nanoflake n/p types | p.5 | matches | medium |
| [5–9] | comparison data in Fig. 2(e) | pp.6, 11 | [5] matches; [6–9] not checked | medium |
| [25] | TI prediction, gap | pp.2–3, 9 | matches | medium |
| [4] | QHE background | p.2 | matches | low |
| [53] | penetration depth | p.11 | matches (no year printed) | low |

Background, low priority, not checked: [1–3, 10–24, 26–28, 30, 31, 33–44, 46, 47, 50–52, 54–56]. [30] and [36] are the same work listed twice.

Placeholder citations: none.

Relevant work not cited: Novoselov et al. 2005 (doi:10.1038/nature04233) is the standard √n cyclotron-mass test of massless carriers that Fig. 4(b) attempts.
