# Group B: Zero-field transport

Re-read: Sec. III.B pp. 4-6, Fig. 3 (rendered, panel (a) at 300 dpi), Fig. S7, Table S1.

### B-01: Monotonic metallic rho(T) in all films, no upturns

**Claim (verbatim).** "Across all synthesized STA films, resistivity decreases monotonically with decreasing temperature down to 2 K, confirming metallic behavior (∂ρ/∂T > 0)." (p. 4); also "confirms the complete absence of any low-temperature resistivity upturns across all the investigated STA thin films" (p. 6).

**Internal evidence.** At 300 dpi, the pO2 = 3e-4 Torr curve in Fig. 3(a) has its lowest value near 5-8 K (about 2.7e-3 Ohm cm) and rises to about 3.4e-3 Ohm cm at 2 K: a small low-temperature upturn. All films grown at 3e-5 Torr are monotonic (Fig. 3(b,c)).

**Strongest reading.** Films grown at 3e-5 Torr are metallic to 2 K without upturns; the 3e-4 Torr film is metallic above ~8 K with a slight upturn below.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a)
- **Would settle it:** the 3e-4 Torr data on a linear scale below 20 K.

### B-02: "Five-order-of-magnitude" reduction with pO2

**Claim (verbatim).** "As shown in Fig. 3(a), reducing pO2 drives a massive five-order-of-magnitude reduction in overall resistivity" (p. 4)

**Internal evidence.** Read from Fig. 3(a): at 2 K, 3.4e-3 to 7e-8 Ohm cm, log10 ratio 4.7; at 300 K, 8e-2 to 3e-4 Ohm cm, ratio 2.4. The caption of the same figure says "four-order-of-magnitude" (P-16). Two pressures only.

**Strongest reading.** About 4.7 orders at 2 K and 2.4 orders at 300 K between 3e-4 and 3e-5 Torr.

- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 3(a) and caption
- **Would settle it:** a consistent statement with the temperature named.

### B-03: RRR from 31 to 3897

**Check.** Fig. 3(a) labels RRR = 31 and 3897; recomputed from the plotted end points, 8e-2/3.4e-3 = 24 and 3e-4/7e-8 = 4300, consistent within reading error. A factor of 126 is "two orders of magnitude".

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-04: High RRR as a film-quality figure

**Claim (verbatim).** "Optimizing both parameters yields the lowest overall resistivity and an exceptionally high RRR of ∼ 3897 at pO2 = 3 × 10−5 torr and Td = 750 ◦C, comparable to values previously reported for high-quality STA thin films [37]." With p. 4: RRR "serves as a metric for crystalline defect concentration".

**Internal evidence.** The paper itself later concludes that parallel interface and substrate channels carry the current (B-07), which means RRR is a property of the stack, not of the STA layer. The thickness trend of Fig. 3(d) is anomalous for a film property.

**Literature.** [37] (= [28]) reports RRR ~10,000 for STA/STO but finds that identical STA grown on insulating GdScO3 has an RRR like SrVO3 (~1-4) and a nearly temperature-independent resistivity of ~1e-4 Ohm cm, and concludes that "the single-slab-interpretation is not valid" [C-002]. STA on insulating LSAT likewise shows nearly temperature-independent rho of 1e-3 to 1e-2 Ohm cm [C-001]. Growing oxides on STO at low pO2 creates oxygen vacancies in the substrate that give high-mobility three-dimensional conduction [C-011, C-012]; reduced STO crystals themselves reach RRR > 3000 [C-008].

**Alternatives.** Conduction through an oxygen-reduced STO substrate or an STO-side accumulation layer reproduces RRR ~1e3-1e4 regardless of the STA quality. Nothing in the paper excludes it (P-6, P-28).

**Strongest reading.** The STA/STO samples have RRR ~3900, comparable to [37]'s STA/STO samples; the cited source shows this is not evidence of STA film quality.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III.B p. 5 (parallel channels); C-002; C-001
- **Would settle it:** the same STA grown on an insulating substrate (LSAT, GdScO3) under identical conditions.

### B-05: Nominal rho(2 K) ~1e-8 Ohm cm

**Check.** Fig. 3(c) gives 3e-8 to 1.5e-7 Ohm cm at 2 K; Table S1 rho0 = 3.5e-8 to 1.9e-7 Ohm cm. [37] reports nominal effective resistivities of 1e-8 to 1e-9 Ohm cm at 2 K for STA/STO [C-002]. The paper's own word "nominal" is right: the value is sheet resistance times film thickness, and if all current flowed in the STA it would imply a mobility of 1/(e x 2e21 x 3.5e-8) = 8.8e4 cm2/Vs and a mean free path of ~23 um in an 11.4 nm film (P-15).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-06: Resistivity falls with decreasing thickness

