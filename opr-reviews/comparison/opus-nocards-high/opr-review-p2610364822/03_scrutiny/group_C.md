# Group C: Derived superconducting parameters

Re-read before this group: Sec II.II pp.7–8 (Eqs 4–5), pp.15–19 (Eqs 6–18, Table 2), Sec II.III p.21, Sec III pp.26–27 (Eqs 31–37). Calculations in `07_verification.md` §2.

### C-01: defects have "no impact whatsoever"

**Claim (verbatim).** "in our view, imperfections (or singularities) such as defects, grain boundaries, dislocations and defects on atomic scale have no impact whatsoever on the consistency of superconductivity in the samples Cuxwt%Nb studied in this work" (Sec II.II, p.8)

**Internal evidence.** The basis is Eq 5, U ≈ n(Δ/EF)ξ³Δ ≈ 1 eV (recomputed with the stated inputs: 10²² cm⁻³ × 2×10⁻⁴ × 10⁻¹⁵ cm³ × 1 meV = 2 eV; same order). A condensation energy per coherence volume large compared with kBT says nothing about whether grain boundaries suppress coupling. The paper's own argument elsewhere is the opposite: the intergranular coupling sets TcJ and "the largest [current] … is determined by the critical inter-granular current … limited by its weakest link" (p.11), and Sec III treats Cu barriers between grains as the disorder that controls coherence. So the paper's own analysis contradicts the claim (P-14).

**Literature.** C-002, C-005: coherence of granular superconductors is controlled by intergrain contacts, which is the premise of the model the paper uses.

**Strongest reading.** The condensation energy per coherence volume is of order eV, much larger than kBTc.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec II.II p.8, p.11; Sec III; C-002
- **Would settle it:** a stated, testable form of the claim (e.g. Tc of the grains independent of defect density), with data.

### C-02: ξ ≈ 1220 Å "typical"

**Claim (verbatim).** "Thus, from the calculation made in 8 we come to a value inξ ≈ 1220 Å, which is a typical value for LTSC's." (Sec II.II, p.17)

**Internal evidence.** Eq 6 is written ξ = hvF/πΔ; the BCS form is ħvF/πΔ. With ħ, vF = 10⁸ cm/s and Δ = 1.764kBTc, ξ·Tc = 1.38 μm·K (with h, 8.7 μm·K); the paper rounds to 1 μm·K, giving 122 nm at 8.2 K. This is a clean-limit estimate from a generic free-electron velocity, not a property derived from the samples. The paper's own Hc2 = 15 kOe gives ξ(2 K) ≈ 15–19 nm (C-04), a factor 6–8 smaller, which is the dirty-limit behaviour expected for Nb with Cu or other impurities; the paper does not reconcile the two (P-16, P-28).

**Literature.** For pure Nb, the two-band average BCS coherence length is ξ0 = 98 nm and the Fermi velocity ≈ 7×10⁷ cm/s (C-013), so 122 nm is of the right order for clean Nb.

**Strongest reading.** The clean-limit BCS coherence length of Nb-like grains is of order 100 nm; the coherence length in these samples is not established by this estimate.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs 6–8; Eq 13; C-013
- **Would settle it:** ξ from the measured Hc2 slope near Tc, with the mean free path from the normal-state resistivity of the grains.

### C-03: ξ(TcJ) = 1430 Å, "21 Å greater"

**Claim (verbatim).** "thus, we found the value ξ ( T CJ ) ≈ 1430 Å , for the granular coupling temperature, which It is 21 Ågreater than the coherence length from bulk pure Nb to samples Cu10wt%Nb-10-01 and Cu20wt%Nb-11-02." (Sec II.II, p.17)

**Internal evidence.** 1430 − 1220 = 210 Å, not 21 Å; and 1220 Å is the paper's estimate for its Cu–Nb samples (Eq 8), not for bulk pure Nb. Applying ξ0 ∝ 1/Tc to TcJ, a coupling (phase-ordering) temperature and not a pairing temperature, has no basis in BCS theory; the grains still have Tc ≈ 7.4–8.2 K at TcJ (P-17).

**Strongest reading.** 1/7.01 K × 1 μm·K = 0.143 μm is arithmetically right; its meaning is not established.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs 8–10
- **Would settle it:** a justification for using TcJ in a BCS coherence-length formula.

### C-04: ξ(2 K) = 187.5 Å and ξJ(2 K) = 1248 Å

