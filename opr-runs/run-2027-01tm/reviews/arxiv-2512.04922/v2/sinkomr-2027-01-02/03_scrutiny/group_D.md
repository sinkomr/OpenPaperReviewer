# Phase 3: Group D, Weak antilocalisation and spin-orbit analysis

### D-01: Positive magnetoresistance is weak antilocalisation

**Check.** A sharp low-field positive cusp at 2 K in all three films is the standard signature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Summary:** A sharp low-field positive cusp at 2 K in all three films is the standard signature.

### D-02: Diffusion coefficient from a combined theory

**Claim (verbatim).** "we have taken the approach of combining both theories and use the LHC expressions to obtain the diffusion coefficient" (Sec. IV)

**Internal evidence.** D = v_F^2 tau_0/(2+2λ+(5/4)λ^2) with l = v_F tau_0 gives D/(l^2/2tau_0) = 1/(1+λ+0.625λ^2). From Table 1 this ratio is 58.8/122.0 = 0.48, 102.2/212.4 = 0.48, 112.2/245.7 = 0.46, hence λ = 0.74, 0.74, 0.79. λ thus changes by under 8 % while tau_so changes by up to a factor 2. The implied v_F = l/tau_0 = 7.4, 7.4, 9.3x10^5 m/s is not discussed.

**Literature.** The formula was not found in a web search; the reference is the literal text [ref].

**Alternatives.** The standard D = v_F^2 tau_0/2 is about twice these values and would shorten every tau_so by about half (tau_so = l_so^2/D), leaving their ratios nearly unchanged.

**Standard practice.** A cited, derivable formula with all inputs (P-2, P-15).

**Strongest reading.** D values are about 0.47 of the usual two-dimensional estimate, by a procedure that cannot be reproduced.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 6 "[ref]", Table 1
- **Would settle it:** The reference, λ and v_F for each film, and results with the standard D for comparison.
- **Summary:** The source theory is a placeholder, λ and v_F are not given, and Table 1's D values imply λ nearly equal in all films although λ is said to track the SOI.

### D-03: HLN fits determine the lifetimes

**Claim (verbatim).** "As we are interested in the SOI lifetime, we use the HLN theory to fit the MR as well, but use the LHC definition for D to obtain the lifetimes." (Sec. IV)

**Internal evidence.** B_tr = ħ/(2 e l^2) = 0.31, 0.10, 0.12 T for l = 32.8, 57.6, 52.9 nm. The plotted range is ±1 T; the fit range is not stated. The fitted B_so = ħ/(4 e D tau_so) = 0.16, 0.15, 0.17 T lies at or above B_tr for the covered films.

**Literature.** The diffusion regime requires B much smaller than B_tr [C-001]. Bi2Se3 films are often described with a prefactor counting coherent channels [C-002]; here it is fixed to one.

**Alternatives.** A different number of channels, ballistic corrections or classical MR can trade against B_so.

**Standard practice.** Fit-range test, free prefactor, or a beyond-diffusion theory (P-13, P-14, P-7).

**Strongest reading.** A low-field phase length and an order-of-magnitude spin-orbit field of 0.1-0.2 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c, Table 1; C-001; C-002
- **Would settle it:** Refit with B below B_tr, a free prefactor, and a ballistic-regime model; report how B_so moves.
- **Summary:** Curves can be fitted, but data to 1 T exceed the transport field 3-10 times, where the diffusive HLN form is not valid and where B_so is set.

### D-04: Momentum lifetime choice

**Claim (verbatim).** "In QI this is normally equated to the elastic lifetime but that is only possible where the spin-orbit lifetime is much less than the elastic lifetime" (Sec. IV)

**Internal evidence.** In HLN the rates add (B1 = B0 + B_so + B_s as the paper writes). Equating the momentum lifetime with tau_0 is accurate when 1/tau_so is much smaller than 1/tau_0, i.e. tau_so much longer.

**Literature.** Follows from the paper's own B1.

**Alternatives.** The sentence may be a slip of wording.

**Standard practice.** Corrected statement.

**Strongest reading.** tau_so and tau_0 are comparable here, so both matter.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV
- **Would settle it:** Correction or derivation.
- **Summary:** The stated condition appears inverted: spin-orbit scattering adds little to momentum relaxation when its lifetime is long, not short, compared with the elastic one.

### D-05: Bare-film spin-orbit lifetime

