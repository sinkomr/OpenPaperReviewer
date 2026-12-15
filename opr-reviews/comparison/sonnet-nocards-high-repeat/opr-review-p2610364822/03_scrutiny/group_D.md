# Group D: Quantitative analysis (coherence length, penetration depth, resistivity, coupling energy)

Sources used in this group: C-001 (Finnemore, abstract). The books cited for the formulas ([36], [38], [40], [41], [43]) were not obtainable; the recomputations are in 07_verification.md section 2.

### D-01: BCS coherence length estimate

**Claim (verbatim).** "Thus, from the calculation made in 8 we come to a value inξ ≈ 1220 Å, which is a typical value for LTSC's." (Sec II.II, Eqs 6-8)

**Internal evidence.** Eq 6 is ξ = ħvF/(πΔ) with Δ = 1.76 kBTc and vF = 1e8 cm/s. Recomputed with those inputs (ħ) at Tc = 8.2 K: ξ = 168 nm and ξ·Tc = 1.38 μm K, against the paper's ξ·Tc ≈ 1 μm K and 122 nm. With h in place of ħ (as printed) the value is 1.06 μm. The inputs have no uncertainty, vF is called "renormalized" without a source other than [36], and Eq 13 gives 187.5 Å (18.75 nm) for the Ginzburg-Landau length of the same grains, a factor 6.5 smaller; the paper does not reconcile the two (see D-05).

**Literature.** [36] and [32] not opened.

**Alternatives.** The BCS length is a clean-limit zero-temperature quantity; the GL length from Hc2 includes disorder and temperature; both are legitimate but different, and the paper treats them as the same ξ.

**Standard practice.** Quote ξ0 (BCS) and ξGL(T) as different quantities with uncertainties (P-3, P-4).

**Strongest reading.** The estimate is an order of magnitude, 100-170 nm for the stated inputs.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs 6-8, 13 (recomputed)
- **Would settle it:** Stating vF with a source and an uncertainty, and separating ξ0 from ξGL.

### D-02: Coherence length at TcJ

**Claim (verbatim).** "thus, we found the value ξ ( T CJ ) ≈ 1430 Å , for the granular coupling temperature" (Sec II.II, Eqs 9-10)

**Check.** Eq 7 (ξ·Tc = constant) follows from ξ0 ∝ ħvF/Δ(0) ∝ 1/Tc, where Tc is the pairing temperature of the material. TcJ = 7.01 K is the temperature at which intergranular coherence sets in, not a gap temperature of any grain; substituting it into Eq 7 gives a number without a defined meaning, and it is quoted as a "ξ(T)" at a temperature, whereas the BCS ξ(T) diverges at the grain Tc, not at TcJ. The result 143 nm is just 1/7.01 K rescaled.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs 9-10
- **Would settle it:** An independent determination of a length scale at TcJ (for example the temperature dependence of Hc2J).

### D-03: "21 A greater than pure Nb"

**Claim (verbatim).** "is 21 Ågreater than the coherence length from bulk pure Nb to samples Cu10wt%Nb-10-01 and Cu20wt%Nb-11-02" (Sec II.II p17)

**Check.** Eqs 8 and 10 give 1220 Å and 1430 Å; the difference is 210 Å, not 21 Å. The 1220 Å value is the paper's own estimate for the samples (Eq 8), not a pure-Nb value.

- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Eqs 8 and 10
- **Would settle it:** Correcting the arithmetic and the comparison value.

### D-04: Coherence lengths from Hc2 and Hc2J

**Claim (verbatim).** "Thus, in the region H C 2 ( T =2 K ) we haveξ 2(T)=187.5Å" (Sec II.II, Eqs 11-14)

**Internal evidence.** Eq 12 is Φ0/(2πHc2) with a temperature factor; Eq 11 writes the same relation as Hc1J, which is the Hc2 relation. Recomputed with Φ0 = 2.0678e-7 G cm^2: ξ = 148 Å (no factor) or 144 Å (with a factor sqrt(1 - t^2), t = 2/8.2); the paper's 187.5 Å does not follow. For Hc2J = 199.25 Oe: 1285 Å (no factor), 1246 Å (same factor), matching the paper's 1248 Å. The use of Hc2J as an upper critical field of a coherence length of the intergranular network is not derived.

**Literature.** [36], [37] not opened.

**Alternatives.** Different temperature factors; the printed equation is partly lost in the PDF text.

**Standard practice.** Give the equation used and propagate uncertainty (P-4, P-17).

