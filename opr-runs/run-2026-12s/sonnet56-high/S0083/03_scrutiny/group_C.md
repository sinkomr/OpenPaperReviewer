# Group C: Mechanism tests

### C-01: Schottky device, nanosecond tails

**Claim (verbatim).** "interfacial built-in electric fields drive directional drift separation, resulting in prolonged transient traces with nanosecond tails indicative of trap-assisted recombination" (p. 6)

**Internal evidence.** The WSe2/Au trace in Fig. 2b stays at 0.82 to 1.0 up to 350 ps, where the plot ends. It is long-lived, but no nanosecond data are shown, and no experiment tests the trap assignment. One device; material and contact both differ from the MoS2 device.

**Literature.** Ref. [10] is a steady-state scanning photocurrent study and reports no transients [C-016].

**Alternatives.** A long carrier lifetime in this flake, or a large RC time of a resistive contact.

**Standard practice.** Show the full decay and compare like with like (P-4).

**Strongest reading.** The WSe2/Au photocurrent persists well beyond 350 ps.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b; C-016
- **Would settle it:** the trace to several nanoseconds.
- **Summary:** The trace is long-lived, but the nanosecond tail and its trap origin are not shown.

### C-02: clean single exponential, no slow tail

**Claim (verbatim).** "the Ohmic devices exhibit clean single-exponential decay profiles free of slow drift tails (Fig. 2b)." (p. 6)

**Internal evidence.** Fig. 2b shows one Ohmic trace (MoS2/Au). It levels at about 0.12 of peak from 200 to 350 ps. The 0 µm trace of Fig. 2c keeps about 25 pA of a 235 pA peak to 400 ps. No fit is drawn on Fig. 2b.

**Literature.** Not applicable.

**Alternatives.** Baseline offset, or a weak slow component.

**Standard practice.** Show fit and residuals (P-13).

**Strongest reading.** The decay is mostly fast, with a residual of roughly 10% whose origin is not stated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b, 2c
- **Would settle it:** fit with residuals and a measured pre-pulse baseline.
- **Summary:** A residual of about 10% of peak persists to the end of the traces.

### C-03: no barrier, so no drift

**Claim (verbatim).** "The absence of a Schottky barrier directly verifies that the ultrafast transient pulse is decoupled from electric-field-driven drift" (p. 6)

**Internal evidence.** The absence of a barrier is not measured (A-04). The comparison device changes semiconductor (WSe2 for MoS2) along with contact behaviour, so it isolates neither.

**Literature.** Ref. [16] reviews contacts and does not test these devices [C-007]. Short built-in-field regions can also give picosecond photocurrent [C-005].

**Alternatives.** Drift across a narrow junction field, which is fast.

**Standard practice.** Same material with two contact types, or gate tuning of one device (P-4, P-20).

**Strongest reading.** The MoS2/Au device behaves very differently from the WSe2/Au device.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** A-04
- **Basis:** paper: Fig. 2a, 2b; C-005
- **Would settle it:** a gate or contact-type series on MoS2 alone.
- **Summary:** The premise is unmeasured and the comparison changes two things at once.

### C-04: lifetime independent of position

**Claim (verbatim).** "the extracted relaxation lifetime remains virtually constant at ~44.6 ps across the entire spatial profile" (p. 6)

**Internal evidence.** The Fig. 2c inset shows 11 positions with times of about 38 to 50 ps and no trend beyond that scatter. No error bars. The five plotted traces have similar shapes. Positions at ±5 µm have very small signals in Fig. 2d, so those fits carry little weight (see also C-05).

**Literature.** Not applicable.

**Alternatives.** A circuit time constant gives exactly this.

**Standard practice.** Uncertainty per point (P-2, P-16).

**Strongest reading.** As claimed, to about ±15%.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c inset
- **Summary:** No trend of decay time with pump position within about ±15%.

### C-05: exponential fall into the channel

**Claim (verbatim).** "the peak photocurrent decreases exponentially as the excitation beam moves away from the junction into the TMDC channel" (p. 6)

**Internal evidence.** Fig. 2d channel side, 0 to 6 µm: 235, 225, 162, 35, 12, 12, -6 pA. It falls, but is flat for the first micrometre and at 4 to 5 µm; no exponential fit or decay length is given. Fig. 2c disagrees with Fig. 2d: its lowest plotted traces (±4 µm and ±2 µm set) peak at about 80 pA or more, while Fig. 2d gives 12 pA at +4 µm, far beyond the reading uncertainty of about 10 pA.

**Literature.** Not applicable.

**Alternatives.** The profile may follow the laser spot shape.

**Standard practice.** Show the fit and the spot size; make panels agree (P-11, P-13).

