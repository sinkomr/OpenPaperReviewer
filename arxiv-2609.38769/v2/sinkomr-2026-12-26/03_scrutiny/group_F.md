# Phase 3: Group F, Scaling, readout and outlook

### F-01: Sensitivity retained on scaling

**Claim (verbatim).** "These results demonstrate that the TIM LEKID architecture retains the required sensitivity when scaled to kilopixel-class arrays" (Abstract)

**Internal evidence.** 490 of 864 pixels (57%) are analysed. The requirement is not stated (D-08). This paper compares response curves with J23 but never compares noise or NEP with J23.

**Literature.** A preprint on TIM arrays, the paper's own reference [5], quotes the single-pixel result as NEP 3.5e-18 W/sqrt(Hz), photon limited at 100 fW, at 250 mK [C-005]. The median here is 1.1e-17, 3.1 times higher (about 10 times in noise power), and at 103 fW the floor is still 38% of the noise power. The reference plane and method behind 3.5e-18 could not be checked because J23 was not opened: if it was referred to absorbed power at 40% efficiency, it would correspond to 8.8e-18 incident, close to this work. The same preprint reports white noise in Sxx for a TIM array comparable to the single-pixel measurement (Sxx at 1 Hz, not NEP, and not this paper's data), which favours no large degradation.

**Alternatives.** Different power convention; higher readout or environment noise in the array test; a real degradation on scaling.

**Standard practice.** Compare NEP like for like with the single pixel (P-5, P-10).

**Strongest reading.** A large isolated subset of one array shows photon-dominated noise at flight-like load. Whether detector noise is unchanged from the single pixel is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III; paper: Fig. 5; C-005
- **Would settle it:** Single-pixel and array NEP under the same power convention and readout, and the pass fraction over all yielded pixels.
- **Summary:** Shown for 490 isolated resonators against an unstated requirement; the floor is about three times a single-pixel NEP quoted elsewhere by the group.

### F-02: Behaviour persists with flight readout

**Claim (verbatim).** "The present work demonstrates that this behavior persists for a statistically representative kilopixel-scale population when read out using the RFSoCbased system intended for the flight instrument." (Sec. V, p. 6)

**Internal evidence.** The optical runs add a variable attenuator and amplifier after the RFSoC because its dynamic range is insufficient over the tested loads (Sec. II C), and tone power is optimized towards bifurcation. Sec. IV B states that the aim is simultaneous drive and readout, but the number of tones on at once is not stated. 490 is not kilopixel scale, and representativeness is open (A-05).

**Literature.** Not applicable.

**Alternatives.** Fewer simultaneous tones relax intermodulation and dynamic-range limits that a full 864-tone flight comb would meet.

**Standard practice.** State the tone count and power plan (P-4, P-11).

**Strongest reading.** An RFSoC multitone system reads 490 isolated resonators with photon-dominated noise at flight-like load.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II C; paper: Sec. III; paper: Fig. 4
- **Would settle it:** Noise with the full comb of yielded tones using the flight signal chain.
- **Summary:** Photon-limited behaviour is shown for 490 isolated resonators with a readout chain modified from flight; the number of tones driven at once is not given.

### F-03: Using simultaneous readout

**Check.** Multitone noise measurement and conversion by Eq. 9 are described and illustrated (Fig. 4). How many tones ran together is not stated (see F-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. IV B; paper: Fig. 4
- **Summary:** Multitone procedure is described; the tone count is not given.

### F-04: Outliers come from readout and analysis

**Claim (verbatim).** "Many of the remaining outliers are strongly correlated with readout and analysis pathologies rather than with the intrinsic detector design, although a few (< 2%) detectors show severely degraded quality factor." (Sec. V, p. 6)

**Internal evidence.** No figure or table identifies outliers, assigns causes or gives the Q distribution. Sec. V names three dominant analysis failures and bounds severely degraded Q below 2%, without counts for the failures. The paper's conclusion that no absorber redesign is needed also rests on Fig. 5, where the distribution is narrow at all loads, so it stands whatever causes the few outliers.

**Literature.** Companion work shows collisions can spoil calibration [C-005], which makes the listed modes plausible; it does not classify these outliers.

**Alternatives.** Some outliers may be intrinsically noisy detectors (film defects, TLS in the capacitor).

**Standard practice.** Tabulate outliers by cause (P-7, P-11).

**Strongest reading.** Some analysis failures involve near neighbours, drive power and circle fits; their share is unknown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. V
- **Would settle it:** A table of failed or outlying KIDs by cause, with counts.
- **Summary:** No outlier list, classification, correlation or Q distribution is shown.

### F-05: Remaining challenges

**Claim (verbatim).** "the principal remaining challenges are array-level tone optimization, resonator tracking, and identification of frequency-domain collisions." (Abstract)

**Internal evidence.** The isolation cut removes 269 of 759 KIDs, so collisions are a large limit. Tone optimization and tracking are named without counts, and the unexplained efficiency shortfall (E-02) is left out of this list.

**Literature.** [C-005] supports collisions as a challenge.

**Alternatives.** Optical efficiency or detector noise could rank as highly.

**Standard practice.** Count losses by cause (P-11).

**Strongest reading.** Collision identification is a main challenge; the others are plausible.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Secs. III, V
- **Would settle it:** Loss counts by cause.
- **Summary:** Collisions plainly limit the sample; the ranking against other limits is not quantified.

### F-06: De-confusion methods published

**Check.** The preprint of [5] describes an improved calibration that flags and separates near neighbours [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-005
- **Summary:** The cited paper presents a calibration routine with a collision threshold.

### F-07: Readout-power quasiparticles negligible

**Claim (verbatim).** "the quasi-particle generation due to absorption of microwave readout power is negligible" (Sec. IV A, p. 4)

**Internal evidence.** No tone powers or estimate of absorbed readout power are given, while tones are driven near bifurcation. Sec. III attributes the weak dQ to readout-power interactions. The good fit of Fig. 3 shows the model works empirically.

**Literature.** [C-003] reports strong readout-power effects on an Al resonator at 120-300 mK and analyses them as quasiparticle redistribution and creation; it does not state that generation is negligible for this device. [10] was not opened [C-013].

**Alternatives.** Readout-generated quasiparticles could enter R0 and P0 and part of the floor K.

**Standard practice.** Estimate absorbed power per tone (P-3).

**Strongest reading.** Under optical load the response can be fitted without a readout term.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; paper: Sec. III
- **Would settle it:** Power sweep at the lowest load.
- **Summary:** Assumed, not shown; the paper invokes readout-power effects for its own dQ data.

## Group F summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
