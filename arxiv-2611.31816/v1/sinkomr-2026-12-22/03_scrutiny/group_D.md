# Phase 3: Group D, Attribution, comparisons and significance

### D-01: Room-temperature conversion in GeTe devices

**Claim (verbatim).** "Here we demonstrate room-temperature spin-charge interconversion in patterned FESO nanoscale devices based on sputtered GeTe" (Abstract; p.2)

**Internal evidence.** Fig. 4 shows magnetization-odd steps in all three stacks. No device without GeTe (CoFe/Ti/TiN) and no measured AHE angle are reported. The reciprocity test cannot discriminate (C-03). The AHE model is a large fraction of sample 1 (C-04).

**Literature.** Ref. [38] [C-001] used measured AHE angles, FEM and a Ta control for Pt, and argues that stray-field ordinary Hall voltage is negligible in that metallic system. Ref. [31] [C-003] excluded Hall artefacts by temperature dependence. Neither test is repeated here.

**Alternatives.** (i) AHE in CoFe (Fig. S7b). (ii) Ordinary Hall voltage from fringing fields: for 10 nm GeTe with n = 3.5e20 cm^-3, R_H/t = 1.8 ohm/T; with about 12 % of lateral current in GeTe (S1 and Table 1) the parallel-layer Hall resistance is about 0.12^2 x 1.8 = 0.024 ohm/T, so a mean fringing field of 0.05-0.2 T would give of order 1-5 mohm per magnetization state (2-10 mohm in 2ΔR) before geometric factors (rough estimate, not a simulation; it assumes the 100 nm film values apply). (iii) Conversion in TiN or in the Ti interlayer.

**Standard practice.** GeTe-free reference device and width/thickness series (P-25).

**Authors' reply.** The Ti-stack signals are 4 to 8 times the modelled AHE (S4). That makes another contribution plausible but does not place it in GeTe rather than Ti or TiN, or bound stray-field Hall voltage.

**Strongest reading.** Devices containing sputtered GeTe give a room-temperature magnetization-odd signal that changes with the GeTe recipe and interface, which points to a contribution involving the GeTe stack.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, S2, S4; C-001; C-003
- **Would settle it:** The same process run on a stack without GeTe, plus measured AHE angle and FEM including fringing fields.
- **Summary:** A magnetization-odd transverse signal is measured, but no control or measured bound isolates conversion in GeTe.

### D-02: Ti interlayer raises the output

**Claim (verbatim).** "By introducing a Ti interfacial layer between the CoFe electrode and GeTe ... we increase the interconversion output signal" (Abstract; p.8; Table 2)

**Internal evidence.** Samples 1 and 2 use the same GeTe1 recipe. Means differ by 6.6 mohm (Welch t about 5, about 3 degrees of freedom); ranges 2-4 and 7-12 do not overlap.

**Literature.** No outside source is needed for the comparison.

**Alternatives.** The two stacks are separate fabrication runs; run-to-run differences are not controlled. Ti or TiOx may change shunting, AHE or generate orbital currents, so the gain need not come from interface quality.

**Standard practice.** One wafer condition each; N = 4 and 5.

**Strongest reading.** The stack with the Ti layer gives about three times the output of the stack without it.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 2, Fig. 4d
- **Summary:** Sample 2 exceeds sample 1 with no overlap between devices (9.8 ± 2.5 against 3.2 ± 0.8 mΩ).

### D-03: Ti limits intermixing and favours injection

**Claim (verbatim).** "it acts both as an intermixing barrier and as a layer favoring spin injection [32]." (p.6)

**Internal evidence.** No measurement of interface resistance or spin transparency is made.

**Literature.** Ref. [32] [C-005] concerns interfacial asymmetric spin scattering and spin-impedance mismatch at FM/Pt; it contains no Ti layer. Ref. [31] [C-003] supports a TiOx barrier role for Sb2Te3.

**Alternatives.** Ti could act through oxidation, shunting or orbital currents.

**Standard practice.** Interface resistance measurement on both stacks (P-26).

**Strongest reading.** A thin barrier is known to help in Sb2Te3; its role in GeTe is a hypothesis.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-005; C-003
- **Would settle it:** Interface resistance with and without Ti on GeTe.
- **Summary:** Ref. [32] studies FM/Pt interfaces without any Ti interlayer.

