# Group D: Phonon bottleneck

### D-01: Phonon bandgap of MoS2

**Claim (verbatim).** "opens an acoustic-optical phonon bandgap of ~1.0 THz in the phonon dispersion spectrum (Fig. 4a)" (Results, p. 9)

**Internal evidence.** Fig. 4a shows ΔR/R traces. No panel shows a dispersion.

**Literature.** Ref. 5 confirms that a gap "completely separates the acoustic and optical branches" [C-008]. Its text gives no 1.0 THz value. A separate calculation puts the gap at "around 50 cm-1", which is 1.5 THz [C-004].

**Alternatives.** Not applicable.

**Standard practice.** The dispersion figure, or a source for the number (P-13).

**Strongest reading.** MoS2 has a gap between acoustic and optical branches, of order 1–1.5 THz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9; Fig. 4a; C-004; C-008
- **Would settle it:** Show the dispersion or cite a source for 1.0 THz.
- **Summary:** The gap is real, but Fig. 4a does not show it and a calculation gives about 1.5 THz.

### D-02: Gap blocks the Klemens channel

**Claim (verbatim).** "This energy gap severely impedes the Klemens decay channel" (Results, p. 9)

**Internal evidence.** The argument uses the wrong condition. The Klemens channel turns a zone-centre optical phonon into two acoustic phonons of half its frequency. It closes when the optical frequency exceeds twice the highest acoustic frequency, not when a gap exists between the branches.

**Literature.** Calculated monolayer values put the longitudinal acoustic branch near 240 cm⁻¹ at M, and the zone-centre modes E′ at 402.7 and A₁′ at 423.9 cm⁻¹ [C-004]. Twice 240 is 480 cm⁻¹, above both. The channel is open for them; only the A₂″ mode at 490.5 cm⁻¹ lies above the limit. The same work calculates 5.5 ps for the polar E′ mode, in agreement with a measured 5.1 ps. Direct measurement gives a 7 ps dephasing time for E2g, and calculations in that work find that optical phonons decay into pairs of acoustic phonons with opposite momentum [C-003], which is the Klemens process. The one long value is a calculated 38 ps for A₁′ [C-004].

**Alternatives.** Not applicable.

**Standard practice.** The kinematic condition or a calculated linewidth (P-19).

**Strongest reading.** Phonon gaps can slow some decay channels, and one non-polar mode has a calculated lifetime of tens of picoseconds. The Klemens channel itself is open for the main Raman modes.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 9; C-003; C-004
- **Would settle it:** A calculation of the three-phonon decay rates of the modes that couple to the carriers.
- **Summary:** Twice the top acoustic frequency (480 cm⁻¹) exceeds the E′ and A₁′ modes, and optical phonons are calculated to decay into acoustic pairs.

### D-03: Hot-phonon reservoir sustains the carriers

**Claim (verbatim).** "These bottlenecked optical phonons undergo continual re-absorption by non-equilibrium carriers, acting as an internal microscopic energy reservoir that sustains hot-carrier super-diffusion over picosecond timescales" (Results, p. 9; Fig. 4b)

**Internal evidence.** Fig. 4b is a schematic. No carrier temperature, phonon population or spectrally resolved transient is shown.

**Literature.** The effect is physically sound in general. For monolayer MoS2, theory finds that cooling by optical phonons is reduced when hot phonons relax slowly [C-013], and ref. 25 reports hot-phonon involvement in few-layer MoS2. That same work puts the cooling time at about 0.6 ps with the effect included [C-005]. The paper cites it for the first thermalization step and does not mention the cooling time.

**Alternatives.** Carriers cool in about a picosecond and the remaining signal is band-edge carriers recombining over tens of picoseconds. This is the standard reading of such transients [C-002].

**Standard practice.** Electron temperature against time from a broadband probe or time-resolved photoemission (P-18).

**Strongest reading.** A hot-phonon effect can slow carrier cooling in MoS2. Its extension to tens of picoseconds is not shown here.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 9; Fig. 4b; C-002; C-005; C-013
- **Would settle it:** Electron temperature against delay under the device pump conditions.
- **Summary:** No electron temperature or phonon population is measured, and ref. 25 reports cooling in about 0.6 ps.