**Strongest reading.** ξ about 145 Å from Hc2 and about 1250 Å from Hc2J on the stated inputs.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs 11-14 (recomputed)
- **Would settle it:** The exact equation and a worked example.

### D-05: Penetration depth and kappa

**Claim (verbatim).** "ξ ( T =2 K ) =187.5 Åand λ ( T =2 K ) =535.94 Å, we can then find the value of κ" (Sec II.II, Eqs 15-18)

**Internal evidence.** λ0 is the mean of a free-electron estimate (600 Å in the paper; recomputed 531 Å with n = 1e22 cm^-3) and the tabulated 470 Å (Table 2), giving 535 Å (or 500 Å with 531 Å); averaging an estimate with a literature value is not a sample-specific measurement. Eq 17 prints "53,594 nm ≈ 53.594 nm" (the intended value is 53.594 nm, i.e. 535.94 Å, which is what Eq 16 gives, arithmetic correct). κ = 535.94/187.5 = 2.858 is arithmetic correct for these inputs. With the paper's own ξ = 1220 Å (Eq 8) κ would be 0.44; with ξ = 144-148 Å (recomputed Eq 13) it would be 3.6-3.7. The value of κ spans a factor of eight depending on which of the paper's ξ is used.

**Literature.** Table 2 values are from [38], [39], not opened.

**Alternatives.** Not applicable.

**Standard practice.** Report κ with an uncertainty from the stated spread of ξ.

**Strongest reading.** κ is of order 1 to 4 for the sample, depending on the coherence length used.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs 8, 13, 15-18 (recomputed)
- **Would settle it:** A single stated ξ with uncertainty and a measured λ.

### D-06: Small differences from pure Nb

**Claim (verbatim).** "we will realize that there are very small differences in the values ofλ ( T ) ξ ( T )and κ ( T )" (Sec II.II p19)

**Check.** The paper's κ = 2.858 and ξ = 187.5 Å (or 1220 Å) are compared with pure Nb from [36] and [38]. C-001 (Finnemore et al., abstract opened) describes high-purity Nb magnetisation as "like those associated with a type-II superconductor with κ ~ 1". κ = 2.86 is about three times that value, so "very small differences" does not hold for κ on the paper's own numbers; the paper's λ (536 Å) is 14% above its Table 2 Nb value (470 Å), and its two ξ values (187.5 Å and 1220 Å) differ from each other by 6.5. The pure-Nb ξ is not quoted in the paper.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; paper: Eq 18, Table 2
- **Would settle it:** A table of λ, ξ, κ for the sample and pure Nb with sources.

### D-07: Imperfections have no impact

**Claim (verbatim).** "imperfections (or singularities) such as defects, grain boundaries, dislocations and defects on atomic scale have no impact whatsoever on the consistency of superconductivity in the samples Cuxwt%Nb studied in this work" (Sec II.II p7-8)

**Internal evidence.** The argument (Eqs 4-5) is that the energy to destroy the Cooper-pair condensate in a coherence volume ξ^3 is about 1 eV (recomputed 2 eV; 1 eV with an extra factor 1/2), much larger than Δ or kBT. A large condensation energy per coherence volume does not imply that defects do not matter: defects act through local suppression of Δ, scattering and Tc, and the paper's own physics is that grain boundaries and the Cu barrier set the lower transition TcJ < Tc and the extrinsic properties that "are strongly dependent on the conditions of preparation" (same section). The Tc of 8.2 K (versus 9.25 K, B-03) is attributed to dissolved Cu.

**Literature.** Not needed.

**Alternatives.** The statement may be meant for the intragranular coherence in the bulk of a grain.

**Standard practice.** A claim of "no impact whatsoever" needs a comparison of samples with different defect densities.

**Strongest reading.** The pair condensation energy in a grain volume is large compared to kBT; the stated consequence is not derived.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs 4-5 versus Sec II.II
- **Would settle it:** Not applicable beyond rewording.

### D-08: Maxwell estimate of alloy resistivity

**Claim (verbatim).** "ρ_alloy(Cux20%Nb) = ρ_Cu (1 − 3f) = (2.12 × 10^-9 Ω cm) × [1 − (3 × 0.2)] = 8.48 × 10^-10 Ω cm" (Sec II.III Eq 26)