### D-04: Improved crystalline quality raises the output

**Claim (verbatim).** "by using GeTe films of improved crystalline quality ... identify interface quality and film crystallinity as key levers for optimizing their performance" (Abstract)

**Internal evidence.** GeTe2 gives about twice the output of GeTe1 (C-11). It is called better on XRD shoulder height alone. It has 3.1 times higher resistivity, 3.3 times lower mobility, broader Raman peaks and, by p.3, a different composition. None of these was measured on the 10 nm films on TiN used in devices.

**Literature.** No outside source is needed.

**Alternatives.** Resistivity: if the spin Hall conductivity were equal in both films, θ = σ_SH ρ would be 3 times larger in GeTe2, while TiN shunting changes the stack sheet resistance by only about 8 % (27.7 against about 30 ohm/sq). That alone could give a gain as large as observed (assumes intrinsic spin Hall, equal diffusion length and injected spin current, and 100 nm resistivities; a diffusion length falling as 1/ρ would cancel it). Composition and defect density are also open.

**Standard practice.** Vary texture at fixed composition and resistivity.

**Strongest reading.** The GeTe2 recipe gives a larger output than the GeTe1 recipe.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1, Fig. 1b,d, Table 2
- **Would settle it:** Films differing only in rotated-domain fraction, or a series that separates resistivity from texture.
- **Summary:** The GeTe2 recipe does give more output, but it has three times lower mobility and another composition, so crystallinity is not shown to be the cause.

### D-05: Output exceeds platinum at comparable size

**Claim (verbatim).** "exceeding values reported for platinum at comparable device size" (Abstract; p.8 (Ref. [38]))

**Internal evidence.** GeTe at 100 nm: mean 19.8 ± 4.8 mohm, best 24.5 (Table 2, Fig. 4d); at 250 nm 4-13 mohm.

**Literature.** Extended Data Table 1 of the preprint of Ref. [38] [C-001] lists 300 K Pt signals of 30.6 ± 3.1 mohm (w_Pt 95 nm), 32.0 ± 0.6 (110 nm), 35 ± 5 (130 nm), 140 ± 20 (35 nm) and 300 ± 50 (65 nm); at 230-270 nm, 9.0-14.4 mohm (one inverted-stack device, 5.0). The published abstract [C-002] states 0.3 ohm at room temperature. A few larger or differently stacked Pt devices give 5-6 mohm. Pt there is 10 nm thick in the 95-135 nm entries, as GeTe is here.

**Alternatives.** 'Comparable size' could be read to mean some other Pt device or an earlier study with smaller values (Ref. [38] quotes 12 mohm from earlier work); the paper cites Ref. [38] and names neither.

**Standard practice.** State the Pt value, width and source compared (P-12).

**Strongest reading.** GeTe is of the same order as Pt of similar width but below it near 100 nm. That reverses the comparison rather than narrowing it: no form of "exceeding" holds at the headline size. Pt signal does not depend on CoFe width in Ref. [38], so the wider Pt CoFe wire does not rescue it.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** C-001; C-002; paper: Table 2, Fig. 4d
- **Would settle it:** A side-by-side Pt control made with the same process, or the specific Pt value meant.
- **Summary:** Ref. [38] reports about 31-32 mΩ for Pt at 95-110 nm channel width and 0.3 Ω at 65 nm, all above the GeTe values.

### D-06: First sputtered GeTe nanodevices

**Claim (verbatim).** "This is the first demonstration of nanofabricated devices based on sputtered GeTe" (p.8)

**Internal evidence.** Asserted.

**Literature.** Ref. [30] [C-006] states that proof-of-concept demonstrations had used only molecular-beam-epitaxy films. The search here was limited and is not a priority search; phase-change memory devices with sputtered GeTe exist (recalled), so the claim is read as about spin-charge devices.

**Alternatives.** Unindexed or concurrent work.

**Standard practice.** None.

**Strongest reading.** Plausibly first for spin-charge nanodevices.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** C-006
- **Summary:** No earlier example was found in a limited search; Ref. [30] says earlier device demonstrations used epitaxial films.

### D-07: A FESO device was fabricated

