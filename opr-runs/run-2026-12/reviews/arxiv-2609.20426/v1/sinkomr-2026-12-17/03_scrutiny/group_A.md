# Group A: Samples and device characterisation

### A-01: Substrate and fabrication

**Check.** A description of the substrate and process (p. 4, Fig. 1a-b); nothing in the paper contradicts it, and the 500 µm thickness is the one used in the BG discussion. Substrate supplier, surface termination and any anneal are not stated (Phase 0 methods list), which matters later for D-06 but not for this statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A plain statement of materials, consistent with Fig. 1 and the later back-gate discussion.

### A-02: Flake thickness and layer number

**Check.** Fig. 1c shows a step of about 42 nm (read from the enlarged panel: about -8 to 35 nm, ±2 nm); 42 nm divided by about 0.65 nm per layer gives about 65 layers, in line with "~60". The profile is taken at one edge only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** AFM step of 42 ± 2 nm, consistent with about 60 layers.

### A-03: Raman separation

**Check.** The two peak positions printed (383.04 and 407.76 cm^-1) differ by 24.72 cm^-1 as stated, and Fig. 1d shows the E2g and A1g peaks at those positions. A separation near 25 cm^-1 is the known signature of thick (bulk-like) MoS2, which agrees with the AFM thickness. Ref 40 was not opened (record matches); the statement is routine.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Peak positions and separation agree with Fig. 1d and with a multilayer flake.

### A-04: Substrate has not modified the flake

**Claim (verbatim).** "implying that the STO substrate has not modified the flake characteritics" (p. 5)

**Internal evidence.** The only evidence is the Raman E2g-A1g separation (Fig. 1d). No Raman or photoluminescence of a flake on another substrate, no peak widths, and no strain or doping analysis are given.

**Literature.** Not needed beyond the standard position of the peaks.

**Alternatives.** For a 42 nm flake, the Raman peak positions are insensitive to modest doping, interface charge and substrate-induced strain, so a substrate effect would not be seen in this separation.

**Standard practice.** A statement about unmodified characteristics would compare with a reference substrate (P-6, P-7).

**Strongest reading.** The Raman spectrum shows a bulk-like MoS2 lattice on STO; it does not test electronic modification by the substrate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d, p. 5
- **Would settle it:** Raman and PL (or a Hall or mobility comparison) of flakes from the same crystal on STO and on SiO2.
- **Summary:** Raman shows a bulk-like lattice, which cannot show the substrate left the electronic properties unchanged.

### A-05: HMDS passivation

**Claim (verbatim).** "A layer of hexamethyldisilazane (HMDS) was spin coated on the standard cleaned STO substrates, prior to MoS2 transfer to passivate the surface for better adhesion and to minimize the interface trap effects" (p. 4)

**Internal evidence.** A fabrication step with no measurement of adhesion or trap density on STO. The HMDS layer lies between the STO and the MoS2, which bears on F-02 and F-03.

**Literature.** The cited work [38] (full text, C-017) shows an HMDS effect on SiO2/Si, with a mechanism (reaction with silanol groups on SiO2) that is specific to that surface, after a 12-15 h immersion plus spin-coating; this paper reports only a spin-coat on STO. [C-017]

**Alternatives.** The step may improve adhesion without reducing traps on STO; nothing tests this.

**Standard practice.** An effect claimed on a new substrate is normally shown with and without the treatment (P-6, P-12).

**Strongest reading.** HMDS was applied as in the cited SiO2 work; its effect on STO traps is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4; C-017
- **Would settle it:** hysteresis or trap-density comparison of devices on STO with and without HMDS.
- **Summary:** The cited HMDS effect was shown on SiO2, not on STO, and no trap measurement is given here.

### A-06: Three devices studied

**Check.** SI-1 shows room-temperature I-V and transfer curves for Devices 2 and 3 on STO with lateral gates, so three devices exist. Their gate-voltage requirements differ a great deal from Device 1 (up to 14 V and 30 V against 1.5-2.5 V), which is treated under G-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** SI-1 supports that three devices were made; how similar their behaviour is belongs to G-03.

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03 (A-04)
- Registry changes made in this phase: none
