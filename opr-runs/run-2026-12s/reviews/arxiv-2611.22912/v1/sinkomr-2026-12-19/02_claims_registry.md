# Phase 2: Claims registry

Claim texts are quoted from the preprint (arXiv:2611.22912v1). Page numbers are those of 00_extraction.md. Checklist items (P-n) refer to 01_checklist_and_references.md.

## Group A: Device and readout characterization of single-orientation nanomagnets

### A-01
- **Text (verbatim):** "The nanomagnet arrays have dimensions of approximately 4 µm × 4 µm and are positioned at the center of the channel (Fig. 1b) in a region of uniform current, which is verified with finite-element simulations (Supplementary Note 1)."
- **Location:** Results, p. 5; SI Note 1, SI Fig. 1a
- **Type:** method
- **Tier:** 1, a finite-element check of a standard geometry
- **Headline:** no
- **Evidence offered in the paper:** SI Fig. 1a (COMSOL current density at 48 mA)
- **Supplementary material:** fully needed, available
- **Checklist items:** P-4

### A-02
- **Text (verbatim):** "The signal reaches a minimum at µ0H = +6 mT (−6 mT), corresponding to the threshold magnetic field beyond which magnetization reversal occurs."
- **Location:** Results, p. 5; Fig. 1d
- **Type:** observation
- **Tier:** 1, a routine hysteresis reading
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1d
- **Supplementary material:** not needed
- **Checklist items:** P-3

### A-03
- **Text (verbatim):** "We therefore set the probing field amplitude to |µ 0Hprobe| = 5 mT for every measurement, which is the largest field that can be applied before magnetic field-induced magnetization switching takes place."
- **Location:** Results, p. 5–6
- **Type:** method
- **Tier:** 1, choice of a measurement setting
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1d (one orientation and one field angle, θnm = 90°, θH = 20°); SI Fig. 2 (R_H(H) for all orientations)
- **Depends on:** A-02
- **Supplementary material:** partly needed, available
- **Checklist items:** P-5

### A-04
- **Text (verbatim):** "The |∆R| is largest at θH ≈ −90° and decreases as θH is increased, reaching zero when the magnetic field is aligned parallel to the long axis at θH = −20°."
- **Location:** Results, p. 6; Figs. 1e, 1f, 2e
- **Type:** observation
- **Tier:** 1, the standard cos 2θ·sin(θH − θnm) form of the planar Hall response
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1e, 1f (θnm = −20°); Fig. 2e (all orientations)
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-16

### A-05
- **Text (verbatim):** "This angular dependence of the planar Hall response is well reproduced by micromagnetic simulations, as shown in Supplementary Note 2."
- **Location:** Results, p. 6; SI Note 2, SI Fig. 2
- **Type:** model
- **Tier:** 1, a standard micromagnetic comparison
- **Headline:** no
- **Evidence offered in the paper:** SI Fig. 2 (experiment and simulation side by side)
- **Depends on:** A-04
- **Supplementary material:** fully needed, available
- **Checklist items:** P-29

## Group B: Orientation dependence of the switching current and its mechanism

### B-01
- **Text (verbatim):** "These hysteresis loops provide clear evidence of SOT-induced magnetization reversal in single-orientation nanomagnet arrays"
- **Location:** Results, p. 7; Figs. 1f, 2c
- **Type:** interpretation
- **Tier:** 2, attribution of current-induced switching to SOT in a new stack and geometry
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1f, 2c (loops); Oersted-field simulation (SI Note 1); macrospin comparison (SI Note 3)
- **Depends on:** A-04
- **Supplementary material:** partly needed, available
- **Checklist items:** P-22, P-23

### B-02
- **Text (verbatim):** "the critical switching current exhibits a strong dependence on θnm, more than doubling from 22 mA to 50 mA when decreasing the angle from θnm = 50° down to θnm = 10°"
- **Location:** Results, p. 7; Fig. 2d
- **Type:** quantity
- **Tier:** 1, a value read from the paper's own plot
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-15

### B-03
- **Text (verbatim):** "in the range 50°< θnm < 90°, the critical switching current shows only a weak dependence on orientation, remaining relatively constant across this regime."
- **Location:** Results, p. 7; Fig. 2d
- **Type:** observation
- **Tier:** 1, a reading of Fig. 2d
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-16

### B-04
- **Text (verbatim):** "These two regimes reflect a fundamental change in the switching mechanism"
- **Location:** Results, p. 7–8 (cites ref. 38); Fig. 2d
- **Type:** interpretation
- **Tier:** 2, a mechanism assignment within an established framework (Type X/Type Y)
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d; ref. 38; SI Note 3 and SI Fig. 4
- **References cited for it:** [38]
- **Depends on:** B-02, B-03
- **Supplementary material:** partly needed, available
- **Checklist items:** P-23, P-29

