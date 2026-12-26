# Group C: Angle-dependent high-field response

### C-01: Strong anisotropy

**Claim (verbatim).** "configurations with a larger perpendicular field component lose accessible bias current rapidly, whereas near-parallel alignment preserves a measurable current scale to much larger total fields." (p. 2; Fig. 2a)

**Internal evidence.** Fig. 2a: at 2 T, I_DCR,200 is about 5.7 µA at 90° and 26.7 µA at 2.0° (read, ±0.3 µA); the 11 traces are ordered by angle.

**Literature.** Orientation dependence of this kind is expected for a thin film, and near-parallel operation to 5–6 T has been reported [C-003, C-004].

**Alternatives.** A heating or instrumental effect would not depend on rotation angle in this ordered way.

**Standard practice.** One device; single sweeps as far as stated (P-10). The effect is far larger than any plausible reproducibility error.

**Strongest reading.** As written: dark-count thresholds survive to much larger total field near parallel.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** Large, ordered angle dependence shown directly.

### C-02: Dark counts to 14 T

**Check.** Fig. 2a, 2.0° trace: 7.6 µA at 14 T, below the dashed 8.9 µA line, which it crosses near 13.4 T. Fig. 4a shows no waveforms above 1.5 T, so this rests on threshold counting (see C-05 and Topic 3).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The 2.0° trace runs to 14 T at 7.6 µA.

### C-03: Operating margin to 12 T

**Claim (verbatim).** "near-parallel alignment enables operation at substantially larger total fields, with a finite operating margin retained to 12 T" (Abstract; p. 2; p. 4 summary)

**Internal evidence.** Fig. 2a gives I_DCR,200(2.0°, 12 T) = 11.8 µA at 4 K. No photon count was measured above about 0.5 T, or at any angle but 90°: the margin is this dark-count current minus a photon onset taken from another cryostat (OptiCool), another temperature (5 K) and perpendicular fields up to 0.35 T. The text takes "∼9 µA" from Fig. 1c, where the onset plots at 9.6 µA and the plateau onset at 11.0 µA. The margin is then 2.8, 2.2 or 0.8 µA. The two set-ups also do not share a current scale: at 5 K, I_DCR,200 is 19.0 µA in Fig. 4c but about 16 µA in Fig. 1b near zero field. At 12 T and 2.0°, B⊥ = 12 sin 2.0° = 0.42 T, above the ∼0.3 T the paper itself gives as the limit for normal operation (B-05); 0.3 T is reached at 8.6 T. This comparison uses the nominal angle: the lower edge of the maps in Fig. 2b, c lies near 1.3° (D-01), where B⊥ at 12 T would be 0.27 T.

**Literature.** Photon counting in near-parallel fields has been shown up to 5–6 T, with a plateau or unchanged efficiency [C-003, C-004]; nothing opened shows it at 12 T.

**Alternatives.** At large total field, pair breaking or changed hotspot formation could move the photon onset or remove the plateau; no measurement excludes this. The angle itself carries an unstated uncertainty that matters (D-10).

**Standard practice.** Operation of a photon detector is normally shown by photon counts with a plateau at the claimed field (P-12, P-6). The paper states its assumption of a weakly field-dependent onset on p. 2; the abstract and summary drop it.

**Strongest reading.** At 4 K and a nominal 2.0°, the 200 cps dark-count current at 12 T stays about 2 µA above a photon onset measured at low perpendicular field; the device is superconducting and biasable there.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1c, Fig. 2a, Fig. 4c, p. 2, p. 4
- **Would settle it:** Photon count rate versus bias at 12 T near parallel, in the same cryostat as the dark counts.
- **Summary:** The margin is an extrapolation across cryostats and field geometry; no photons were counted.

### C-04: Higher temperature lowers the scale

**Check.** Fig. 2c shows lower values and the same angular ordering as Fig. 2b. No 6 K line traces are shown in current units.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Visible in the 6 K map.

### C-05: Maps as a guide to usable angles

**Claim (verbatim).** "The resulting field–orientation maps provide a practical measure of the angular range available for maintaining a desired detector operating current at a given magnetic field." (p. 4; Fig. 2b, 2c)

**Internal evidence.** Figs. 2b and 2c are coloured up to a straight edge from about (2.7 T, 90°) to (14 T, 2°). The 4 K traces they are built from end much earlier at intermediate angles: 3.6 T at 44.2° (edge 8.6 T), 5.5 T at 22.6° (11.4 T), 7.9 T at 14.2° (12.4 T). About 43 % of the coloured area in the plotted axes lies beyond the end of the traces in Fig. 2a. Every 4 K trace except 2.0° ends at 4.5–5 µA and the current falls with field on each, so the filled area concerns currents below about 5–6 µA, well under the ∼9 µA photon onset drawn in Fig. 2a. The caption says "interpolated" and does not mark measured points. No interpolation method is given. The 6 K maps have no companion traces, so their coverage cannot be checked.

**Literature.** No source bears on this.

**Alternatives.** Between a trace end and the edge, the colour can only come from filling between distant end points; the current there was not measured.

**Standard practice.** Unmeasured regions are normally left blank or marked (P-18, P-5).

**Strongest reading.** For operating currents above about 5 µA, which include all currents above the photon onset, the 4 K map is a usable guide, subject to interpolation between the measured angles. The area beyond the trace ends should be blank or marked.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, Fig. 2b
- **Would settle it:** Maps with measured (B, θ) points overlaid and the unmeasured area blank.
- **Summary:** Much of the coloured area is unmeasured and unmarked, but it lies below about 5–6 µA, under any usable operating current.

### C-06: Slope changes

**Check.** Fig. 2a shows plateaux or kinks near 10 µA on the 4.7–44.2° traces and near 0.55–0.7 T × sin θ; the 2.0° trace has at most a small step near 5.5 T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible on most traces.

### C-07: Consistent with vortex entry or reorganisation

**Check.** The wording is hedged and the B⊥ at which the kinks fall (about 0.5–0.7 T) is of the order expected for vortices in a 100 nm strip (D-05). Lusche 2014 (abstract only) reports agreement with vortex-assisted models in NbN meanders [C-011]. A readout or threshold effect at a fixed current near 10 µA is not discussed, but Fig. 4a shows pulses far above the 100 mV threshold there.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Hedged and physically reasonable; not uniquely identified.

### C-08: Critical current versus field

**Check.** The only evidence is Supplementary Fig. S1(a), which was not available: the arXiv record lists no ancillary files.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3, reference to Supplementary Fig. S1(a)
- **Would settle it:** Supplying Supplementary Fig. S1.
- **Summary:** Evidence is in an unavailable supplement.

### C-09: Hairpin explanation of the symmetry

**Check.** The data (Supplementary Fig. S1(c)) were not available. Engel 2012 does model a field-sign asymmetry from turnarounds that are not all equal [C-002].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3, reference to Supplementary Fig. S1(c); C-002
- **Would settle it:** Supplying Supplementary Fig. S1(c).
- **Summary:** The symmetry it explains is only in the missing supplement.

## Group C summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03, C-06, C-08
- Registry changes made in this phase: none
