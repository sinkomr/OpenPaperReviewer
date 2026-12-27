# Phase 3: Group D, Interpretation: a triplet spin moment as one half of a spin valve

### D-01: Triplet moment and Ni moment form a spin valve

**Claim (verbatim).** "this current induced triplet spin moment, in conjunction with the magnetic moment of a ferromagnetic layer, can enable a magnetic spin-valve response in Nb/Pt/Ni/Pt/Nb vertical nano-devices" (Abstract; Conclusion, p. 5)

**Internal evidence.** The moment M_S is drawn (Fig. 4c), never measured. The raw data in Fig. 4(a) do not fit the two-state picture in two ways. (1) Size. Smooth devices with the same layers have a total residual resistance of about 0.07 Ω at 2 K; an estimate for 30 nm Pt and 20 nm Ni at 20 and 10 µΩ cm in a 300 × 200 nm² pillar gives (2×10⁻⁷ × 30×10⁻⁹ + 1×10⁻⁷ × 20×10⁻⁹)/(6×10⁻¹⁴) Ω = 0.13 Ω. The change of 0.41 Ω is about six times the measured residual. The rough device itself falls to 0.02-0.03 Ω at +37 mT, so in that state its barrier contributes no more than that. (2) Field dependence. Between −148 and +148 mT, where Ni is close to saturation and the current fixed, R falls from 0.62 to 0.10 Ω. This 0.52 Ω, odd in field, exceeds the switching itself and is not mentioned; subtraction removes it from Fig. 4(b). As a result positive magnetization is the high state at zero field (0.55 against 0.145 Ω) and the low state at ± 148 mT. A valve on top of a separate field-odd background could give this, but no such background is identified. The authors could also reply that a rough barrier is more resistive: the other two rough devices level off near 0.4 Ω (Fig. S2). The minimum of 0.02-0.03 Ω in Fig. 4(a) argues against a large fixed barrier resistance.

**Literature.** Two rough devices level off near 0.4 Ω below about 3 K, after a transition about five kelvin wide (Fig. S2); where this resistance sits is not shown. In a partly resistive superconductor, resistance follows the critical current. Hou et al. find in Nb and V films with an adjacent ferromagnet a critical current that differs between current directions, is hysteretic with the magnetization and reverses with it, from stray field; it persists with an insulating spacer [C-001]. The authors' earlier paper reports nonreciprocal critical current in their own Nb/Pt/Nb pillars [C-002].

**Alternatives.** Stray-field or edge nonreciprocity in the Nb could account for hysteresis, reversal with current, a field-odd slope and loss with temperature. Nothing in the paper excludes it. A magnetization-dependent thermoelectric voltage has the same symmetry. The normal spin-Hall effect is the only alternative discussed.

**Standard practice.** I-V curves in both magnetic states and the bias current (P-24), an insulating spacer or a no-Pt device (P-25), and the field direction (P-26) are needed. None is given.

**Strongest reading.** Below Tc, rough devices have a hysteretic resistance, odd in Ni magnetization and in current polarity (C-03, C-07). That is an observation, not a form of this claim.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4(a), 4(b); Fig. S1; Fig. S2(a), S2(b); C-001; C-002
- **Would settle it:** I-V curves at 2 K for both Ni directions and both polarities, with the same device without Pt or with an insulating layer between Nb and Ni
- **Summary:** ΔR is six times the barrier resistance of like smooth devices, a larger field-odd term is unexplained, and diode-like critical current in Nb is not excluded.

### D-02: M_S independent of the Ni magnetization

**Claim (verbatim).** "For a fixed direction of bias current, the direction of Ms in Pt remains unchanged, irrespective of the direction of Ni magnetization." (Results, p. 4; Fig. 4(c))

**Internal evidence.** Asserted. Two points stand against it. (1) Symmetry. A current along the axis of a pillar with statistically isotropic interfaces picks out no in-plane direction, so it cannot by itself set a uniform in-plane M_S. The Z-shaped current path has in-plane parts that could, but these have the same sense in both electrodes while the Nb/Pt and Pt/Nb interface normals are opposite, so interfacial moments would be opposite in the two Pt layers. Fig. 4(c) draws them parallel. (2) The paper holds that Ni's exchange field is an 'essential ingredient' of the conversion (p. 2). In the cited theory the triplet source is linear in that field [C-004], so it changes sign when Ni reverses.

**Literature.** [18] gives a polarization fixed by the in-plane current direction in a 2D layer [C-003]. [34] proposes the current-direction rule for Nb/Pt without measuring M_S [C-002].

**Alternatives.** A moment tied to the Ni direction would give no fixed reference and no valve.

**Standard practice.** State the direction of the field and of the electrode current, and rotate the field in the plane.

