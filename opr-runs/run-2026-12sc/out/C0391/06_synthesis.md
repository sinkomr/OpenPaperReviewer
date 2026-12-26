# Review of "An Open Source RFSoC-based Readout Electronics System for Arrays of Kinetic Inductance Detectors and Superconducting Resonators"

| | |
|---|---|
| Paper | arXiv:2608.02860, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper presents an RFSoC readout for kinetic inductance detectors (KIDs): firmware on a ZCU111, an IF up/down converter, Python software, and noise measurements in loopback, in a dark cryostat and on sky. The measured spectra support a working single-channel system: with 1000 tones, IF loopback noise after common-mode removal is flat at −100.6 dBc/Hz down to 0.1 Hz, and on the SKIPR instrument with 869 tones the on-resonance noise is well above the off-resonance system noise. The headline scope is wider than the data: no measurement uses both channels or reports an LO above 400 MHz, the flatness needs cleaning that the abstract omits, and no link to the open-source material is given. In the dark test the paper's own numbers do not single out the low-noise amplifier (LNA) as the limit.

**In plain language.** The authors built electronics that listen to many superconducting light sensors at once. The tests show one half of it working well on a real telescope. They do not show both halves running together or the highest frequencies, and the paper does not say where to download the system.

## 2. What the paper establishes

- The requirement and sampling-rate estimates recompute (A-01, A-02).
- A channelizer and waveform design for 1024 tones per 512 MHz channel is described (B-01, B-03, B-05), with a working GUI shown (C-01).
- Low-frequency noise is strongly common to all tones and can be removed; raw and cleaned spectra are both shown for 1000 tones (D-06). The IF system adds 2.1 dB (D-09) and levels off near −110 dBc/Hz (D-10, D-13).
- DAC noise near one tone is at or below −108 dBc/Hz (D-05).
- The sky-test off-resonance noise matches the budget to about 1 dB (E-06), and on-resonance noise exceeds it by 6 dB (dissipation) and 11.5 dB (frequency) at the upper end of the band (E-07). This three-way comparison of loopback, off-resonance and on-resonance data is a sound design.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The dark-test noise budget does not single out the amplifier (E-01)

The low-noise amplifier (LNA) is estimated at no more than −110 dBc/Hz (about −112 from the stated 4.5 K and −80 dBm), while the room-temperature IF loopback with the same tones is −109.4. So the room-temperature term is at least as large as the LNA, not smaller, and part of the off-resonance level of −105.4 is unexplained. The paper's allowance for the precision of the power estimate does not reverse the order. At the flat level, subtracting off-resonance or dissipation noise from the frequency-basis −102.3 leaves a detector part of −105.2 to −105.8, so the Fig. 9 caption's "well below" does not hold there for the dark case. A tone-power sweep on and off resonance would separate the terms.

#### I-2: Two-channel operation, the 4 GHz range and scaling are not measured (B-02, B-06, F-01)

All noise data use one channel with at most 1000 tones, and all IF loopback data use a 400 MHz LO; the LO for the KID tests is not stated. The abstract words the two-channel system as a design, but the summary says a system probing 2048 resonances has been demonstrated. For the 4 GHz range only the LO source's reach is given. The abstract's sufficiency statement holds for the SKIPR on-sky case on one channel; wider scaling is a design expectation. Noise, packet loss and crosstalk with both channels streaming, and loopback noise and image rejection up to 4 GHz, would settle these.

#### I-3: The abstract's flat −100 dBc/Hz needs conditions it omits (D-12)

It is IF loopback, after removing 8–10 principal components. Raw noise at 0.1 Hz is about −81 dBc/Hz, and through the cryostat the off-resonance spectrum rises about 8 dB (100 tones) and 3 dB (869 tones) toward 0.1 Hz. The body states the cleaning; naming it in the abstract would fix this.

#### I-4: The paper does not say where to get the open-source system (F-03)

No URL, repository, licence or version is given for KidPy, rfsocinterface, the firmware or the IF hardware. The code may well be public; the paper does not let a reader find it.

