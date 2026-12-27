# Group C: Origin of the asymmetry

### C-01: The asymmetry originates from Hy

**Claim (verbatim).** "Combined symmetry analysis and macrospin simulations reveal that the asymmetry originates from the transverse effective field Hy" (Discussion, p. 14; the Abstract has a variant: "Combined experiments and macrospin simulations reveal that the asymmetric switching originates from an in-plane effective field Hy")

**Internal evidence.** Three legs. (1) Symmetry (p. 6, Fig. 2d): checked in C-02; a y-directed in-plane field is one term that removes the equivalence of the two current polarities. (2) Experiment: the sign pattern of Fig. 2(e) follows the sign of the y-component of the Fe magnetization (B-04), and an external y-field of 10 to 15 Oe cancels the offset (Fig. S6; read: loop centre +12 mA at 0 Oe, +6 at +10 Oe, −5 at +15 Oe, ±3 mA; the loop height collapses from about 36 to 3 mΩ for negative fields). The slope is about 1.1 mA/Oe, or about 4% of the mean threshold (about 29 mA) per Oe. (3) The macrospin model (Figs. 3, 4): with Hy = 0 the loops are symmetric (Fig. 4e), with Hy = 500 Oe they are shifted. But the model uses Hx = Hy = 500 Oe (p. 8), 50 times the measured Hy ≈ 10 Oe (C-06), and current densities of 1.2 to 3.5×10^8 A/cm² against 3.1 to 4.1×10^6 A/cm² measured (a factor 35 to 85). At λ = 0.3 the modelled centre shift is (3.45 − 1.75)/2 = 0.85 (10^8 A/cm²), 33% of the mean (2.6), for 500 Oe: 0.065% per Oe. The measured 4% per Oe is about 60 times larger. This compares an average slope of the model over 0 to 500 Oe, which assumes the offset is linear in Hy (the model was not run at 10 Oe), and it depends on λ: the same calculation gives about 40 times at λ = 0 and over 300 times at λ = 0.4. The model's asymmetry also depends strongly on λ: it falls to 0.05 at λ = 0.5 and is zero within the reading error from λ = 0.7 (Fig. 4f), and λ is not measured for this stack (P-27). So the model does not show that a field of 10 Oe produces the observed asymmetry; the experimental compensation does.

**Literature.** [44] is cited for the symmetry argument (standard; record matches). The standard macrospin threshold scales roughly linearly with the anisotropy field and with an in-plane field applied along the current (Lee et al., C-006, abstract; the abstract does not treat a field transverse to the current), so by analogy a 10 Oe field against 4 kOe would give a small effect; the model of the paper itself (above) is the direct evidence for a transverse field. The measured sensitivity is far larger; [39] (C-001) says macrospin and domain-wall depinning analyses of PMA switching can misjudge the SOT efficiency by up to thousands of times, which is not a statement about this device. The paper does not discuss this.

**Alternatives.** The FL torque is independent of the Fe state and cannot make a state-dependent bias. An Fe-state-dependent out-of-plane field would change the bias direction with polarity; the observed bias depends on the y-component only (B-04), which fits a y-field. A DMI-type field as in [39] is not excluded (C-08).

**Standard practice.** A model compared with a measured asymmetry should use measured Hk, Ms, fields and current scale (P-26).

**Strongest reading.** An effective in-plane field along y, of order 10 to 15 Oe, set by the Fe magnetization, controls the sign and size of the threshold asymmetry; the macrospin simulations are qualitative and do not reproduce its magnitude.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 8 (Hy ≈ 10 Oe); p. 8-9 (500 Oe); Fig. 4; Fig. S6
- **Would settle it:** a simulation with the measured Hy and an independently measured λ and Hk, or a domain-wall model.
- **Summary:** experiments show a ~10 Oe y-field controls the offset; the macrospin used 500 Oe and 10^8 A/cm² and cannot show it.

### C-02: Symmetry argument

