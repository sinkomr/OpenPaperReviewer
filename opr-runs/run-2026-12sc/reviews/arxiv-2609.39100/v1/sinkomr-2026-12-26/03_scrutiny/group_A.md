# Phase 3: Group A, System design and architecture

### A-01: 860 bolometers per line

**Claim (verbatim).** "The readout systems for these telescopes use microwave frequency multiplexing to simultaneously read out 860 optically-coupled bolometers per transmission line." (Abstract; §3)

**Internal evidence.** Not treated as headline: the abstract states it as background on all four telescopes, and §6 and §7 do not rest on it. §3 gives 1,720 optically coupled channels per MF/UHF UFM on two RF lines, so 860 per line by design. Fig. 9 shows 93.1% of resonators located, 86.3% tracked and 81.4% of TES channels with a transition, and §6.1 says this is not a simultaneous bias count. LF modules carry 236 optical channels each.

**Literature.** Dober et al. [C-001] describe an 1,820-channel multiplexer built from two bands; nothing contradicts the design figure.

**Alternatives.** Not an interpretive claim.

**Standard practice.** P-7: the abstract's present-tense wording states capacity as achieved operation.

**Strongest reading.** The MF/UHF system is designed to carry 860 optically coupled bolometers per line, of which roughly 700 showed a transition in the analysed data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §3; paper: Fig. 9
- **Would settle it:** Median number of simultaneously biased, streaming optical detectors per line during observations.
- **Summary:** 860 is the designed capacity per line; the measured working fraction is about 81%.

### A-02: Harness capacity

**Check.** Moore et al. state up to 24 RF coaxial pairs per harness [C-009]. 36 MF/UHF modules at 2 chains each plus one LF chain is 73, within 4 × 24 = 96.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-009
- **Summary:** Counts are consistent with the cited harness design (73 RF chains, 96 available).

### A-03: Crate capacity

**Check.** Seven slots less one network switch leave six SMuRF systems, one per MF/UHF UFM; three UFMs per optics tube gives two tubes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from one SMuRF system per MF/UHF UFM and one slot for the network switch.

### A-04: Block diagram counts

**Claim (verbatim).** "4 x ATCA crates" (Fig. 2, label)

**Internal evidence.** Fig. 2 prints '6 x Optics tubes', '4 x ATCA crates', '4 x SMuRF servers' and '18 x Cryostat cards'. §2 to §4 give 13 OTs, seven crates and seven servers; with one cryostat card per SMuRF system, 39 UFMs need about 37. The same caption counts 39 modules. The figure also shows a 1 dB attenuator at 100 mK while §3 calls the 3 dB attenuator at 4 K 'final'.

**Literature.** Satterthwaite et al. 2024 [C-004] report six optics tubes and four crates as of early 2024, which matches the figure's counts.

**Alternatives.** The figure may intend one quadrant or the pre-upgrade stage; neither is said.

**Standard practice.** P-9: a system diagram should match the configuration analysed.

**Strongest reading.** Fig. 2 correctly shows the chain topology for one UFM; its unit counts describe an earlier configuration.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2; paper: §3; paper: §4; C-004
- **Would settle it:** A redrawn Fig. 2 with the counts of the analysed (13-tube) configuration, or a caption saying which configuration it shows.
- **Summary:** Fig. 2's unit counts (6 tubes, 4 crates, 4 servers, 18 cryostat cards) disagree with the 13-tube system in the text.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
