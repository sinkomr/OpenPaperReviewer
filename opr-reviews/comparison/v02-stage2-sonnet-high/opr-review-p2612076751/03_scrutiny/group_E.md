# Group E: Band-structure calculations

The calculations were not reproduced: the equilibrium lattice parameter, the treatment of the Dy 4f electrons in the nonmagnetic calculation, the MBJ parameter, the Fermi-level placement and the structure files are not given (Sec. II B). Judgements below are on what the figures and text show. C-005 is the abstract of ref. [16] (Al-Sawai et al.), read at abstract level only.

### E-01: a narrow-gap semiconductor

**Claim (verbatim).** "The results of ab-initio electronic band structure calculations revealed that the compound is a narrow-gap semiconductor" (Abstract; Sec. IV)

**Internal evidence.** Four calculations are shown for the two functionals, two magnetic states and two lattice parameters (Figs. 6, 7, S7). Only some give a gap: MBJGGA nonmagnetic at the equilibrium parameter gives 27 meV with trivial order (Fig. 6(a)); a 1% reduction of the lattice parameter gives 0.25 eV (Fig. 6(b)), a nine-fold change; MBJGGA+U ferromagnetic gives about 15 meV with partly inverted order (Fig. 6(c)) and about 0.11 eV and trivial order under 1% compression (Fig. 6(d)); GGA gives zero gap with the Fermi level at a Dirac point and a "pronounced inversion" (Fig. S7(a)), a full inversion for FM (Fig. S7(c)), and trivial order only with a 1% compression (Fig. S7(b)). The paper says in the body that the result "is strongly dependent on the exchange-correlation functional", and Sec. V concludes that DyPtSb "lies close to the boundary between trivial and inverted electronic structures". The abstract states the narrow-gap result without these qualifications. The gap is a calculated one: no experimental gap is extracted (no activation analysis, no optical gap below 2 eV; D-09, B-01), and the measured crystals show Drude carriers of 10^18 cm^-3 and metallic-like resistivity below 35 K. The antiferromagnetic ground state (T_N = 2.2 K) and the paramagnetic state above it are not calculated; the nonmagnetic and ferromagnetic calculations bracket them, and the 4f treatment in the nonmagnetic case is not stated.

**Literature.** C-005 (abstract of [16]): 28 half-Heuslers with M = Lu, La, Sc, Y and M'X including PtSb and PtBi are classed as "topologically nontrivial semimetals, or nontrivial metals, or trivial insulators", with inversion strength tied to the lattice parameter; that agrees with the strong lattice dependence seen here but gives no value for DyPtSb. Ref. [62] (Feng et al.) is cited for the MBJ functional.

**Alternatives.** The experimental ground state may have a different gap or none (semimetal) depending on functional, on 4f treatment and on the real lattice parameter, none of which is tested against experiment.

**Standard practice.** Gap claims from MBJ and GGA are normally given as a range over functional and lattice parameter, with the equilibrium lattice parameter compared with the measured one (P-28).

**Strongest reading.** MBJGGA nonmagnetic calculations at the equilibrium lattice parameter give a 27 meV gap with trivial band order; other functionals, magnetic states and lattice parameters give zero gap with inverted order, 15 meV, 0.11 eV or 0.25 eV. "Narrow-gap semiconductor" is the outcome of one choice among these.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; Fig. S7; Sec. IV; C-005
- **Would settle it:** a gap measurement (activation analysis or optical absorption edge) and the calculated and measured lattice parameter.
- **Summary:** The 27 meV gap is one of several functional-dependent results; the abstract states it without the dependence the body admits.

### E-02: nonmagnetic MBJGGA gap of 27 meV and trivial order

**Check.** Fig. 6(a) shows bands at Gamma with s-type Gamma_6 (red) above p-type Gamma_8 (blue) and a near-linear conduction-band minimum; the text gives 27 meV. The comparison "similarly to the recent findings for LuPtSb [16]" cites a 2010 paper, whose abstract (C-005) confirms that Lu-PtSb is among the 28 compounds studied but gives no result for it, so it cannot be checked beyond that; "recent" is loose. The equilibrium lattice parameter that fixes this gap (E-01) is not stated. The result is what the figure shows.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 6(a) shows a small trivial gap; it cannot be reproduced from the details given.

### E-03: GGA zero gap and inversion

**Check.** Fig. S7(a) shows Gamma_8 at E_F with the s-type Gamma_6 below it (about -0.15 eV) and no gap, consistent with the text. The 4f electrons and lattice parameter are as in E-02 (unstated).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. S7(a) shows the inverted, zero-gap GGA structure as described.

### E-04: near the trivial/nontrivial boundary