**Claim (verbatim).** "As displayed in Fig. 3(d), the overall film resistivity decreases as the STA layer thickness is reduced from 56.8 nm down to 8.3 nm, while the RRR demonstrates a non-monotonic upward trend with decreasing thickness." (p. 5)

**Internal evidence.** Fig. 3(d), rho300K (1e-4 Ohm cm): 3.7 (56.8 nm), 3.6 (41.2), 2.05 (32.5), 1.4 (22.3), 1.05 (11.4), 2.65 (8.3). The decrease holds from 56.8 to 11.4 nm; the 8.3 nm film is higher than the 11.4 and 22.3 nm films. RRR: 2.5, 1.8, 2.3, 1.6, 3.3, 3.9 (x1e3), non-monotonic as stated. One film per thickness (P-20).

**Strongest reading.** rho300K decreases from 56.8 to 11.4 nm and rises again at 8.3 nm.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(d)
- **Would settle it:** a second film per thickness.

### B-07: Parallel conduction channels must be included

**Claim (verbatim).** "This anomaly strongly suggests that electrical transport cannot be fully accounted for by intrinsic conduction through the bulk STA layer alone. Instead, parallel conduction channels—specifically the STO/STA interfacial 2DEG and an oxygen-deficient bulk STO substrate—must be taken into account." (p. 5)

**Internal evidence.** Thinner films having lower nominal resistivity is what a fixed parallel sheet conductance divided by a smaller film thickness gives. B-05's implied mean free path (~23 um) is 2000 times the film thickness, which no film channel can have. Fig. S9(b) mobility rising to 740-1060 cm2/Vs at 100 K implies a mean free path of ~190-270 nm, already 17-24 times the 11.4 nm thickness.

**Literature.** [37] makes the same argument from a GdScO3 control [C-002]; STA on LSAT has mobility 0.1-0.5 cm2/Vs [C-001]; substrate vacancies from low-pO2 growth [C-011, C-012].

**Alternatives.** None weakens the claim; the open question is the share of each channel, not whether they exist.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(d), Fig. S9(b); C-002; C-001

### B-08: Fermi-liquid parameters

**Claim (verbatim).** "The extracted values for residual resistivity ρ0 (0.102 µΩ·cm) and the coefficients A (5.54 × 10−6 µΩ·cm·K−2) and B (5.54×10−8 µΩ·cm·K−3) are consistent with prior findings for related correlated oxides such as SrNbO3 [41]." (p. 6)

**Internal evidence.** Recomputed: these values give rho(250 K) = 0.102 + 0.35 + 0.87 = 1.3 µOhm cm, against 67-235 µOhm cm plotted in Fig. S7 for every film. No Table S1 film has rho0 = 0.102 (values 0.035-0.185). Table S1 A values are 0.71-2.11e-4 and B values 0.11e-6 to 7.7e-6, 13-140 times the main-text values; A and B share the same mantissa 5.54 in the main text. Table S1 itself reproduces Fig. S7 for 11.4, 22.3 and 32.5 nm (67, 88, 129 µOhm cm at 250 K, matching the plots) but not for 8.3, 44.6 and 56.8 nm (9, 9, 16 µOhm cm vs 170, 228, 235 plotted). No uncertainties (P-3, P-16, P-17).

**Literature.** [41] was not opened beyond its abstract (rho300K = 2.82e-5 Ohm cm for stoichiometric SNO, T^2 below 180 K); it is not needed to reach the verdict.

**Strongest reading.** The main-text parameters do not describe any measured film.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III.B p. 6; Fig. S7; Table S1
- **Would settle it:** a corrected parameter table with uncertainties, identified by film.

### B-09: "B orders of magnitude smaller than A", so T^2 dominates

**Claim (verbatim).** "Because the electron-phonon coefficient B is found to be orders of magnitude smaller than the electron-electron coefficient A, the resistivity follows a dominant T2 dependence. This confirms that low-temperature transport is primarily governed by electron-electron interactions" (p. 6)

**Internal evidence.** A (per K^2) and B (per K^3) have different units; the relevant comparison is the crossover T* = A/B at which A T^2 = B T^3. Main text: T* = 100 K, so B T^3 dominates above 100 K. Table S1: T* = 18 K (11.4 nm), 19 K (22.3 nm), 17 K (32.5 nm); at 250 K B T^3 is 63-120 µOhm cm against A T^2 of 4-8 µOhm cm. For these films the resistivity is dominated by the T^3 term above ~18 K, which contradicts "dominant T^2 dependence" over 2-200 K. In addition, the rho(T) analysed is that of a parallel stack (B-07), so A and B cannot be assigned to STA electron-electron and electron-phonon scattering.

**Strongest reading.** A T^2 term is needed below ~18 K for some films; T^3 dominates above that.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S1; Sec. III.B p. 6
- **Would settle it:** the fits redone for the STA layer alone (insulating substrate), with T* reported.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 4 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-07 (parallel conduction, used against E-04, E-06, E-09)
- Registry changes made in this phase: none