**Claim (verbatim).** "In Bi2Se3 the spin-orbit lifetime, so, is 0.13 ps" (Abstract)

**Internal evidence.** Table 1: 0.173 ± 0.002 ps; p. 7 repeats 0.173 ps. The abstract says 0.13 ps.

**Literature.** None needed.

**Alternatives.** An earlier analysis with another D left in the abstract.

**Standard practice.** One value throughout (P-10).

**Strongest reading.** The HLN analysis gives a lifetime of order 0.1-0.2 ps for the stated D.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1, Sec. IV
- **Would settle it:** One consistent value with its systematic uncertainty.
- **Summary:** The abstract value contradicts the 0.173 ps given in Table 1 and the text; only an order of 0.1 ps survives, conditional on D.

### D-06: Lifetime drops with overlayers

**Claim (verbatim).** "This lifetime drops further to 0.06 ps (0.09 ps) with the addition of p-n (n-p) molecular diodes" (Abstract)

**Internal evidence.** Table 1 and p. 7: p-n 0.085, n-p 0.107 ps. Both are shorter than 0.173. Ratios: 0.49 and 0.62 (Table) against 0.46 and 0.69 (abstract).

**Literature.** None needed.

**Alternatives.** The shortening follows D: tau_so = l_so^2/D with l_so nearly fixed (D-07).

**Standard practice.** Consistent numbers with systematics (P-4, P-10).

**Strongest reading.** The derived spin-orbit scattering time is shorter in covered films, about 0.6 and 0.5 of bare.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1
- **Would settle it:** Corrected abstract; systematic error budget.
- **Summary:** Table 1 gives 0.085 and 0.107 ps; a shorter fitted lifetime in covered films survives because it follows the larger D.

### D-07: Strengthened spin-orbit interaction

**Claim (verbatim).** "This strengthened spin-orbit interaction occurs even though molecules are made of light elements" (Abstract)

**Internal evidence.** l_so = 32, 33, 31 nm (Table 1); B_so = ħ/(4 e D tau_so) = 0.162, 0.150, 0.173 T, within 8 % of bare and lower for n-p. The factor 1.6-2.0 in 1/tau_so follows the factor 1.74-1.91 in D, which comes from mobility and mean free path. The magnetoresistance fit thus returns nearly the same spin-orbit field in all three films.

**Literature.** For Dyakonov-Perel relaxation with splitting Ω, 1/tau_so is proportional to Ω^2 tau, so a longer momentum lifetime raises 1/tau_so at fixed Ω and leaves B_so fixed (consistent with the (Ωτ)^2 B_tr scale in [C-001]). On that reading, Ω^2 ∝ 1/(tau_so tau_0) = 131, 120, 206 ps^-2: unchanged for n-p, about 1.6 times larger for p-n. Other mechanisms give other factors; the paper identifies none.

**Alternatives.** (1) Cleaner transport at unchanged spin splitting (DP). (2) Density change moving v_F and the Rashba splitting, possibly for p-n. (3) Fit degeneracies (D-03).

**Standard practice.** Gate or disorder series separating D from splitting; density-matched comparison (P-6, P-8).

**Strongest reading.** Covered films have a higher derived spin-orbit scattering rate and the same spin-orbit length. A larger splitting is possible for p-n and not indicated for n-p.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1; C-001
- **Would settle it:** tau_so, D and l_so at matched carrier density over a range of mobility.
- **Summary:** The derived scattering rate rises, but the fitted spin-orbit length and field are essentially unchanged; a stronger spin-orbit coupling is not shown.

### D-08: Comparable to the strongest spin-orbit materials

**Claim (verbatim).** "which is comparable to the strongest spin-orbit materials" (Abstract)

**Internal evidence.** Comparison values: 1.0 ps (Cu50Ti50), 0.14 ps (Ca70Al28Au2), 0.09 ps (Pd80Si20). The value compared in the abstract is not the Table 1 value (D-05).

**Literature.** [28], [29], [31] could be read as abstracts only [C-016, C-017, C-019]; [30] concerns Al-Cu-Fe [C-018]. [31] reports three-dimensional localisation.

**Alternatives.** tau_so in disordered metals depends on elastic scattering time, so it is not an intrinsic measure of SOI.

**Standard practice.** Compare spin-orbit energy or length with strong spin-orbit films (P-9).

**Strongest reading.** tau_so is as short as in some heavy-metal-containing alloys.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV; C-019
- **Would settle it:** Comparison against measured values in heavy elements and Bi2Se3 films.
- **Summary:** The paper compares with a few disordered alloys only; that does not establish rank among the strongest spin-orbit materials.