**Strongest reading.** A working assumption needed by the model.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2, p. 4, Fig. 4(c); C-003; C-004
- **Would settle it:** ΔR against in-plane field angle, and a calculation of M_S for this geometry
- **Summary:** Asserted only; a current along the pillar axis selects no in-plane direction, and the cited conversion term reverses with Ni.

### D-03: Magnitude set by conversion efficiency

**Claim (verbatim).** "The magnitude of this spin-valve effect depends on the efficiency of singlet-triplet Cooper pair conversion at the Nb/Pt interface." (Abstract)

**Internal evidence.** No conversion efficiency is measured or calculated. What is varied is the argon pressure for the bottom Nb, in two settings. The two kinds of device differ in much more than interface shape: R(10 K) is 14.2 against 5.4 Ω for the same nominal stack; R(T) is still falling at 3-4 K against flat below 6 K; and the resistance left at 2 K is about 0.4 against 0.07 Ω (Figs. 3, S1, S2).

**Literature.** Satchell et al. test the role of spin-orbit coupling by exchanging Pt for Cu, and find no sign of conversion [C-005]. Edge disorder strongly changes nonreciprocal critical current in superconducting films [C-001].

**Alternatives.** Higher growth pressure gives more resistive Nb with weaker superconductivity. If such electrodes are partly resistive at 2 K, they respond to small changes of critical current; fully superconducting ones do not. That would give 'rough only' with no triplets. The paper does not show where the 0.4 Ω residual sits, so this is not excluded, nor is it shown.

**Standard practice.** Vary the conversion with the electrodes held fixed: Cu for Pt, or roughness added after the Nb. Measure more than two roughness values.

**Strongest reading.** The effect appears in stacks whose bottom Nb was grown at the higher pressure and not in the others.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-01
- **Basis:** paper: Fig. 3(b), 3(d); Fig. S1; Fig. S2; no efficiency measured
- **Would settle it:** rough devices with Cu in place of Pt, with I-V curves, on electrodes of matched resistivity and transition width
- **Summary:** Conversion efficiency is never measured, and rough and smooth devices also differ in Nb resistance, transition width and residual resistance.

### D-04: Delayed transition as drainage

**Claim (verbatim).** "This delayed superconducting transition in the rough interface devices in supplementary Fig S2(a) and (b) could be a signature of the significant drainage of singlet cooper pairs due to triplet formation at the interface, as previously reported[42] by Banerjee et al." (Discussion, p. 5)

**Internal evidence.** R falls gradually from about 8 K in both rough devices and levels off near 0.4 Ω, below about 2.7 K (Ni 20 nm) and 3.5 K (Ni 40 nm).

**Literature.** Banerjee et al. report a field-dependent shift of Tc by tens of mK in Nb/Pt/Co/Pt, with transitions no wider than about 180 mK [C-007]. They do not report a transition spread over several kelvin.

**Alternatives.** Nb of varying quality in the narrowed electrodes, ion-beam damage and weak proximity in the barrier all broaden R(T).

**Standard practice.** R(T) of the rough Nb alone, patterned the same way.

**Strongest reading.** The rough devices have a broad transition of unknown origin.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S2(a), S2(b); C-007
- **Would settle it:** R(T) of an electrode-only track cut from the rough stack
- **Summary:** A transition about five kelvin wide is not what Ref. [42] reports, and poorer Nb is untested; the wording is hedged.

### D-05: Normal spin-Hall effect excluded

**Claim (verbatim).** "The possibility of a normal spin-hall effect contribution to the apparent spin moment in the Pt layer can be excludes because of two reasons." (Discussion, p. 5)

**Internal evidence.** The first reason, the loss of ΔR between 2 and 4 K, does argue against an effect of normal carriers in Pt, which varies little in that range. The second, that a bulk effect would appear in smooth devices too, is reasonable.

**Literature.** The second reason also counts against the paper's own mechanism as the authors describe it in [34], where the supercurrent spin-Hall effect comes from intrinsic coupling in Pt and Rashba coupling is neglected [C-002].

**Alternatives.** Excluding the normal spin-Hall effect leaves the alternatives in D-01 untouched.

**Standard practice.** A dependence on current and Pt thickness would be more direct.

**Strongest reading.** A normal spin-Hall effect in Pt is unlikely to be the main source of ΔR. The reasoning makes it unlikely; it does not exclude a contribution.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, Fig. 4(d); C-002
- **Would settle it:** ΔR above Tc and against bias current
- **Summary:** The arguments make a dominant normal spin-Hall effect unlikely, but the second also counts against the authors' own bulk mechanism.

### D-06: Rapid loss with temperature

**Check.** ΔR falls from about 0.41 Ω at 2 K to 0.08 Ω at 4 K (Fig. 4d). The intermediate temperatures are not labelled, and one device is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(d)
- **Summary:** ΔR falls about fivefold between 2 and 4 K.

### D-07: Rough-only response fits the Rashba hypothesis