**Claim (verbatim).** "Thus, in the region H C 2 ( T =2 K ) we haveξ 2(T)=187.5Å … Thus, in the region H C 2 ( T =2 K ) we haveξ J ( T =2 K ) =1248 Å ." (Sec II.II, p.18)

**Internal evidence.** Eq 12 reads ξ² = Φ0/(2πHc2(T)) with a factor (1 − T/Tc) whose placement is garbled in the PDF. Recomputed with Φ0 = 2.0678×10⁻⁷ G cm²: Hc2 = 15 kOe gives ξ = 148 Å (no factor), 129 Å (×(1 − T/Tc)) or 170 Å (÷(1 − T/Tc)); none gives 187.5 Å (which would need Hc2 ≈ 9.4 kOe). Hc2J = 199.25 Oe gives 1285, 1118 or 1478 Å, not 1248 Å. Using Hc2J, the field at which an intergranular feature ends, in the GL upper-critical-field formula has no stated justification. No uncertainty (P-4, P-17).

**Strongest reading.** Hc2(2 K) = 15 kOe implies a GL coherence length of 13–17 nm at 2 K.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs 12–14; Fig 12
- **Would settle it:** the equation as used, with each input, so that 187.5 Å and 1248 Å can be reproduced.

### C-05: λ(2 K) = 535.94 Å

**Claim (verbatim).** "So wewill use the mean of these two values: λ 0 =535 Å ." with "Thus, we estimate for the sample Cux20%Nb-11-02 at T =2 K … λ ( T =2 K ) =535.94 Å" (Sec II.II, p.19)

**Internal evidence.** λ0 is the average of a free-electron London estimate (600 Å; recomputed with CGS e = 4.80×10⁻¹⁰ esu and m = 10⁻²⁷ g: 557 Å; the paper writes e in coulombs) and the Table 2 value for pure Nb (470 Å). Nothing in it is measured on the sample. Averaging an estimate with a tabulated value is not a determination. A sample with Hc2 ≈ 15 kOe (several times that of pure Nb) is in the dirty limit, where λ is enhanced over the clean value, so the pure-Nb input is not appropriate (P-3, P-28). The temperature factor (Eq 17) is computed correctly (535 → 535.95 Å); "53,594 nm" in Eq 17 is a unit typo for 53.5 nm.

**Literature.** For pure Nb an isotropic London estimate gives ≈ 33 nm (C-013), showing how much such estimates vary with the inputs.

**Strongest reading.** λ of order 50 nm is a plausible order of magnitude; it is not a property of this sample.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs 15–17, Table 2; C-013
- **Would settle it:** a measurement of λ (e.g. from low-field ac susceptibility of separated grains or μSR), or the dirty-limit estimate from Hc2 and ρn.

### C-06: κ(2 K) ≈ 2.858

**Check.** κ = 535.94/187.5 = 2.858 is arithmetically right, but both inputs fail: λ is not a sample property (C-05) and 187.5 Å is not reproducible from Hc2 = 15 kOe (C-04; with 148 Å the ratio would be 3.6). The value has no uncertainty.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** C-04, C-05
- **Basis:** paper: Eq 18
- **Would settle it:** κ from measured Hc1, Hc2 and thermodynamic Hc of the grains.

### C-07: "very small differences" from pure Nb

**Claim (verbatim).** "Observing the value of the result of the calculation performed in equation 18 and comparing with the results for the pure Nb [38] and [36], we will realize that there are very small differences in the values ofλ ( T ) ξ ( T )and κ ( T )" (Sec II.II, p.19)

**Internal evidence.** The paper's λ is itself partly the pure-Nb value (C-05), so agreement for λ is built in. Its ξ(2 K) ≈ 19 nm and κ ≈ 2.9 rest on Hc2 = 15 kOe.

**Literature.** Prozorov, Zarea and Sauls (C-013, full text) give for pure Nb: Tc = 9.33 K, reported Hc2(0) "3 − 5 kOe", two-band BCS ξ0 = 98 nm, and κ near or below the type-I/type-II boundary (κ(0) ≈ 0.36 in an isotropic estimate), noting that disorder raises Hc2 and moves Nb to type II. The paper's Hc2 (15 kOe, ≈ 3–5× pure Nb), ξ (≈ 5× smaller than ξ0) and κ (≈ 3, versus ≲ 1) differ substantially from pure Nb, in the direction of strong scattering. The cited [36] and [38] are books not reachable in this run.