**Check.** The FM MBJGGA+U result of a partly preserved inversion and a 15 meV gap (Fig. 6(c)), the trivial order under 1% compression (Fig. 6(d)) and the full inversion in GGA (Fig. S7) support the sentence as a statement about the calculations; "appears" is hedged. Placement near a boundary is a property of the functional and the lattice-parameter uncertainty, not a measurement; the experiment gives no check on the band order.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Calculated results straddle the boundary as stated; no experimental test.

### E-05: anisotropic valence bands and sensitivity to magnetic polarization

**Claim (verbatim).** "showing pronounced anisotropy of valence bands and strong sensitivity to magnetic polarization" (Abstract; Figs. 6, 7)

**Internal evidence.** Fig. 7(b)-(d) shows the valence bands near Gamma in a +-0.15 eV window for magnetization along [001], [011] and [111] in the FM MBJGGA+U calculation: the valence-band maximum and the splitting differ visibly among the three directions, and Fig. 6(a) against 6(c) shows that the FM state differs strongly from the nonmagnetic one (gap 27 meV against 15 meV, partly inverted). Dependence on the direction of the moment in a cubic crystal with strong spin-orbit coupling is expected, and the figures show it. The calculations use a ferromagnetic moment with U = 8 eV on Dy 4f; the real state at 2 K below 3 T is antiferromagnetic with field-dependent canting.

**Literature.** none needed.

**Alternatives.** Part of the NM-FM difference may follow from different 4f treatments (E-07 and the open question on 4f).

**Standard practice.** Show a quantity that can be tested, such as band splittings or Fermi-surface changes with the polarization (P-28).

**Strongest reading.** The FM calculations show a strong dependence of the valence bands near Gamma on the direction of magnetization, and of the gap on whether Dy is spin-polarized.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; Fig. 6
- **Summary:** Fig. 7 shows direction-dependent valence bands and Fig. 6 a strong NM-FM difference, for a ferromagnetic model.

### E-06: the band anisotropy "can account for" the observed transport anisotropy

**Claim (verbatim).** "reveals a strong anisotropy of the electronic bands, which can account for the observed transport anisotropy." (p. 9)

**Internal evidence.** No Fermi surface, group-velocity or transport calculation is shown, so the link from Fig. 7 to the angular magnetoresistance of Fig. 3 is not made. The calculated anisotropy concerns the direction of an assumed ferromagnetic moment, with a gap at E_F in the FM case and no carriers; the measured Fermi level lies in a band with carriers of 10^18 cm^-3 (B-10), a doping the calculation does not include. The measured angular dependence arises with a field rotated at a fixed 2-9 T, for an antiferromagnet that is being polarized (A-09), with a current-field geometry (C-02) that the calculation does not model. The Sec. IV text concedes that "a detailed description of the Fermi surface evolution ... is beyond the scope".

**Literature.** none needed.

**Alternatives.** Orbital MR anisotropy of the Fermi surface in the polarized state; anisotropic magnetic scattering; the AFM-domain structure.

**Standard practice.** Calculate the Fermi surface at the experimental chemical potential for the relevant magnetic state (P-28, P-29).

**Strongest reading.** The FM calculations show that the bands depend on the moment direction; nothing links this to the measured angular magnetoresistance.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; Sec. IV p. 9; Fig. 3
- **Would settle it:** Fermi surfaces and a Boltzmann transport estimate of the angular MR for the calculated states, at a chemical potential matching the measured density.
- **Summary:** No Fermi-surface or transport calculation connects the calculated anisotropy to the measured one.

### E-07: smaller U_eff does not move the 4f states

**Check.** Asserted without evidence: no calculation with other U_eff is shown in the main text or SI, and the value U_eff = 8 eV is not justified (Sec. II B).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** the DOS for two or three smaller U_eff in the SI.
- **Summary:** No calculation with smaller U_eff is shown.

### E-08: the DOS is consistent with the optical conductivity

**Check.** The statement compares the FM DOS (Fig. 8, very small near E_F) with the absence of linear sigma_1 and the "low-carrier" picture. No calculated optical conductivity is shown, the DOS is for a ferromagnetic state that the 5 K optical measurement does not probe, and the measured spectrum has a Drude term with omega_p = 180 meV, meaning a Fermi level inside a band with finite DOS, unlike the gapped calculation. The comparison is qualitative.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8; Fig. 4(b); Fig. 5(b)
- **Would settle it:** calculated sigma_1 at the experimental carrier density against the measured spectrum.
- **Summary:** No calculated optical response is compared with the measurement.

## Group E summary

- Verdicts: 4 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01 (D-08), E-05 (F-01, F-04, F-07), E-06 (F-02)
- Registry changes made in this phase: none