**Claim (verbatim).** "We have demonstrated the nanofabrication of a FESO device based on large-scale deposited GeTe." (Conclusions, p.8)

**Internal evidence.** The paper defines FESO by control of the conversion sign through ferroelectric polarization (p.1). Page 8 and S5 state that switching was not possible. No polarization measurement on device films on TiN is shown.

**Literature.** Ref. [24] [C-004] shows such switching in epitaxial GeTe films.

**Alternatives.** Films on TiN may or may not be switchable.

**Standard practice.** Demonstrate switching or call it a spin-orbit read-out device.

**Strongest reading.** A GeTe spin-orbit read-out structure of FESO type was fabricated; FESO operation is not shown. The paper says so (p.8; Conclusions, last sentence), but the abstract calls these FESO devices without that limit.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.8, S5
- **Would settle it:** Ferroelectric switching of the conversion in a patterned device.
- **Summary:** The structure was built, but its defining function, ferroelectric control of the conversion, was not obtained.

### D-08: Shunting prevented ferroelectric switching

**Claim (verbatim).** "The present device design did not allow ferroelectric switching, owing to current shunting (see supplementary material S5)." (p.8; S5, Fig. S8)

**Internal evidence.** S5 gives no pulse data or leakage measurement.

**Literature.** No outside source is needed.

**Alternatives.** High carrier density screening (about 3.5e20 cm^-3), pinned or self-poled domains on TiN, or breakdown of the CoFe wire.

**Standard practice.** Leakage and pulse data.

**Strongest reading.** Switching was not achieved in this design.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S5
- **Would settle it:** Current-voltage data under pulses and a design with an insulated sidewall.
- **Summary:** The failure to switch is reported; the shunting cause is argued from a sketch without data.

### D-09: Spin Hall and Rashba-Edelstein not separated

**Check.** Correct for this geometry. Supplement S4 nevertheless extracts a spin Hall angle (C-06).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both effects share the measured symmetry.

### D-10: Signals far below cascading requirement

**Check.** The arithmetic holds. At the 50-100 µA used, 24 mohm is 1.2-2.4 µV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 100 mV / 1 mA = 100 Ω, about 4000 times 24 mΩ.

### D-11: GeTe is a viable platform for spin logic

**Claim (verbatim).** "These results establish large-scale-deposited GeTe as a viable material platform for spin-logic devices" (Abstract)

**Internal evidence.** The abstract does not carry the limits stated later. The conclusions state the signals are 'well below the level required for cascading' and that switching failed. Device yield is 5-15 %.

**Literature.** No outside source is needed.

**Alternatives.** Not applicable.

**Standard practice.** A conclusion no stronger than the results (P-14).

**Strongest reading.** Sputtered GeTe can be patterned to 100 nm and gives a measurable room-temperature transverse signal.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.8, S5, Table 2
- **Would settle it:** Ferroelectric control and an output within reach of the logic requirement, at useful yield.
- **Summary:** Integration with a measurable signal is shown; viability for logic is not, since outputs are orders of magnitude short and no switching was obtained.

### D-12: Process is simple, reproducible and transferable

**Claim (verbatim).** "The nanofabrication process presented here is simple, reproducible and is directly transferable to these systems." (p.8)

**Internal evidence.** Yield 5-15 %; device-to-device spread of 25 %; no transfer test.

**Literature.** No outside source is needed.

**Alternatives.** Other tellurides or WTe2 may react differently to the etches.

**Standard practice.** Demonstration on a second material and repeat runs.

**Strongest reading.** The process produced working devices for GeTe (and, in Ref. [31], a related one for Sb2Te3).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.6, p.8
- **Would settle it:** Yield statistics and one other material.
- **Summary:** No other material was processed and the reported device yield is 15 % at most.

### D-13: GeTe conversion is ferroelectrically controllable at room temperature

**Check.** Ref. [24] [C-004] reports room-temperature ferroelectric switching of spin-to-charge conversion. Ref. [25] [C-008] (abstract) shows ferroelectric control of the spin texture, not of conversion, so it supports in part.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Ref. [24] shows it directly; Ref. [25] shows control of spin texture.

## Group D summary

- Verdicts: 5 Supported, 6 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
