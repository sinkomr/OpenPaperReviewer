# Phase 2: Claims registry

## Group A: Device, drive and mechanism

### A-01
- **Text (verbatim):** "we engineer dissipation in a flux-tunable transmon qubit by using sideband modulation to bring it into resonance with a lossy resonator, opening an on-demand Purcell decay channel"
- **Location:** Abstract
- **Type:** method
- **Tier:** 1, established sideband technique
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1b black, Fig. 3a
- **References cited for it:** [51]
- **Supplementary material:** not needed
- **Checklist items:** P-7

### A-02
- **Text (verbatim):** "Parametric frequency modulation is a standard tool in superconducting circuits for activating tunable interactions and implementing quantum gates."
- **Location:** Abstract
- **Type:** citation
- **Tier:** 1, textbook background
- **Headline:** no
- **Evidence offered in the paper:** Sec. I citations
- **References cited for it:** [39]–[50]
- **Supplementary material:** not needed

### A-03
- **Text (verbatim):** "resulting in a time-dependent qubit frequency ωq (t) ≈ ωq + Am cos(ωm t), where ωq is the static transition frequency, Am is the effective modulation amplitude, and ωm is the modulation frequency."
- **Location:** Sec. II.A, p. 2
- **Type:** method
- **Tier:** 1, standard circuit theory
- **Headline:** no
- **Evidence offered in the paper:** asserted; Jacobi–Anger expansion, geff ≈ g0 J2(Am/ωm)
- **References cited for it:** [51]
- **Supplementary material:** not needed
- **Checklist items:** P-17

### A-04
- **Text (verbatim):** "Without this n = 2 sideband modulation, the resonant coupling geff strictly vanishes, and the qubit remains Purcell-protected."
- **Location:** Sec. II.A, p. 2
- **Type:** model
- **Tier:** 1, dispersive-limit statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a off-resonant baseline
- **Depends on:** A-01
- **Supplementary material:** not needed

### A-05
- **Text (verbatim):** "the qubit frequency is shifted to ωq,on /2π = 4.259 GHz due to modulation-induced AC Stark shift."
- **Location:** Sec. II.B, p. 3
- **Type:** interpretation
- **Tier:** 1, known effect of flux modulation
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-17

### A-06
- **Text (verbatim):** "We measure modulation-induced qubit-resonator coupling geff /2π = 0.14 MHz and a resonator decay rate of κ/2π = 0.375 MHz."
- **Location:** Sec. II.B, p. 3
- **Type:** quantity
- **Tier:** 1, routine calibration
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-18

## Group B: Measured spectra

### B-01
- **Text (verbatim):** "pulsing this channel on and off does not simply lower the time-averaged decay rate; instead, it reorganizes the dissipation spectrum into a structured interference pattern."
- **Location:** Abstract; Sec. II.C
- **Type:** observation
- **Tier:** 2, new measurement within established physics
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1b, c; Fig. 3
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-7

### B-02
- **Text (verbatim):** "In the continuous case, the spectrum is characterized by a single, relatively broad resonance dip centered at the n = 2 sideband transition"
- **Location:** Sec. II.C, p. 3; Figs. 1b, 3a
- **Type:** observation
- **Tier:** 1, expected response
- **Headline:** no
- **Evidence offered in the paper:** Figs. 1b, 3a
- **Supplementary material:** not needed

### B-03
- **Text (verbatim):** "Near the center of the spectrum, the interference features are separated by δωm /2π = 1/(2tc ), where tc = τon + τoff is the duration of one on/off block."
- **Location:** Sec. II.C, p. 3
- **Type:** quantity
- **Tier:** 2, central quantitative result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1b, c; Fig. 3
- **Supplementary material:** not needed
- **Checklist items:** P-4

### B-04
- **Text (verbatim):** "At larger detunings, a weaker set of off-center features appears with twice this spacing."
- **Location:** Sec. II.C, p. 3; Figs. 1b, 3c
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b
- **Supplementary material:** not needed

