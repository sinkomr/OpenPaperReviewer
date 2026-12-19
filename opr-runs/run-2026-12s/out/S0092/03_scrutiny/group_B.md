# Group B: Proximity-effect modelling

### B-01: Usadel prediction of an 85% gap in the 10 nm Al layer

**Claim (verbatim).** "Usadel-equation calculations using literature-based material parameters predict a proximity-enhanced gap in a 10 nm Al layer of approximately 85% of the bulk Nb value." (Abstract; Sec. 3, p. 8)

**Internal evidence.** The figure shows the result: the gap onset of the density of states at 10 nm Al on 120 nm Nb lies at ≈ 1175 ± 15 µeV in the 400 dpi crop of Fig. 2b, 84 ± 1% of Δ_Nb = 1398 µeV, so 85% is read correctly; 5 nm gives ≈ 1285 µeV (92%). Eqs. (1)-(6) and Table 1 list the inputs, except the interface resistance R_B, which is not given ("a clean Nb/Al interface"). Two checks I made. (1) Al conductivity 1.8 × 10^8 S/m equals the 180 µΩ^-1 m^-1 of Ref. [25]'s table [C-008]. (2) A thin-film Cooper-limit estimate, ln T_c,eff = (d_Nb ln T_c,Nb + d_Al ln T_c,Al)/(d_Nb + d_Al) with equal densities of states, gives T_c,eff = 7.87 K and Δ = 1.764 k_B T_c,eff = 1196 µeV, 85.5% of 1398 µeV, for 10 nm Al on 120 nm Nb, and 92.2% for 5 nm: the same numbers as the Usadel result. This is a consistency check on the number, not a test of the physics.

**Literature.** Ref. [28] was opened [C-007]: the value ξ_Al = 147 nm is an estimate for polycrystalline Al with a 40 nm TEM grain size, and [28] states that the dirty-limit condition is not actually valid for such films; its interface parameters for Nb/Al were obtained by fitting a measured gap and critical current (γ_BN = 2.7 in its example), not assumed clean. Ref. [32] (Nb ξ = 6.7 nm) is behind a paywall and was not opened.

**Alternatives.** The prediction depends on the assumed transparent interface: a finite R_B lowers the Al gap. No sensitivity scan over R_B, σ, ξ or thickness is shown. The paper states that conductivities and coherence lengths "may also vary" (p. 8).

**Standard practice.** A calculation like this would normally be checked against a measured T_c or tunnelling gap of the same stack, or at least shown for a range of interface transparency (P-24). Neither is done. The claim as worded is about what the calculation predicts with literature parameters and an assumed interface, and the abstract and p. 3 say so.

**Strongest reading.** With the stated parameters and a transparent interface, the calculated gap in 10 nm Al on 120 nm Nb is ≈ 85% of the bulk Nb gap. Whether the fabricated devices realise it is not tested here.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, Table 1, p. 7-8; C-007; C-008
- **Summary:** the calculated number is read correctly and independently reproduced to within 1%, under an unreported, assumed interface

### B-02: gaps of 92% and 85% at 5 nm and 10 nm, "strong proximitisation"

**Claim (verbatim).** "At the Al thicknesses of approximately 5 nm and 10 nm used in this study, the calculated energy gaps remain approximately 92% and 85% of the bulk Nb gap, respectively, demonstrating strong proximitisation throughout the Al layers." (Sec. 3, p. 8)

**Internal evidence.** The 10 nm value is B-01. The 92% value is for 5 nm Al on 120 nm Nb. In the junction, the 5 nm layer lies under the 50 nm Nb counterelectrode M2 (with the 200 nm wiring layer on top only where contacted), not under 120 nm Nb. The paper says so: the bilayer calculation "estimates the proximitisation of each electrode rather than modelling the complete junction stack" (p. 7). With the same Cooper-limit estimate, 5 nm Al under 50 nm Nb gives ≈ 1160 µeV, ≈ 83% (my approximation, not a Usadel result). The words "demonstrating ... throughout the Al layers" go beyond a calculation for a different geometry.

**Alternatives.** None needed beyond B-01; the geometry difference is the issue.

**Standard practice.** Model the actual M2 thickness for the 5 nm side (P-24).

**Strongest reading.** For 120 nm Nb the calculated gaps are 92% (5 nm Al) and 85% (10 nm Al) of the Nb gap; the top electrode of the device was not modelled, and its gap is probably lower than 92%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, p. 7, Fig. 2b
- **Would settle it:** a Usadel calculation with 50 nm Nb on the 5 nm Al layer
- **Summary:** the 92% figure is for a thicker Nb layer than the device's counterelectrode, as the paper partly says

### B-03: a gap much larger than bare Al in the multilayer devices

**Check.** The calculation (Fig. 2b: ≈ 1175 µeV against Δ_Al = 182 µeV) and Ref. [22] [C-004], whose abstract reports that the higher gap energy "results in reduced quasiparticle sensitivity above 0.16 K", support a gap far above that of bare Al for Nb trilayer junctions generally. Ref. [24] was not opened. In this paper the gap of the fabricated stack is not measured (no T_c, tunnelling or I-V data). Alternative: the gap of an actual stack with a lossy interface could be lower; the paper says so for the model on p. 8.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; C-004
- **Summary:** supported by the calculation and Ref. [22], but not measured on these devices

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01 (D-03, B-03), B-03 (G-02)
- Registry changes made in this phase: none
