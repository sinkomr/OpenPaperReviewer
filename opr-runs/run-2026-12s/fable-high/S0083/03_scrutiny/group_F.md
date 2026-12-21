# Group F: Premises, novelty and significance

The reference deep-dives used here are ref_05, ref_06, ref_07 and ref_15 in `04_references/`.

### F-01: Intrinsic mobility of TMDCs is typically 10 to 100 cm²/Vs

**Claim (verbatim).** "the intrinsic room-temperature band-edge drift mobility of TMDCs is modest (typically 10-100 cm2V-1s-1) [5,6]" (Introduction, p. 2)

**Internal evidence.** A background statement with two references.

**Literature.** The references give higher intrinsic values. [C-004] (the paper's [5]): a calculated room-temperature "mobility of ∼ 410 cm2 V−1 s−1" for monolayer MoS2, limited by phonons. [C-005] (the paper's [6]): the mobility falls "to about 130 cm2 /Vs at room temperature", with 320 cm²/Vs for transport in the K valleys alone. The stated range of 10 to 100 describes mobilities commonly measured in devices; [C-001] reports 15 to 20 cm²V⁻¹s⁻¹ in its own devices at 5 K. It is not the intrinsic, phonon-limited value of the cited calculations.

**Alternatives.** Not applicable.

**Standard practice.** Numbers that match the sources they are attributed to (P-16).

**Strongest reading.** Measured device mobilities in MoS2 are often 10 to 100 cm²V⁻¹s⁻¹; the cited calculations give an intrinsic limit of 130 to 410. The argument built on this premise survives the higher values (B-06).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2; C-004; C-005; C-001
- **Would settle it:** citing measured device mobilities for the range, and giving the calculated intrinsic values as such.
- **Summary:** The cited calculations give intrinsic mobilities of 130 to 410 cm²/Vs, above the stated 10 to 100, which describes typical measured devices; no conclusion depends on it.

### F-02: Typical TMDC photodetectors respond in microseconds to milliseconds

**Claim (verbatim).** "limit the response times of typical TMDC photodetectors to the microsecond or even millisecond regime [7,8]" (Introduction, p. 2)

**Internal evidence.** A background statement with two references.

**Literature.** [C-026] (the paper's [8]) supports it for a photoconductive-gain detector: a temporal response of "t ∼ 10 ms to 10 s". [C-001] (the paper's [7]) reports the opposite: "monolayer molybdenum disulfide photodetector can have intrinsic response times as short as 3 ps implying photodetection bandwidths as wide as 300 GHz". Slow response is typical of detectors that rely on trapping and gain, not of TMDC detectors as such.

**Alternatives.** Not applicable.

**Standard practice.** References that say what they are cited for (P-14).

**Strongest reading.** TMDC photodetectors with photoconductive gain are slow, milliseconds or longer; junction-type MoS2 detectors with picosecond response were reported in the paper's own reference [7].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2; C-001; C-026
- **Would settle it:** removing [7] from this sentence and citing it as prior picosecond work.
- **Summary:** Reference [8] supports slow response for gain-type detectors, but reference [7] reports a 3 ps intrinsic response and 300 GHz bandwidth, the opposite of its use here.

### F-03: Hot-carrier extraction at TMDC interfaces is an experimental blind spot

**Claim (verbatim).** "these obstacles have rendered the non-equilibrium hot-carrier extraction dynamics at TMDC interfaces an experimental blind spot" (Introduction, p. 3)

**Internal evidence.** A novelty statement; the preceding paragraph says the questions "have remained elusive due to the lack of direct time-domain experimental interrogation".