## 4. Minor and cosmetic points

- The quoted ADC density of −149.2 dBm/Hz does not follow from +5 dBm, 56.2 dB and 1.966 GHz, which give −144.1; −149.2 is the value relative to the carrier. It would be right only for 0 dBm at the ADC pins, which the paper does not state (D-02). The −124 dBc/Hz estimate is −119 in either case (D-04), and the agreement of the −103 budget with loopback is not established (D-08). The ADC still meets the requirement.
- The IF floor near −110 dBc/Hz is attributed to LO phase noise without a test (D-11). By the reviewer's estimate, delay mismatch would need τ of about 90 µs to leave only 25 dB of suppression at 100 Hz. Changing the LO synthesizer or frequency would test it. The measured floor is unaffected.
- Dark frequency noise is clearly detector-dominated at low frequency and only marginally so at the flat level, where on and off resonance differ by 3.1 dB (E-03).
- The cited Sinclair et al. 2022 preprint does not mention CORDIC (B-04).
- "Agreement with Xilinx specifications" quotes no specification and cites none; the white paper mentioned is not in the reference list (D-03).
- The Fig. 6 line sits near 254 MHz although labelled 240 MHz (D-01).
- Tone-count steps are 12.3 and 10.5 dB, not both about 10 (D-07).
- "Limited by the LNA" for dissipation noise rests on I-1 (E-02); the 1–2 dB extrapolation compares with total, not detector-only, noise (E-04).
- The 10 dB on-sky factor in the cited work is for a 180 K load, above its 40–150 K expected range (E-05).
- "Negligible impact" is shown for one on-sky case (F-02); novelty is one of integration (F-04); other applications are untested and limited by the 488 Hz rate (F-05); shared-LO benefit is not measured (B-07).
- Processing order flexibility cannot be checked without code (C-02).
- The noise PSD is never defined (methods topic 1); "dBc Hz−1" is used for differences that are in dB; a sentence in §3.2 about the FFT core is duplicated.

## 6. References

The record check found 21 of 22 references matching and one difference of author-name form (EBEX). One background reference record (Zhu et al. 2021, doi:10.3847/1538-4365/ac0db7) carries a correction (doi:10.3847/1538-4365/ac2e95) [C-006]; no claim depends on it. The form difference is in the EBEX entry [C-007]. Both were checked as records only. Sayers et al. 2025 supports the parameters and the on-sky system, and also reports that the LNA was not the limiting noise source in its measurements [C-001]. Sinclair et al. 2022 supports the DDR4 and channelization design but not the CORDIC step [C-002]. Hempel-Costello et al. 2025 supports the on-sky factor only at 180 K [C-003]. The other background references were not opened. The Xilinx datasheet could not be reached [C-008].

## 7. Methods

Sound: raw and cleaned spectra, tone-to-tone spread, and loopback versus off- and on-resonance comparisons. Gaps: no PSD definition; component number not stated for all data; no level diagram or analyzer floor; loopback at one LO; no repeats or uncertainties; no code or data links.

## 8. What would settle the open questions

No Critical finding exists. In order of weight:

