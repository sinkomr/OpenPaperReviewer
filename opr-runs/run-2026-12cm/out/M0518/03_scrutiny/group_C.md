### C-01: larger polarization in the HS

**Check.** Figs. 2a,b and 3a show |P| of about 17-19.5 % in the HS against 6-8 % in 1L at 3 T. The 1L region is the control.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in spectra and in the extracted polarization.

### C-02: subtracted polarization follows CrSBr magnetization

**Claim (verbatim).** "showing a field dependence that closely follows the CrSBr magnetic state" (Fig. 3b caption)

**Internal evidence.** Fig. 3b rises approximately linearly and levels off near ±2 T, like Fig. 2c. It is asymmetric (-13.5 % against +8.7 %), mostly inherited from the 1L trace (-6 against +8.3 %); the asymmetry is not discussed.

**Literature.** Not needed.

**Alternatives.** An offset or intensity-calibration error between the two circular configurations would add asymmetry but no kink at saturation.

**Standard practice.** No uncertainties (P-16).

**Strongest reading.** The difference curve follows the CrSBr saturation behaviour, with an unexplained sign asymmetry.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Shape and saturation field match the CrSBr state.

### C-03: subtraction isolates the charge-transfer contribution

**Claim (verbatim).** "To isolate the contribution from the interlayer charge transfer, we subtract the monolayer WS2 valley polarization from the HS region" (p. 5)

**Internal evidence.** The subtraction assumes that the non-transfer part of P is the same in both regions. Fig. 2d shows it is not: at ±3 T the HS splitting is 1.52 and 1.71 times the 1L one. The paper itself attributes 1L polarization to the Zeeman population imbalance. Scaling 1L polarization by the splitting ratio gives +12.6 % and -10.3 %, against +17 % and -19.5 % measured: the enlarged splitting could account for roughly 40 % of the subtracted signal on average (linear-scaling estimate).

**Literature.** Not needed.

**Alternatives.** Partial thermalization toward the lower-energy valley with the larger proximity splitting; a different exciton lifetime under quenching; different doping of HS and 1L trions. Lifetime shortening could reduce or increase the needed correction.

**Standard practice.** A model of P against splitting and lifetime, or gating HS and 1L to equal doping, is needed (P-9, P-22).

**Strongest reading.** The difference measures how much HS and 1L polarization differ, not the charge-transfer part alone.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2d, 3a; p. 5
- **Would settle it:** Time-resolved valley populations, or P against splitting with transfer switched off (an hBN spacer).
- **Summary:** The subtraction leaves in the effect of the larger HS splitting, lifetime and doping.

### C-04: charge transfer strongly spin selective and governed by alignment

**Claim (verbatim).** "The interlayer charge transfer shows strong spin selectivity and is governed by the relative alignment between the valley-spin polarization of photoexcited carriers in WS2 and the magnetization in CrSBr" (Abstract)

**Internal evidence.** The evidence is that |P| is larger in the HS and follows CrSBr magnetization (Figs. 2a, 3). No charge-transfer rate, population or lifetime is measured. Only co-polarized spectra are shown, so no optically written valley polarization is demonstrated: at 0 T the σ+σ+ and σ−σ− spectra coincide, which symmetry requires whether or not photoexcited carriers keep their valley. Excitation at 540 nm (2.30 eV) is about 0.26 eV above the exciton.

**Literature.** Ref 24 [C-004] attributes a related MoSe2/CrSBr behaviour to spin-dependent charge transfer, so the mechanism is plausible. Degree of circular polarization is normally taken from co- and cross-polarized intensities [C-012].

**Alternatives.** Population relaxation into the lower Zeeman level, enlarged by proximity exchange, predicts the observed sign (the weaker valley at +3 T is the higher in energy). At 4 K, kT = 0.34 meV against splittings of 0.8-1.4 meV, so even partial thermalization produces percent-level P. Lifetime and doping differences also remain. None is excluded; the linear estimate in C-03 leaves an excess, which these could also produce. Fig. 3c argues from a spin-polarized CrSBr conduction band, which would make selectivity plausible, but no spin-resolved bands, transfer rate or selectivity value is given.

**Standard practice.** Co/cross polarization, excitation-helicity dependence at zero and finite field, and time resolution would be expected (P-9, P-21, P-22).

**Strongest reading.** HS PL polarization is enhanced and tracks CrSBr magnetization; spin-dependent transfer is one candidate cause.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: Figs. 2a, 2d, 3a; p. 5-6
- **Would settle it:** Measure valley-resolved lifetimes (or transient populations) in HS and 1L, or compare with an hBN-spaced stack that keeps exchange weak or transfer off.
- **Summary:** Mechanism is inferred from steady-state PL that splitting-driven population imbalance could also produce.

### C-05: sign agrees with expectation

**Check.** The sign follows from the proposed model given the assumed spin convention, but the same sign follows from thermal population of the lower Zeeman level, so it does not discriminate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a, 2d
- **Would settle it:** An observable whose sign differs between the two mechanisms.
- **Summary:** Consistent, but not a test of spin-selective transfer.

### C-06: consistent behaviour across alignments

**Check.** No polarization data for any second device or twist angle are shown, and the supplement was not available.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Would settle it:** Show field-dependent polarization for each twist-angle device.
- **Summary:** Robustness across alignments is asserted without displayed data.

### C-07: spin polarization preserved in transfer

**Claim (verbatim).** "Our results show that spin polarization is preserved during the interlayer charge transfer process" (Discussion, p. 7)

**Internal evidence.** No measurement follows spin after transfer: neither CrSBr carrier spin, emission polarization of CrSBr, nor magnons are probed.

**Literature.** No cited work establishes it for this stack.

**Alternatives.** The HS signal can arise without any spin being preserved in CrSBr (C-04).

**Standard practice.** Spin-resolved detection in the receiving layer, or a pump-probe measurement, would be needed (P-13, P-21).

**Strongest reading.** Nothing beyond the WS2 polarization of C-01 and C-02.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-04
- **Basis:** paper: Fig. 3; p. 7
- **Would settle it:** Time-resolved magneto-optical detection of the transferred spin in CrSBr.
- **Summary:** No measurement tracks spin across the interface.

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-04
- Registry changes made in this phase: none
