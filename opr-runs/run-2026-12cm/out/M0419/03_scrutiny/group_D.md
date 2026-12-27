# Group D: PFM, capacitors and lateral devices

### D-01: PFM loops show switching

**Claim (verbatim).** "The PFM response shows a butterfly-shaped amplitude loop and an approximately 180° phase reversal. In particular, the direction of the hysteresis loop indicated by the arrows in Figure 2a is consistent with ferroelectric polarization switching" (Results p.8; Fig. 2a)

**Internal evidence.** Loops are off-field at ±60 V. The off-field amplitude keeps rising to ≈95–125 pm at the ends of the sweep instead of saturating (Fig. 2a).

**Literature.** Balke et al. find similar off-field loops on ferroelectric PZT and non-ferroelectric HfO2 and state that loops, poled contrast and relaxation cannot separate them [C-002]. SS-PFM loops also arise on soda-lime glass [C-011].

**Alternatives.** Charge injection and electrostatic force, or ion motion, under ±60 V give the same shape. Nothing shown excludes them: no AC-amplitude dependence, on-field comparison, contact-resonance tracking or non-ferroelectric control.

**Standard practice.** P-12: at least one of the above tests.

**Strongest reading.** The film shows a hysteretic electromechanical or electrostatic response. 'Consistent with' switching is true but does not discriminate.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-002; C-011; paper: Fig. 2a
- **Would settle it:** The same protocol on a non-ferroelectric film, AC-amplitude dependence and Kelvin or cKPFM measurements.
- **Summary:** Loops of this kind also occur without ferroelectricity and no control is shown.

### D-02: PFM loop offset is a tip effect

**Claim (verbatim).** "the switching onsets of the two polarities (Figure 2e) are offset by only ~2 V, and in the opposite field direction to the PFM loop, so the PFM offset is attributed to the tip contact rather than to a built-in field in the film" (Results p.8)

**Internal evidence.** Coercive points +17.4 and −7.74 V give a ~4.8 V offset. The comparison is with PUND onsets on a different stack (SiO2 in series), where the film sees about 6% of the voltage.

**Literature.** Tip–surface asymmetry is a common cause of offsets; [28] not opened.

**Alternatives.** Fixed or injected charge, or a real built-in field.

**Standard practice.** Comparing tip materials or top electrodes would test it.

**Strongest reading.** A tip-contact origin is plausible.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.8, Fig. 2
- **Would settle it:** PFM through a top electrode.
- **Summary:** Plausible, but the capacitor comparison does not test it.

### D-03: Out-of-plane ferroelectricity at 5 nm by PFM

**Claim (verbatim).** "These results indicate that out-of-plane ferroelectricity is maintained even at a reduced thickness of 5 nm." (Results p.8; Supp. Fig. 14)

**Internal evidence.** The amplitude loop reaches ≈1.8 nm at ±10 V (Supp. Fig. 14b), 36% of the 5 nm film thickness and ~15 times the value on the 22.7 nm film at ±60 V. The phase image (14c) is speckle inside and outside the written squares, with no visible 180° contrast; the amplitude image (14d) shows faint square edges.

**Literature.** Poled contrast and loops also appear on non-ferroelectric films [C-002].

**Alternatives.** Electrostatics, charge writing or surface damage; a mislabelled amplitude unit would also explain the loop size.

**Standard practice.** Domain images with clear two-level phase contrast and calibrated amplitude (P-12).

**Strongest reading.** Writing with ±10 V leaves a faint trace in the amplitude image.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Supp. Fig. 14; C-002
- **Would settle it:** Calibrated (pm) amplitude, raw phase images with histograms, and time dependence.
- **Summary:** Phase image shows no domain contrast and the loop amplitude is implausible.

### D-04: I–V peaks indicate polarization switching

**Claim (verbatim).** "Pronounced current peaks are observed during the voltage sweep, consistent with ferroelectric polarization switching" (Results p.10; Fig. 2c)

**Internal evidence.** The peak is seen only on the negative branch. Triangle-wave displacement current of the stack is C·dV/dt ≈ 1.46 pF × 3.4×10^5 V/s ≈ 0.5 µA at 5 kHz (±17 V), while the peak is about 17 µA. The loops themselves carry about ±2 µA at zero volts (Fig. 2c; Supp. Fig. 20c), as for about 6 pF, some four times the reference-derived value and unexplained; the peak is still about 8 times that. The reference capacitor was measured only over ±2 V.

**Literature.** Leaky, non-polar dielectrics can give ferroelectric-like hysteresis [C-001].

