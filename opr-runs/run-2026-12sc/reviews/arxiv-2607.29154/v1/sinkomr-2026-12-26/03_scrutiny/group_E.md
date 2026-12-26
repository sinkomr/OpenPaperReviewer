# Group E: Loss mechanisms

### E-01: Standard beats HR SOI

**Claim (verbatim).** "standard resistivity silicon-on-insulator substrates perform better than high resistivity silicon-on-insulator substrates at cryogenic temperatures." (Abstract)

**Internal evidence.** Fig. 2a and 3a: 3.8e3–4.6e3 against 1.0e3–2.1e3 at 25 mK; 1.0e3 against 0.8e3 at 500 mK.

**Literature.** A change of ranking below 50 K was reported for bulk and trap-rich substrates [C-008]; abstract only.

**Alternatives.** Device or wafer scatter; the 20–40 % spread between the two trap-rich devices is smaller than the factor of 2–4 at low temperature. Standard SOI has a thinner BOX.

**Standard practice.** One device per wafer (P-11).

**Strongest reading.** For these two wafers the claim holds from 25 mK to 500 mK.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A factor of 1.3 to 4 at all powers and temperatures, on one device of each wafer.

### E-02: PSC dominates HR SOI

**Claim (verbatim).** "In the latter case, the presence of a parasitic sheet conduction at the interface between bulk silicon and silicon oxide acts as the dominant loss mechanism." (Abstract)

**Internal evidence.** HR SOI and trap-rich SOI share top-Si and BOX thicknesses; the trap-rich device is about 20 times better (Fig. 2a). Fig. 4c predicts a PSC in HR SOI. The non-TLS behaviour (B-09, B-10) fits a conducting channel.

**Literature.** Shen et al. report that a trap-rich layer removes parasitic conduction on lithium niobate on insulator [C-007] (abstract only).

**Alternatives.** The handles also differ (2000 against 5800 Ω·cm), which at millikelvin temperature should matter little once dopants freeze out; other wafer differences are not excluded.

**Standard practice.** A back-gate test would be a direct check (optional).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Adding a trap layer to an HR handle raises Qi about 20-fold, and the simulation predicts a PSC.

### E-03: Traps suppress the PSC

**Claim (verbatim).** "This parasitic sheet can be suppressed using substrates with intentionally induced traps." (Abstract)

**Internal evidence.** Fig. 2a.

**Literature.** Shen et al. report that a trap-rich polysilicon layer eliminates parasitic conduction on lithium niobate on insulator [C-007] (abstract).

**Alternatives.** See E-02.

**Standard practice.** Adequate for an established effect.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Established technique, and the trap-rich device is about 20 times better than HR SOI.

### E-04: Trap-rich limited by SiO2

**Claim (verbatim).** "In such substrates, losses are ultimately limited by the dielectric losses of the silicon oxide layer." (Abstract; Sec. V.A p15; Conclusion p18)

**Internal evidence.** An EM simulation gives Qi = 23000 for tanδ(SiO2) = 3e-4, implying a BOX participation of 0.145; the paper does not report it. A 2D electrostatic estimate made in verification (CPW 10/2 µm, 75 nm top Si, 200 nm BOX) gives 0.15 and Qi ≈ 22000, which supports the simulated number. Qi still fixes only the product p·tanδ for whatever hosts the loss. The HR bulk control (Qi ≈ 2.5e5) bounds metal-related interface loss at about 10 % of the trap-rich loss. Against a unique assignment: the two nominally similar trap-rich devices differ by 1.2–1.4 times; β = 0.17–0.27; a second channel is visible from 150–200 mK (C-03).

**Literature.** O'Connell et al. give an intrinsic tanδ of thermal SiO2 of 3.1e-4 at T < 100 mK and single-photon drive [C-002], which supports the value. Krupka et al., cited with it, is a float-zone silicon study from 10 to 400 K according to its abstract [C-003].

**Alternatives.** TLS at the top-Si/BOX or BOX/polysilicon interfaces, in the polysilicon layer, or loss in the 10 Ω·cm top Si: none is excluded by a measurement.

**Standard practice.** Vary the BOX participation (gap width, BOX thickness, local undercut) (P-13).