### B-05
- **Text (verbatim):** "The resulting two-dimensional spectrum shows that both the central interference dips and the weaker detuned features shift systematically with τ."
- **Location:** Sec. II.C; Fig. 1c
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1c
- **Supplementary material:** not needed

## Group C: Analytical model

### C-01
- **Text (verbatim):** "For an initial state |ψ0 ⟩ = |e, 0⟩, the excited-state probability after N on/off blocks Pe (N ) is calculated using the Chebyshev-polynomial representation of powers of a 2 × 2 matrix"
- **Location:** Sec. III.A, Eq. (3); App. A
- **Type:** model
- **Tier:** 1, standard matrix identity
- **Headline:** no
- **Evidence offered in the paper:** Eqs. (A1)–(A10)
- **Supplementary material:** not needed

### C-02
- **Text (verbatim):** "δon/off = nωm − ωr − ωq,on/off are corresponding sideband detunings in the on/off segments"
- **Location:** Sec. III.A, p. 4; App. A
- **Type:** model
- **Tier:** 1, definition
- **Headline:** no
- **Evidence offered in the paper:** definition
- **Supplementary material:** not needed
- **Checklist items:** P-4

### C-03
- **Text (verbatim):** "Thus, the central-dip spacing is set by the cycle time. The single-window coupling and resonator loss primarily determine the envelope, width, and contrast"
- **Location:** Sec. III.B, Eqs. (4)–(6)
- **Type:** model
- **Tier:** 1, elementary phase argument
- **Headline:** no
- **Evidence offered in the paper:** Eqs. (4)–(6)
- **Supplementary material:** not needed

### C-04
- **Text (verbatim):** "the transfer probability separates into two factors: one describing the response of a single modulation window and one describing interference among the N repeated windows."
- **Location:** Sec. III.A; App. B, Eqs. (B1)–(B5)
- **Type:** model
- **Tier:** 1, algebra
- **Headline:** no
- **Evidence offered in the paper:** Eqs. (B1)–(B5)
- **Depends on:** C-01
- **Supplementary material:** not needed

### C-05
- **Text (verbatim):** "reveals a close structural correspondence to N-slit Fraunhofer diffraction, with each on-window acting as a temporal aperture."
- **Location:** Abstract; Sec. II.D; App. B; Sec. IV
- **Type:** interpretation
- **Tier:** 2, analogy resting on a derivation
- **Headline:** yes
- **Evidence offered in the paper:** Eqs. (B5), (B6)
- **Depends on:** C-04
- **Supplementary material:** not needed

## Group D: Model against data, and switching edges

### D-01
- **Text (verbatim):** "A Chebyshev-propagator model for the repeated on/off block reproduces the measured spectra"
- **Location:** Abstract
- **Type:** comparison
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3, 4
- **Depends on:** C-01, A-06
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-20

### D-02
- **Text (verbatim):** "the same repeated-block model based on Eq. (3) reproduces the emergence and growth of multiple interference dips as the number of on/off blocks is increased."
- **Location:** Sec. III.A; Fig. 3b
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b
- **Depends on:** C-01, A-06
- **Supplementary material:** not needed
- **Checklist items:** P-20

### D-03
- **Text (verbatim):** "The agreement is also visible in the two-dimensional comparison, where the simulated spectra capture the evolution of the central interference features with pulse duration and modulation detuning."
- **Location:** Sec. III.A; Figs. 3d, 4
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3d
- **Supplementary material:** not needed

### D-04
- **Text (verbatim):** "showing interference features confined within the single-slit, sinc2 Ωτon/2 envelope (dashed black curves)"
- **Location:** Fig. 3 caption (d)
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3d
- **Supplementary material:** not needed

### D-05
- **Text (verbatim):** "these smaller dips are consequence of sharp on/off switching edges (solid red line) which are not captured with the piecewise-constant model (cyan dashed) where we assume smooth switching."
- **Location:** Fig. 3 caption (c); Sec. III.C
- **Type:** interpretation
- **Tier:** 2, causal attribution
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c, Eqs. (7)–(9)
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-19