**Alternatives.** The grains are disordered (dirty-limit) Nb; this is the ordinary explanation and it contradicts "very small differences".

**Strongest reading.** The Nb grains are superconducting Nb, but in a strongly disordered state compared with pure Nb.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs 13–18, Fig 12; C-013
- **Would settle it:** a table of the sample's values next to pure-Nb values with sources and uncertainties.

### C-08: Tc reduced by Cu dissolved in Nb

**Claim (verbatim).** "this value different from the volumetric transition temperature of Nb(T c − Bulk =9.25 K ) pure because there is, in the case of samples Cuxwt%Nb an amount of Cu dissolved in Nb (also possible Nb dissolved in Cu)." (Sec II.III, p.21)

**Internal evidence.** No composition of the grains is measured (EDS deferred, A-08). The paper's own phase-diagram discussion puts the solubility of Cu in Nb near 1100 °C at about 0.07 wt% (p.4, p.19), and does not show that so little Cu lowers Tc by ≈ 1 K. Nor do the magnetic onsets (7.3–7.6 K) give the same ΔTc as the resistive onset (8.2 K), so ΔTc itself depends on the technique (B-03). The melting and annealing atmospheres are not stated, so interstitial impurities cannot be judged (P-8).

**Literature.** Disorder in Nb raises Hc2 and changes κ (C-013); Roberge and Fihey (C-006) discuss superconductivity in Cu–Nb in terms of Nb connectivity. Neither tests the Cu-in-Nb explanation.

**Alternatives.** Interstitial O/N/H uptake during arc/RF melting and annealing; strain; proximity suppression at Nb/Cu interfaces of small grains; none excluded.

**Strongest reading.** The grains' Tc is below that of pure Nb; the cause is not identified.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec II.I p.4; Sec II.II p.19; Sec II.III p.21; C-013
- **Would settle it:** the composition (including interstitials) of the Nb grains, and Tc of a Nb reference melted and annealed the same way.

### C-09: Tc of bulk Nb = (9.25 ± 2.02) K [1]

**Check.** The central value agrees with pure Nb (Tc = 9.33 K in C-013), but an uncertainty of ±2.02 K on the Tc of an element is not credible and is not explained, and Ref. [1] (Kamerlingh Onnes's 1911/1922 Leiden communications, no identifier, not opened) is cited for it; its title concerns the lowest temperatures obtained, not niobium. The value 9.25 K is used for ΔTc (C-08).

- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Sec II.I p.3; C-013
- **Would settle it:** a modern source for Tc of pure Nb, without the ±2.02 K.

### C-10: EJ^MXT from TcJ^MXT = 7.31–7.64 K

**Claim (verbatim).** "T cJ ( H ) ⟹ 7.31 K ≤ T cJ ( H ) ≤ 7.64 K : For dc magnetic fields 15 Oe ≤ H appl ≤ 150 Oe andusing equation 31 we will have" (Sec III, p.27)

**Internal evidence.** In Figs 1–2 (M×T, 15–150 Oe) the TcJ labels are 7.01, 6.8, 6.6, 6.5 K. The numbers 7.31 and 7.64 K are the χac Tc(H) labels at 5 and 1 Oe (Figs 6, 3), i.e. the upper onset of the other sample. So the EJ^MXT range (Eqs 32–33, 1.009–1.055×10⁻²² J) is computed from the wrong transition (P-16). Recomputed with the Fig 1–2 values: kB × (6.5–7.01 K) = 0.897–0.968×10⁻²² J. The multiplication itself is right (1.3807×10⁻²³ × 7.31 = 1.0093×10⁻²²). EJ ≈ kBTcJ is an order-of-magnitude criterion and the "range" carries no uncertainty. "kB = … 0,0862 MeV K" should be meV/K (Cosmetic).

**Strongest reading.** EJ ≈ 0.9–0.97×10⁻²² J from the M×T TcJ values, similar to the χ estimate (0.88–0.95×10⁻²² J); the distinction the paper draws between the two ranges is an artefact of the mislabelled input.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs 1–6; Eqs 32–37
- **Would settle it:** the TcJ values intended for Eqs 32–33.

## Group C summary

- Verdicts: 0 Supported, 3 Partially Supported, 3 Unsupported, 4 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none of the headline claims depend on group C
- Registry changes made in this phase: none