**Strongest reading.** Single-photon loss in trap-rich SOI is quantitatively consistent with a thermal-oxide BOX and is not dominated by the metal interfaces that limit HR bulk. 'Confirms that bulk SiO2 losses is the dominant loss mechanism' goes further than one matched number.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. V.A; C-002; C-003
- **Would settle it:** Qi against CPW gap width or BOX thickness on trap-rich SOI, or with the BOX removed locally.
- **Summary:** The loss is compatible with thermal-SiO2 dielectric loss; no measurement separates the oxide from other TLS hosts.

### E-05: Standard SOI limited by doped Si

**Claim (verbatim).** "Standard resistivity SOI substrates perform better but they are still limited by losses in the doped Si substrate." (Conclusion, p18; Sec. I p3; Table III)

**Internal evidence.** Sec. V.C: 'we tentatively conclude that ... other mechanisms dominate the microwave losses, possibly due to the doping'. The route there is elimination of the PSC (D-05) and the different power and temperature behaviour. The conclusion and introduction drop the qualification. Sec. V.A says instead that the lower Qi of standard and HR SOI 'points towards the existence of a PSC at millikelvin temperature'.

**Literature.** Boron-doped silicon gives bulk TLS loss that scales with concentration [C-001]; with the handle's doping and participation it predicts Qi of about 0.8–1.8e4 (E-06), so it could supply part of the measured loss (1/4000) within the paper's doped-Si reading, but not all of it on this estimate.

**Alternatives.** A weak or strong PSC (D-05); BOX TLS plus a conduction loss (B-07); the thinner BOX; top-Si loss. None is excluded by measurement, and no standard-resistivity bulk reference was measured. Boron-acceptor TLS in the handle would count as doped-Si loss.

**Standard practice.** A 10 Ω·cm bulk Si resonator, or a trap-rich wafer on a standard handle (P-5).

**Strongest reading.** Standard SOI is limited by an unidentified, mostly non-saturating loss; the handle doping is one possible cause.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. V.A, V.C, VI; C-001
- **Would settle it:** Resonators on bulk Si of the same resistivity as the standard handle, with the same process.
- **Summary:** Doped-Si loss is a viable candidate, stated in the discussion as tentative; the conclusion states it as established with no test.

### E-06: Boron mechanism gives much higher Q

**Claim (verbatim).** "typical expected values of Qi associated to this mechanism would be more than one order of magnitude higher." (Sec. V.C, p18)

**Internal evidence.** No estimate is given.

**Literature.** Zhang et al., Fig. 3 (arXiv version) [C-001], re-read in verification: Qi ≈ 1.0e4 (<n> ≈ 0.003) and 1.5e4 (<n> ≈ 0.6) at [B] = 7.4e14 cm⁻³, and 2.6e3 and 3.7e3 at 2.5e15 cm⁻³ (from the plot, about ±30 %). The standard handle, 10 Ω·cm, is about 1.3e15 cm⁻³: interpolated bulk Qi ≈ 5.5e3–8e3, against 4000 measured.

**Alternatives.** The handle holds less of the field than a bulk substrate, and acceptors depleted near the BOX are ionised and do not act as TLS. A 2D electrostatic estimate made in verification puts 73 % of the electric energy in the handle and 42 % deeper than about 1.1 µm below the BOX (maximum depletion), against 92 % in [C-001]. This raises the expected Qi to about 0.8–1.8e4, 2 to 4.5 times the measured value; ten times would need under about 15 % participation. The paper's other argument, that Qi falls with temperature unlike a TLS loss, does not depend on this number and stands (Sec. V.C, p18).

**Standard practice.** Give the estimate (P-6).

**Strongest reading.** Boron acceptors alone would give a somewhat higher Qi (a factor of a few, not ten) and do not explain the temperature dependence; they could contribute part of the loss.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; paper: Table I
- **Would settle it:** The expected Qi computed with the handle's boron concentration and participation.
- **Summary:** The cited study implies Qi about 1.5 to 4.5 times the measured value, not over ten times; the separate temperature argument against a TLS-dominated mechanism still stands.