### B-05
- **Text (verbatim):** "The measured angular dependence is reproduced by macrospin simulations (see Supplementary Note 3) and is consistent with predominantly damping-like spin-orbit torques as presented in Supplementary Fig. 4."
- **Location:** Results, p. 8; SI Note 3, SI Fig. 4
- **Type:** model
- **Tier:** 2, a model–data comparison used to assign the torque type
- **Headline:** no
- **Evidence offered in the paper:** SI Fig. 4
- **References cited for it:** [38], SI-2, SI-4
- **Depends on:** B-02
- **Supplementary material:** fully needed, available
- **Checklist items:** P-2, P-23, P-29

### B-06
- **Text (verbatim):** "Furthermore, the Oersted field at the maximum switching current remains below the nanomagnet coercive field, indicating that it is not responsible for the magnetization switching (Supplementary Fig. 1b)."
- **Location:** Results, p. 8; SI Note 1, SI Fig. 1b
- **Type:** interpretation
- **Tier:** 2, exclusion of an alternative mechanism
- **Headline:** no
- **Evidence offered in the paper:** SI Fig. 1b (COMSOL, 3.5 mT at 48 mA); Fig. 1d (coercive field about 6 mT)
- **Depends on:** A-02
- **Supplementary material:** fully needed, available
- **Checklist items:** P-7, P-15

### B-07
- **Text (verbatim):** "By injecting current pulses of selected amplitude through an underlying heavy-metal layer, we achieve field-free, selective spin–orbit torque switching of the individual nanomagnet sublattices."
- **Location:** Introduction, p. 4
- **Type:** interpretation
- **Tier:** 2, a statement about mechanism and about the absence of an assisting field
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2–4 (current loops); Methods p. 19 (sequence)
- **Depends on:** B-01, C-02
- **Supplementary material:** not needed
- **Checklist items:** P-22, P-24

## Group C: Two-sublattice arrays: selective switching and readout

### C-01
- **Text (verbatim):** "Four distinct jumps in ∆R are observed, each corresponding to the switching of one sublattice"
- **Location:** Results, p. 8–9; Fig. 3 (top)
- **Type:** observation
- **Tier:** 1, a plain reading of the loop
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3, SI Fig. 5, 6
- **Supplementary material:** partly needed, available
- **Checklist items:** P-16

### C-02
- **Text (verbatim):** "This ensures that there is no overlap of critical switching currents between the sublattices, as highlighted by the shaded regions in Figs. 2c and 2d, enabling sequential and independent SOT-induced switching of each sublattice employing a single current channel."
- **Location:** Results, p. 8; Figs. 2c, 2d
- **Type:** observation
- **Tier:** 2, a new result within an established framework (the key enabling step of the work)
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2c, 2d (switching ranges 13.7–23.0, 24.8–36.2, 37.3–43.0 mA read from the figure); Figs. 3 and 4a
- **Depends on:** B-02, B-03
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-20, P-25

### C-03
- **Text (verbatim):** "Second, with appropriate selection of θH, the switching events of either one or both sublattices can be selectively detected."
- **Location:** Results, p. 9; Fig. 3, SI Fig. 5, 6
- **Type:** observation
- **Tier:** 2, selective readout by field angle is the second enabling step
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3 (θH = 20°, −80°, −20°); SI Fig. 6
- **Depends on:** A-04
- **Supplementary material:** partly needed, available
- **Checklist items:** P-27

### C-04
- **Text (verbatim):** "First, the dependence of ∆R on θH observed for single-orientation nanomagnet arrays is preserved in two-orientation nanomagnet arrays, confirming that each sublattice contributes independently to the measured signal."
- **Location:** Results, p. 9; Fig. 2e versus Fig. 3
- **Type:** interpretation
- **Tier:** 1, linear superposition of signals
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2e, Fig. 3, SI Fig. 5
- **Depends on:** A-04, C-01
- **Supplementary material:** partly needed, available
- **Checklist items:** P-27

## Group D: Triangular ASI: eight states, the compensated state and imaging

### D-01
- **Text (verbatim):** "this major loop runs through six of the eight states: ① → ② → ③ → ④ as the θnm = −80°, 40° and −20° sublattices are successively reversed by positive pulses"
- **Location:** Results, p. 10; Fig. 4a (top)
- **Type:** observation
- **Tier:** 2, sequential switching of three sublattices in the combined lattice
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4a (top), SI Fig. 7
- **Depends on:** C-02, C-03
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-20, P-25