**Internal evidence.** The arithmetic is right (2.12e-9 x 0.4). But 1 - 3f is the first-order small-f form of Maxwell's formula for ρ1 = 0; the exact expression from Eq 22 is (1 - f)/(1 + 2f) = 0.571 for f = 0.2, giving 1.21e-9 Ohm cm; f is taken as the Nb weight fraction (0.2) where the volume fraction is 0.207. The formula assumes isolated spherical inclusions; at the grain density discussed in A-02 a connected superconducting network would short-circuit the Cu. The comparison that follows is with 1e-24 Ohm cm (C-08), not with the measurement: the normal-state R = 1.56e-4 Ohm (Fig 14b) on the stated geometry (L = 0.4 cm, cross-section 0.2 x 0.01 cm^2, taps assumed at the ends) implies 7.8e-7 Ohm cm, 370 times the Cu value used and 920 times the Maxwell estimate; the paper does not mention this. [42] is a web page.

**Literature.** Not opened ([41], [42]).

**Alternatives.** Grain-boundary and impurity scattering raise the Cu resistivity above that of pure Cu; the voltage tap spacing may be shorter than L.

**Standard practice.** Compare calculated and measured normal-state resistivity (P-17).

**Strongest reading.** For Cu with isolated Nb inclusions the low-field resistivity near Tc would be roughly 0.6 of the Cu value; the measured value is far larger.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs 21-26, Fig 14b (recomputed)
- **Would settle it:** A normal-state resistivity from the geometry and tap spacing versus the Cu reference.

### D-09: Cubic temperature dependence explains the mismatch

**Claim (verbatim).** "in normal metals such as Cu and other metals, the dependence of the resistance (resistivity) with temperature, for temperature values considered low, is cubic as suggested by Debbye's theory [43], and not linear as suggested by Maxwell" (Sec II.III p23)

**Check.** The two numbers compared (1e-24 Ohm cm, a book bound for the superconducting state, and 8.48e-10 Ohm cm, a normal-state Cu estimate) differ by 14 orders of magnitude for a reason that has nothing to do with the temperature exponent: one refers to the superconducting state, the other to the normal conductor between Nb inclusions. Maxwell's mixing formula contains no temperature dependence, so it is not "linear" in T. No temperature-dependent resistivity is analysed. (From recollection and not relied on: the low-temperature phonon resistivity of simple metals follows the Bloch-Grüneisen law, T^5, not T^3; the verdict does not depend on this.)

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec II.III p21-23
- **Would settle it:** Removing the explanation.

### D-10: Coupling energy from the M(T) data

**Claim (verbatim).** "1.0093 × 10^-22 J ≤ E_J^{MxT} ≤ 1.0549 × 10^-22 J" (Sec III, Eq 36)

**Internal evidence.** Eqs 32-33 use TcJ^{MxT} = 7.31 K and 7.64 K "for dc magnetic fields 15 Oe ≤ H ≤ 150 Oe". The paper's own Figs 1-2 label TcJ for those fields as 7.01, 6.8, 6.6 and 6.5 K, while 7.31-7.64 K are the bulk Tc(H) values of the ac data in Figs 3-6 (T_C(H) = 7.31-7.64 K, text p10). The arithmetic is correct (kB x 7.31 K = 1.0093e-22 J; x 7.64 K = 1.0549e-22 J); with the labelled values 6.5-7.01 K the range would be 0.90-0.97e-22 J. The text says the estimate is "for the sample Cu20wt%Nb" using "figures 1 and 2", which show Cu10wt%Nb. E_J = kBTcJ is an equality of scales, not a measurement of a coupling energy; no junction Ic enters, and the nominal E_J = Φ0 Ic/2π with the sample Ic (156 mA) would not apply to one junction.

**Literature.** [36], [39] not opened.

**Alternatives.** The 7.31-7.64 K temperatures may have been used deliberately; the text does not say so.

**Standard practice.** One consistent set of temperatures, with uncertainty (P-16, P-17).

**Strongest reading.** The thermal energy at the intergranular transition is about 0.9-1.1e-22 J.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs 1-2 versus Eqs 32-33; Sec III p27
- **Would settle it:** Restating TcJ for each field with the figure it comes from.

### D-11: Grain radius much larger than lambda

**Check.** Grain radii of 0.2-0.5 μm or more (from sizes in A-01) against λ = 54 nm (Eq 17): at least four times larger on the paper's numbers; "≫" is a fair description for a 0.5 μm radius.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group D summary

- Verdicts: 1 Supported, 4 Partially Supported, 3 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01 (D-02, D-03), D-04 (D-05), D-08 and C-08 (D-09)
- Registry changes made in this phase: none
