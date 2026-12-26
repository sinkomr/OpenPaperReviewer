# Claims registry

## Group A: Measurement method

### A-01
- **Text (verbatim):** "The qubit transition frequency is not affected significantly by the applied electric field since transmons are designed to be insensitive to offset charge [33]."
- **Location:** Fast defect environment mapping, p. 1
- **Type:** method
- **Tier:** 1, standard transmon property
- **Headline:** no
- **Evidence offered in the paper:** asserted with reference
- **References cited for it:** [33]
- **Supplementary material:** not needed

### A-02
- **Text (verbatim):** "This results in millisecond-scale time resolution, comparable with some of the fastest relaxation rate measurements [11], albeit with larger uncertainty."
- **Location:** Fast defect environment mapping, p. 2
- **Type:** method
- **Tier:** 1, instrumental performance
- **Headline:** no
- **Evidence offered in the paper:** 4096 bins of 64 repetitions per sweep (Fig. 1)
- **References cited for it:** [11]
- **Supplementary material:** not needed
- **Checklist items:** P-10

### A-03
- **Text (verbatim):** "we average over 64 repetitions, which yields sufficient single-shot statistics to resolve the changes in Pe produced by strongly coupled TLS defects."
- **Location:** Fast defect environment mapping, p. 2
- **Type:** method
- **Tier:** 1, visible in the raw maps
- **Headline:** no
- **Evidence offered in the paper:** Figs. 1b, 2, 3, 4
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-3, P-10

### A-04
- **Text (verbatim):** "a change in the background Pe occurs near ∼ 38h ... it does not affect the sweep-direction comparison below."
- **Location:** Individual TLS tracking, p. 2
- **Type:** method
- **Tier:** 1, internal control
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b; Fig. 2 compares directions within the same sweep cycle
- **Supplementary material:** not needed
- **Checklist items:** P-4

## Group B: Hysteresis observations

### B-01
- **Text (verbatim):** "we observe significant differences between Pe,↑ and Pe,↓ (clearly visible for Vg ≲ 0V in Fig. 1 (c)), indicating memory effects in the defect environment [22]."
- **Location:** p. 2, Fig. 1c
- **Type:** observation
- **Tier:** 2, new measurement in an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1c, 2a-c
- **References cited for it:** [22]
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-6, P-7

### B-02
- **Text (verbatim):** "Strongly coupled TLS defects reproducibly exhibit history-dependent resonance voltages"
- **Location:** Introduction, p. 1
- **Type:** observation
- **Tier:** 2, generalization from the defects shown
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2-4 (TLS-1, TLS-2)
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-6

### B-03
- **Text (verbatim):** "Our repeated mapping shows that this hysteresis persists over many hours and is therefore not a transient artefact."
- **Location:** Conventional hysteresis, p. 2
- **Type:** observation
- **Tier:** 1, directly visible
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c
- **Depends on:** B-01
- **Supplementary material:** not needed

### B-04
- **Text (verbatim):** "the same TLS crosses the qubit resonance twice in one sweep direction but only once in the opposite direction, producing three dips in Pe."
- **Location:** Reappearance hysteresis, p. 2; Figs. 2e, 3
- **Type:** observation
- **Tier:** 2, unusual but directly visible
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2e, 3a,b
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-5

### B-05
- **Text (verbatim):** "These events are absent from the faster-sweep data at Te < 60 h and appear in the slower-sweep data at Te > 80 h. This indicates sweep-rate-dependent switching"
- **Location:** Probabilistic hysteresis, p. 3
- **Type:** observation
- **Tier:** 2, kinetic signature
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2f; Fig. 4
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-6

### B-06
- **Text (verbatim):** "similar behaviour is seen for TLS-2 as well as other TLS."
- **Location:** Phenomenological mechanism, p. 4
- **Type:** observation
- **Tier:** 2, extends the finding
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c (TLS-2 conventional hysteresis)
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-12

### B-07
- **Text (verbatim):** "the simultaneous jumps of TLS-1 and TLS-2 in Fig. 2(a,b), while other defects remain unchanged, are consistent with coupling to a common electric environment."
- **Location:** p. 4
- **Type:** interpretation
- **Tier:** 1, worded as consistency
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a,b
- **Supplementary material:** not needed
- **Checklist items:** P-7

## Group C: Fluctuator model and sweep-rate data

### C-01
- **Text (verbatim):** "The observations can be explained by TLS coupling to electric field-polarised charge fluctuators in the defect bath."
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 2, established mechanism applied to new data
- **Headline:** yes
- **Evidence offered in the paper:** Phenomenological model, Figs. 3, 4
- **References cited for it:** [1], [22-25]
- **Depends on:** B-01, B-04, C-03
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-9, P-12

### C-02
- **Text (verbatim):** "This model predicts a sharp onset or termination of the TLS induced dip in Pe when the CF switching threshold overlaps with the TLS resonance. Such a threshold is observed in Fig. 3(b) between 24 h and 31 h"
- **Location:** p. 4, Fig. 3b
- **Type:** comparison
- **Tier:** 2, qualitative model test
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b inset
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-5