### D-02
- **Text (verbatim):** "we now apply the same approach to the triangular ASI and demonstrate access to all 2³ = 8 magnetization states, labeled ① to ⑧ in Figs. 4b and 4c."
- **Location:** Results, p. 9–10; Fig. 4a–c (also Abstract, Discussion)
- **Type:** observation
- **Tier:** 2, a new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4a (ΔR curves with states ①–⑦ labelled), Fig. 4b, 4c (protocols and schematics for ①–⑧), Fig. 4d (MFM of ④ and ⑤)
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-28

### D-03
- **Text (verbatim):** "as ∆R at a given current pulse amplitude depends on the preceding pulse sequence, leading to the history dependence of the signal."
- **Location:** Results, p. 10; Fig. 4a
- **Type:** observation
- **Tier:** 1, hysteresis by construction
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4a (major loop versus minor loop at θH = −60°)
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-17

### D-04
- **Text (verbatim):** "Notably, this transition from an uncompensated to a fully magnetically compensated state is achieved entirely through current pulse protocols, without the need for a staggered conjugate field."
- **Location:** Results, p. 11; Fig. 4c, 4d
- **Type:** observation
- **Tier:** 2, a new route to a flux-closure state
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c (protocol), Fig. 4d (MFM of ④ and ⑤); text on p. 11 (a small number of 40° magnets "unintentionally reversed")
- **Depends on:** D-01, D-09
- **Supplementary material:** not needed
- **Checklist items:** P-28

### D-05
- **Text (verbatim):** "Specifically, we demonstrate combined electrical writing and reading of a compensated state in a triangular artificial spin ice."
- **Location:** Abstract; Results, p. 9–11
- **Type:** observation
- **Tier:** 2, the central demonstration
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4a, 4c, 4d
- **Depends on:** D-01, D-04
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-11

### D-06
- **Text (verbatim):** "Despite the vanishing net moment, the planar Hall measurement still yields a clear, non-vanishing ΔR signal for this compensated magnetic configuration, whose amplitude can be further tuned by varying θH (Fig. 4a)."
- **Location:** Results, p. 11; Fig. 4a
- **Type:** observation
- **Tier:** 3, a claim about the central open problem in the field of compensated magnets; it needs evidence that excludes an offset or background
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4a (three stacked panels at θH = −60° and 90°)
- **Depends on:** D-01, D-05
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-9, P-10, P-26

### D-07
- **Text (verbatim):** "This constitutes a direct electrical readout of a magnetically compensated state, a capability that remains one of the central open challenges in antiferromagnetic spintronics"
- **Location:** Results, p. 11
- **Type:** significance
- **Tier:** 3, claims to address a central open problem of antiferromagnetic spintronics
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4a; the Introduction (p. 3) for the open problem
- **References cited for it:** none in the sentence
- **Depends on:** D-06, C-04
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-10, P-12

### D-08
- **Text (verbatim):** "Here we use artificial spin ice as a mesoscale platform in which compensated order can be engineered, directly imaged, and electrically controlled."
- **Location:** Abstract; Fig. 4c–e
- **Type:** observation
- **Tier:** 2, combines three demonstrations for the compensated state
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4c (protocol), Fig. 4d (MFM of ⑤), Fig. 4e
- **Depends on:** D-04, D-05
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-28

### D-09
- **Text (verbatim):** "The magnetic configurations are independently confirmed with spatial imaging, allowing the electrical readout to be directly correlated with the underlying magnetic order."
- **Location:** Introduction, p. 4; Fig. 4d
- **Type:** observation
- **Tier:** 2, independent confirmation by a second technique
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4d (MFM of states ④ and ⑤)
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-28

### D-10
- **Text (verbatim):** "This protocol drives the system into the magnetic ground state of the triangular ASI, which is characterized by alternating flux-closed loops of spins in the triangular plaquettes (Fig. 4e)."
- **Location:** Results, p. 11; Fig. 4e
- **Type:** interpretation
- **Tier:** 1, identification of a known state of the lattice
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4e (SEM with shaded plaquettes); no energy calculation
- **Depends on:** D-04
- **Supplementary material:** not needed
- **Checklist items:** P-12

### D-11
- **Text (verbatim):** "At θH = 90° (bottom plot of Fig. 4a), all three switching events are again resolved, but with a clearly different ∆R response from θH = −60°"
- **Location:** Results, p. 10; Fig. 4a (bottom)
- **Type:** observation
- **Tier:** 1, readout depends on field angle, as in single-orientation arrays
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a (bottom), SI Fig. 7
- **Depends on:** C-03
- **Supplementary material:** partly needed, available
- **Checklist items:** P-16

