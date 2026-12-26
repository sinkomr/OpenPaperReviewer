# Group D: Resonator case study

### D-01: Sample is optimally doped YBCO

**Check.** The paper says the YBCO nanostructures of Ref. [33] are reused. The abstract of [C-002] describes oxygen-depleted, photodopable YBCO resonators; its full text could not be opened, and it may include optimally doped devices too. No Tc or R(T) of this sample is given. If the sample were oxygen-depleted, persistent photodoping under the laser would be a non-periodic change (P-10).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-002; paper: Case study
- **Would settle it:** Tc and R(T) of the measured resonator.
- **Summary:** No Tc or doping data here, and the cited work describes oxygen-depleted resonators.

### D-02: Two-step average response

**Check.** About half of the final excursion (to about -0.05 of -0.1) is reached near 0.1 ms; the rest accumulates over the remaining half period (±0.005).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Case study, p. 6, Fig. 5a
- **Summary:** Fig. 5a shows a fast step followed by a much slower drift.

### D-03: Sign of the signal

**Check.** Fig. 5b shows the probe near 5.257 GHz above the peak near 5.253 GHz. The caption calls the two curves laser away and near, the text calls them 30 K and 32 K; which they are should be stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Case study, p. 6, Fig. 5b
- **Summary:** A probe on the high-frequency flank loses transmission when the peak moves down.

### D-04: Signal proportional to frequency shift

**Check.** Proportionality holds for shifts small against the linewidth. No power sweep, measured shift amplitude or diode law is given. Fig. 5b shows S21 at the probe dropping from about 0.0095 to 0.005 between its two curves (P-7).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Case study, p. 6
- **Would settle it:** δ against laser power, or the measured peak shift relative to linewidth.
- **Summary:** No linearity test; the illustration shows a change of about half the signal, which is not small.

### D-05: Images faster than the scan

**Claim (verbatim).** "highlights the capability of this technique to generate thermal images on time scales significantly shorter than the intrinsic scanning speed, thus enabling dynamic thermal characterization with high spatial fidelity" (Abstract)

**Internal evidence.** Fig. 5 shows five frames between 46 µs and 3.1 ms; a full scan takes minutes.

**Literature.** The same equivalent-time idea is established [C-001].

**Alternatives.** The frames are not snapshots of temperature: each pixel is the whole device's response to heating there. The paper says so plainly.

**Standard practice.** Periodicity and drift over the acquisition are not checked (P-2).

**Strongest reading.** As written, for periodic responses, with images of susceptibility and not of temperature.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; C-001
- **Summary:** Frames spaced far more finely than the scan time are shown for a periodic drive.

### D-06: Early response on the meander

**Check.** At 46 µs both objectives show signal only along the meander strip and, faintly, the adjacent ground edges.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Case study, p. 6, Fig. 5
- **Summary:** Frame I shows only the central conductor.

### D-07: Central conductor fastest

**Check.** Fig. 6b: curve 1 covers about 80% of its swing within about 0.1 to 0.2 ms; curves 2 to 5 take milliseconds. Fig. 5 frames II and III are brightest on the meander.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Case study, p. 7
- **Summary:** Position 1 in Fig. 6b rises far faster than the other positions.

### D-08: Fast time scales as a²/D

**Check.** With a = 2 to 6.5 µm (half to full spot size at 10x and 20x) and D = 41.7 mm²/s, a²/D = 0.1 to 1 µs. The fast step of Fig. 5a and Fig. 6b takes of order 50 to 100 µs, resolvable at 9 µs sampling. The scaling is a dimensional estimate for diffusion, not something these data test, and the mismatch suggests D or the model is wrong (E-05).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Case study, p. 7
- **Would settle it:** Rise time against spot size on the meander.
- **Summary:** Neither a nor D is varied, and with the paper's own values a²/D is at most about 1 µs against an observed 0.1 ms.

### D-09: Meander saturates by 185 µs

**Check.** Fig. 6b curve 1 is at about 0.2 (80% of the swing) near 0.2 ms and about 0.07 at 2.8 ms (±0.03). Narrower statement: the meander reaches most of its response by 185 µs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Case study, p. 7, Fig. 5
- **Would settle it:** a statement of the missing details named above.
- **Summary:** The meander is near, not at, its final level; it keeps rising for the rest of the half period.

