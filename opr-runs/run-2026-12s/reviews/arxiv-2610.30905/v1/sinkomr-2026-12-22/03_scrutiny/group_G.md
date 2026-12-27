# Scrutiny, group G: Comparisons and significance

### G-01: Cavity-device visibilities

**Check.** [47] reports 71.9±0.2% in 3 ns for an InAs/InAlGaAs dot in a circular Bragg grating; [31] reports up to 91.7±0.2% with demultiplexed photons [C-003, C-004].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-003; C-004
- **Summary:** Both sources report these values.

### G-02: Mesa-device visibility

**Check.** [46] reports 35±3% in 4 ns and 29±2% over the full repetition period [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** Source reports 35(3)% in 4 ns.

### G-03: The planar 14% citation

**Claim (verbatim).** "while a planar MOVPE-grown InGaAs QD on an AlAs/GaAs distributed Bragg reflector (DBR) showed a visibility of 14% [43]." (p. 9)

**Internal evidence.** The paper's own Table 1 lists the planar DBR result (14.4%) under [52] and gives [43] as InAs/InP in a circular Bragg grating with 19.3%.

**Literature.** [43]'s own measurement is the InAs/InP grating one, but its supplement also states that a visibility of 14.4±1.5% has been reported for planar QDs, citing the work that is [52] here [C-002]. The published [46] lists 14(2)% for the same work [C-001].

**Alternatives.** The citation is second-hand, not wrong.

**Standard practice.** Cite the primary work, [52], as Table 1 does.

**Strongest reading.** As written; the value is relayed by the cited source.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 1; C-002; C-001
- **Summary:** [43] relays the 14% planar result; the primary work is [52].

### G-04: Comparison table

**Claim (verbatim).** "Reported two-photon interference visibility metrics (VHOM) for a single QD emitting in the telecom C-band, with experimental conditions" (Table 1)

**Internal evidence.** The values marked "fit" are defined as full-peak-amplitude analyses.

**Literature.** The [31] row gives Purcell 4.7(5), T1 257.5 ps and 28.9 µeV; these are the values [47] reports [C-003], and they were not found in the [31] article [C-004; its supplement was not read]. For [50], the preprint's 0.349 and 0.104 are raw full-period integrations, not fits, and it also reports 0.664 and 0.508 [C-005]; the published version was not opened. The [46], [47], [51] and [43] visibilities agree with their sources.

**Alternatives.** The [31] supplement or the published [50] may differ.

**Standard practice.** Take each row from its own source.

**Strongest reading.** The visibilities are broadly right; some device parameters and labels are not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; C-004; C-005
- **Would settle it:** Check the [31] and [50] rows against the published articles and supplements.
- **Summary:** Some entries appear taken from another work or mislabelled.

### G-05: References for strain-reducing-layer dots

**Claim (verbatim).** "notably InAs/InP [38], In(Ga)As/GaAs structures employing strain-reducing layers [39–42]" (Introduction, p. 2)

**Internal evidence.** By its title in the reference list, [39] (= [18]) is about InP/InGaAlAs Bragg reflectors, not In(Ga)As/GaAs dots; [40] is about 1.3 µm emission and [42] is about dot microlenses. [39]-[42] duplicate [18]-[21].

**Literature.** Titles and records only; contents not opened.

**Alternatives.** A numbering slip.

**Standard practice.** Cite C-band strain-reducing-layer work.

**Strongest reading.** Such structures exist; these entries do not evidently show them.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: reference list
- **Would settle it:** Replace with the intended references.
- **Summary:** Cited entries include a DBR paper and duplicates.

### G-06: Among the highest without Purcell

**Claim (verbatim).** "To the best of current knowledge, the latter value ranks among the highest reported full-wavepacket visibilities for pulsed InAs/InP C-band emission without intentional resonant Purcell enhancement." (Summary)

**Internal evidence.** 41% against Table 1.

**Literature.** The InAs/InP mesa result without cavity is 29% full period and 35% in 4 ns [C-001]; cavity InAs/InP gives 19% [C-002]. A search for pulsed planar InAs/InP C-band HOM results made for this review found no higher one.

**Alternatives.** The category holds very few entries, so the rank says little; the quoted 1% error is too small (F-02), but several percent does not reverse the order with [46].

**Standard practice.** Hedged wording and a table, both given.

**Strongest reading.** As written, with a small comparison set and one emitter.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; C-002
- **Summary:** No higher comparable result was found; comparison set is small.

### G-07: Monolithic platform demonstrated

**Claim (verbatim).** "We demonstrate a monolithic telecom C-band single-photon platform based on low-density InAs/InP quantum dots grown on an InGaAsP/InP distributed Bragg reflector" (Abstract)

**Internal evidence.** The stack is shown (Fig. 1), its stopband measured (Fig. 2a), isolated emitters imaged (Fig. 3) and antibunching measured (Fig. 4b).

**Literature.** None needed.

**Alternatives.** None for the existence of the device.

**Standard practice.** Adequate.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1-4
- **Summary:** Structure grown and single-photon emission shown.

### G-08: Route to deterministic fabrication

**Claim (verbatim).** "this architecture paves the way for marker-based deterministic fabrication of high-quality monolithic nanophotonic devices." (Abstract)

**Internal evidence.** Isolated emitters are localized optically. No markers, lithography or post-processing coherence are shown, and the paper says the precision is not yet placement accuracy (p. 6).

**Literature.** None needed for an outlook.

**Alternatives.** Processing near the dots could add charge noise and reduce visibility.

**Standard practice.** A fabricated device would be needed to demonstrate it; the sentence only claims a route.

**Strongest reading.** The platform is a plausible starting point.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 6, 10
- **Summary:** A hedged outlook; fabrication is not demonstrated.

## Group G summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