### D-06
- **Text (verbatim):** "Including the switching-induced loss channels reproduces the positions of both the central and outer dips."
- **Location:** Sec. III.C, p. 5
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c
- **Supplementary material:** not needed
- **Checklist items:** P-5

### D-07
- **Text (verbatim):** "these resonances can be suppressed by using smoother pulse edges, which reduce the higher-frequency Fourier components generated by abrupt switching."
- **Location:** Sec. III.C, p. 6
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** D-05
- **Supplementary material:** not needed

## Group E: Timing control

### E-01
- **Text (verbatim):** "Because the total cycle time (tc = 3τ ) is the same in both cases, the interference dips have the same frequency spacing; the main difference appears in their width and contrast."
- **Location:** Sec. III.D; Fig. 4
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Supplementary material:** not needed

### E-02
- **Text (verbatim):** "As a result, the (2τ, τ ) sequence produces a narrower envelope, so fewer interference dips fit within the central response, but the longer interaction time makes the visible dips stronger."
- **Location:** Sec. III.D
- **Type:** interpretation
- **Tier:** 1, follows from the pulse length
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Supplementary material:** not needed

### E-03
- **Text (verbatim):** "Experimental data and simulation of (a) longer-off sequences, (τon , τoff ) = (2τ, τ ), and (b) longer-on sequences, (τon , τoff ) = (τ, 2τ )."
- **Location:** Fig. 4 caption
- **Type:** method
- **Tier:** 1, labelling
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4 schematics
- **Supplementary material:** not needed
- **Checklist items:** P-3

### E-04
- **Text (verbatim):** "Thus the duty cycle provides a direct control knob over the balance between coherent exchange and phase accumulation, thereby shaping both the contrast and spacing of the interference pattern."
- **Location:** Sec. III.D
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Supplementary material:** not needed
- **Checklist items:** P-3

### E-05
- **Text (verbatim):** "By varying the pulse duration and duty cycle, we demonstrate control over the spacing, contrast, and envelope of the dissipation spectrum."
- **Location:** Abstract
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1c, 3d, 4
- **Supplementary material:** not needed

## Group F: Significance and outlook

### F-01
- **Text (verbatim):** "These results establish pulsed parametric modulation as a direct method for shaping engineered dissipation in superconducting circuits and provide a new control knob for open quantum system dynamics."
- **Location:** Abstract; Sec. IV
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1–4
- **Depends on:** B-01, E-05
- **Supplementary material:** not needed
- **Checklist items:** P-21

### F-02
- **Text (verbatim):** "opening a route to dynamically reconfigurable many-body dissipative phases, directional photon routing, and non-Hermitian Floquet physics [56] that are inaccessible with static reservoir engineering"
- **Location:** Sec. IV, p. 7
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [56]
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Parametric frequency modulation is a standard tool…" | A-02 |
| Abstract 2: "Here, we engineer dissipation…" | A-01 |
| Abstract 3: "We find that pulsing…" | B-01 |
| Abstract 4: "A Chebyshev-propagator model…" | D-01, C-05 |
| Abstract 5: "By varying the pulse duration…" | E-05 |
| Abstract 6: "These results establish…" | F-01 |
| Conclusion 1–3: "We investigated pulsed Purcell…", "Each on window…" | B-01, C-05 |
| Conclusion 4: "The resulting interference organizes…" | B-03, C-03 |
| Conclusion 5: "A Chebyshev-propagator description captures…" | C-04, D-01 |
| Conclusion 6–8: "These results show…", "By varying…", "This establishes…" | E-05, F-01 |
| Conclusion 9: "The results presented here rely on a single…" | scope statement, no separate claim |
| Conclusion 10–11: "A natural and considerably richer extension…", "Independently programming…" | F-02 |

## Reading list (Phase 4)

[51] (high). Added because the registry or a verdict leans on them: [39] (sideband basis); Didier et al. (A-03, A-05); Kofman and Kurizki, Fischer et al. (prior work; D-05).
