# Group D: Field response and vortex lattice

### D-01: Flux-quantized vortex lattice

**Check.** B/n = 2.07e-15 T m². A rough count of the maps (field of view about 200 nm) at 0.2, 0.5 and 1 T gives about 4, 10 and 20, as expected.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Map counts and the slope agree with one flux quantum per vortex.

### D-02: Distorted quasi-hexagonal lattice

**Check.** Fig. 2b shows the distorted pattern. The anisotropy explanation is offered as likely, not demonstrated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in the maps, FFT and autocorrelation at 6 T.

### D-03: Coherence peak moves outward with field

**Claim (verbatim).** "the coherence peak progressively shifts to higher binding energies as the magnetic field increases" (p. 4, Fig. 2d)

**Internal evidence.** Fig. 2d and 2e agree: ratio about 1.25 at 8 to 9 T. The spectra also broaden strongly and the zero-bias value rises to about 0.55.

**Literature.** Not needed.

**Alternatives.** Concern the meaning, not the observation (D-05).

**Standard practice.** Number of locations and an error bar are not given (Minor).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 4, Fig. 2d
- **Summary:** The peak maxima move from about 0.80 to about 1.0 mV between 0 and 9 T.

### D-04: Unlike other type-II superconductors

**Claim (verbatim).** "This behavior contrasts with the data for most other type-II superconductors" (p. 4, Fig. 2e)

**Internal evidence.** Fig. 2e plots points from [22, 44-52] with no extraction rule, temperature or field direction.

**Literature.** The cited sources were not opened in this run.

**Alternatives.** Different broadening, field geometry or normalization between studies.

**Standard practice.** A table of how each point was obtained.

**Strongest reading.** Within the points plotted, K2Cr3As3 alone rises.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 4, Fig. 2e
- **Would settle it:** The extraction rules and per-material conditions.
- **Summary:** The ten literature data sets and how EP was extracted from each were not checked.

### D-05: Shift shows weak magnetic pair breaking

**Claim (verbatim).** "The anomalous enhancement of the coherence-peak energy observed here thus supports the relatively weak magnetic pair-breaking effect" (p. 4; conclusion)

**Internal evidence.** The argument treats the maximum position as the gap scale. Over the same fields the peaks fall from about 2.4 to 1.3 and zero-bias conductance rises to about 0.55, while the curves cross unity near a nearly unchanged bias.

**Literature.** Lifetime broadening of a tunneling gap edge is a measured effect [C-016]. Computed here from N(E) = |Re[(E − iΓ)/√((E − iΓ)² − Δ²)]|, the usual broadened BCS form: Δ = 0.8 meV fixed, Γ = 0.05, 0.2, 0.3 meV put the maximum at 0.83, 0.95, 1.05 meV (up to +31 %), with zero-bias 0.06, 0.24, 0.35. This reproduces the size of the shift without any stronger pairing; it is not a fit to the data.

**Alternatives.** Pair-breaking or spatial-average broadening; Doppler smearing; core-state leakage. None is modelled in the paper. Zeeman splitting and Doppler shift are invoked without estimate.

**Defence.** The paper attributes the filling of the gap bottom to leakage from vortex cores (p. 4). Added in-gap weight does not show that the peak maximum still marks Δ; the peaks themselves fall and widen, and no fit separates the two.

**Standard practice.** Fit each spectrum to extract Δ and Γ separately (P-28).

**Strongest reading.** The peak maximum moves outward while the spectrum broadens and fills.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 4; conclusion; C-016
- **Would settle it:** Fits of Fig. 2d separating gap from broadening, with Zeeman and Doppler estimates.
- **Summary:** A fixed gap with growing lifetime broadening moves the peak maximum outward by this much.

### D-06: Consistent with triplet pairing

**Claim (verbatim).** "is consistent with the widely discussed spin-triplet pairing in this system from an electronic-spectroscopy perspective" (p. 4)

**Internal evidence.** Rests on D-05.

**Literature.** Field-direction dependence of spin susceptibility, not tunneling peak position, is what [16] uses [C-005].

**Alternatives.** Singlet superconductor with broadening.

**Standard practice.** A quantitative prediction differing between singlet and triplet.

**Strongest reading.** The data do not argue against triplet pairing.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-05
- **Basis:** paper: p. 4; C-005
- **Would settle it:** A model predicting the field dependence for each pairing state.
- **Summary:** The shift does not discriminate pairing states; the paper concedes it is no direct proof.

## Group D summary

- Verdicts: 3 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: splits or merges, or none: none
