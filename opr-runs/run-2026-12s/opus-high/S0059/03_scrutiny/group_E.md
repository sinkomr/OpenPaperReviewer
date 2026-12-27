# Group E: Significance

### E-01: Reproducible and stable orbital-current generation at ambient conditions

**Claim (verbatim).** "Unlike previously studied CoO/Cu bilayers that rely on uncontrolled natural oxidation, our trilayer geometry enables reproducible and stable orbital-current generation at ambient conditions." (Abstract)

**Internal evidence.** No data on reproducibility (one device per thickness, no repeat growth; P-17) or stability (no measurement over time or after air exposure; P-12). All transport is at 200 K; nothing is measured at room temperature. "Ambient conditions" is undefined: if it means room temperature, the Néel-vector OMR requires CoO to be ordered, and nothing here shows the 5 nm CoO is ordered at ≈ 295 K; if it means storage in air, stability is not measured. The capped geometry does remove deliberate air oxidation as a variable, which is a reasonable design argument.

**Literature.** Ding et al. 2025 [C-011]: "The Néel temperature of CoO reduces from TN=293 K in the bulk to below 200 K in 2-nm-thick CoO", so a 5 nm film is expected at or below bulk TN, near room temperature. Ref. [21] [C-008] reports the CoO/Cu* OMR falling from 0.28 % (150 K) to 0.15 % at 275 K.

**Alternatives.** Not applicable.

**Standard practice.** Several devices or growths per thickness; Rxx and MR versus time in air; a room-temperature measurement if ambient operation is claimed.

**Strongest reading.** The narrower statement established: the capped trilayer gives an OMR-like orbital-current signal (at 200 K) without relying on natural surface oxidation, by design and with no O detected in the Cu (A-07); the trilayer avoids reliance on natural surface oxidation by design; reproducibility, stability and ambient operation are not tested.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Depends on:** A-02, D-07
- **Basis:** paper: SI-1, SI-2 (200 K only, one sample per thickness); C-011
- **Would settle it:** repeat samples per thickness, MR at room temperature, and MR/Rxx after days to weeks in air.
- **Summary:** No reproducibility, ageing or room-temperature data are shown; all measurements are at 200 K on one sample per thickness.

### E-02: Cu–oxide interfaces are efficient OAM sources; mechanism clarified

**Claim (verbatim).** "Our results identify Cu–oxide interfaces as efficient sources of orbital angular momentum and clarify the microscopic mechanism underlying orbital current generation." (Abstract)

**Internal evidence.** No efficiency (orbital Hall angle, OREE length, orbital current per charge current) is extracted. The OMR magnitude reflects both generation and absorption by CoO; Ref. [21] [C-008] itself argues that the large CoO/Cu* OMR "cannot be explained solely by the large orbital currents" and invokes strong orbital coupling in CoO. The mechanism is inferred, not measured (D-07, D-09).

**Literature.** Ding 2025 [C-011] had already attributed a strong OREE to the Cu/CoO interface in capped stacks; the paper cites [36] but not for this.

**Alternatives.** Large OMR from strong absorption in CoO rather than efficient generation (as [21] argues).

**Standard practice.** Quantify the source efficiency independently of the absorber (P-10, P-12).

**Strongest reading.** The narrower statement established: a Pt-capped CoO/Cu stack produces an OMR as large as naturally oxidised CoO/Cu*, so the oxidised Cu surface is not the necessary source; the results are consistent with a CoO/Cu-related orbital source that does not need surface oxidation; efficiency and mechanism are not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** D-08
- **Basis:** paper: Abstract; C-008; C-011
- **Would settle it:** an absorber-independent measurement of the orbital current (e.g. orbital torque on a reference ferromagnet) from the capped CoO/Cu source.
- **Summary:** No efficiency is quantified, the OMR size mixes generation with absorption, and the mechanism is inferred (D-07, D-09).

### E-03: Platform for all-orbitronic devices without relativistic SOC

**Claim (verbatim).** "Consequently, this work establishes a well-defined materials platform for all-orbitronic devices that does not require relativistic spin–orbit coupling or orbital-spin interconversion processes." (Abstract)

**Internal evidence.** Every device studied contains Pt, the archetypal high-SOC metal, and no Pt-free capped device is measured (E-04). The OMR read-out itself does not need orbital-to-spin conversion, which is supported by the CoO/Cu* concept of [21]; but the trilayer platform is not shown to function without Pt, and the source identification it rests on (D-08) is not established. "Well-defined" is in tension with the ≈ 2 nm Cu/Pt intermixing (Fig. S2(b)).

**Literature.** As E-02.

**Alternatives.** Not applicable.

**Standard practice.** Demonstrate the device with a low-SOC cap.

**Defence pass (Phase 7).** The strongest reply from the paper: the giant, sign-inverted Néel-vector MR does not come from Pt, because Pt in direct contact with CoO gives a ≈ 100× smaller MR of opposite sign (Fig. 2(b); Fig. 3 at 0 nm; B-03), and the same OMR exists without any Pt in CoO/Cu* (Ref. [21], [C-008]); the OMR read-out needs no orbital-to-spin conversion. This does not show that the capped device works without Pt, but it establishes a narrower form of the claim.

**Strongest reading.** The narrower statement established: in the Pt-capped CoO/Cu stack the large OMR arises on the Cu side without surface oxidation and is not the spin-orbit (SMR) signal of Pt, which is ≈ 100× smaller; that the platform works without any high-SOC layer is proposed, not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a); paper: SI-1, p. 16 (every device has a 2 nm Pt cap); paper: Fig. S2(b); paper: Fig. 2(b); C-008
- **Would settle it:** the same OMR in CoO/Cu capped with a low-SOC, non-oxidising layer.
- **Summary:** All devices contain Pt and no Pt-free device is shown; the CoO/Pt reference shows the OMR is not Pt's SMR, so only a narrower claim stands.

### E-04: Pt cap replaceable by any inexpensive material

**Check.** Framed as a possibility ("could be substituted"), it is a proposal, but no alternative cap is tested, and the effect of the cap on the signal (Pt contributes current and possibly orbital current, B-02) is not separated. As a statement of a demonstrated route it is unsupported; as an outlook it is reasonable.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 10
- **Would settle it:** measure one non-Pt capped device.
- **Summary:** No alternative cap is tested; the statement is an outlook.

## Group E summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate (E-03 changed in Phase 7)
- Claims that other groups depend on: none
- Registry changes made in this phase: none
