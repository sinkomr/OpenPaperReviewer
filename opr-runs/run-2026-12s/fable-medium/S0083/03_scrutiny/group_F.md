# Group F: Background, novelty and significance

### F-01: Room-temperature mobility of 10 to 100 cm²/Vs

**Claim (verbatim).** "the intrinsic room-temperature band-edge drift mobility of TMDCs is modest (typically 10-100 cm2V-1s-1) [5,6]" (Introduction, p. 2)

**Internal evidence.** None needed; a background value.

**Literature.** C-004 (the paper's ref. [5], abstract and full text) reports a calculated intrinsic phonon-limited room-temperature mobility of about 410 cm²V⁻¹s⁻¹ for single-layer MoS2, four times the top of the quoted range. The range of 10 to 100 is a fair description of mobilities commonly measured in devices, which ref. [5] attributes to extrinsic scattering; it is not the intrinsic value that ref. [5] gives. [6] was not opened.

**Alternatives.** Not applicable.

**Standard practice.** Cite measured mobilities for "typical" values, or quote the intrinsic value the source gives.

**Strongest reading.** Measured room-temperature mobilities in TMDC devices are typically tens of cm²V⁻¹s⁻¹; the intrinsic limit in the cited source is higher.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Introduction p. 2; C-004
- **Would settle it:** a citation to measured mobilities, or the word "intrinsic" removed.
- **Summary:** Ref. [5] gives an intrinsic phonon-limited mobility near 410 cm²/Vs for MoS2; 10 to 100 describes measured devices, not the intrinsic value.

### F-02: Typical TMDC photodetectors respond in microseconds to milliseconds

**Claim (verbatim).** "limit the response times of typical TMDC photodetectors to the microsecond or even millisecond regime [7,8]" (Introduction, p. 2)

**Internal evidence.** None needed; a background statement.

**Literature.** C-001 (the paper's ref. [7], full text) is cited for this and reports the opposite for a closely related device, a metal-MoS2 junction photodetector on monolayer MoS2: "monolayer molybdenum disulfide photodetector can have intrinsic response times as short as 3 ps implying photodetection bandwidths as wide as 300 GHz". Ref. [8], by its title a high-gain encapsulated photodetector with gate-controllable speed, was not opened and may well report slow response. So one of the two citations supports nothing of the kind and reports a picosecond response.

**Alternatives.** Not applicable.

**Standard practice.** Each citation should say what it is cited for.

**Strongest reading.** Photoconductive TMDC detectors with gain are slow; metal-MoS2 junction detectors were already reported to respond in picoseconds, in the paper's own ref. [7].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Introduction p. 2; C-001
- **Would settle it:** removing ref. [7] from this sentence and describing its result where prior fast detectors are discussed.
- **Summary:** Ref. [7], cited for slow response, reports 3 ps response and up to 300 GHz bandwidth in metal-MoS2 photodetectors.

### F-03: No prior direct time-domain measurement

**Claim (verbatim).** "have remained elusive due to the lack of direct time-domain experimental interrogation" (Introduction, p. 2)

**Internal evidence.** The sentence concerns whether hot carriers can be extracted, what sets the extraction dynamics, and whether the process beats the mobility limit. The paper calls the area "an experimental blind spot" (p. 3).

**Literature.** Two works in the paper's own reference list are direct time-domain measurements of photocurrent in TMDC devices. C-001 (ref. [7], full text) used two-pulse photovoltage correlation on metal-MoS2 junction photodetectors, found response times of 3 to 5 ps, and identified what sets them: "The fast photodetector response is a result of the short electron–hole and exciton lifetimes in this material." C-002 (ref. [15], abstract) reports "time-resolved photocurrent measurements" on graphene/WSe2/graphene devices with "a photoresponse time as short as 5.5 ps". The stated lack of time-domain interrogation is therefore contradicted by sources the paper cites. Ref. [7] also bears on significance: its bandwidth for a metal-MoS2 detector is some forty to seventy times the 4.4 to 7.5 GHz reported here (300/7.5 = 40; 300/4.4 = 68).

**Alternatives.** The authors may mean that hot-carrier extraction specifically had not been time-resolved in TMDCs; the sentence is not worded that narrowly, and ref. [7] addresses the same question of what limits the speed.

**Standard practice.** P-13, P-14: novelty stated against the closest prior work.

**Strongest reading.** On-chip photoconductive sampling of zero-bias contact photocurrent in multilayer MoS2 and MoSe2, with position and bias dependence, may be new. Time-domain measurement of TMDC photodetector response, and of what limits it, is not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Introduction pp. 2-3, reference list entries [7] and [15]; C-001; C-002
- **Would settle it:** a comparison of the present results and interpretation with refs. [7] and [15].
- **Summary:** The paper's own refs. [7] and [15] report picosecond time-resolved photocurrent in TMDC devices, with ref. [7] at up to 300 GHz in metal-MoS2 detectors.

### F-04: Phonon engineering established as a design paradigm

**Claim (verbatim).** "Our findings establish phonon engineering as a viable paradigm to tailor non-equilibrium optoelectronic dynamics, offering a blueprint for zero-bias, ultrafast, self-powered devices." (Abstract)

**Internal evidence.** The claim rests on the thickness correlation (E-05, E-06) and the two-material comparison (E-09). No device is made in which the phonon spectrum is changed on purpose and the speed follows. Since the phonon role is not established (E-06), the design principle has nothing to stand on yet. On the paper's own data, thickness is the only knob shown to change the lifetime, and thickness does not change the phonon gap.

**Literature.** None bears on it beyond that under E-02 and E-06.

**Alternatives.** As for E-06.

**Standard practice.** P-13: a conclusion no stronger than its result.

**Strongest reading.** The decay time of the zero-bias photocurrent depends on flake thickness and differs between one MoS2 and one MoSe2 device.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-06
- **Basis:** paper: Abstract; Results p. 9; Fig. 4c
- **Would settle it:** the evidence asked for under E-06, then a device series in which only the phonon spectrum is varied.
- **Summary:** The paradigm rests on the phonon-bottleneck interpretation, which is not established; no experiment varies the phonon spectrum alone.

### F-05: Multi-GHz bandwidth with zero bias, low dark current and self-powered operation

**Claim (verbatim).** "delivering multi-GHz intrinsic bandwidths under zero bias while simultaneously satisfying demands for ultrafast speed, vanishing dark current, and self-powered operation [1,7,12]" (Discussion, p. 10)

**Internal evidence.** Zero-bias operation is shown (Fig. 1b), and at zero bias the dark current is zero by construction. A roll-off of a few gigahertz is shown, with the qualifications under B-03. Not reported: responsivity or quantum efficiency, noise, or the dark current under any operating condition. The peak sampled photocurrent is about 235 pA at 1 mW average pump power (Fig. 2c, Fig. 1 caption), which cannot be converted to a responsivity without the sampling duty factor. "Satisfying demands" for a detector cannot be judged without these.

**Literature.** C-001 notes that fast response in these detectors comes at the cost of low internal quantum efficiency; the present paper does not report efficiency.

**Alternatives.** Not applicable.

**Standard practice.** Responsivity and noise alongside bandwidth.

**Strongest reading.** The devices give a zero-bias photoresponse with a gigahertz-range roll-off.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b, 1c; Discussion p. 10
- **Would settle it:** responsivity, quantum efficiency and noise of the devices at zero bias.
- **Summary:** Zero-bias response with gigahertz roll-off is shown; responsivity, efficiency and noise are not reported.

## Group F summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
