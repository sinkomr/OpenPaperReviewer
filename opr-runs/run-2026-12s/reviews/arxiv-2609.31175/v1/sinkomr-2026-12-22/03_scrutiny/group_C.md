# Scrutiny, group C: Conduction analysis and mechanism

### C-01: Power-law exponents

**Claim (verbatim).** "For negative cycle, with increasing voltage till |V | ∼ 0.5 V, a n = 1.2 suggests an Ohmic-like conduction." (Sec. III.B, p.6, Fig. 6a,b)

**Internal evidence.** The red lines follow the data over their short ranges. Several segments span less than a factor two in voltage; no uncertainty or range criterion is given; the negative up-branch between 1.2 and 3.4 V has no exponent.

**Literature.** None.

**Alternatives.** A smooth curve gives a continuum of local slopes.

**Standard practice.** P-2, P-5.

**Strongest reading.** Low-voltage conduction on the up branch is near-linear and steepens at intermediate voltage.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a,b
- **Would settle it:** Local slope d ln I/d ln V against V.
- **Summary:** Exponents describe short segments without uncertainties; 1.2-3.4 V is left unfitted.

### C-02: Ohmic and SCLC mechanisms

**Claim (verbatim).** "Our analysis reveals that the charge conduction in low voltage regime follows Ohmic and SCLC type mechanism" (Conclusion, p.8)

**Internal evidence.** Segments with n near 1 and n from 2.4 to 5.9 are shown. Return branches give 0.7, 1.6 and 1.5, which the SCLC picture does not explain. No thickness or temperature dependence is measured.

**Literature.** Exponential trap distributions give steep power laws under space-charge limitation [C-011].

**Alternatives.** Barrier-limited injection, series barriers in LSMO/SiOx/Si, heating and charging give similar curvature.

**Standard practice.** P-4, P-6: thickness and temperature scaling are the usual tests; needed for the mechanism.

**Strongest reading.** The up-branch data resemble the SCLC pattern.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a,b; Sec. III.B
- **Would settle it:** I-V against SMO thickness and temperature.
- **Summary:** Power-law segments are consistent with SCLC but do not identify it.

### C-03: Trap-free SCLC after switching

**Claim (verbatim).** "Above the RS switching voltage (3.4 - 5.0) V, we get n nearly 2, suggesting a trap-free SCLC behavior." (Sec. III.B, p.7)

**Internal evidence.** n = 2.2 is fitted from 3.4 to 5.0 V; the return sweep over the same range gives 1.5.

**Literature.** Ref. 50 is a different stack.

**Alternatives.** Ohmic plus another parallel path gives intermediate exponents.

**Standard practice.** P-6.

**Strongest reading.** Current after the step rises faster than linearly.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6a
- **Would settle it:** Thickness scaling (V^2/d^3) after switching.
- **Summary:** One exponent over a factor 1.5 in voltage cannot identify trap-free SCLC.

### C-04: Schottky conduction at high field

**Claim (verbatim).** "in high voltage regime Schottky behavior is observed." (Conclusion, p.8; Sec. III.B, Fig. 6c,d)

**Internal evidence.** High-field tails are linear in ln I vs V^1/2 over |V| of about 3-5 V. From my reading of the lines, with d = 70 nm, T = 300 K and uniform field, eps_r = q/[4 pi eps0 d (s kT/q)^2] gives about 7 (negative up), 16 (negative down) and 29 (positive) for slopes s = 2.15, 1.38, 1.03 V^-1/2. The positive data are also fitted as I proportional to V (Fig. 6b).

**Literature.** A Schottky fit is normally checked against eps_r = n^2 [C-003].

**Alternatives.** Ohmic or Poole-Frenkel conduction fits a short range equally well. A thinner barrier region would raise eps_r further.

**Standard practice.** P-13. n of SMO is not given; the check needs it.

**Strongest reading.** The high-field data can be fitted by a Schottky form.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6c,d; C-003
- **Would settle it:** Temperature-dependent I-V and a Richardson plot, with the dielectric constant compared with n^2.
- **Summary:** Linearity over a narrow range is not diagnostic; slopes imply inconsistent dielectric constants.

### C-05: Disorder and trap bands