**Check.** Take the mirror plane yz (normal x), x → −x. The current along x is a polar vector and reverses. Axial vectors keep their component along the normal and reverse the components in the plane: m_z reverses, H_y reverses, H_x is unchanged. So with H_x alone, (I, m) maps to (−I, −m) and the switching by positive and negative current is equivalent (the picture of Fig. 2d); with H_y ≠ 0 the map sends H_y to −H_y and is no longer a symmetry, so the two polarities may differ. Likewise H_x breaks Mxz (normal y), which is the condition for deterministic switching [44]. The text of p. 6 agrees. The argument gives the necessary symmetry condition, not the size of the effect.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** the mirror-symmetry argument is correct as derived (axial Hy reverses under Myz; I and m reverse).

### C-03: Hx sets polarity, Hy sets bias

**Claim (verbatim).** "These systematic correlations demonstrate that the in-plane field Hx induced by Fe magnetization determines the switching polarity, while the magnetization induced Hy controls the bias direction of the asymmetric switching curves." (p. 7-8)

**Internal evidence.** The sign table of B-04: polarity follows the sign of Mx (x = [1-10]) and bias follows the sign of My, over the four combinations. This agrees with the simulated loops of Fig. 4(a)-(d), where the preset field direction (±500, ±500) gives the same four patterns (II, III, I, IV). Both components come from one Fe direction at 45° to the current, so |Hx| = |Hy| by geometry, and the four states vary the two signs independently. S4(b),(d): with the field along y, switching disappears (Hx negligible), as expected.

**Literature.** None specific.

**Alternatives.** Another Fe-state-dependent mechanism with the same symmetry (an x-odd term for polarity, a y-odd term for bias) would give the same table. The word "demonstrate" is stronger than the data, which show the symmetry class.

**Standard practice.** The sign rule is the expected test (P-13).

**Strongest reading.** The polarity follows Mx and the bias follows My of the Fe layer, as an x-field and a y-field would give.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the four-state sign table follows Mx for polarity and My for bias, which is the signature of Hx and Hy.

### C-04: Field-free switching from the Fe/MCA coupling field

**Claim (verbatim).** "The switching polarity is consistent with the corresponding initial magnetization direction, confirming that the field-free switching originates from the coupling field between Fe and MCA." (p. 7)

**Internal evidence.** The dependence of polarity on the Fe preset is shown (Fig. 2e). The inference to "the coupling field" assumes the mechanism is an effective field produced by Fe at MCA. Fe and MCA are in direct contact, so exchange coupling is plausible. Nothing separates it from another Fe-state-dependent mechanism: spin currents with a z polarization generated in or at the in-plane ferromagnet (the paper itself lists σz-polarized spin currents as a field-free route, [33], p. 3) or dipolar fields at the bar edges. No measurement of the coupling (an exchange-bias-like shift of a minor loop of MCA, for instance) is given.

**Literature.** None specific.

**Alternatives.** As above; none tested.

**Standard practice.** Naming a coupling mechanism calls for a measurement of the coupling (P-8, P-13).

**Strongest reading.** The Fe magnetization state sets the switching polarity at zero field, as a field-like coupling from Fe to MCA would.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(e); p. 3 ([33])
- **Would settle it:** a measurement of the Fe-to-MCA coupling, or a stack with a spacer between Fe and MCA.
- **Summary:** Fe state controls polarity (shown); "the coupling field" is named without a measurement or exclusion of other Fe-dependent mechanisms.

### C-05: Joule heating

**Check.** Fig. S5: Rxx rises symmetrically from about 443 Ω at 0 mA to about 496 Ω at ±40 mA (±2 Ω), a rise of 12%. So heating is substantial and the same for the two polarities, as the paper states. A symmetric temperature rise cannot by itself make the thresholds for the two polarities differ, and the pulses are separated by a 5 s delay, which leaves little carry-over from one pulse to the next. The reasoning is sound for the polarity asymmetry. It does not test thermal effects on the switching itself. The step "ruling out" rests on this argument and not on a direct test (for example the same loops at another bath temperature).

**Literature.** Thermoelectric voltages are a known confound for second-harmonic readouts (C-008, abstract); the readout here is taken after the pulse, so they do not enter.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** symmetric heating (+12% resistance) cannot give polarity-dependent thresholds; a direct temperature test is absent.

### C-06: Hy of about 10 Oe

**Claim (verbatim).** "we estimated the effective field Hy to be approximately 10 Oe" (p. 8)