**Alternatives.** Trap filling, ionic motion or resistive switching in SiO2 or In2Se3 give frequency-dependent current peaks. The paper says so itself (p.10) and defers to PUND (D-05).

**Standard practice.** A bare-SiO2 capacitor swept to the same voltages (P-3).

**Strongest reading.** The stack shows a frequency-dependent non-linear current on the negative branch.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-05
- **Basis:** paper: p.10, Fig. 2c, Supp. Fig. 17
- **Would settle it:** The same sweeps on a bare 29.7 nm SiO2 capacitor.
- **Summary:** Peak current far exceeds the stack's capacitive scale and no matched control exists.

### D-05: PUND isolates the ferroelectric charge

**Claim (verbatim).** "the corresponding non-switching pulses (U and D) show markedly reduced responses, enabling the ferroelectric switching contribution to be isolated" (Results p.10–11; Fig. 2d,e)

**Internal evidence.** Cox = 3.29 pF on a 30 µm radius pad (Supp. Fig. 17), 0.116 µF/cm2. At 12–17 V the oxide can hold at most 1.4–2.0 µC/cm2; SiO2 breaks down near 3–4 µC/cm2. The P − U charge is ≈23 µC/cm2 at 13 V and ≈123 µC/cm2 at 16 V (Fig. 2e); carrying 22–120 µC/cm2 as oxide displacement would need 64–350 MV/cm. The charge must therefore be conducted through the SiO2. The transients agree: several µA flow for the whole pulse (≈8 µA for 0.5 ms is ≈4 nC, against 17.5 pC on the oxide at 12 V). The two branches differ by up to an order of magnitude. Allowance for a larger capacitance does not remove the gap: the zero-volt current of the I–V loops (about ±2 µA at 5 kHz) and the low-frequency rise in Supp. Fig. 17a allow at most about 6 pF on the 40 µm pad (0.48 µC/cm2 per volt, 6–8 µC/cm2 at 13–17 V), still 3.7 times less than the positive-branch value at 13 V and 16 times less at 16 V.

**Literature.** PUND removes repeatable non-switching current; a history-dependent leakage survives it. Non-polar leaky dielectrics can produce such history dependence [C-001]. [29] supplies the protocol and calls the unsubtracted value an upper bound [C-005].

**Alternatives.** State-dependent conduction (traps, resistive switching). Supp. Fig. 18 shows hysteretic leakage at only ±2.5 V, which its caption reads as a polarization-dependent (ferrodiode) effect. That reading assumes the ferroelectricity to be shown, and a difference between two conduction currents is not a switched polarization charge.

**Standard practice.** P-11: switched charge within C·V bounds, symmetric, saturating with amplitude and independent of pulse width.

**Strongest reading.** P and U transients differ, so the stack's conduction depends on its pulse history.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Supp. Fig. 17, Fig. 2d,e, Supp. Fig. 21, p.10
- **Would settle it:** PUND on an insulating stack (or bare-SiO2 control), with pulse-width dependence showing a time-independent charge below the oxide limit.
- **Summary:** The subtracted charge is many times what the series oxide can hold, so it is conduction.

### D-06: Excess charge is screening charge

**Claim (verbatim).** "so most of the PUND charge is attributed to screening carriers rather than to lattice polarization" (Results p.11)

**Internal evidence.** The estimates of ~1.2 and ~7 MV/cm recompute. But carriers that move within the In2Se3 or between it and the bottom electrode do not add charge at the top electrode, and carriers reaching the In2Se3/SiO2 interface from the top must cross the SiO2 by conduction. Interface screening of P ≈ 1.87 µC/cm2 is a few µC/cm2, not 22–40.

**Literature.** None supports screening charge exceeding the polarization it screens.

**Alternatives.** Steady leakage that differs between first and second pulse.

**Standard practice.** Charge balance for the series stack.

