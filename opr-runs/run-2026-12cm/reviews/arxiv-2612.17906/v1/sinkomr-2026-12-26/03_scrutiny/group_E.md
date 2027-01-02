# Phase 3: Group E

### E-01: TiOxNy reported n-type semiconductor

**Check.** Li et al. use TiOxNy as an electron-selective contact, with resistivity 9×10⁻⁴ Ω·cm [C-007], a metal-like value; Ali et al.'s abstract concerns phases and optical constants [C-008]. Conduction in TiOxNy depends strongly on O/N ratio, so "reported" n-type behaviour does not imply a material that freezes out.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-007; C-008
- **Would settle it:** Cite transport data against temperature for the relevant composition.
- **Summary:** n-type behaviour is reported; semiconducting freeze-out is composition dependent.

### E-02: Sheet resistance of oxidized TiN reaches 10^11 Ω/sq when cold

**Claim (verbatim).** "oxidized TiN electrodes exhibited a dramatic increase in sheet resistance under cryogenic conditions, reaching the hundred giga ohm (1011 Ω/sq) range" (Sec. 3.4, p. 13; Fig. 4)

**Internal evidence.** Fig. 4 gives single points: oxidized TiN ≈11 Ω/sq at room temperature and ≈9×10¹⁰ cold. No R–L data, fit, contact resistance, cold temperature or error bar is shown. Two features need explanation. (1) Oxidized TiN is about four times more conductive at room temperature than as-deposited TiN (≈46 Ω/sq), although oxidation removes metal (annealing may lower resistivity; no annealed, unoxidized control exists). (2) A lateral measurement on a film with a metallic remnant is shunted by it; reaching 10¹¹ Ω/sq requires that no continuous metallic path survive in 20 nm, while 11 Ω/sq at room temperature over 20 nm is 2×10⁻⁵ Ω·cm, a good metal. The text adds mA to pA currents at unstated voltage.

**Literature.** A metal-to-insulator change of this size in a film with metallic room-temperature resistivity is not addressed by any cited work.

**Alternatives.** Loss of probe or pad contact on cooling (Al on an oxidized surface), an insulating surface oxide under the pads (which would be contact, not sheet, resistance), or film damage. None is excluded (P-8, P-27).

**Standard practice.** Raw I–V at each spacing, R–L fits at both temperatures, and thickness of the oxidized film (P-10, P-27, P-28).

**Strongest reading.** Some two-terminal current through the oxidized sample fell by many orders on cooling; that it is the sheet resistance of an oxidized layer is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Sec. 3.4
- **Would settle it:** R–L data and fits at several temperatures between 298 and 98 K, with four-point and contact checks.
- **Summary:** Single points with no raw data that are hard to reconcile with each other.

### E-03: Carrier freeze-out in the oxidized layer

**Claim (verbatim).** "This oxidized TiN layer exhibits carrier freeze out at low temperatures" (Abstract; Sec. 3.4)

**Internal evidence.** Rests on the two-temperature point in Fig. 4 (E-02). No temperature series shows activated behaviour, and no Hall or capacitance data give a carrier density. The model assumes a nondegenerate semiconductor, but the room-temperature value it is fitted to (2×10⁻⁵ Ω·cm if 20 nm conducts) is 6 to 9 orders below what that model gives at E_c−E_f = 0.294 eV (n = N_c·exp(−11.4) with N_c = 2.5×10¹⁹–10²¹ cm⁻³ and μ = 1–10 cm²/Vs gives ρ ≈ 60–2×10⁴ Ω·cm). Even a film only 1 nm thick (ρ ≈ 10⁻⁶ Ω·cm) makes the gap larger.

**Literature.** Reported TiOxNy ranges to metal-like resistivity [C-007]; nothing opened shows freeze-out in an oxynitride of this origin.

**Alternatives.** Contact failure, percolation loss in a damaged film, or an insulating oxide with a barrier at the pads.

**Standard practice.** Freeze-out is normally shown by ln(n) or ln(ρ) against 1/T over a range (P-12).

**Strongest reading.** The oxidized sample became much more resistive on cooling; the cause is open.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Sec. 3.4 model; C-007
- **Would settle it:** Resistivity and Hall or C–V carrier density against temperature on a film of measured thickness and composition.
- **Summary:** Freeze-out is inferred from two points that contradict the semiconductor model used.

### E-04: Pristine films and Pt stay conductive

**Check.** Fig. 4 shows the other three films within about 0.25 decade between temperatures, so they stay conductive. Two readings deserve checking: Pt rises on cooling, the opposite of usual metal behaviour, and as-deposited Pt at ≈0.4 Ω/sq is, from recalled bulk values (not verified here), lower than a 30 nm film should reach. No uncertainties (P-3, P-15).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Would settle it:** Four-point values with uncertainties and film thicknesses.
- **Summary:** They remain conductive, but the Pt numbers look unreliable.

### E-05: E_c − E_f ≈ 0.294 eV

**Claim (verbatim).** "By substituting the experimentally obtained resistance ratio (R2 /R1 = 8.2 × 109) into the above relation, we estimate Ec − Ef ≈ 0.294 eV" (Sec. 3.4, p. 13)

**Internal evidence.** Recomputed: R = ρ ∝ T^(1/2)·exp(ΔE/kT) from n ∝ kT·exp(−ΔE/kT) and μ ∝ T^(−3/2). With R2/R1 = 8.2×10⁹, T = 98 and 298 K, ΔE = [ln(8.2×10⁹) − 0.5·ln(98/298)]·k/(1/98 − 1/298) = 23.38 × 8.617×10⁻⁵/6.85×10⁻³ = 0.294 eV. The arithmetic is right. Two points fix one parameter and cannot test the model; any large ratio returns some energy.

**Literature.** [52] was not read beyond its record. The 0.7 eV vacancy level of rutile TiO2 [C-006] is for a different material.

**Alternatives.** If E_f sat midway between donor level and band edge (uncompensated freeze-out) the donor depth would be about 0.6 eV; a non-activated mechanism is also possible.

**Standard practice.** Temperature series and uncertainty (P-4).

**Strongest reading.** An activation-energy-like number computed from two points under assumed conditions.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Sec. 3.4; C-006
- **Would settle it:** Arrhenius plot over at least five temperatures.
- **Summary:** Correct arithmetic on a two-point, untested model.

### E-06: Nitridation statement cited to [53]

**Check.** Lee, Clark and Robertson calculate vacancy and interstitial defects in rutile TiO2 and find a state 0.7 eV below the conduction band [C-006]; the full text, read as arXiv:1207.2579, has no treatment of nitridation. The source supports the 0.7 eV level in TiO2 only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-006
- **Would settle it:** Cite a calculation or measurement on Ti(O,N).
- **Summary:** The source supports the TiO2 level, not the nitridation statement.

## Group E summary

- Verdicts: 0 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02, E-03
- Registry changes made in this phase: none