### D-04: Phonon lifetime from ΔR/R against thickness

**Claim (verbatim).** "As the flake thickness increases, the microscopic optical-to-acoustic phonon scattering lifetime (τph-ph) systematically varies" (Results, p. 9; Fig. 4a, c)

**Internal evidence.** Fig. 4c plots τ(ph-ph) rising with thickness: 32, 45 and 65 ps for 5, 13 and 30 nm. The traces it comes from do the opposite. In Fig. 4a the signal left at 50 ps is 0.53, 0.36 and 0.12 for 5, 13 and 30 nm; the 1/e times are about 100, 49 and 17 ps. Free bi-exponential fits to the digitized traces (the function named in the Methods) give slow constants near 173, 91 and 58 ps and fast ones near 23, 8 and 12 ps; neither set rises. Holding one constant at the Fig. 4c value also fits, but only if 32 and 45 ps are the faster constant (beside about 220 and 130 ps) and 65 ps the slower (beside about 14 ps). That compares different components. Swapped 5 and 30 nm labels would fix the order, not the values. The paper does not say which constant is τ(ph-ph).

**Literature.** The identification is also open. Wang et al. see MoS2 pump–probe lifetimes grow with layer number and assign them to recombination at surface defects, with rates linear in carrier density [C-002]. The optical phonon E2g has the same ~7 ps dephasing time in monolayer and bulk [C-003], which argues against a phonon lifetime that doubles from 5 to 30 nm.

**Alternatives.** Surface or Auger recombination.

**Standard practice.** Fit table, and fluence and temperature dependence (P-18).

**Strongest reading.** ΔR/R transients in MoS2 change with thickness. As plotted, they shorten as the flake thickens.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; Fig. 4c; p. 9; p. 12; C-002; C-003
- **Would settle it:** The fit parameters for the three traces of Fig. 4a, with the labels checked.
- **Summary:** Fig. 4a decays faster with thickness while Fig. 4c plots longer lifetimes, and no single fit component gives 32, 45 and 65 ps.

### D-05: Response time synchronized with phonon lifetime

**Claim (verbatim).** "the macroscopic response time is quantitatively synchronized with the microscopic optical-to-acoustic phonon scattering lifetime governed by the intrinsic phonon bottleneck" (Abstract; Results, p. 9; Fig. 4c)

**Internal evidence.** In Fig. 4c the two sets agree within error bars at all three thicknesses (29/32, 45/45, 70/65 ps). The agreement depends on τ(ph-ph), and no single fit component of the traces in Fig. 4a gives those values, and the traces run in the opposite order (D-04). Taken from Fig. 4a, the optical decay gets shorter with thickness while the electrical one gets longer: anticorrelation, not synchronization. The photocurrent traces for the 5 and 30 nm devices are not shown, so that side cannot be checked. Three points, one device each, carry the claim; "point-by-point" (p. 9) means these three. The text cites a "Fig. 4d" that does not exist.

**Literature.** Even if the times agreed, both would track the carrier population when both are recombination-limited [C-002]. Agreement would not single out phonons.

**Alternatives.** A shared carrier lifetime. The measurements also differ in pump wavelength (680 against 400 nm), and probably in density.

**Standard practice.** Both transients for each device under one pump condition, several devices per thickness (P-15).

**Strongest reading.** The photocurrent decay is reported to lengthen with thickness from 29 to 70 ps. The plotted optical data do not follow it.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; Fig. 4c; p. 9; C-002
- **Would settle it:** The raw ΔR/R and photocurrent transients and fits for all three thicknesses.
- **Summary:** The optical lifetimes in Fig. 4c do not follow from the traces in Fig. 4a, whose decays shorten with thickness while the electrical ones lengthen.

### D-06: Bottleneck as the rate-limiting step