**Claim (verbatim).** "the observed I-V behavior is sensitive to substrate-induced interfacial disorder and formation of trap bands within bandgap of SrMnO3" (Abstract; Sec. III.B, Fig. 7)

**Internal evidence.** No measurement probes the interfaces, defect density or trap energies. Fig. 7 is a schematic. No separate SMO reflection or mode is identified (A-05, A-10).

**Literature.** No outside evidence offered for this system.

**Alternatives.** Switching at the Si/LSMO interface or its native oxide, current through the Si substrate, contact barriers, ion migration or filaments at either electrode: none is excluded. No LSMO/Si control without SMO.

**Standard practice.** P-3, P-4.

**Strongest reading.** The I-V curves are compatible with trap-affected transport somewhere in the series path.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 1, 6, 7
- **Would settle it:** Control devices (LSMO/Si and contacts without SMO), area and thickness series, and interface TEM.
- **Summary:** Neither interfacial disorder nor traps in SMO are measured or varied.

### C-06: Fermi-level matching at switching

**Claim (verbatim).** "This gives a matching of Fermi level of SMO and LSMO, hence a RS is realized from HRS to LRS." (Sec. III.B, p.7, Fig. 7b)

**Internal evidence.** The Mott-limit trap-band picture is asserted; no carrier or trap density is estimated. Joined metal and insulator share an equilibrium Fermi level, so a zero-bias "mismatch" needs a barrier argument that is not given.

**Literature.** None.

**Alternatives.** Filament formation, vacancy drift, interface redox.

**Standard practice.** P-4.

**Strongest reading.** A hypothesis to test.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: Fig. 7
- **Would settle it:** Band alignment by photoemission and an estimate of trap density against the injected charge.
- **Summary:** A qualitative schematic with no calculation or measurement of band alignment.

### C-07: Origin of polarity asymmetry

**Claim (verbatim).** "These indicate a reduced charge injection during positive bias because bottom LSMO electrode experiences a diminished electric field." (Sec. III.B, p.8)

**Internal evidence.** The same two LSMO electrodes give symmetric curves on STO and LAO, so the trilayer alone does not explain the asymmetry.

**Literature.** None.

**Alternatives.** A rectifying element at the Si interface or in the substrate.

**Standard practice.** P-4.

**Strongest reading.** The asymmetry is specific to the Si-based sample.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III.B; Fig. 2
- **Would settle it:** Separate contacts to measure the bottom LSMO/Si path.
- **Summary:** Field distribution is neither measured nor modelled.

### C-08: Trap-limited SCLC without conduction band

**Claim (verbatim).** "These traps usually stay within the band-gap of insulator where the charge conduction rather happens through tunneling without involving the conduction band." (Sec. III.B, p.7)

**Internal evidence.** The Mark-Helfrich law quoted next describes injected carriers partly immobilised in traps. The text also defines l = Tt/T as a ratio of traps to free carriers, which its own formula does not say.

**Literature.** Ref. 52 abstract describes space-charge-limited currents with an exponential trap distribution [C-011]; refs 50, 51 not used to judge this. Judgement from recollection.

**Alternatives.** None.

**Standard practice.** Not applicable.

**Strongest reading.** Traps lie in the gap.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. III.B
- **Would settle it:** Cite a source for tunnelling-only transport or rephrase.
- **Summary:** This differs from the trapping model the paper then applies, in which carriers move in a band and are trapped.

### C-09: SMO structure and Neel temperature citation

**Claim (verbatim).** "the most commonly occurring SMO phase is 4H-hexagonal (space group P63 /mmc, lattice parameters a = b = 5.454 Å and c = 9.092 Å) with AFM transition temperature TN ∼ 280 K." (Introduction, p.2)

**Internal evidence.** Background statement.

**Literature.** Ref. 27 states that SrMnO3 is hexagonal [C-005]. Ref. 29 is titled on parametric excitation in microscopic magnetic dots [C-012], which does not bear on SrMnO3; only its record was read.

**Alternatives.** None.

**Standard practice.** Not applicable.

**Strongest reading.** 4H SrMnO3 is hexagonal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** C-005; C-012
- **Would settle it:** Replace ref. 29.
- **Summary:** Ref 29 is a paper on magnetic dots; ref 27 supports the hexagonal structure.

## Group C summary

- Verdicts: 0 Supported, 4 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05
- Registry changes made in this phase: none