### C-03
- **Text (verbatim):** "Sweep-rate dependence is not observed in (a), but is visible in (b), where TLS-1 appears at the lower-voltage location with higher probability for lower sweep rates."
- **Location:** Fig. 4 caption
- **Type:** observation
- **Tier:** 2, central kinetic evidence
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4a-d
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-4, P-6

### C-04
- **Text (verbatim):** "the probabilities of TLS-1 appearing in the left, right, or both locations are plotted."
- **Location:** Fig. 4 caption, Fig. 4d
- **Type:** quantity
- **Tier:** 2, data entering the timescale fit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c,d
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-3, P-13

### C-05
- **Text (verbatim):** "We find Vsym ∼ −4.6 V"
- **Location:** p. 4, Eq. (1) and Fig. 4
- **Type:** quantity
- **Tier:** 2, model parameter
- **Headline:** no
- **Evidence offered in the paper:** fit of Eq. (1), Fig. 4d
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-13

## Group D: Timescales

### D-01
- **Text (verbatim):** "τeq = 5.4 ± 0.3 s, where the quoted uncertainty is the standard error obtained from the fit and does not account for model uncertainty."
- **Location:** p. 4
- **Type:** quantity
- **Tier:** 2, numerical result of the paper
- **Headline:** no
- **Evidence offered in the paper:** fit of Eq. (1) to Fig. 4d
- **Depends on:** C-04, C-05
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-9, P-11, P-13

### D-02
- **Text (verbatim):** "we observe several hysteretic effects in the TLS environment with memory timescales of the order of seconds"
- **Location:** Abstract; Discussion
- **Type:** quantity
- **Tier:** 2, headline result within known phenomena
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2, 4; Eq. (1)
- **Depends on:** C-03, D-01
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-13

### D-03
- **Text (verbatim):** "The associated equilibration times are many orders of magnitude longer than the qubit lifetime and typical resonant TLS coherence times"
- **Location:** Discussion, p. 4
- **Type:** comparison
- **Tier:** 1, arithmetic
- **Headline:** no
- **Evidence offered in the paper:** T1 about 30 µs; equilibration of seconds
- **Depends on:** D-02
- **Supplementary material:** not needed

### D-04
- **Text (verbatim):** "far beyond the lifetimes of individual TLS defects."
- **Location:** Abstract
- **Type:** comparison
- **Tier:** 2, comparison with literature
- **Headline:** no
- **Evidence offered in the paper:** Introduction; no TLS lifetime measured
- **References cited for it:** [16], [26]
- **Depends on:** D-02
- **Supplementary material:** not needed

## Group E: Context, novelty and implications

### E-01
- **Text (verbatim):** "Previously, such long timescales for charge relaxation have been only observed in other platforms such as single-electron transistors [25]."
- **Location:** p. 4
- **Type:** citation
- **Tier:** 2, priority statement
- **Headline:** no
- **Evidence offered in the paper:** asserted with reference
- **References cited for it:** [25]
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-12

### E-02
- **Text (verbatim):** "coherence times are typically measured in microseconds, with only a few recent works demonstrating relaxation times in the 10-100 ms range [16, 26]"
- **Location:** Introduction, p. 1
- **Type:** citation
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** asserted with references
- **References cited for it:** [16], [26]
- **Supplementary material:** not needed

### E-03
- **Text (verbatim):** "with the TLS-phonon relaxation rates typically seen in amorphous glasses in the kHz range [24]."
- **Location:** Introduction, p. 1
- **Type:** citation
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** reference
- **References cited for it:** [24]
- **Supplementary material:** not needed

### E-04
- **Text (verbatim):** "Similar behaviour has previously been attributed to coupling between a TLS and a slow field-polarised charge fluctuator"
- **Location:** p. 2
- **Type:** citation
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** references
- **References cited for it:** [22], [30]
- **Supplementary material:** not needed

### E-05
- **Text (verbatim):** "the associated memory effects which can introduce temporally correlated noise."
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 2, implication
- **Headline:** no
- **Evidence offered in the paper:** history dependence of Figs. 2-4
- **References cited for it:** [17], [27-29]
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-9

### E-06
- **Text (verbatim):** "Our method enables detailed mapping of the dynamics of the bath's coupled microscopic degrees of freedom and the associated memory effects"
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, methodological claim
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1-4
- **Depends on:** A-02, A-03
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-14

### E-07
- **Text (verbatim):** "This information may be used to improve qubit-stabilisation and quantum error correction protocols."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 1, speculative outlook
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **References cited for it:** [20], [30-32]
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "We reveal long-lived memory effects…" | B-01, D-02 |
| Abstract 2: "Using a fast TLS mapping method…" | A-02, B-04, D-02, D-04 |
| Abstract 3: "The observations can be explained…" | C-01 |
| Abstract 4: "Our method enables detailed mapping…" | E-05, E-06 |
| Abstract 5: "This information may be used…" | E-07 |
| Discussion 1-2: "In summary, we show…", "This memory appears…" | B-01, C-01, D-02 |
| Discussion 3: "The associated equilibration times…" | D-03 |
| Discussion 4-5: "Our method thus provides…", "Further extending our method…" | E-06 |
| Discussion 6: "Furthermore, this understanding…" | E-07 |

## Reading list

[22], [25], [30] (Phase 1 high priority); [5], [16], [26], [15], [24], [11] (needed for timescale and background claims).