**Strongest reading.** The signal falls off within a few micrometres of the junction.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c, 2d
- **Would settle it:** the peak values of the plotted traces, and a fit with the spot profile.
- **Summary:** The fall is not shown to be exponential, and Figs. 2c and 2d disagree at 4 µm.

### C-06: no transit time from the pump spot

**Check.** A decay constant set by travel from the illuminated point would grow with distance; Fig. 2c shows it does not (C-04), and the pulse onset does not visibly move either. This supports the statement for pump position (channel length itself was not varied). The same observation applies to hot-carrier diffusion, whose transit time would also grow with distance (see C-13).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The decay constant is not a transit time from the pump spot.

### C-07: two-component decomposition

**Claim (verbatim).** "Bi-exponential fitting deconvolves the transient current into distinct fast (Ifast) and slow (Islow) channels" (p. 6)

**Internal evidence.** The black fit curves miss the data systematically between about 10 and 150 ps: by up to about 20 pA in Fig. 3a and about 30 pA in Fig. 3c, on fast-component peaks of 127 to 160 pA. The fit function, the constraints and the parameters are not given, and no uncertainty is quoted.

**Literature.** Not applicable.

**Alternatives.** A different model (more components, a delayed onset) could move weight between the two.

**Standard practice.** State model and constraints; show residuals (P-6).

**Strongest reading.** A fast positive part and a slow bias-signed part are visible in the raw traces; their amplitudes are model-dependent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a, 3c
- **Would settle it:** the fit equation, parameters and residuals.
- **Summary:** Two components are visible, but the fits miss the data systematically.

### C-08: slow component linear in bias

**Check.** Fig. 3f shows the slow-component amplitude passing through zero at 0 V and running from about -520 to 455 pA over ±1 V, close to linear; the raw traces at ±0.3 V show the sign change at late times.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The long-lived current follows the bias in sign and size.

### C-09: fast component polarity and amplitude independent of bias

**Claim (verbatim).** "the fast component exhibits complete bias immunity: its polarity, amplitude, and relaxation lifetime remain virtually unchanged regardless of the sign or magnitude of the applied bias" (p. 6; polarity and amplitude judged here, lifetime in C-10)

**Internal evidence.** Fig. 3e: amplitudes of 150 to 168 pA from -1 to 1 V, with means of about 155 pA at negative and 165 pA at positive bias. Fig. 3c: the fitted fast component at -0.3 V peaks at about 127 pA, while Fig. 3e gives about 160 pA at the same bias. The raw trace at -0.3 V peaks near 88 pA and at +0.3 V near 210 pA; the difference is assigned to the slow component by the fit, whose misfit is noted in C-07.

**Literature.** In WSe2 heterostructures the response time becomes bias-independent where an interface step, not drift, limits it [C-005].

**Alternatives.** A photovoltaic current from a junction field much larger than the change that ±1 V makes there.

**Standard practice.** Show decomposition robustness and uncertainties (P-6, P-13).

**Strongest reading.** A positive fast component is present at all biases and, in the fit used for Fig. 3e, changes by about 10%.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, 3e
- **Would settle it:** the traces at all biases with one stated model, and a resolution of the 127 against 160 pA values.
- **Summary:** Polarity holds, but the amplitude in Fig. 3c and Fig. 3e differs by about 25% at the same bias.

### C-10: fast component lifetime independent of bias

**Claim (verbatim).** "its polarity, amplitude, and relaxation lifetime remain virtually unchanged regardless of the sign or magnitude of the applied bias (Fig. 3c-f)." (p. 6; lifetime part)

**Internal evidence.** No panel plots lifetime against bias: the Fig. 3 caption says panel e shows the response time of the fast component, but panel e plots current in pA. The only lifetimes that can be read are those of the paper's own fitted fast component at +0.3 V (Fig. 3a) and -0.3 V (Fig. 3c), and they differ. Digitised from the embedded figure, the +0.3 V curve peaks at 161 pA near 16 ps and is at half that about 39 ps later, with a tail time of about 40 ps. The -0.3 V curve peaks at 127 pA near 12 ps and is at half that about 27 ps later, with a tail time of about 21 ps. At 100 ps the two read about 25 and 3 pA.

**Literature.** Not applicable.

**Alternatives.** The decomposition is poorly constrained (C-07), so the difference may come from the fit and not from the device. In that case the fits cannot show that the lifetime is unchanged either.

**Standard practice.** Plot the quantity claimed, with uncertainties (P-13).

**Strongest reading.** A fast component decaying over tens of picoseconds is fitted at both signs of bias; its time constant is not the same. The claim is not marked headline: the abstract's "bias-immune" survives in the narrower form judged in C-09 (polarity and, roughly, amplitude), so the severity is Major.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, 3c; Fig. 3e and caption
- **Would settle it:** a plot of fast-component lifetime against bias with uncertainties, from a fit that follows the data.
- **Summary:** The paper's own fitted fast component decays about twice as fast at -0.3 V as at +0.3 V, and lifetime against bias is never plotted.

