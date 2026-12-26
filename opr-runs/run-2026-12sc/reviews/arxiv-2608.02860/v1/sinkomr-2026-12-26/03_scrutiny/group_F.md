# Group F: Overall claims

### F-01: detector-noise-limited and scalable

**Claim (verbatim).** "the performance of the readout system is sufficient for detector-noise-limited operation while also being scalable to the large detector counts in existing and planned imagers." (Abstract)

**Internal evidence.** The on-sky SKIPR data support the first part for 869 tones (E-07). The dark test is marginal at the flat level (E-03). Scaling is shown within one channel only; no two-channel or multi-board data (B-02). The authors can answer that capacity grows by adding independent channels and boards, each of which meets the requirement at 1000 tones (Fig. 8). That is a reasonable design expectation, but independence of two channels on one board is not measured.

**Literature.** Sinclair et al. 2024 show detector-noise-limited RFSoC readout in some lab conditions and readout-limited in others [C-004].

**Alternatives.** Sufficiency depends on detector noise, loading and tone count.

**Standard practice.** Show the scaling that is claimed (P-8).

**Strongest reading.** Sufficient for SKIPR on sky with one loaded channel; wider scaling is a design expectation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-02
- **Basis:** paper: §4.4; C-004
- **Would settle it:** Two-channel noise data and a stated minimum detector noise for which the readout suffices.
- **Summary:** Shown for one instrument and channel.

### F-02: negligible impact on typical imagers

**Claim (verbatim).** "the full-system noise performance is sufficiently low to have a negligible impact on typical KID-based imagers operating in the millimeter-wavelength regime." (§5)

**Internal evidence.** On sky, IF loopback is 14 dB and the off-resonance system noise 11.5 dB below SKIPR frequency noise (Fig. 9). Relative to the LNA (about −100 dBc/Hz) it is not negligible, and in the dark 1000-tone case the paper itself says it exceeds detector noise.

**Literature.** No data from other imagers.

**Alternatives.** Other arrays with lower loading or higher Q may have a different balance.

**Standard practice.** Bound the detector-noise range covered.

**Strongest reading.** Negligible for SKIPR-like on-sky loading after common-mode removal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §4.4, Fig. 9
- **Would settle it:** The detector noise below which the readout stops being negligible.
- **Summary:** Shown for one on-sky case.

### F-03: open source

**Claim (verbatim).** "An Open Source RFSoC-based Readout Electronics System" (Title)

**Internal evidence.** KidPy is called a free open-source library (§3) and the firmware uses CASPER tools. The text gives no URL, repository, licence, version or archive for KidPy, rfsocinterface, the firmware or the IF hardware, and has no availability statement (P-1). The PDF's only link outside the reference DOIs is to its own arXiv page. The authors can answer that KidPy is named as free and open source (§3); a name without a location or licence does not let a reader obtain the system.

**Literature.** Smith et al. 2024, by comparison, give a public repository for their open RFSoC readout [C-005].

**Alternatives.** The code may well be public; one web search in this run found no repository link for rfsocinterface, which shows nothing either way.

**Standard practice.** An open-source instrument paper names where to get each part and under what licence.

**Strongest reading.** The system builds on open-source tools and KidPy is stated to be open source.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: whole text; C-005
- **Would settle it:** Repository links, licences and a tagged release for software, firmware and IF design.
- **Summary:** Nothing lets a reader obtain the system.

### F-04: novelty

**Claim (verbatim).** "We present a novel readout electronics system" (Abstract)

**Internal evidence.** §1 and §3 say the firmware adopts the DDR4 architecture and approach of earlier CCAT-Prime work; the IF chain, software and telescope integration are presented as the addition.

**Literature.** Sinclair et al. 2022 describe the same board and architecture [C-002]; Sayers et al. 2025 already report SKIPR using a ZCU111 readout [C-001].

**Alternatives.** None.

**Standard practice.** State what is new against the nearest system.

**Strongest reading.** An integration of an existing firmware approach with new IF electronics and software.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §1, §3; C-001; C-002
- **Would settle it:** A list of differences from primecam firmware and software.
- **Summary:** Novel as an integration, not as an architecture.

### F-05: other resonator applications

**Claim (verbatim).** "It is also applicable to a wide range of other applications involving high-quality-factor resonators." (§5)

**Internal evidence.** No other application is measured. The 488 Hz output rate and the dropped TES compatibility (§3.2) limit some uses.

**Literature.** Not checked.

**Alternatives.** None.

**Standard practice.** Name the applications and their requirements.

**Strongest reading.** Applicable to resonator readout needing a bandwidth below about 244 Hz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3.2, §3.5.3
- **Would settle it:** Stating bandwidth and power limits for other uses.
- **Summary:** Limited by output rate; untested.

## Group F summary

- Verdicts: 0 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
