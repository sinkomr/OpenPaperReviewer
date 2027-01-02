# Group D: Anomalous Hall effect and interfacial moment

### D-01: Hysteretic AHE with full remanence

**Claim (verbatim).** "Remarkably, despite being symmetry-forbidden in altermagnets with perpendicular magnetic anisotropy, a large spontaneous AHE is observed at both 10 K and 170 K, with remanence of approximately 100% (Fig. 2f)" (p.5, Fig. 2f)

**Internal evidence.** Read from Fig. 2f: remanence ±1.54 Ω at 10 K against ±1.80 Ω at 1.5 T; the high-field slope extrapolated to zero field is about ±1.5 Ω, so remanence is close to 100% after removing the linear term. At 170 K ±1.24 Ω against ±1.30 Ω. The bulk-forbidden statement refers to CrSb; the bilayer symmetry allows the effect (B-01). "Large" is taken as stated.

**Literature.** None needed for the observation.

**Alternatives.** The observation itself is not at issue; its origin is (B-05, D-05).

**Standard practice.** Device count is not stated (P-9), which is a note, not a reason to lower the verdict. (P-8, P-9)

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2f
- **Summary:** Fig. 2f shows square hysteresis; remanence is near complete once the linear high-field slope is removed.

### D-02: Controls exclude defects and doping

**Claim (verbatim).** "No AHE is observed in the control samples of CrSb and PtTe2/Cr (Fig. S17), ruling out defects or doping under the growth conditions as the origin of the observed effect43" (p.5)

**Internal evidence.** Even if both controls are null as stated, they do not contain a PtTe2/CrSb junction, so they cannot exclude intermixed phases specific to it. "Ruling out" goes further than these two samples can. Severity reflects that B-05 leans on this.

**Literature.** Ref. [43] (preprint, opened) is about Mn-doped CrSb, where doping changes symmetry and produces AHE [C-019]; it does not test this case.

**Alternatives.** Te diffusion into CrSb or a (Cr,Pt)-Te-Sb interlayer.

**Standard practice.** Elemental depth profiling of the measured bilayer. (P-3, P-4)

**Strongest reading.** Plain CrSb and PtTe2/Cr are reported without AHE.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: p.5; C-019
- **Would settle it:** Fig. S17 plus EELS/EDS of the interface.
- **Summary:** The controls are unseen, and neither reproduces the Te–Cr–Sb interface where an interfacial phase could form.

### D-03: Hysteresis up to 230 K

**Check.** Consistent with the 13 mT coercivity at 220 K in Fig. 4e, but the value of TC rests on Fig. S18.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 4e
- **Would settle it:** Fig. S18.
- **Summary:** Fig. S18 was not available; Fig. 4e shows switching and coercivity up to 220 K.

### D-04: AHC 73 S/cm

**Claim (verbatim).** "A large AHC of around 73 S cm-1 is estimated at 10 K" (p.5)

**Internal evidence.** Order check: ρ_xy = R_xy t = 1.54 Ω × 13e−7 cm = 2.0e−6 Ω cm (both layers). σ_xy ≈ ρ_xy/ρ_xx^2 = 73 S/cm needs ρ_xx ≈ 1.7e−4 Ω cm, i.e. R_xx ≈ 450 Ω for 21 µm × 6 µm (assumed orientation). That is below the 515–525 Ω at 300–390 K, as a metal requires, so the value is plausible but cannot be reproduced. No uncertainty.

**Literature.** None.

**Alternatives.** Current shunting between layers changes the intrinsic value.

**Standard practice.** State ρ_xx, thickness and formula. (P-2, P-8)

**Strongest reading.** AHC of order 10^2 S/cm.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: pp.5, 12
- **Would settle it:** ρ_xx(10 K) from Fig. S13 and the formula used.
- **Summary:** ρxx at 10 K, the formula and the thickness are not in the main text.

### D-05: Origin of the measured AHE

**Claim (verbatim).** "A large AHC of around 73 S cm-1 is estimated at 10 K, attributed to the breaking of PT and {C6zT |00 1/2} symmetries in CrSb and the orbital gap opening at the heterointerface" (p.5)