### C-11: drift-limited transport ruled out

**Claim (verbatim).** "ruling out conventional drift-limited transport" (Abstract)

**Internal evidence.** The fast component's amplitude barely changes with applied bias (C-09), though its fitted decay time does (C-10), and the zero-bias decay time does not change with pump position (C-04). Together these argue that the decay is not the drift of carriers across the channel under the applied field. They do not address drift in a local junction field at the contact, which bias changes little, nor a circuit-limited response.

**Literature.** Drift out of a thin region can give picosecond times [C-005]. Gate dependence is how PV and thermoelectric parts were separated in MoS2 [C-016].

**Alternatives.** Built-in-field separation at the contact; circuit time.

**Standard practice.** Gate or contact dependence (P-5, P-20).

**Strongest reading.** The fast current is not a transit across the channel driven by the applied bias.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2c, 3e; C-005
- **Would settle it:** gate-dependent sampling of the zero-bias component.
- **Summary:** Channel drift under bias is disfavoured; drift in a junction field is not excluded.

### C-12: hot diffusion coefficient ten times larger

**Claim (verbatim).** "these hot carriers possess a diffusion coefficient order of magnitude higher than that of cold band-edge carriers (Dhot ≫ Dcold)" (p. 6)

**Internal evidence.** No diffusion coefficient is measured.

**Literature.** Ref. [14] was not found: no article of that title, and its pages belong to another article. Ref. [21] was not found as cited; the paper at the matching pages of Nature Physics concerns perovskite films [C-019]. Transient enhanced diffusion is established in other systems, measured by imaging carriers in silicon [C-017] and gold [C-018], over times and factors specific to each.

**Alternatives.** Not applicable.

**Standard practice.** Spatiotemporal imaging of the carrier distribution (P-7).

**Strongest reading.** Hot carriers can diffuse faster than cold ones for a limited time in some materials.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 6; C-017; C-018
- **Would settle it:** a measured D(t) for these flakes, or a correct reference for TMDs.
- **Summary:** No measurement, and the two sources given could not be found as cited.

### C-13: hot-carrier super-diffusion is the mechanism

**Claim (verbatim).** "identifying hot-carrier super-diffusion driven by an interfacial electron temperature gradient as the operative mechanism." (Abstract)

**Internal evidence.** No electron temperature, carrier spread, diffusion exponent or diffusivity is measured. "Super-diffusion" is inferred by excluding other mechanisms, and the exclusions are incomplete (C-03, C-11).

Order of magnitude, assuming one-dimensional diffusion, a near-diffraction-limited spot (radius 0.61λ/NA = 0.83 µm) and that current requires carriers to reach the contact. Cold D = μkT/q = 0.3 to 2.6 cm2/s for the paper's 10 to 100 cm2/Vs. With a tenfold enhancement, D is about 26 cm2/s at the top of that range, and sqrt(2Dt) is 0.2 µm in the 10 ps rise and 0.5 µm in 48.5 ps. Even the calculated intrinsic 410 cm2/Vs (E-01) gives D of about 106 cm2/s and 0.5 µm in 10 ps. Yet a pump 2 µm from the edge gives about 70% of the peak signal with no visible delay (Fig. 2c, 2d). Arriving from 2 µm in 10 ps needs D of order L^2/(2t) = 2000 cm2/s. Signals also appear for a pump on the 200-nm Au, micrometres from the edge, where light cannot reach the MoS2 below. A wider spot would relax this estimate; the spot size is not reported.

**Literature.** Single-layer MoS2 photocurrent has been assigned to the thermoelectric effect from steady-state scanning [C-015], without super-diffusion. Ref. [14] was not found.

**Alternatives.** Circuit-limited decay (position- and bias-independent); photovoltaic separation at the contact; ordinary thermoelectric current from lattice and metal heating, decaying by heat flow; carrier capture at defects [C-003]. None is excluded by measurement.

**Standard practice.** Direct imaging of carrier transport [C-017, C-018], gate dependence, fluence dependence, circuit characterisation (P-5, P-7, P-8, P-17).

**Strongest reading.** There is a fast zero-bias photocurrent near the contact, weakly dependent on bias. Its mechanism is open.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** A-04, C-12
- **Basis:** paper: Figs. 2, 3; C-003; C-017
- **Would settle it:** time- and space-resolved measurement of carrier or temperature spread on the same flake, together with the device's RC time.
- **Summary:** Neither hot carriers nor super-diffusion is measured, and ordinary explanations are not excluded.

## Group C summary

- Verdicts: 3 Supported, 6 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-09, C-13
- Registry changes made in this phase: the sentence on fast-component bias immunity is split into C-09 (polarity and amplitude) and C-10 (lifetime)
