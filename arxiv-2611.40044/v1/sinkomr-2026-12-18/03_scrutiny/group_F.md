# Group F: Filling modes, outlook and significance

### F-01: Partial filling modes are relevant for the time scales of spintronics

**Claim (verbatim).** "Partial filling modes of synchrotrons are particularly relevant for the physical and heat-management time scales of spintronics." (Abstract s.4; Secs. 3.3, 4.1)

**Internal evidence.** The argument is that processes such as DW motion and switching need a reset stimulus and rest time of tens of ns, and that the current heats the wire. The two pulsed experiments of the paper (Figs. 3b and 4, J = 7×10^11 and 3.6×10^11 A/m²) were done in 8-bunch mode with 147.64 ns between probes. Order of magnitude for the heating (my calculation): with ρ = 15 µΩ·cm and a volumetric heat capacity of permalloy of about 3.7×10^6 J/(m³ K), a 3 ns pulse at 3.6×10^11 A/m² deposits 15×10^-8 × (3.6×10^11)² × 3×10^-9 = 5.8×10^7 J/m³, an adiabatic rise of about 16 K; a 5 ns pulse at 7×10^11 A/m² deposits 3.7×10^8 J/m³, about 100 K as an upper bound (heat loss to the membrane lowers it). The paper says that it can estimate the temperature from the resistance but gives no values (Q-13). For the sinusoidal full-filling experiments at 2×10^10 to 7×10^10 A/m² the mean power density is ρJ²/2 ≈ 1×10^14 W/m³ (J = 4×10^10), which is not a heat-management problem on this evidence. The claim is therefore a statement about experiments with large current pulses, and the paper's examples are of that kind. No experiment compares full and partial filling for the same process, and the paper does not need one for a statement about relevance.

**Literature.** The use of low-bunch modes for pump–probe with slow relaxation is common knowledge in stroboscopic STXM (C-003, abstract consistent; the claim in its detail is not checked).

**Alternatives.** Not applicable.

**Standard practice.** A temperature estimate would make the heat argument quantitative (P-4).

**Strongest reading.** For pulsed current experiments with long relaxation or rest times, partial filling is required, and the paper demonstrates two such experiments; the heat-management argument is qualitative.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Secs. 3.3, 4.1; Figs. 3b, 4
- **Summary:** Two pulsed experiments with rest times were done in 8-bunch mode; temperatures are not quantified.

### F-02: S/N reduction in 8-bunch mode

**Check.** Table 1: 500 mA against 100 mA is a factor 5 in flux; sqrt(5) = 2.24, "slightly above 2". This holds for shot-noise-limited counts and would be worse for a detector-noise-limited signal (the paper does not discuss the camera noise).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** 5^(1/2) = 2.24 for Poisson-limited signal.

### F-03: Time-resolved ptychography precedent

**Check.** The cited work "employed time-resolved pump-probe soft X-ray ptychography" to study DW dynamics in permalloy microstructures, with GHz excitation [C-002, abstract read]. It supports "a few with ptychography". It also means that the present work is the first at HERMES, not the first demonstration (the paper's wording is consistent with this).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cited paper used time-resolved pump–probe soft X-ray ptychography.

### F-04: Camera cannot be used with register-based fast counting

**Check.** The statement concerns the frame-based CMOS camera of Sec. 2.1, and is correct for it. Its generality ("as it is based on a 2D detector") is narrower than the paper's own Sec. 4.2, which lists detectors with time-stamping and gating as an expected solution. The cited source (C-010, record only) is a 2018 abstract on STXM at one facility, and I could not read it. The sentence also cites SLS and BESSY, which the cited abstract (title: PolLux endstation at SLS) cannot all cover.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** True for the present camera; generality qualified by Sec. 4.2.

### F-05: SOLEIL II bunch length

**Check.** 9 ps × 2.355 = 21.2 ps, as stated. The value of 9 ps rms comes from a conference paper [C-012], which I could not find a record of (not in Crossref), so the design value is unverified.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** The arithmetic is right; the design value is unverified.

### F-06: EIGER-iLGAD detector

**Check.** The cited work introduces "the first single-photon-counting hybrid pixel detector capable of detecting X-ray energies as low as 550 eV" and demonstrates ptychographic imaging at the Fe L3 edge (707 eV) at MAX IV [C-008, abstract read].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cited abstract states both points.

### F-07: Data rate of 67 Gbit/s

**Check.** 2048 × 2048 = 4.194×10^6 pixels × 16 bit = 6.71×10^7 bit per frame × 1000 frames/s = 6.71×10^10 bit/s = 67 Gbit/s.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 4.194×10^6 × 16 × 10^3 = 67 Gbit/s.

### F-08: Forecast that low-filling modes will bring new insights

**Claim (verbatim).** "We believe that time-resolved ptychography combined with low-filling modes will bring new insights, revealing fine details in the inner structure of dynamic magnetization structures or localized resonance modes" (Sec. 4.1, p. 18)

**Internal evidence.** A forecast. It depends on the spatial resolution of the setup (A-05), which is not measured, and on DW and mode structure analyses that the paper does not show (B-06, E-01). Not headline.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 4.1 p. 18
- **Would settle it:** a measured resolution and one dynamic internal structure resolved at that resolution.
- **Summary:** A forecast, with no internal structure shown yet.

## Group F summary

- Verdicts: 7 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