### D-09: Same inelastic time in all samples

**Claim (verbatim).** "The fits return nearly the same value of the inelastic time for all samples which is very reassuring." (Sec. IV)

**Internal evidence.** 21.5/33.5 = 0.64.

**Literature.** None.

**Alternatives.** Density or interface dephasing in p-n.

**Standard practice.** Consistent text (P-10).

**Strongest reading.** Bare and n-p agree within 4 %; p-n differs.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1
- **Would settle it:** Corrected text and the reason for the p-n value.
- **Summary:** Table 1 gives 33.5, 32.2 and 21.5 ps; the p-n value is 36 % lower with quoted errors near 1 %.

### D-10: Difference in MR entirely due to SOI

**Claim (verbatim).** "We can then confidently say that the difference in the MR between the samples is due entirely to the SOI." (Sec. IV)

**Internal evidence.** MR = Δρ/ρ scales with sheet resistance: at 1 T, MR(p-n)/MR(bare) ≈ 0.55/1.05 = 0.52, close to ρ(p-n)/ρ(bare) = 0.48. Converted to conductance, the corrections are about 2.3, 2.9, 2.5 e^2/(2π^2 ħ) (bare, n-p, p-n). B_0 = ħ/(4 e D tau_0) = 0.64, 0.21, 0.26 T differs by a factor 3, while B_so changes by under 16 % between any two films.

**Literature.** None needed.

**Alternatives.** The differences come from resistivity and elastic scattering.

**Standard practice.** Compare Δσ, not Δρ/ρ (P-11).

**Strongest reading.** The curves differ mainly through sheet resistance and elastic scattering field.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1, Fig. 3c
- **Would settle it:** Δσ(B) for all films on one axis with fitted characteristic fields.
- **Summary:** D, elastic time, resistivity and inelastic time all differ, and the fitted spin-orbit field hardly changes.

### D-11: Lifetimes at the limit of measurability

**Claim (verbatim).** "at the limit of measurable values" (Abstract)

**Internal evidence.** The fitted B_so of 0.15-0.17 T lies inside the ±1 T data range.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Parameter covariance or profile (P-4).

**Strongest reading.** No quantified limit is given.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: no sensitivity analysis
- **Would settle it:** Fit χ² profile in B_so.
- **Summary:** No analysis states what limit is meant or how sensitive the fit is to tau_so.

### D-12: SOI energy increased by 2.5 and 4.2 meV

**Claim (verbatim).** "the addition of a layer of C60/MnPc has increased the SOI energy by 2.5 meV and the MnPc/C60 layer by 4.2 meV" (Sec. IV)

**Internal evidence.** ħ/tau_so = 3.80, 6.15, 7.74 meV; differences 2.35 and 3.94 meV.

**Literature.** Relation of relaxation rate to splitting depends on mechanism [C-001].

**Alternatives.** Change of D-driven rate at fixed splitting (D-07).

**Standard practice.** Identify mechanism before converting (P-8).

**Strongest reading.** The rate, in energy units, rises by 2.4 and 3.9 meV.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1
- **Would settle it:** Splitting measured or inferred with a stated relaxation mechanism.
- **Summary:** ħ/tau_so is a scattering rate, not a spin-orbit energy; it changes with elastic scattering at fixed coupling. Table values give 2.35 and 3.9 meV.

### D-13: Table 1 mean free path precision

**Claim (verbatim).** "m.f.p. [nm] 32.77 ± .04" (Table 1)

**Internal evidence.** tau_0 = 0.044 ± 0.006 ps (bare), yet mfp = v_F tau_0 has 0.12 % and D ∝ tau_0 has 0.34 %. No v_F uncertainty or systematic is included.

**Literature.** None opened; checklist card C-UNCERTAINTY asks that input uncertainties be propagated.

**Alternatives.** tau_0 error may be a typo for 0.0006.

**Standard practice.** Propagated uncertainties (P-3, P-4).

**Strongest reading.** The central values can be used; the quoted errors cannot.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1
- **Would settle it:** Error budget for each Table 1 row.
- **Summary:** A 0.1 % error on the mean free path and 0.3 % on D are incompatible with 14 % on the elastic time they are built from.

## Group D summary

- Verdicts: 1 Supported, 5 Partially Supported, 4 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-07
- Registry changes made in this phase: none