### E-07: SiO2 harder to saturate

**Claim (verbatim).** "shows that absorption in SiO2 is more difficult to saturate (β ∼ 0.3) compared to interface TLS which dominates in bulk silicon substrates (β ∼ 0.8)." (Sec. V.A, p15)

**Internal evidence.** β = 0.17–0.27 from two fits that disagree (B-02). Sec. III gives field inhomogeneity, non-saturable parts or a large bath as possible causes.

**Literature.** Sec. III states β = 1 for dielectric TLS in a uniform field [31], [34].

**Alternatives.** Mixed channels with different saturation powers lower an effective β.

**Standard practice.** An SiO2-only reference.

**Strongest reading.** Trap-rich loss saturates much more slowly than HR bulk loss.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, V.A
- **Would settle it:** Power sweep on resonators over thermal SiO2 on HR Si.
- **Summary:** It assumes the loss is all SiO2, and Sec. III itself gives other causes of a low β.

### E-08: Factors of 5 and 20

**Claim (verbatim).** "quality factors higher than 20 000 are demonstrated for superconducting resonators on trap-rich SOI substrates, which is 5 and 20 times better than standard and high-resistivity SOI substrates respectively" (Sec. V.A, p15)

**Internal evidence.** At <n> ≈ 1: 22500–26600 (trap-rich), 3940 and 1200.

**Literature.** Not needed.

**Alternatives.** Device scatter of 20–40 % (B-02) is small against these factors.

**Standard practice.** One device per substrate (P-11).

**Strongest reading.** As written, for the single-photon regime.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Low-power ratios are 5.7–6.8 and 19–22.

### E-09: HR SOI below 1e3

**Claim (verbatim).** "We show that high-resistivity SOI substrates present large losses, due to the presence of the PSC layer, limiting internal quality factors to less than 103 ." (Sec. I, p3–4)

**Internal evidence.** Fig. 2a: 950 to 2155; Fig. 3a high power 2000 at 25 mK. The conclusion says 'about 10^3'.

**Literature.** Not needed.

**Alternatives.** 'Single-photon' may be meant; at <n> ≈ 1 Qi is 1200.

**Standard practice.** Quote the regime.

**Strongest reading.** Qi of order 1e3.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a, Sec. VI
- **Would settle it:** Change to 'of order 1e3' or give the regime.
- **Summary:** HR SOI Qi reaches 2.1e3 and exceeds 1e3 above about 0.1 photon; the conclusion says about 1e3.

### E-10: Bell-shape hypothesis

**Claim (verbatim).** "Carriers trapped to shallow defects could then be liberated by a temperature increase or microwave signal and contribute significantly (compared to the very low intrinsic dopant density) to the reduction of the spatial extension of the conductive PSC layer" (Sec. V.C, p18)

**Internal evidence.** None beyond the bell shapes it is meant to explain; it rests on D-06.

**Literature.** [25] not opened.

**Alternatives.** Release of carriers would ordinarily add conducting charge; why it lowers loss needs the sheet-resistance side of the loss curve, which is not computed.

**Standard practice.** Estimate or bias test.

**Strongest reading.** A possibility to be tested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. V.C
- **Would settle it:** An impedance model giving the sign of dQi/dn_s at the inferred sheet resistance.
- **Summary:** Offered as a hypothesis with no estimate or test.

### E-11: Room-temperature column of Table III

**Claim (verbatim).** "In Table III, we summarize the discussion by indicating the dominant loss mechanisms for the studied SOI substrates." (Sec. V.C, p18)

**Internal evidence.** The only 300 K measurements reported are TiN resistivity maps.

**Literature.** PSC and bulk loss at 300 K are discussed in the introduction from [22]–[26].

**Alternatives.** Not applicable.

**Standard practice.** Mark literature entries.

**Strongest reading.** The 25 mK column summarises this work (subject to E-05).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table III, Sec. II
- **Would settle it:** Label the 300 K column as literature or simulation.
- **Summary:** The 300 K entries have no microwave measurement in this work and are not marked as taken from the literature.

## Group E summary

- Verdicts: 4 Supported, 2 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-08
- Registry changes made in this phase: none
