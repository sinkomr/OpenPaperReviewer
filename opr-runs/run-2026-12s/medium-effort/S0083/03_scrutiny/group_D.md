# Group D: Mechanism: super-diffusion

### D-01: Hot-carrier super-diffusion is the operative mechanism

**Claim (verbatim).** "identifying hot-carrier super-diffusion driven by an interfacial electron temperature gradient as the operative mechanism" (Abstract; p. 6)

**Internal evidence.** The paper's three arguments are barrier suppression (B-04, Unsupported), spatial invariance (C-02) and bias immunity (C-04). None measures a carrier distribution, a carrier energy, a transport length or a diffusion coefficient. The observed features (zero-bias current, bias-independent, decay of tens of ps, polarity fixed by the contact asymmetry) are those of a photothermoelectric current; the paper labels the same component "PTE" in Fig. 3e and Fig. 4c. The mechanism named is also internally ambiguous: "non-thermalized carrier distribution" (p. 6) with "electron temperature gradient" (∇Te) describes a thermalized hot electron gas, which is PTE (Seebeck) physics, not super-diffusion of non-thermalized carriers. A rough check: the signal falls over ≈1.5 µm (Fig. 2d) in ≈45 ps; a diffusion coefficient D ≈ L²/τ = (1.5e-4 cm)²/4.5e-11 s ≈ 500 cm²/s, versus a cold carrier D = μkT/e = 50 × 0.0259 ≈ 1.3 cm²/s at 50 cm²/Vs, a ratio of ≈400, not the "order of magnitude" of the text (speculative: this treats the decay as a transport time, which the paper does not establish). The signal from Au excitation (Fig. 2d) is not accounted for by this mechanism. Pump fluence is not stated; my estimate from the Methods (1 mW, 80 MHz, spot ≈0.7–1.7 µm diameter) is ≈0.2–2 mJ/cm² per pulse, i.e. of order 1e14–1e15 absorbed photons/cm² in the flake: a regime of strong carrier–carrier and exciton–exciton interaction and heating, and no power dependence is shown.

**Literature.** The super-diffusion support [14] could not be found (C-007), and the other support [21] is misattributed (C-004), so the cited basis is unverified. PTE contributions in MoS2 [9], [10] are cited in the paper itself.

**Alternatives.** (i) Ordinary PTE: heating at the contact, Seebeck mismatch, decay set by electron–lattice and interface thermal relaxation; (ii) circuit/line response (A-01); (iii) metal heating (Fig. 2d). The paper excludes none by a measurement; (i) is the paper's own label for the fast component.

**Standard practice.** To claim super-diffusion one would show transport vs time and distance (e.g. a delay of arrival with spot-contact distance, or scanning ultrafast microscopy), a power dependence, and a gate/doping dependence (Vgate was fixed at 0, Fig. 1 caption). P-4, P-5, P-8, P-9.

**Strongest reading.** At zero bias, the contact edge of MoS2/Au gives a bias-independent fast photocurrent with a decay of tens of ps, consistent with a photothermoelectric (temperature-gradient-driven) origin. That the carriers move by super-diffusion is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-04, C-02
- **Basis:** paper: Fig. 2c,d; Fig. 3e; Fig. 4c; p. 6; C-004
- **Would settle it:** photocurrent arrival delay vs distance and the fluence dependence, with a metal-only illumination control.
- **Summary:** Evidence fits a thermally driven (PTE) zero-bias current; super-diffusion of non-thermal carriers is neither measured nor distinguished.

### D-02: Drift-limited transport ruled out

**Claim (verbatim).** "ruling out conventional drift-limited transport" (Abstract; p. 6)

**Internal evidence.** Bias independence of the fast part (C-04) and the lack of a transit-time dependence (C-02) argue against a drift current driven by an externally applied field. They do not rule out drift driven by a built-in field at zero bias, because the lack of a built-in field rests on A-02 (Unsupported). The drift term is not in a quantitative comparison with the observed amplitude either. The slow component with drift character exists (C-05) and is separated.

**Literature.** [16] describes contacts; [C-003] reports pinning of deposited contacts.

**Alternatives.** Built-in-field drift at the barrier of a nominally Ohmic contact.

**Standard practice.** I–V showing a barrier, or a bias dependence of the zero-bias current for a Schottky reference, P-19.

**Strongest reading.** Externally biased drift is excluded for the fast component in one device (±1 V); built-in-field drift is not excluded.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-02, C-04
- **Basis:** paper: Fig. 3e; p. 4; C-003
- **Would settle it:** I–V curves and a barrier estimate for the measured devices.
- **Summary:** Bias-driven drift is excluded for one device; built-in-field drift is not.

### D-03: Dhot ≫ Dcold

**Claim (verbatim).** "these hot carriers possess a diffusion coefficient order of magnitude higher than that of cold band-edge carriers (Dhot ≫ Dcold)" (p. 6)

**Internal evidence.** No measurement or estimate in the paper. **Literature.** [14] was searched in Crossref and with a web search and not found as printed (Nat. Nanotechnol. 16, 631–636 (2021)); [21] as printed was not found, and the Nat. Phys. 16, 171–176 (2020) paper with these pages is about perovskites [C-004]. Both are therefore unverified, and neither supports a statement about 2D TMDCs on the evidence I could reach. "Order of magnitude" (×10) and "≫" are in any case different statements.

**Alternatives.** Not an interpretation.

**Strongest reading.** Nothing shown supports it for these devices.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: p. 6 (no measurement); C-004
- **Would settle it:** a correctly cited source reporting D_hot in MoS2 (or a measurement in these devices).
- **Summary:** No data; one cited source not found, the other misattributed to a perovskite paper.

### D-04: Multi-GHz at zero bias circumvents drift limits

**Check.** A zero-bias fast signal does avoid a bias-driven transit limit, which is the established advantage of PTE or built-in-field detectors; "completely circumvents" overstates, because no efficiency, responsivity or bandwidth of a calibrated device is given (peak ≈160–235 pA at 1 mW pump, Fig. 2c,3, gives an average-current responsivity of order 2e-7 A/W). The bandwidth is not shown to be intrinsic (A-01, B-02).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-02
- **Summary:** Fast zero-bias response is shown; "completely" and the bandwidth are overstated.

## Group D summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