## Group E: Interpretation and significance

### E-01
- **Text (verbatim):** "Importantly, the fully compensated state produces a finite planar Hall response despite its zero net magnetization, reminiscent of recent observations of Hall responses in compensated altermagnetic systems10."
- **Location:** Discussion, p. 11
- **Type:** comparison
- **Tier:** 2, a comparison with a different physical system
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a; ref. 10
- **References cited for it:** [10]
- **Depends on:** D-06
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-12

### E-02
- **Text (verbatim):** "the structural symmetry of our triangular lattice prevents it from possessing a net toroidal moment39"
- **Location:** Discussion, p. 12
- **Type:** citation
- **Tier:** 1, a symmetry statement
- **Headline:** no
- **Evidence offered in the paper:** ref. 39
- **References cited for it:** [39]
- **Supplementary material:** not needed
- **Checklist items:** P-12

### E-03
- **Text (verbatim):** "if we replace each nanomagnet in the triangular unit cell with a pair of side-by-side nanomagnets, this would allow antiferrotoroidal order to be established through the same current-pulse protocol"
- **Location:** Discussion, p. 12
- **Type:** interpretation
- **Tier:** 2, a proposal for a new structure
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence (refers to ref. 20)
- **References cited for it:** [20]
- **Supplementary material:** not needed
- **Checklist items:** P-12

### E-04
- **Text (verbatim):** "the combination of multiple accessible spin states, nonlinear switching dynamics, and history-dependent resistance response fulfills the key prerequisites for physical reservoir computing."
- **Location:** Discussion, p. 12
- **Type:** significance
- **Tier:** 2, an application claim
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence (refs. 33–35 cited in the Introduction)
- **Depends on:** D-02, D-03
- **Supplementary material:** not needed
- **Checklist items:** P-12

### E-05
- **Text (verbatim):** "Our results establish an approach to electrically programmable compensated magnetic systems and provide an important foundation for reconfigurable magnetic devices and unconventional computing."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, a statement of significance. Not marked headline: the abstract's results do not depend on it; it states an outlook.
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2–4 taken together
- **Depends on:** D-02, D-05, E-04
- **Supplementary material:** not needed
- **Checklist items:** P-12

### E-06
- **Text (verbatim):** "However, simultaneous electrical writing and readout of the complete magnetic state space of a compensated ASI has not yet been realized."
- **Location:** Introduction, p. 4
- **Type:** significance
- **Tier:** 2, a statement of novelty against the literature
- **Headline:** no
- **Evidence offered in the paper:** refs. 28–32 (electrical probes of ASI); ref. 37 cited elsewhere
- **References cited for it:** [28]–[32]
- **Supplementary material:** not needed
- **Checklist items:** P-12

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Compensated magnetic systems, such as antiferromagnets…" | background (no claim of the paper's own results; context for D-07) |
| Abstract 2: "Yet, electrical writing and reading of their order remains…" | background (context for D-07) |
| Abstract 3: "Here we use artificial spin ice as a mesoscale platform…" | D-08, D-04, D-09 |
| Abstract 4: "Specifically, we demonstrate combined electrical writing and reading…" | D-05, D-06 |
| Abstract 5: "Exploiting the orientation dependence of the spin–orbit torque switching current…" | B-01, B-02, B-03, B-05, C-02, C-03, D-01 |
| Abstract 6: "This grants access to all eight magnetization states…" | D-02, D-03, D-05 |
| Abstract 7: "Our results establish an approach…" | E-05, E-04 |
| Discussion 1: "In summary, we have demonstrated full electrical writing and readout…" | D-01, D-02, D-05, C-02, C-03 |
| Discussion 2: "Importantly, the fully compensated state produces a finite planar Hall response…" | E-01, D-06 |
| Discussion 3: "While the flux-closure configuration… toroidal" | E-02, E-03 |
| Discussion 4: "Furthermore, the combination of multiple accessible spin states…" | E-04 |
| Introduction last paragraph: "…field-free, selective spin–orbit torque switching…" | B-07 |
| Introduction last paragraph: "The magnetic configurations are independently confirmed…" | D-09 |
| Introduction: "…has not yet been realized." | E-06 |

## Reading list for Phase 4

High priority in Phase 1, and the main outside support for B-04 and B-05: [38] (Liu et al. 2021), SI-4 (Liu et al. 2020), and [37] (Takahashi et al. 2019).
