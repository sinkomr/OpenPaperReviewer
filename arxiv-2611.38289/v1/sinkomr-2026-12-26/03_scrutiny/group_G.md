# Group G: conclusions and significance

### G-01: Mixed-topology bubbles mediate skyrmion formation

**Claim (verbatim).** "These results support a mechanism in which mixed-topology bubbles mediate dipole skyrmion formation in Fe/Gd multilayers" (Abstract)

**Internal evidence.** The simulations show the II→III→I route. Experimentally, the only sequence shown is stripe → candidate Type-III, which is still labelled Type-III at the last field shown (Fig. 2f); no candidate is seen becoming Type-I. The simulation uses parameters from [5] that are not stated, 80 nm thickness for a 90 nm stack, collapses at about 230 mT against 110 mT measured, and uses α = 1.

**Literature.** Monopole-mediated stripe-to-skyrmion conversion in Fe/Gd has been reported [C-008] and Type-III intermediates in Fe3Sn2 [C-006], which makes the mechanism plausible. The parameters in [C-001] are Ms = 400 emu/cm³, Ku = 4×10⁵ erg/cm³, A = 5×10⁻⁷ erg/cm, from ×80 films.

**Alternatives.** Ultrafast events in the experiment may follow other routes, or Type-I may form directly in unobserved ways.

**Standard practice.** Experimental capture of the sequence, or robustness of the simulated route across parameters.

**Strongest reading.** The mechanism operates in the authors' micromagnetic model, and is plausible for Fe/Gd given prior work.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c-f; Fig. 5l; Sec. III.C; C-008
- **Would settle it:** A field series showing the same object change from candidate Type-III to Type-I, and simulations across α, A, Ku, Ms, thickness and seed.
- **Summary:** Shown in one simulation protocol; the experiment observes no III-to-I conversion.

### G-02: Routes for control

**Claim (verbatim).** "and suggest routes for controlling topology selection in centrosymmetric magnetic multilayers." (Abstract)

**Internal evidence.** The conclusion repeats that the results 'suggest routes' without naming a control knob, a value or a test.

**Literature.** Field-history control is reported in [C-009].

**Alternatives.** Not applicable.

**Standard practice.** State the proposed knob and its predicted effect.

**Strongest reading.** In-plane field and damping are candidate knobs.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. VI
- **Would settle it:** A simulated or measured change of the Type-I fraction with a stated control parameter.
- **Summary:** No route is specified or tested.

### G-03: Explains apparent stochasticity

**Claim (verbatim).** "This interpretation also explains why topology selection during stripe collapse appears stochastic in imaging experiments." (Sec. V, p. 9)

**Internal evidence.** The argument relies on neighbouring domains changing the demagnetizing field. No outcome is correlated with neighbourhood, and Sec. VI says their role is future work, a limitation the paper states.

**Literature.** None.

**Alternatives.** Thermal fluctuations, disorder, pinning.

**Standard practice.** Correlate outcomes with local environment.

**Strongest reading.** It is a reasonable hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. V; Sec. VI
- **Would settle it:** Outcome versus neighbour distance and orientation in the simulations.
- **Summary:** Neighbour effects are invoked but not analyzed; the paper defers them to future work.

### G-04: Not a protocol artefact

**Claim (verbatim).** "supports mixed-topology bubbles as physical intermediates rather than artifacts of a particular simulation protocol." (Sec. V, p. 10)

**Internal evidence.** One sweep protocol, one damping, one mesh and one analyzed run; the 273 K run is not shown. The experimental items listed rest on the hand classification examined under C-02 and do not discriminate Type-III from Type-II.

**Literature.** Type-III states are reported in other simulations and materials [C-005], [C-006], as Sec. II notes (refs [18,19]). That supports their being more than a feature of this protocol, though not their occurrence in this film.

**Alternatives.** Mesh-dependent Bloch-point dynamics, damping.

**Standard practice.** Vary the protocol.

**Strongest reading.** Type-III states are not peculiar to this protocol, given prior reports; this paper's own data do not show that for this film.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II; Sec. III.C; Sec. V; C-005; C-006
- **Would settle it:** Seeds, damping, cell size and ramp rate varied.
- **Summary:** Prior reports make Type-III states credible; this paper's one protocol and non-discriminating experimental inputs do not show it here.

### G-05: Origin of offsets

**Claim (verbatim).** "a higher effective collapse field would produce smaller projected domains without changing the topological distinction between Type-II and Type-III populations." (Sec. V, p. 9-10)

**Internal evidence.** Collapse fields differ by 2.1 (110 vs about 230 mT). The slab is 80 nm while 120 × (0.34+0.41) nm = 90 nm. Experimental |B| reaches about 0.7 T (Fig. 4d), above μ0·Ms = 0.50 T for the Ms of [C-001] (0.63 T for the top of their 350-500 emu/cm³ range), which points to a different Ms or an induction scale error.

**Literature.** [C-001] gives the parameters and their range.

**Alternatives.** Induction calibration (thickness or defocus) error.

**Standard practice.** Measure Ms and Ku of this film; state the phase-to-tesla conversion.

**Strongest reading.** Temperature, disorder and calibration can shift fields and sizes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. V; Sec. III.A; C-001
- **Would settle it:** Magnetometry on this film and a simulation at 90 nm with those values.
- **Summary:** Plausible for size, untested for the distinction; thickness and parameter mismatch are not mentioned.

## Group G summary

- Verdicts: 0 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
