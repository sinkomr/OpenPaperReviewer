# Group E: Model, significance, availability

### E-01: Close agreement with the model

**Claim (verbatim).** "the oscillation frequency and coherence depend systematically on inter-chain coupling and quantum-dot detunings, in close agreement with our model for short, partially protected chains" (abstract)

**Internal evidence.** The systematic dependence is shown (Fig. 2–4). Agreement with ED10/ED11 is qualitative: the maps share the fan, the flux dependence, the diagonal/antidiagonal selection and the contrast between chain and cross-chain detuning. No measured and simulated quantity is overlaid, noise widths were chosen to reproduce ED7/ED8 and "No fitting procedure is performed" (Methods VII). Quantitatively (table in group D, lever arm assumed) the measured widths are about 25–75 % of the model's, mostly about half. This is metric dependent: with the rms metric the ratios run from about 30 % to above 100 % (outer pair). On both metrics the inner pair is narrower than the outer (0.14 against 0.24 mV here) where the model gives similar widths (13 and 11 µeV), but dot-to-dot differences in lever arm, suggested by unequal L1 and L2 widths against equal model widths, could account for this. ED10i simulates the coupler dependence, but no T2 is extracted to compare with Fig. 2d.

**Literature.** The model class follows [C-002].

**Alternatives.** Unequal lever arms or dot-coupler couplings, or smaller t and Δ than in Table 1, could account for the differences.

**Standard practice.** Overlay linecuts or widths with measured lever arms (P-4, P-21).

**Strongest reading.** The model reproduces the trends qualitatively.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, ED10, Methods VII; C-006
- **Would settle it:** Measured lever arms, t and Δ in the model, and overlays of visibility width, frequency and T2 with data.
- **Summary:** Agreement is qualitative; no quantitative comparison is shown and some widths differ.

### E-02: Model reproduces the main observations

**Check.** ED10 and ED11 do reproduce the qualitative features listed under E-01. "Reproduces the main observations" claims no more than that.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. ED10, ED11
- **Summary:** The main qualitative features appear in the simulations.

### E-03: Demonstration of a Majorana parity qubit

**Claim (verbatim).** "we demonstrate a Majorana parity qubit by realizing coherent coupling between two-site Kitaev chains" (abstract)

**Internal evidence.** Shown: initialization by measurement, readout, and coherent rotation about one axis set by the inter-chain coupling, with a driven decay time of about 26 ns at 107 MHz (about f·T2 = 3 periods). Not shown: rotation about a second axis, a Ramsey or idle coherence time, relaxation time of the superposition, or gate and readout fidelity. The longitudinal term appears only as a tilt during coupled evolution (Fig. 3i,j). The introduction says arbitrary rotations "can be generated"; that is theory.

**Literature.** The roadmap for this system treats two-axis control as part of operating it as a qubit [C-002]; the cited simulation proposes both Rabi and Ramsey experiments [C-003].

**Alternatives.** The observation is that of a coherent two-level system; what makes it this qubit is E-05.

**Standard practice.** P-17, P-18.

**Strongest reading.** Coherent one-axis oscillations between parity states of two coupled minimal chains, with single-shot readout.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, 3, conclusion; C-002
- **Would settle it:** A Ramsey sequence with a controlled z rotation (coupling off, chain detuned) giving T2* and two-axis control.
- **Summary:** One-axis coherent oscillation is shown; full qubit control and idle coherence are not.

### E-04: First coherent control

**Claim (verbatim).** "Our results establish the first coherent control of a Majorana qubit" (abstract)

**Internal evidence.** Asserted. Coherent control of the coupling is shown (B-01).

**Literature.** Web searches in this review found theory proposals [C-002, C-003] and this experiment, and no earlier time-domain control of such a qubit. A search cannot establish priority.

**Alternatives.** Not applicable. **Standard practice.** Priority rests on the literature.

**Strongest reading.** No earlier demonstration was found.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: abstract; C-002; C-003
- **Summary:** No earlier demonstration was found; the search was limited.

### E-05: Encoded in Majorana zero modes of minimal chains

**Claim (verbatim).** "encoded in the fermion parity of Majorana zero modes in minimal Kitaev chains" (abstract)

**Internal evidence.** The hybrid-gate selection rules (Fig. 3), the single versus paired dot detuning behaviour (Fig. 4) and the near-equal frequencies are what two chains near t = Δ, µ = 0 give. The transport tune-up and any direct measure of Majorana localization are not in this paper.

**Literature.** These are poor man's Majoranas, protected only to first order in dot energies [C-001]; with interactions a degeneracy alone need not mean well-separated modes, and the even/odd frequency difference is a proposed measure [C-002].

**Alternatives.** Any two weakly coupled parity doublets give the same low-energy Hamiltonian, as Methods VIII states; the dot-detuning data argue for the two-chain structure.

**Standard practice.** An independent measure of Majorana polarization would be good to have.

**Strongest reading.** As written, for poor man's Majoranas with overlap bounded only roughly.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, 4; C-001; C-002
- **Summary:** Selection rules and detuning response match coupled minimal chains.

### E-06: Route to a protected qubit in longer chains

**Check.** A forward statement resting on theory of longer chains; later analysis says exponential protection can be revealed in longer chains while the coupling operations stay unprotected [C-005], as the paper also says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-005
- **Summary:** A theoretical prospect, stated with its limitation.

### E-07: Data and code available

**Check.** The Zenodo record holds raw data, figure datasets, notebooks and theory code under CC-BY; the figure datasets opened and reproduced the quoted fits. The raw archive (4.9 GB) was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-006
- **Summary:** The deposit exists and its figure data reproduce the fits.

### E-08: Exponential protection

**Check.** Standard result for separated Majoranas [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-005
- **Summary:** Established theory.

### E-09: Properties of poor man's Majoranas

**Check.** The original proposal describes them as unprotected topologically but otherwise sharing Majorana properties [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** Matches the source.

## Group E summary

- Verdicts: 7 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-05
- Registry changes made in this phase: none