### D-10: Edge current factor

**Check.** [C-003] is an optical measurement of current profiles in YBCO coplanar lines; its abstract does not give 1 + 2g/w. The qualitative point that ground-plane edges carry less current agrees with the faint edges in Fig. 5.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-003
- **Would settle it:** The passage of Ref. [34] and the values of g and w.
- **Summary:** Only the source's abstract could be read, and it does not state the factor; g and w are not given.

### D-11: Ground-plane heat arrives late

**Check.** Frame III and curves 2 to 5 of Fig. 6b show delayed, slow responses when the spot is off the current-carrying strip. Heat must reach that strip to produce any signal. Whether it goes through substrate or film is not separated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Case study, p. 7
- **Summary:** Pixels away from the conductor respond later, as heat transport to it requires; the paper words this as a suggestion.

### D-12: Phase delay from finite diffusivity

**Check.** Fig. 5 IV and Fig. 6b show ground-plane signals lagging switch-off. Heat capacity, film-substrate boundary resistance and the thermal anchoring can also set the lag (the paper says interfaces are neglected). Narrower statement: a position-dependent thermal lag.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Case study, p. 7
- **Would settle it:** A model with independent κ and c reproducing the measured delays.
- **Summary:** The delay is shown; that diffusivity alone governs it is not tested.

### D-13: Model reproduces the experiment

**Check.** Meander first and persistence of the ground plane after switch-off appear in both. In frames III to V the model's inner ground region is much brighter relative to the strip than in the 20x data. No time trace, residual or parameter fit is shown, and parameters were tuned to the data. The paper itself notes minor differences and an oversimplified model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Case study, p. 8, Fig. 5
- **Would settle it:** Modelled and measured δ(t) at the five positions of Fig. 6a.
- **Summary:** The order of appearance is reproduced; the inner ground plane is far brighter in the model, and no traces are compared.

### D-14: Parameters matched to the data

**Check.** κ/(ρ Cv) = 1.5/(6740 × 5.33) m²/s = 41.75 mm²/s, the D derived from the delay slope (E-06), which the Discussion says is used in COMSOL. So Cv is not an independent match. The κ value could not be checked in [C-006]. Fix needed: state which parameters were fitted to what.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Case study; paper: Discussion; C-006
- **Would settle it:** The optimization procedure and an independent low-temperature Cv for the substrate.
- **Summary:** Cv = 5.33 J/kgK equals κ/(ρD) for the D of E-06, so it is inherited from that analysis; no fit is shown.

### D-15: Origin of the two-step behaviour

**Claim (verbatim).** "the two-step temporal behavior of Fig. 5(a) originates from the finite time required for the heat generated in the ground plane to diffuse toward the high-current-density regions" (Case study, p. 8)

**Internal evidence.** Fig. 6b shows slow responses off the strip; their average with fast strip pixels must give a two-step δ̄(t). Curve 1, on the strip, also has a slow tail, but only of about 0.2 of its swing, against about half for the average (Fig. 5a). If curve 1 is typical of strip pixels, off-strip pixels therefore supply most of the slow part (at least 60%, see the verification log). No simulated δ̄(t) is compared with Fig. 5a; the model's maps use tuned parameters (D-14).

**Literature.** No cited source addresses this device.

**Alternatives.** Slow warming of substrate, film-substrate boundary resistance, the wide tail of the thermal spot, or distant resonator sections: none is excluded.

**Standard practice.** A quantitative time-domain comparison and a variation of chopping frequency or base temperature (P-11, P-12).

**Strongest reading.** Heating away from the conductor supplies most of the delayed, slow part of the average response; the split, and the role of interfaces, are not quantified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b; paper: Fig. 5
- **Would settle it:** Area-weighted decomposition of δ̄(t) into strip and ground-plane pixels, and a simulated δ̄(t).
- **Summary:** Off-strip pixels supply most of the slow part; the split is not quantified and no model trace is compared.

## Group D summary

- Verdicts: 6 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: D-13, D-14
- Registry changes made in this phase: none
