# Phase 3: Group A, Instrumentation and contacts

### A-01: Parasitics eliminated, intrinsic response captured

**Claim (verbatim).** "we eliminate external parasitic delays and directly capture the intrinsic interfacial photoresponse in unencapsulated TMDCs under zero bias." (Abstract, p. 1)

**Internal evidence.** On-chip LT-GaAs sampling removes the external electronics from the timing. No instrument response, reference pulse, transmission-line description or deconvolution procedure is shown, although p. 4 says lifetimes come from deconvolution. The measured rises are slow compared with 100 fs excitation and <2 ps gate: from Fig. 1b the MoS2 pulse climbs from 0.2 to 0.85 between about -10 and -2 ps, the MoSe2 pulse over about 5 ps (reading ±2 ps); Fig. 2c traces peak 10 to 18 ps after onset. These are comparable to the 14.2 ps lifetime.

**Literature.** Massicotte et al. measured picosecond TMDC photoresponse by photocurrent autocorrelation, because real-time electronics were instrument-limited, and state RC limits explicitly [C-006].

**Alternatives.** Line dispersion and loss on a degenerate Si substrate, gate-switch response or RC of the flake and contacts could set rise and decay; nothing shown excludes it.

**Standard practice.** P-6, P-19: an impulse response of the same chip is needed for the word 'intrinsic'.

**Strongest reading.** Picosecond-resolved photocurrent transients were recorded with on-chip sampling; that they are free of circuit response is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1b, 2c; Methods pp. 12-13
- **Would settle it:** Measure the impulse response of the chip (for example a fast reference photoconductor in place of the flake) and publish the deconvolution.
- **Summary:** No instrument response shown; rise times are several picoseconds

### A-02: Evaporated contacts remove built-in fields

**Claim (verbatim).** "The thermally evaporated contacts ensure intimate metal-semiconductor interfaces with minimal interfacial defect states, thereby eliminating built-in electric fields and parasitic Schottky barrier effects." (Results, p. 4)

**Internal evidence.** Asserted. No I-V curve, contact resistance, barrier extraction, microscopy or band-alignment measurement is in the paper. Methods even speak of tuning 'the pinning barrier' (p. 12).

**Literature.** The cited sources say the reverse: deposited metal on MoS2 gives hybridized interfaces with many defects and Fermi-level pinning [C-004]; typical metal-semiconductor interfaces suffer disorder and pinning, which lamination avoids [C-003]. The authors could answer that they evaporated slowly (0.03 to 0.05 nm/s, p. 12); ref. 12 reports thermal deposition at 0.6 nm/min (0.01 nm/s) for Au on MoS2 and still finds more sub-gap absorption than for transferred Au, which it links to interface hybridization [C-004]. Ref. 16, also cited, is a general review of contacts; its abstract makes no statement that evaporated contacts are defect-free [C-018].

**Alternatives.** A pinned Schottky barrier with a built-in field can drive a fast photocurrent and survives small external bias.

**Standard practice.** P-24: barrier height or linear low-bias I-V, preferably temperature dependent.

**Strongest reading.** The contacts were thermally evaporated; nothing shows they are defect-free or field-free.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-004; C-003; paper: p. 4, p. 12
- **Would settle it:** Two-terminal I-V, transfer-length measurements and temperature-dependent barrier extraction on these devices.
- **Summary:** The cited work reports defective, pinned deposited contacts

### A-03: Contacts are Ohmic

**Claim (verbatim).** "source and drain electrodes deposited via vacuum thermal evaporation to establish high-quality Ohmic interfaces (Ni/Au for MoS2 and Ag for MoSe2)" (Results, p. 4; Methods p. 12)

**Internal evidence.** No I-V data anywhere. The interface metal for MoS2 is Ni (10 nm) under Au, while the text and figures label it MoS2/Au.

**Literature.** Ref. 12 does not show Ohmic Ni contacts [C-004].

**Alternatives.** Schottky-like contacts are common for evaporated metals on MoS2 [C-004]. The authors could point to Fig. 3f, where the slow photocurrent is linear in bias through zero; that is a photo-induced transient over ±1 V, not a dark current-voltage curve, and gives no contact resistance or barrier height.

**Standard practice.** P-24, P-12.

**Strongest reading.** Contacts were evaporated Ni/Au and Ag.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4, p. 12; C-004
- **Would settle it:** Show I-V curves and contact resistance for each device.
- **Summary:** No electrical evidence of Ohmic behaviour

### A-04: Sub-picosecond resolution

**Claim (verbatim).** "whose defect-assisted non-equilibrium carrier lifetime of <2 ps enables sub-picosecond temporal resolution" (Results, p. 4)

**Internal evidence.** A carrier lifetime stated as '<2 ps' for LT-GaAs bounds the gate near 2 ps; it does not by itself give sub-picosecond resolution, and no resolution measurement is shown. Ref. [18] is a 1988 paper on photoconducting antennas [metadata only].

**Literature.** Not checked beyond the record.

**Alternatives.** Resolution can be limited by the line, the switch capacitance and jitter.

**Standard practice.** P-19.

**Strongest reading.** Resolution of a few picoseconds at best is implied; sub-picosecond is not shown. This is still well below the 14 to 49 ps decay times (p. 4), so correcting the wording changes no conclusion by itself; the missing impulse response is weighed under A-01.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; Fig. 1b
- **Would settle it:** Report the measured system response.
- **Summary:** Stated lifetime does not establish sub-ps resolution

## Group A summary

- Verdicts: 0 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-04
- Registry changes made in this phase: none
