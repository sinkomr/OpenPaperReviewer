# Group A: Device and proximity-effect modelling

Re-read before this group: Sec. 2, Sec. 3, Table 1, Fig. 2 (page image viewed), Fig. 1.

### A-01: In-situ stack deposition

**Check.** A process statement, standard for Nb/Al trilayers and taken from the process of [22], which describes the same in-situ trilayer growth [C-002]. Fig. 1c shows the resulting multilayer junction. Layer thicknesses are nominal, not measured (P-51), which matters for A-05, not here.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-02: Calculated gap of 92% and 85% of bulk Nb for 5 and 10 nm Al

**Claim (verbatim).** "At the Al thicknesses of approximately 5 nm and 10 nm used in this study, the calculated energy gaps remain approximately 92% and 85% of the bulk Nb gap, respectively" (Sec. 3, p. 8; Abstract)

**Internal evidence.** Fig. 2b shows the DOS map with Δ_Nb = 1398 µeV marked; at the 10 nm marker the gap edge lies near 1.2 meV, and 0.85 × 1398 ≈ 1188 µeV, consistent with the plot. The bulk value checks: 1.764 kB × 9.2 K = 1.764 × 0.08617 meV/K × 9.2 K = 1.398 meV, matching the label. Fig. 2a's Δ(x) in the Nb is ≈16 K in temperature units, again 1.764 × 9.2 K. The trend (gap falling toward Δ_Al with thickness, reaching Nb's value for 1 nm) is what the Usadel model gives for a thin, low-gap layer on a thick, high-gap layer. The interface is described as "clean" but the value of RB (or γB) used is not stated (P-53), and no code is given (P-2), so the numbers cannot be recomputed.

**Literature.** The framework follows [25], which solves the same equations with the same Kupriyanov-Lukichev conditions and a boundary parameter γB = RB/(ρξ) [C-006]. Brammertz et al. show for Nb-Al bilayers that the gap is uniform across a proximity-coupled bilayer and lies between the bulk values [C-007]. The same work, fitting measured gap and critical current of Nb-based junctions, needed a finite interface parameter (γBN = 2.7) [C-007]; a clean interface is therefore an assumption, not the established case for Nb/Al.

**Alternatives.** Not applicable to a calculation as such; what the calculation assumes is discussed under A-05.

**Standard practice.** The claim is stated as a calculation with literature parameters and "an assumed Nb/Al bilayer interface" (Sec. 1), which is how it is worded in the abstract ("predict"). For the claim as written this is enough. Stating RB and showing the sensitivity of the gap to it (P-53) would let readers see how firm 85% is.

**Strongest reading.** A clean-interface Usadel calculation with the Table 1 parameters gives a gap at the outer surface of a 10 nm Al layer on 120 nm Nb of about 85% of bulk Nb (92% for 5 nm). That is the claim.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 3, Fig. 2b, Table 1; C-006; C-007

### A-03: Common gap across proximity-coupled layers

**Check.** Fig. 2a shows the solid (outer Al) and dashed (outer Nb) DOS for 1 nm Al with a common onset. Brammertz et al. state that in a Nb/Al bilayer "the energy gap is the same as in the Al film" and is not position dependent [C-007]; Zhao et al. treat the multilayer with one gap and Tc [C-006, C-008]. The citation supports the statement.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-04: Literature sources of the Table 1 parameters

**Claim (verbatim).** "Al thin-film critical temperature and normal-state conductivity from Ref. [25]." (Table 1 footnotes)

**Internal evidence.** Table 1 lists Al: Tc 1.2 K, σ 1.8 × 10⁸ S/m, ξ0 1600 nm, ξ 147 nm; Nb: Tc 9.2 K, σ 1.1 × 10⁷ S/m, ξ0 38 nm, ξ 6.7 nm.

**Literature.** [25] gives Al Tc = 1.21 K and σN = 180 /µΩ m = 1.8 × 10⁸ S/m [C-006]. [31] gives Nb Tc = 9.2 K and ρ = 8.8 µΩ cm, i.e. σ = 1/(8.8 × 10⁻⁸ Ω m) = 1.14 × 10⁷ S/m [C-009]. [28] gives ξAl(0) ≈ 1.6 µm, ξNb(0) ≈ 38 nm and an effective ξAl ≈ 147 nm from TEM grain size [C-007]. The Nb ξ = 6.7 nm attributed to [32] could not be opened (C-010, unverified).

**Alternatives.** The parameters belong to other groups' films. Brammertz's 147 nm is for Al whose mean free path is grain-limited in thicker films; in 5-10 nm Al the mean free path is limited by thickness, so ξ would be shorter (about √(10 nm × 1600 nm / 3) ≈ 73 nm by the same dirty-limit expression). Brammertz also notes that for Nb the dirty limit gives ξ ≈ 23 nm, not 6.7 nm [C-007]. The paper says the parameters "may also vary" (Sec. 3) but does not bound the effect (P-55).

**Standard practice.** Literature inputs are normal for a predictive calculation; the claim is only that each value comes from the named source, which holds for every source that could be opened.

**Strongest reading.** The parameters are correctly taken from [25], [28] and [31]; the [32] value is unverified.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 1; C-006; C-007; C-009; C-010

### A-05: Strong proximitisation throughout the Al layers of the devices

**Claim (verbatim).** "demonstrating strong proximitisation throughout the Al layers" (Sec. 3, p. 8)

**Internal evidence.** Only the calculation of A-02. No property of the fabricated junction that depends on its gap is reported: no I-V gap voltage, no normal-state resistance, no Tc of the stack, no measured thickness (P-51, P-54). Indirect evidence exists: the junction still produces a power-dependent dispersive shift at 1.6 and 2 K (Fig. 5), above the Tc of bulk Al, which requires the junction to remain superconducting there.

**Literature.** For the same type of trilayer the earlier process measured 2Δ = 2.89 meV from junction I-V at 860 mK [C-002], close to twice the bulk Nb gap, so strong proximitisation in such stacks is well established. Brammertz et al. fitted a non-transparent Nb/Al interface (γBN = 2.7) to measured Nb-junction gaps [C-007], so the "clean interface" value used here is not the established one, and a finite RB lowers the induced gap.

**Alternatives.** A thicker or rougher Al layer, interdiffusion, or a non-transparent interface (P-52) would give a smaller gap than 85%; the sidewall-spacer process and residual dielectric (Sec. 2) do not affect the gap directly. Nothing in the paper excludes these, but the 2 K signature bounds the gap from below at a level well above Al's.

**Standard practice.** A careful demonstration measures the gap of the junctions actually made, as [22] did [C-002]. Here this is missing; it is needed for "demonstrating" in the device sense, not for the calculation.

**Strongest reading.** The calculation predicts strong proximitisation for a clean interface, and the persistence of a Josephson-coupled response to 2 K shows the junction gap is well above Al's. The specific 85% value for these devices is not demonstrated.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3, Fig. 2, Fig. 5; C-002; C-007
- **Would settle it:** an I-V curve (gap voltage) of a test junction from the same wafer, or the measured Tc of the stack, compared with the Usadel prediction for the fitted RB.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05 (G-03)
- Registry changes made in this phase: none