**Internal evidence.** The calculation shows the mechanism can exist, not that it dominates. The measured AHE vanishes at a temperature the paper calls a Curie temperature (230 K), 120 K below the quoted T_N, as an interfacial ferromagnet would.

**Literature.** No outside source resolves it.

**Alternatives.** Ordinary AHE of a proximity-induced or intermixed ferromagnetic layer; topological-Hall or two-channel contributions.

**Standard practice.** Scaling of σ_xy against σ_xx, thickness dependence of areal Hall signal, comparison with magnetization. (P-4, P-6, P-10)

**Strongest reading.** Symmetry permits, and DFT predicts, an AHE of the observed order.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.5; Fig. 4e
- **Would settle it:** Correlate sign and size of R_xy with a direct probe of L and of the interfacial moment.
- **Summary:** The attribution rests on symmetry and DFT of an ideal interface; competing origins are not tested by measurement.

### D-06: Interfacial moment is not the origin

**Claim (verbatim).** "We emphasize that, although the interfacial moment is important for the observation of AHE, it does not constitute its origin. This is further corroborated by the extremely weak AHC in the PtTe2/Cr2O3 sample (Fig. S6), despite the presence of interfacial moments44,45" (pp.5–6)

**Internal evidence.** Cr2O3 is an insulator with a different surface chemistry, no Sb, sputtered at 400 °C, and no current in the magnet; the size of an induced moment there need not match. A weak AHE in it does not show the moment here is not the source. Fig. S6 is unavailable, and the paper does not say whether it is measured or computed.

**Literature.** [44] (abstract) concerns Cr2O3 surfaces with in-plane easy axis [C-021]; [45] not opened.

**Alternatives.** The induced moment in CrSb bilayers is simply larger.

**Standard practice.** A control with the same interface chemistry and equal induced moment but no altermagnetism. (P-3, P-4)

**Strongest reading.** PtTe2/Cr2O3 is reported to give a much weaker Hall signal.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp.5–6, 11
- **Would settle it:** A same-chemistry control with quantified interfacial moment.
- **Summary:** A different insulating antiferromagnet does not control for the moment or current path at the CrSb interface.

### D-07: Interfacial loop matches AHE coercivity

**Claim (verbatim).** "The red line indicates the interfacial magnetization mi at the PtTe2/CrSb interface, exhibiting a consistent coercivity field with the AHE loop" (p.6, Fig. 2g)

**Internal evidence.** M_t in Fig. 2g has a second step near 0.5 T matching the AHE coercivity (0.55 T). The red m_i is M_t minus a soft component, but how that component was chosen is not stated, and nothing assigns m_i to the PtTe2/CrSb interface rather than anywhere else in the film.

**Literature.** None.

**Alternatives.** A second magnetic phase elsewhere would give the same step.

**Standard practice.** State the subtraction; show raw data and substrate correction (P-5). (P-5, P-8)

**Strongest reading.** The film has a hard magnetic component whose switching field matches the AHE.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f,g
- **Would settle it:** The subtraction procedure and depth- or element-resolved out-of-plane magnetometry.
- **Summary:** The two-step loop is real; the split into interfacial and defect parts is an undescribed subtraction.

### D-08: Moment–Néel coupling

**Check.** No quantity that depends on L is measured, so a coercivity match between m_i and R_xy cannot show spin–Néel coupling. Any Hall signal produced by m_i would match it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2f,g
- **Would settle it:** Simultaneous probe of L and m_i.
- **Summary:** Matching coercivities show the moment and the Hall signal switch together, not that either is tied to L.

### D-09: TC and TN thickness trends

**Check.** Not visible. Two quantities that both fall with thinning need not be coupled.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p.6
- **Would settle it:** Figs. S15, S20, S21.
- **Summary:** The evidence is only in Figs. S15, S20 and S21, and T_N rests on the SMR proxy.

## Group D summary

- Verdicts: 1 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 4 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