1. Both channels streaming together, with noise, packet loss and crosstalk.
2. Tone-power sweeps on and off resonance in the dark setup.
3. LO-frequency and synthesizer swaps in IF loopback, up to 4 GHz.
4. The PSD formula, a level diagram with the ADC input power, and the component count per data set.
5. Repository links with licences.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: sufficient for detector-noise-limited operation and scalable | established in part |
| F-03: open source | established in part |
| B-01: designed for 1024 tones per 512 MHz channel | established |
| B-02: two-channel 2048-resonator system demonstrated | established in part |
| B-06: IF converts up to 4 GHz | established in part |
| D-12: full-system noise flat to 100 mHz at −100 dBc/Hz | established in part |
| D-13: as low as −110 dBc/Hz with fewer tones | established |
| E-07: on-sky performance detector-noise limited | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | noise requirement | 1 | Supported | none | High |
| A-02 | sampling rate | 1 | Supported | none | High |
| B-01 | 1024 tones per channel | 1 | Supported | none | Medium |
| B-02 | two-channel 2048 resonators | 2 | Partially Supported | Major | High |
| B-03 | DDR4 waveform memory | 1 | Supported | none | Medium |
| B-04 | CORDIC down-conversion | 1 | Partially Supported | Minor | Medium |
| B-05 | polyphase filter bank | 1 | Supported | none | Medium |
| B-06 | IF up to 4 GHz | 2 | Partially Supported | Major | Medium |
| B-07 | homodyne cancellation | 1 | Partially Supported | Minor | Medium |
| B-08 | packet loss | 1 | Supported | none | Medium |
| B-09 | timestamp offset | 1 | Supported | none | Medium |
| C-01 | software library | 1 | Supported | none | High |
| C-02 | processing order | 1 | Cannot Evaluate | Minor | Medium |
| D-01 | ADC SNR and SFDR | 1 | Partially Supported | Minor | Medium |
| D-02 | ADC noise density | 1 | Contradicted | Minor | Medium |
| D-03 | agreement with Xilinx specifications | 1 | Unsupported | Minor | High |
| D-04 | −124 dBc/Hz floor | 1 | Partially Supported | Minor | High |
| D-05 | DAC-limited −108 dBc/Hz | 1 | Supported | none | Medium |
| D-06 | common-mode removal in digital loopback | 1 | Supported | none | High |
| D-07 | 10 dB per decade of tones | 1 | Partially Supported | Minor | High |
| D-08 | budget agrees with loopback | 2 | Unsupported | Minor | Medium |
| D-09 | IF adds 2 dB | 2 | Supported | none | High |
| D-10 | IF floor near −110 | 2 | Supported | none | Medium |
| D-11 | LO phase noise as cause of the floor | 2 | Unsupported | Minor | High |
| D-12 | −100 dBc/Hz flat to 100 mHz | 2 | Partially Supported | Major | Medium |
| D-13 | −110 dBc/Hz with fewer tones | 2 | Supported | none | High |
| E-01 | cryogenic testbed limited by LNA | 2 | Unsupported | Major | High |
| E-02 | dissipation noise limited by LNA | 2 | Partially Supported | Minor | Medium |
| E-03 | dark frequency noise detector limited | 2 | Partially Supported | Minor | Medium |
| E-04 | 1000-tone extrapolation | 1 | Partially Supported | Minor | High |
| E-05 | on-sky 10 dB margin | 2 | Partially Supported | Minor | Medium |
| E-06 | off-resonance budget on sky | 1 | Supported | none | High |
| E-07 | SKIPR detector-noise limited | 2 | Supported | none | Medium |
| F-01 | detector-noise-limited and scalable | 2 | Partially Supported | Major | Medium |
| F-02 | negligible impact on typical imagers | 2 | Partially Supported | Minor | Medium |
| F-03 | open source | 1 | Partially Supported | Major | High |
| F-04 | novelty | 2 | Partially Supported | Minor | Medium |
| F-05 | other resonator applications | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Sayers et al. 2025 | full_text | confirmed |
| C-002 | Sinclair et al. 2022 | full_text | confirmed |
| C-003 | Hempel-Costello et al. 2025 | full_text | confirmed |
| C-004 | Sinclair et al. 2024 | full_text | confirmed |
| C-005 | Smith et al. 2024 | full_text | confirmed |
| C-006 | Zhu et al. 2021 (record only) | metadata | unverified |
| C-007 | EBEX Collaboration 2018 (record only) | metadata | unverified |
| C-008 | AMD datasheet DS926 | none | unverified |

## Appendix C: Limits of this review

- Sayers, Sinclair (2022, 2024) and Smith were read as arXiv preprints; published versions were not opened. Only the relevant sections were read.
- The AMD datasheet DS926 could not be reached, so converter specifications were not compared.
- No data or code was available. Plot readings carry about ±1 dB.
- The delay-mismatch and crest-factor arguments are the reviewer's own estimates.
- One web search for the software found no repository; this was not an exhaustive search.