**Claim (verbatim).** "This quantitative synchronization demonstrates that the dissipation rate of the hot-phonon bottleneck constitutes the rate-limiting step for interfacial charge extraction" (Results, p. 9; title; Discussion, p. 10)

**Internal evidence.** The step from equal times to a rate-limiting cause rests on D-05, which fails. On its own evidence it would still need the ΔR/R decay to be a phonon signal. The 680 nm probe sits on the A exciton (p. 12), where the response is dominated by band filling and exciton screening, that is, by carriers. No observable specific to phonons is measured.

**Literature.** Surface-defect recombination explains a lifetime that grows with thickness in MoS2 [C-002]. The photocurrent times in Fig. 4c (29, 45, 70 ps for 5, 13, 30 nm) run in that direction. Phonon decay does not predict a strong thickness trend, since the E2g dephasing time is the same in monolayer and bulk [C-003].

**Alternatives.** Recombination at the surfaces of unencapsulated flakes, which is the ordinary explanation and is not mentioned.

**Standard practice.** Change the phonons and nothing else, for example with sulfur isotopes, or compare encapsulated with bare flakes to change the surface (P-6).

**Strongest reading.** The photocurrent decay depends on thickness. Its cause is not identified, and no narrower statement about phonons is shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-05
- **Basis:** paper: Fig. 4; p. 9; p. 12; C-002; C-003
- **Would settle it:** Fluence, temperature and encapsulation dependence of the decay for one thickness.
- **Summary:** It rests on the failed match in Fig. 4, and surface recombination, the ordinary cause of thickness-dependent decay, is not considered.

### D-07: Narrower gap in MoSe2

**Claim (verbatim).** "the heavier selenium (Se) atoms reduce the cation-anion mass disparity, narrowing the acoustic-optical phonon bandgap" (Results, p. 9)

**Internal evidence.** The mass statement follows from the atomic masses: Mo 95.95 to S 32.06 is 3.0, Mo to Se 78.97 is 1.2.

**Literature.** Refs. 5 and 6 cover MoS2 and silicene. A search of both texts finds no mention of MoSe2 [C-008], [C-009].

**Alternatives.** Not applicable.

**Standard practice.** A MoSe2 dispersion, with the gap value.

**Strongest reading.** The mass ratio is much smaller in MoSe2. A smaller gap is plausible but is not in the cited works.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9; C-008; C-009
- **Would settle it:** Cite or calculate the MoSe2 phonon dispersion.
- **Summary:** The mass trend is right, but neither cited work treats MoSe2.

### D-08: MoSe2 corroborates the framework

**Claim (verbatim).** "Comparative measurements on MoSe2 corroborate this phonon-governed transport framework." (Results, p. 9)

**Internal evidence.** The only MoSe2 data are one photocurrent trace and its FFT (Fig. 1b, c). There is no MoSe2 pump–probe measurement, so no phonon lifetime to compare with 14.2 ps. The comparison changes three things at once: the semiconductor, the metal (Ag for Ni/Au), and probably the thickness, which is not given. By the paper's own Fig. 4c, thickness alone changes the MoS2 lifetime by a factor of 2.4, close to the MoS2/MoSe2 ratio of 3.4.

**Literature.** Ref. 28, cited for faster hot-carrier cooling, could not be found; the cited page lies inside an unrelated paper.

**Alternatives.** Different thickness, defect density or contact.

**Standard practice.** Matched thickness and metal, with both transients on MoSe2 (P-5).

**Strongest reading.** One MoSe2/Ag device has a faster photocurrent decay than one MoS2/Au device.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 9; Fig. 1b; Fig. 4c; ref. 28, p. 15
- **Would settle it:** Pump–probe and photocurrent on MoSe2 and MoS2 flakes of equal thickness with the same metal.
- **Summary:** One MoSe2 trace, with no phonon measurement, a different metal and no stated thickness, cannot test a phonon model.

## Group D summary

- Verdicts: 0 Supported, 2 Partially Supported, 3 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01 to D-05 (D-06), D-07 (D-08), D-05, D-06 and D-08 (E-01)
- Registry changes made in this phase: none