**Internal evidence.** S6 states that the offset "disappeared at +10 Oe" and "reappeared with the opposite sign" at +15 Oe. In Fig. S6(b), read at 500 dpi (±3 mA), the loop at +10 Oe is still clearly asymmetric (transitions at about −15 and +28 mA, centre +6 mA) and the centre crosses zero between +10 and +15 Oe (−5 mA at +15 Oe), so the cancelling field is about 12 to 14 Oe by linear interpolation. At negative fields the loop height falls from about 36 mΩ (≥ 0 Oe) to 11, 8 and 3 mΩ at −5, −10, −15 Oe: the loops do not simply shift but vanish within the ±40 mA window. No uncertainty is stated, the field step is 5 Oe, and the Fe state used is not stated. The estimate of order 10 Oe holds; the figure of 10 Oe and the description of "disappearance" do not match the data to better than about ±5 Oe.

**Literature.** None.

**Alternatives.** None needed for a field-compensation estimate.

**Standard practice.** An uncertainty from the scatter of the loop centre across repeated loops (P-3, P-21); a stated Fe preset (P-16).

**Strongest reading.** The effective y-field of the preset Fe is about 10 to 15 Oe (±5 Oe) in the Fe state used.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S6(b); p. 8
- **Would settle it:** the loop centres with their scatter versus field, and the Fe state, for all four presets.
- **Summary:** Hy is of order 10 to 15 Oe; the loop at +10 Oe is not symmetric and no uncertainty is given.

### C-07: Large fields along x

**Claim (verbatim).** "This behavior confirms that the switching asymmetry is governed by the effective field Hy." (S4, p. 22)

**Internal evidence.** The sentence follows the report that at ±400 Oe "the switching asymmetry is almost suppressed". Fig. S4(a),(c) shows more: at ±400 Oe along 0° or 180° the loops are flat, so the switching itself is gone, not only its asymmetry. At +200 Oe (a) shows a loop with transitions near −35 and +20 mA. The loss of switching cannot tell a loss of asymmetry from a loss of the switching mechanism. With an Hx of 400 Oe, the macrospin model (Hx = 500 Oe, Fig. 4e) predicts full switching. The data therefore also disagree with the model the paper uses. The statement is offered as support and is not needed for C-01.

**Literature.** None.

**Alternatives.** The 400 Oe field also turns the MCA magnetization away from z and changes the Fe state; nothing separates the effects.

**Standard practice.** A test of Hy as the cause would vary Hy alone (as S6 does).

**Strongest reading.** At 400 Oe along the current the switching disappears; the figure says nothing more about Hy.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S4(a),(c); S4 text
- **Would settle it:** loops at intermediate fields (200 to 400 Oe) with the Fe angle measured.
- **Summary:** switching vanishes entirely at ±400 Oe along x; this does not isolate the asymmetry or Hy.

### C-08: DMI-type mechanisms

**Claim (verbatim).** "our results do not indicate signatures of DMI driven chiral spin textures, and the observed behavior is consistently explained by an effective transverse in-plane field" (p. 14)

**Internal evidence.** No measurement of DMI, no domain imaging and no test is offered. "Consistently explained" rests on the arguments for C-01, which are consistent with an effective y-field but do not exclude other fields of the same symmetry.

**Literature.** [39] (full text, C-001) reports that a long-range intralayer DMI effect gives an out-of-plane effective field and asymmetric switching in HM/FM bilayers with an applied in-plane field, and programmable logic from it; its logic is the same as here. [39] is cited by the paper only for logic (p. 3). The paper does not say why its stack differs.

**Alternatives.** DMI-based fields and domain-wall depinning; see C-01.

**Standard practice.** Excluding a named mechanism needs a measurement of it (P-8, P-13).

**Strongest reading.** The paper's data are described by an effective y-field; no test of DMI is made.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 14 (no data); C-001
- **Would settle it:** a measurement of the DMI field (field-driven domain-wall depinning or Brillouin light scattering) on the Fe/MCA/Pt stack.
- **Summary:** the DMI alternative is dismissed in one sentence with no measurement; a close precedent [39] reports similar behaviour from it.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01 (for F-05), C-02, C-06 (for D-01)
- Registry changes made in this phase: none