**Claim (verbatim).** "The presence of a valve-like behavior exclusively in devices with rough interface is consistent with the hypothesis that interfacial Rashba SOC enhances singlet-triplet conversion at the Nb/Pt interface" (Discussion, p. 5)

**Internal evidence.** The response is seen in three rough and none of three smooth devices here.

**Literature.** It is not exclusive to rough devices across the authors' work: the paper itself says the 'relatively smoother' Nb/Pt/Ni/Nb device of [34] showed the effect, and [34] explains it with Rashba coupling neglected [C-002].

**Alternatives.** The hypothesis that rough electrodes are partly resistive at 2 K would fit as well (D-03).

**Standard practice.** Being consistent with one hypothesis is weak support while a simpler one fits too. The sentence claims consistency only, and the next one (p. 5) reports the effect of about 1 mΩ in the smoother earlier junctions, so a caveat is enough here. The causal claim is judged in D-03.

**Strongest reading.** In this symmetric stack the response was found only with the higher-pressure Nb. That fits the hypothesis but also fits degraded electrodes, and the hypothesis does not explain the earlier smooth device.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; Fig. S1; Fig. S2; C-002
- **Would settle it:** the [34] structure made smooth and rough, measured at 2 K and 4.8 K
- **Summary:** Fits, but no better than degraded electrodes do, and the earlier smoother device showed the effect with Rashba coupling neglected.

### D-08: What Satchell et al. attributed their null to

**Claim (verbatim).** "They attributed this to the micron-sized junctions, which could promote the formation of multiple magnetic domains within the ferromagnetic structure, thereby hindering the generation of triplet correlations." (Discussion, p. 5)

**Internal evidence.** Citation only.

**Literature.** Satchell et al. name three possible reasons: a multi-domain state, a conversion efficiency too poor to detect, or an incomplete theory [C-005]. They do not attribute the null to the junction size, and they put the domain size at 100 nm or below.

**Alternatives.** With domains of that size, a 300 nm pillar could also be multi-domain, so small size would not remove the difficulty.

**Standard practice.** Report all the reasons the source gives, since poor efficiency bears directly on the present claim.

**Strongest reading.** Satchell et al. offered a multi-domain state as one of three possible explanations.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-005
- **Would settle it:** no experiment: quote the source's three reasons
- **Summary:** The source lists domains as one of three possible reasons, including poor conversion efficiency, and does not blame junction size.

### D-09: Bergeret and Tokatly's in-plane condition

**Check.** The source gives this case: for in-plane magnetization the long-range component needs αβ ≠ 0 and unequal in-plane field components [C-004]. The second condition is not mentioned in the paper.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-004
- **Summary:** The source states it, with the added condition that the in-plane field components differ.

### D-10: Josephson coupling not required

**Claim (verbatim).** "Establishment of a Josephson coupling across the Nb layers is, however, not a requirement for the functioning of the spin valve devices." (Discussion, p. 5)

**Internal evidence.** The devices have a finite resistance at 2 K, so the current through Ni, and at least part of that in Pt, is dissipative. No argument is given for why a supercurrent effect survives.

**Literature.** [18] sets the voltage across the junction to zero and derives the moment from the supercurrent driven by the phase difference between two electrodes [C-003].

**Alternatives.** In a resistive barrier the ordinary current-induced spin polarization of Pt applies, which the paper excludes (D-05).

**Standard practice.** A model of the moment produced by the current near a single S/N interface at finite voltage.

**Strongest reading.** Triplet correlations in Pt need only one superconducting electrode. That a supercurrent-driven moment follows without a supercurrent across the junction is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 5; C-003
- **Would settle it:** a calculation for one S/N interface at finite voltage, or the effect compared in a Josephson-coupled device
- **Summary:** The cited theory derives the moment from a Josephson supercurrent at zero voltage; these devices are resistive.

### D-11: Smooth interfaces exclude a valve response

**Claim (verbatim).** "Both effects are practically negligible in very smooth interface devices, which minimizes the chances of triplet generation, thereby excluding the possibility spin-valve response in the devices." (Conclusion, p. 5)

**Internal evidence.** Neither the Rashba coupling nor the out-of-plane magnetization of a smooth device is measured (B-03, B-06).

**Literature.** Flokstra et al. find triplets at Pt/Nb interfaces that are flat and clean, with no ferromagnet [C-006], a result the paper cites as proof of triplets at Nb/Pt. The authors' smoother earlier device showed the effect [C-002].

**Alternatives.** The null in smooth devices would also follow if only the rough electrodes are partly resistive.

**Standard practice.** Measure the two quantities said to be negligible.

**Strongest reading.** No response was seen in three smooth devices (C-02).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-05
- **Basis:** paper: p. 5; C-002; C-006
- **Would settle it:** a triplet-sensitive measurement on the smooth stack
- **Summary:** Neither effect is measured in smooth devices, and the paper's own references report triplets at flat Nb/Pt interfaces.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 6 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03
- Registry changes made in this phase: none
