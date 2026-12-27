# Group C: Fast magnetization switching (Sec. 3.3)

### C-01: Switching of circulation seen in a time-resolved series

**Claim (verbatim).** "This series shows that switching of circulation at the modulation is achieved" (Sec. 3.3, p. 14; Fig. 4)

**Internal evidence.** Fig. 4 shows eight frames at 100 ps spacing (0 to 700 ps) of the modulation of a 135 nm wire during a 3 ns pulse of 3.6×10^11 A/m². The contrast at the modulation (the bright and dark spot at the centre) is bright in the first four frames, near zero at about 400 ps and dark from 500 ps to 700 ps. A reversal of the sign of the XMCD contrast at the modulation is exactly what the circulation switching described in Sec. 3.3 predicts for this geometry, and the pulse amplitude (3.6×10^11) is above the stated threshold (3×10^11 A/m², see C-04). Frames are shown at one scale (±15%). What the figure does not show: the static before and after images at this wire, a noise estimate for the small spot, and the time origin of the frame series against the current edge (a grey bar on a schematic only). Because the pulse generator rise time is slightly below a nanosecond (Sec. 2.3), the current reaches 3×10^11 A/m² some time after the edge starts.

**Literature.** Switching of the circulation at chemical modulations by the Œrsted field of a current has been reported by the same group [C-014, abstract read in Phase 7: "typical magnitude 10^12 A/m^2 for a diameter of ~100 nm", from microscopy with analytical and micromagnetic modelling; the abstract does not describe a static before/after protocol] and for Bloch-point walls [C-007 abstract is consistent with the role of the Œrsted field]. The claim is that the switching was observed in real time, not that it exists.

**Alternatives.** Heating changing the contrast (XMCD falls with temperature, but would not reverse sign); a shift of the whole wire or drift (the wire is the same in each frame); a change of the circulation of the neighbouring segment (not excluded by anything shown). A sign reversal of local XMCD is not produced by an ordinary artefact.

**Standard practice.** The expected evidence is the before/after states plus the series, and a reproducibility statement. Only the series is shown here (P-6, P-25); that does not undo the observed reversal.

**Strongest reading.** A reversal of the XMCD contrast at the modulation was observed during the pulse, consistent with circulation switching.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Sec. 3.3
- **Summary:** The XMCD contrast at the modulation changes sign across the 0–700 ps series.

### C-02: Switching in a few hundred picoseconds

**Claim (verbatim).** "switching of circulation at the modulation is achieved in a few hundreds of picoseconds" (Sec. 3.3, p. 14; Fig. 4)

**Internal evidence.** In Fig. 4 the contrast goes from bright (≤300 ps) to dark (≥500 ps), which bounds the transition between about 200 and 300 ps at 100 ps sampling (±100 ps reading uncertainty). Each frame is an average over a very large number of pulses (Sec. 3.2: "billions of times"). If the onset of switching varies from pulse to pulse (thermal activation near the threshold, noise on the current, trigger jitter), the average contrast is a smoothed step whose width is the distribution of switching times, and "a few hundreds of picoseconds" then bounds the spread plus the intrinsic duration, not the duration of a single event. The frame at about 400 ps with near-zero contrast would look the same for a very fast switch with a wide spread of onset times. The paper does not state the current at the time of the switch, the time origin, or any evidence on shot-to-shot reproducibility. The paper itself raises non-reproducibility as an alternative for grey areas in Fig. 3a (p. 12). The pulse edge (rise time slightly below 1 ns) also means that the field ramps over longer than the quoted switching time.

**Literature.** Not applicable beyond C-01.

**Alternatives.** As above (intrinsic duration against ensemble averaging).

**Standard practice.** A time of a stochastic process is normally shown with its distribution or with single-shot data; stroboscopic data give only the ensemble mean (P-25, P-26).

**Strongest reading.** The ensemble-averaged contrast reverses within about 300 ps in 100 ps steps; the duration of an individual switching event is at most that, and may be much shorter.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Sec. 3.2 p. 12
- **Would settle it:** the time origin against the current edge, the instantaneous current, and a delay series of the modulation contrast with its error bars across several repeated scans.
- **Summary:** The averaged contrast reverses within about 300 ps; this does not give the duration of one event.

### C-03: Smaller width and contrast during 200 ps as a hint to the mechanism

**Claim (verbatim).** "the width (measured along the wire axis) and magnitude of the contrast appear smaller during 200 ps, providing hints about the detailed switching mechanism." (Sec. 3.3, p. 14)

**Internal evidence.** The effect is judged by eye in Fig. 4: the contrast spot at 300–400 ps is smaller and fainter than at 0–200 ps and at 500–700 ps. No profile, width, amplitude or error estimate is shown. The same appearance follows from averaging (C-02): a spread of switching times produces a reduced mean contrast between the two saturated states, and the spot width is also tied to the local contrast through the image resolution (unmeasured, A-05). The paper does not separate these causes.

**Literature.** None cited. **Alternatives.** Ensemble averaging of an unsynchronised switch; limited spatial resolution and noise; heating.

**Standard practice.** A mechanism inferred from a feature needs a quantified feature and a control for averaging (P-8, P-11).

**Strongest reading.** The mean contrast passes through a minimum between the two saturated states; the mechanism is not constrained.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Sec. 3.3 p. 14
- **Would settle it:** width and amplitude against delay with uncertainties, and a simulation of the averaged contrast under the measured timing spread.
- **Summary:** A feature seen by eye that ensemble averaging also explains.

### C-04: Switching threshold of 3×10^11 A/m²

**Claim (verbatim).** "we have determined that the threshold for switching circulation in large-magnetization modulations of these particular wires is 3 × 1011 A/m2." (Sec. 3.3, p. 14)

**Internal evidence.** The value comes from static imaging before and after pulses; no images, number of wires or pulses, step size of the amplitude scan, or uncertainty are given. It matters because the pulse used in Fig. 4 (3.6×10^11 A/m²) is 20% above it. A current-density threshold also depends on the temperature during the pulse, and no temperature is stated (Sec. 2.3 says one can estimate it). Cited method: Álvaro Gómez et al. 2022 [C-014].

**Literature.** Current-induced switching of modulation circulation by the Œrsted field has been reported by the same group (C-014, abstract read in Phase 7). The abstract gives a typical current density of 10^12 A/m^2 for about 100 nm diameter, not a threshold, and it is higher than the 3×10^11 A/m^2 of this paper for 135 nm; the abstract does not say how the two relate (sample, definition, pulse length), so it neither supports nor contradicts the value.

**Alternatives.** Not applicable.

**Standard practice.** A threshold is shown with data, steps and uncertainty (P-3, P-10).

**Strongest reading.** A value that the authors report from earlier static experiments.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.3 p. 14
- **Would settle it:** the static before/after images and the switching probability against current density.
- **Summary:** A threshold asserted with no data, step size or uncertainty.

## Group C summary

- Verdicts: 1 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