**Strongest reading.** Most of the PUND charge is not lattice polarization, which the paper states.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.11, Supp. Fig. 17 (Gauss's law for the series stack)
- **Would settle it:** Separate measurement of SiO2 leakage at the pulse voltages.
- **Summary:** Screening cannot pass tens of µC/cm2 through an insulating oxide.

### D-07: Apparent remanent polarization 11.0 µC/cm2

**Claim (verbatim).** "with an estimated coercive field of 0.9 MV/cm and an apparent remanent polarization of 11.0 μC/cm2" (Abstract p.2; Fig. 3b; Supp. Fig. 20f)

**Internal evidence.** 11 µC/cm2 is half the bilayer P − U value at 13 V (≈22). The same series reads ≈6 (9 V), 4 (10 V), 3 (11 V), 13 (12 V), 22 (13 V) and 6 (14 V): the quoted point is an isolated maximum in a non-monotonic set, from one device, with no uncertainty. The negative branch gives ≈106 at 13 V. The text also calls the positive-branch 2Pr the 'apparent Pr' (p.11), so the factor of two is unclear to a reader. The underlying transients differ by only a few µA on a ~13 µA background (Supp. Fig. 21b). 2Pr = 22 µC/cm2 exceeds the oxide limit ~15 times, and ~3.5 times even if the capacitance were 6 pF (D-05). The text's statement that, for each thickness, "the switched charge increased with the applied voltage" (p.12) does not hold for this positive branch.

**Literature.** See D-05 [C-001].

**Alternatives.** Fluctuating leakage subtraction.

**Standard practice.** A saturated plateau of switched charge against amplitude and time (P-11).

**Strongest reading.** At one pulse amplitude one bilayer device passed 22 µC/cm2 more on the first positive pulse than on the second. The paper's 'apparent' and 'upper bound' wording does not make it a polarization.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-05
- **Basis:** paper: Supp. Figs. 17, 20f, 21b
- **Would settle it:** Several bilayer devices with a saturating PUND charge below the oxide limit.
- **Summary:** Single outlying point of a leakage-dominated difference; cannot be charge held by the stack.

### D-08: Switching persists to the bilayer

**Claim (verbatim).** "Notably, clear ferroelectric switching signals persisted down to the bilayer limit" (Results p.11; abstract; Supp. Figs. 19, 20)

**Internal evidence.** The 1.88 nm device shows a negative-branch current peak (−11.93 V at 500 Hz) and P/N transients. Its positive PUND branch is small and erratic (D-07), and its positive leakage is well above that of the 2.7 nm device. The film drops only ≈1.4% of the applied voltage in the paper's own model.

**Literature.** Leaky dielectrics can mimic these signatures [C-001].

**Alternatives.** Conduction features of the 29.7 nm SiO2 and its interfaces, which are the same for all thicknesses. No capacitor without In2Se3 was swept to these voltages.

**Standard practice.** Bare-oxide control and an independent local probe at bilayer thickness (P-3, P-6).

**Strongest reading.** The bilayer stack shows the same hysteretic current features as the thicker ones.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-05
- **Basis:** paper: Supp. Figs. 17, 20, 21
- **Would settle it:** Matched bare-SiO2 control, then PUND and domain imaging on the bilayer.
- **Summary:** No signature separates the bilayer response from the oxide's own conduction.

### D-09: Coercive field of 0.9 MV/cm

**Claim (verbatim).** "The out-of-plane response persists down to the bilayer limit (~1.9 nm), with an estimated coercive field of 0.9 MV/cm" (Introduction p.3; abstract)

**Internal evidence.** E = V_sw/(t_FE + k_FE·t_ox/k_ox) = 11.93 V/(1.88 + 129.5) nm = 0.91 MV/cm. The film takes 1.4% of the voltage. The value uses k = 17 of bulk α-type flakes and the negative-peak voltage at one frequency; V_sw runs from ~10.5 to ~14.7 V with frequency on the 8.1 nm device. The capacitive divider assumes an insulating stack, which D-05 rules out: under conduction the division is set by the layers' unknown leakage.

**Literature.** [32] measured k of α-phase (R3m-modelled) flakes, bulk ≈17 and lower below ~6 layers [C-003].

**Alternatives.** V_sw is a property of the oxide and interfaces.

**Standard practice.** Metal–ferroelectric–metal capacitor or a measured internal-voltage division (P-2).

**Strongest reading.** Under an assumed capacitive divider and k = 17, the peak voltage corresponds to about 1 MV/cm. The paper states the k dependence but not the conduction problem.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-05
- **Basis:** paper: p.12, Fig. 2c–e; C-003
- **Would settle it:** Frequency-resolved switching on capacitors without the thick SiO2 layer.
- **Summary:** Rests on a capacitive divider that the measured conduction invalidates.

### D-10: Coercive field independent of thickness

**Claim (verbatim).** "the extracted coercive field of β-In2Se3 is independent of thickness down to the bilayer" (Results p.12; Conclusion)

**Internal evidence.** Because 129.5 nm of 'oxide-equivalent' thickness dominates the denominator, E ≈ V_sw/130 nm whatever the film thickness. V_sw is 11.93, 12.98 and 13.13 V for 1.88, 2.72 and 8.1 nm, so near-equal E follows from near-equal V_sw and could arise if the film did not set V_sw at all. A film-controlled E_c of 0.95 MV/cm would change V_sw by only ~0.6 V between 1.9 and 8.1 nm, less than the 1.2 V seen and comparable to the 0.57 V device spread at 8.1 nm. One device per thinner thickness is shown.

**Literature.** Below ~6 layers k falls [C-003], which would raise the thin-film values, as the paper notes.

**Alternatives.** Switching voltage set by the common SiO2 layer.

**Standard practice.** Thickness series without a dominant series dielectric.

**Strongest reading.** The stack's peak voltage changes little with In2Se3 thickness.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-09
- **Basis:** paper: p.12, Supp. Figs. 19e, 20e, Fig. 2h
- **Would settle it:** Switching voltage against thickness in capacitors without SiO2, several devices per thickness.
- **Summary:** The measurement has almost no sensitivity to the film's own coercive voltage.

### D-11: Device-to-device spread below 5%

**Claim (verbatim).** "Films grown by metal-organic chemical vapor deposition on 2-inch wafers yield capacitor arrays with a switching-voltage spread below 5% across 100 devices" (Abstract p.2; Fig. 2f–h)

**Internal evidence.** Mean 13.13 V, s.d. 0.57 V, CV 4.3% recompute. The 100 devices cover 4.0 × 1.5 mm2 of one film, one thickness, negative peak only. About 94% of the applied voltage sits on the SiO2 at 8.1 nm in the paper's model, so the spread mainly reflects the oxide and contacts.

**Literature.** None needed.

**Alternatives.** Uniform SiO2 and leakage give a uniform peak voltage.

**Standard practice.** Sampling across the wafer for a wafer-scale statement (P-9).

**Strongest reading.** 100 stacks in a 4 × 1.5 mm2 patch have negative-peak voltages with 4.3% spread.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.11, Fig. 2g,h
- **Would settle it:** The same statistic across the 2-inch wafer and for bare-oxide pads.
- **Summary:** The number holds for a small patch and a voltage mostly dropped across SiO2.

### D-12: Lateral hysteresis from in-plane switching

**Claim (verbatim).** "These observations are consistent with switching of the in-plane polarization component" (Results p.14; Fig. 3c–e)

**Internal evidence.** The subtracted charge, 3–5 nC, is about 1000 times the ~5 pC expected (2 × 21 µC/cm2 × 22.7 nm × 500 µm = 4.8 pC, recomputed). The paper states it is conduction.

**Literature.** Field-driven Se-vacancy migration is reported for β′ lateral devices [55] (not opened).

**Alternatives.** Trapping, ion or vacancy migration and Schottky-contact hysteresis, all with thresholds. None is tested.

**Standard practice.** Lateral PFM or a switching current of the expected size.

**Strongest reading.** The lateral device has history-dependent conduction above ~0.5 MV/cm, which is compatible with in-plane switching but equally with trapping or ion motion. The paper itself says the charge is conduction and gives no in-plane polarization (p.14), and its Conclusion rests nothing on the lateral device.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.13–14, Fig. 3e, Supp. Fig. 22
- **Would settle it:** In-plane PFM before and after lateral pulses, with temperature and pulse-width dependence.
- **Summary:** Compatible with in-plane switching, but conduction hysteresis does not identify polarization.

### D-13: Ionic drift argued against

**Claim (verbatim).** "and argue against slow ionic drift as the origin of the lateral hysteresis" (Results p.14)

**Internal evidence.** The grounds given are a threshold field, reversal within sub-millisecond pulses and a uniform STEM distortion. Ionic and defect processes can have thresholds and act on sub-millisecond scales at ~0.5 MV/cm; the STEM lamellae are from vertical devices, not this lateral one.

**Literature.** [55] not opened.

**Alternatives.** Fast vacancy or trap dynamics.

**Standard practice.** Pulse-width, temperature and relaxation measurements.

**Strongest reading.** Reversal within sub-millisecond pulses (p.14) argues against drift on a time scale of seconds being the whole effect, which is what 'slow' claims; it does not exclude faster ionic or electronic processes. No later conclusion rests on this.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.14
- **Would settle it:** Switched charge against pulse width over several decades and temperature.
- **Summary:** Argues against slow drift only; fast ionic or electronic processes remain open.

## Group D summary

- Verdicts: 0 Supported, 4 Partially Supported, 6 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05, D-07, D-09
- Registry changes made in this phase: none
