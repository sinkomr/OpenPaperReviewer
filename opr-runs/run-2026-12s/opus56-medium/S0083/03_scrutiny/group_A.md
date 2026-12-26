# Group A: Devices, contacts and readout

### A-01: Ohmic contacts

**Claim (verbatim).** "source and drain electrodes deposited via vacuum thermal evaporation to establish high-quality Ohmic interfaces (Ni/Au for MoS2 and Ag for MoSe2)" (Results, p. 4; also abstract and Methods, p. 11)

**Internal evidence.** Deposition rates and base pressure are given (p. 11). No current–voltage curve, contact resistance or barrier height is shown for any device, although "Ohmic" appears in the abstract, the results, the caption of Fig. 2 and the discussion. The Methods say the deposition rates "tune the pinning barrier", which concedes that a barrier is in play.

**Literature.** The paper's own ref. 10 reports that in multilayer MoS2 the photovoltaic effect at the MoS2–metal interface dominates in accumulation and the photothermoelectric effect in depletion [C-011]. The contact regime therefore has to be shown for these devices, at the one gate voltage used (0 V).

**Alternatives.** Linear I–V at room temperature can coexist with a thin barrier; here not even that is shown. The linear bias dependence of the slow photocurrent in Fig. 3f is compatible with weakly blocking contacts, but it is photocurrent in a fitted component, not a contact test.

**Standard practice.** Output curves at several gate voltages and a contact resistance (P-20). The later argument needs this gap closed.

**Strongest reading.** Ni/Au and Ag contacts were evaporated under stated conditions, and the slow photocurrent is linear in bias to ±1 V.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4; p. 11; Fig. 3f; C-011
- **Would settle it:** Dark I–V curves at several gate voltages and temperatures for the devices of Figs. 1–4.
- **Summary:** No I–V or contact-resistance data are shown, yet the case against a photovoltaic origin rests on the contacts being Ohmic.

### A-02: Parasitic delays eliminated

**Claim (verbatim).** "we eliminate external parasitic delays and directly capture the intrinsic interfacial photoresponse in unencapsulated TMDCs under zero bias" (Abstract; Results, p. 4)

**Internal evidence.** No instrument response is shown. The traces in Fig. 1b rise over about 10 ps, and the fitted components in Fig. 3 peak at 12–17 ps, well above the <2 ps switch lifetime. Something other than the switch (line dispersion, device RC, or the carriers themselves) sets the rise, and the paper does not say what. On the other side, the MoSe2/Ag trace falls to 0.46 in 10 ps on the same kind of platform, so the readout is not what limits a 48.5 ps decay.

**Literature.** On-chip sampling with LT-GaAs is an established way to pass the electronics bottleneck, and time-resolved photocurrent has resolved 5.5 ps responses in WSe2 devices [C-007].

**Alternatives.** Device RC. Channel dimensions and resistance are not given, so it cannot be computed. MoS2 and MoSe2 devices with different resistances could then differ in decay for a circuit reason.

**Standard practice.** An impulse response measured on the same line, for example with a second LT-GaAs switch as emitter (P-4). "Intrinsic" needs it.

**Strongest reading.** The readout resolves decays down to roughly 10–15 ps, so the slower MoS2 decays are not set by the external electronics.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b; Fig. 3a, c; C-007
- **Would settle it:** The impulse response of the same line, with device resistance and capacitance.
- **Summary:** The readout is fast enough for the MoS2 decay, but no instrument response or device RC is given to support 'intrinsic'.

### A-03: Sub-picosecond resolution

**Claim (verbatim).** "defect-assisted non-equilibrium carrier lifetime of <2 ps enables sub-picosecond temporal resolution" (Results, p. 4)

**Internal evidence.** A lifetime quoted only as below 2 ps does not by itself give sub-picosecond resolution, and no resolution test is shown. The sharpest feature in the data is a rise of about 10 ps (Fig. 1b).

**Literature.** Sub-picosecond photoconductive sampling exists as a technique; ref. 18 was not opened here, so no verdict rests on it.

**Alternatives.** Not applicable to a statement of instrument performance.

**Standard practice.** An autocorrelation or a measured impulse response (P-4). None of the paper's lifetimes needs sub-picosecond resolution.

**Strongest reading.** A switch with a carrier lifetime below 2 ps, giving a resolution of a few picoseconds at best shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; Fig. 1b
- **Would settle it:** A measured impulse response of the sampling line.
- **Summary:** The stated lifetime bound does not give sub-picosecond resolution and none is demonstrated; no conclusion needs it.

### A-04: Response times of earlier TMDC detectors

**Claim (verbatim).** "limit the response times of typical TMDC photodetectors to the microsecond or even millisecond regime" (Introduction, p. 2)

**Internal evidence.** None; the sentence rests on refs. 7 and 8.

**Literature.** Ref. 7 is cited for slow response but reports the opposite as its main result: "intrinsic response times as short as 3 ps implying photodetection bandwidths as wide as 300 GHz" in monolayer MoS2 metal–semiconductor detectors [C-001]. The word "typical" is still fair: ref. 15 says observed response times usually range from nanoseconds to seconds [C-007].

**Alternatives.** Not applicable.

**Standard practice.** The fast prior results should be stated where the speed limit is introduced (P-21).

**Strongest reading.** Many TMDC detectors are slow, though ref. 7 itself reports a 3 ps response.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2; C-001; C-007
- **Would settle it:** Cite slow detectors for the slow regime and state the 3 ps result of ref. 7.
- **Summary:** True of typical devices, but ref. 7, cited for it, reports a 3 ps intrinsic response.

## Group A summary

- Verdicts: 0 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01 (C-07, C-08, C-09), A-02 (B-02)
- Registry changes made in this phase: none