**Literature.** Three earlier electrical, time-resolved studies exist, two of them in the paper's reference list. [C-001] (the paper's [7], 2015): picosecond photoresponse of metal-MoS2 junctions by two-pulse photovoltage correlation, with fast (3 to 5 ps) and slow (80 to 110 ps) components. [C-002] (the paper's [15], 2016): "time-resolved photocurrent measurements" on WSe2 heterostructures with "a photoresponse time as short as 5.5 ps". [C-003] (2017, not cited): "an on-chip THz-time domain photocurrent detection scheme" with an Auston switch on monolayer MoS2 with metal contacts, at zero and finite bias, resolving components of about 3 ps and about 100 ps at the contacts and discussing thermoelectric currents from a heated electron bath. The technique, the material class, the contact geometry and the time scale of the present work were thus all covered before.

**Alternatives.** The statement could be read narrowly, as "no earlier work attributed such a signal to super-diffusion"; that is a statement about interpretation, not about an experimental blind spot.

**Standard practice.** A novelty statement measured against the closest prior work (P-14).

**Strongest reading.** Earlier studies did not combine a position scan, a bias series and thickness-dependent pump-probe in one paper.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 2-3; C-001; C-002; C-003
- **Would settle it:** a comparison with these three studies, stating what is new.
- **Summary:** Picosecond electrical measurements of TMDC junction photocurrents were published in 2015, 2016 and 2017, one with the same on-chip sampling scheme on MoS2 contacts.

### F-04: Multi-GHz bandwidth with vanishing dark current and self-powered operation

**Claim (verbatim).** "delivering multi-GHz intrinsic bandwidths under zero bias while simultaneously satisfying demands for ultrafast speed, vanishing dark current, and self-powered operation [1,7,12]" (Discussion, p. 11)

**Internal evidence.** Zero-bias operation is shown (Figs. 1 to 2), and a detector at zero bias has no bias-driven dark current by construction. The bandwidth figure is qualified in B-04. Nothing else that defines a useful detector is reported: no responsivity, quantum efficiency, noise, or dark current measurement. The sampled currents are a few hundred picoamperes at 1 mW of average pump power, on an uncalibrated scale.

**Literature.** As a speed figure, a few gigahertz is far below the 200 to 300 GHz inferred for metal-MoS2 junctions in the paper's reference [7] [C-001], which also notes the cost of speed obtained from short lifetimes: "the small internal quantum efficiency".

**Alternatives.** Not applicable.

**Standard practice.** Device claims stated no more strongly than the measurements (P-13) and compared with prior values (P-14).

**Strongest reading.** The devices give picosecond-scale photocurrent pulses at zero bias. Their sensitivity is unreported and their speed does not exceed earlier MoS2 junction detectors.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 11; Fig. 1; C-001
- **Would settle it:** responsivity and noise measurements, and a comparison table with earlier zero-bias TMDC detectors.
- **Summary:** Zero-bias pulses are shown, but no responsivity, efficiency or noise is reported, and the speed is below the 300 GHz of the paper's own reference [7].

### F-05: Phonon engineering established as a paradigm

**Claim (verbatim).** "Our findings establish phonon engineering as a viable paradigm to tailor non-equilibrium optoelectronic dynamics" (Abstract; also Results, p. 10, and Discussion, p. 11)

**Internal evidence.** The claim rests on two findings, as the Results put it: "cross-thickness and cross-material". The cross-thickness finding is the agreement in Fig. 4c, which is not established and whose optical time constant is not shown to be a phonon lifetime (E-06, E-07, E-08). The cross-material finding is one MoSe2 device compared with one MoS2 device with thickness and contact metal uncontrolled (E-10), backed by references that do not contain MoSe2 or do not exist (E-09). No experiment in the paper changes a phonon property on purpose and observes the response time follow: there is no isotope, strain, temperature or substrate series, and no phonon spectrum or lifetime is measured for any sample. The Discussion's stronger wording, that response times "can be deterministically tailored by manipulating lattice vibrational spectra, atomic mass disparities, and acoustic-optical phonon bandgaps", has no experiment behind it.

**Literature.** The physical basis offered, a gap that blocks optical-phonon decay, is not supported by the phonon energies in the paper's reference [6] (E-03) [C-005].

**Alternatives.** The response time varies with thickness and between two devices for reasons that may be carrier lifetime, surface recombination or contact differences.

**Standard practice.** A design rule is established by varying the design parameter and seeing the predicted change, with the parameter itself measured (P-12, P-13).

**Strongest reading.** The decay time of the zero-bias photocurrent differs between flakes of different thickness and between one MoS2 and one MoSe2 device. That is an observation about these samples; it does not establish control through phonons in any narrower form.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-07, E-08, E-10
- **Basis:** paper: Abstract; p. 10; p. 11; Fig. 4c; Fig. 1b; no measurement of any phonon property of any sample in the paper; C-005
- **Would settle it:** a series in which a phonon property is changed and measured (temperature, isotope or strain) while thickness and contacts are fixed, with the response time following the predicted phonon lifetime.
- **Summary:** No phonon property is measured or deliberately varied; the two supporting findings, the lifetime agreement and the MoSe2 comparison, are themselves unsupported.

## Group F summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
