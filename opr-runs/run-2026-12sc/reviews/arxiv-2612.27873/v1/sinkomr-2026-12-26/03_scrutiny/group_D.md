# Group D: Interpretation and mechanism

### D-01: scaling in hole-doped cuprates

**Claim (verbatim).** "Tc of optimally hole-doped cuprates is governed almost entirely by the nearest-neighbor hopping amplitude t1 and the correlation strength u = U/t1" (p. 1)

**Internal evidence.** Imported.

**Literature.** Schmid et al. report a scaling Tc ∼ 0.16|t1|F_SC for optimally hole-doped model Hamiltonians of four materials, F_SC being a computed order parameter depending mainly on U/|t1| [C-003]; Morée et al. apply it to Hg1223 as a proposal to be assumed [C-007]. These are calculations on a few compounds.

**Alternatives.** Other descriptions of the material dependence of Tc exist; the paper presents this one.

**Standard practice.** A model result would be named as such and with its scope.

**Strongest reading.** A computed scaling across four hole-doped materials supports Tc being governed mainly by t1 and u within that method.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; C-007
- **Would settle it:** Tests of the scaling on further materials.
- **Summary:** Holds as a computational result for four compounds, stated as general.

### D-02: Uemura slope four times smaller

**Claim (verbatim).** "Uemura relation ... also holds for optimally electron-doped cuprates although with a proportionality constant about four times smaller" (p. 1)

**Internal evidence.** Imported, p. 1; used again on p. 4 to set the prefactor of Eq. (1).

**Literature.** Li et al. write that the distinct scaling ratios of hole- and electron-doped cuprates had been unexplained, and argue that one universal scaling holds when only the hole part of the electron-doped superfluid density is counted, with hole-to-total ratios of 0.27 (NCCO) and 0.2 (PCCO) [C-004]. A factor near four for total superfluid density follows from those ratios; the source's conclusion is that the constant is shared for the hole part.

**Alternatives.** Not applicable.

**Standard practice.** State which superfluid density the factor refers to.

**Strongest reading.** For total superfluid density the electron-doped slope is several times smaller.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004
- **Would settle it:** The explicit value and its uncertainty from the data used.
- **Summary:** The factor is for total density; the source stresses a shared slope for hole carriers.

### D-03: transfer of the scaling to electron doping (Eq. 1)

**Claim (verbatim).** "it is reasonable as a first approximation to assume that the same scaling form also applies to electron-doped cuprates ... we obtain Tc ≃ 0.04 t1 FSC(u)" (pp. 3–4, Eq. (1))

**Internal evidence.** The argument is: particle–hole transformation flips the sign of t2; F_SC does not depend explicitly on t2; so the same form applies, with the prefactor 0.16 divided by 4 to give 0.04. No calculation on an electron-doped Hamiltonian is shown, and no comparison of Eq. (1) with an independent electron-doped datum (P-29).

**Literature.** Schmid et al. solved hole-doped Hamiltonians; they find |t2/t1| dependence weak over 0.2–0.3 in the hole-doped region [C-003]. The factor four is a ratio of Tc to superfluid density [C-004], not of Tc to t1 F_SC.

**Alternatives.** F_SC itself may differ for electron doping (antiferromagnetic competition, two-band Fermi surface [C-004]).

**Standard practice.** A scaling law is validated on the class it is applied to, or its use is labelled as an assumption with an error range. The paper says "first approximation" but then draws quantitative u values from it.

**Strongest reading.** Eq. (1) is a working hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 3–4; C-003; C-004
- **Would settle it:** Solving the electron-doped Hamiltonians of PCCO and NCCO and comparing F_SC and Tc.
- **Summary:** No validation of the hole-doped scaling or its 1/4 prefactor for electron doping.

### D-04: linear extrapolation of u reproduces the disappearance

**Claim (verbatim).** "Extrapolating this u linearly to higher pressures reproduces the complete suppression of superconductivity at 15–20 GPa" (p. 4; Fig. 3(a))

**Internal evidence.** u is inferred from five PCCO midpoints at 1–6 GPa and extrapolated linearly (Fig. 3c); the curve reaches zero near 17.6 GPa (Fig. 3a). Between 8 and 16 GPa the data lie above it by up to ≈ 8.6 K (inset), and at 16 GPa by about a factor of two (7.8 against ≈ 3.9 K). So the agreement is in the end point only. The window excludes the pressures that deviate, and no uncertainty or window test is given (P-8, P-16, P-22). The same curve for NCCO reaches zero near 56 GPa, untested.

**Literature.** No citation.

**Alternatives.** Any smooth accelerating curve fitted at low pressure can reach zero near the end of the range; the steepness of F_SC at low u does this by construction.

**Standard practice.** Show the fit for other windows and with uncertainties.

**Strongest reading.** Within Eq. (1), a linear u fitted at 1–6 GPa extrapolates to zero near 17–18 GPa.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(a,c)
- **Would settle it:** The spread of the zero-crossing under other fit windows and uncertainties.
- **Summary:** End point matches; the stated deviation aside, no fit-window or uncertainty test.

### D-05: contrast understood by faster decrease of u

**Claim (verbatim).** "The contrast can be understood if the effective correlation strength u decreases much faster in PCCO than in NCCO under pressure." (conclusion; p. 4)

**Internal evidence.** Fig. 3(c): within Eq. (1), u falls from ≈ 7.89 to 7.50 over 1–6 GPa in PCCO and from ≈ 7.85 to 7.50 over 1–16 GPa in NCCO. These u values are a re-expression of the measured Tc through F_SC and t1, so their difference restates the Tc difference and does not test it. The dome is outside the description. The NCCO line in Fig. 3(c) uses data to 16 GPa, not the 1–6 GPa window the caption states (P-3).

**Literature.** The ab initio u values the paper quotes (8.6–9.3) lie outside the inferred range.

**Alternatives.** Other causes of a different Tc(p) (Fermi-surface reconstruction [C-002], disorder, specimen form) are not compared.

**Standard practice.** An explanation is tested by an independently computed u(p) for both compounds (P-29).

**Strongest reading.** If Eq. (1) holds, the measured Tc requires u to fall faster in PCCO.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-03
- **Basis:** paper: Fig. 3(c); p. 4
- **Would settle it:** Independently computed u(p) with 4f screening for both compounds.
- **Summary:** A conditional restatement of the Tc data through an unvalidated relation.

### D-06: mismatch implies extra 4f screening

**Claim (verbatim).** "This discrepancy suggests that an additional screening channel, not captured when the 4f electrons are frozen into the core, substantially reduces the effective onsite interaction U." (p. 4)

**Internal evidence.** The calculated u with 4f electrons frozen is 8.6–9.3 and the inversion requires u below about 8; the paper reads the gap as extra screening. The inversion uses Eq. (1) (D-03), and picks the branch of the non-monotonic F_SC below its maximum, which is natural if u falls with pressure but is not argued. Fig. S11 is missing.

**Literature.** Morée et al. place the maximum of F_SC near u ≃ 8.5 [C-007], so the calculated values straddle the upper side of it.

**Alternatives.** The mismatch could equally mean that F_SC or the 0.04 prefactor does not transfer to electron doping, or reflect the accuracy level of the calculation (the same group reports that u depends on the calculation level for Hg1223 [C-007]).

**Standard practice.** A calculation including 4f screening.

**Strongest reading.** 4f screening is one possible source of the gap.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: p. 4; C-007
- **Would settle it:** u computed with 4f electrons included, and F_SC for an electron-doped Hamiltonian.
- **Summary:** The mismatch does not single out 4f screening.

### D-07: bandwidth not the sole cause

**Check.** Rests on calculated t1 and its pressure dependence, given only in the supplement, which was not supplied (P-2).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** The supplement's t1(p) and U(p) for both compounds.
- **Summary:** Calculations are only in the missing supplement.

### D-08: correlation strength may explain the contrast

**Claim (verbatim).** "These results suggest that differences in the strength of electronic correlations may play an important role in the contrasting pressure responses of the two compounds." (abstract; conclusion)

**Internal evidence.** The support is D-05 (inversion of Tc through Eq. (1)) and a chemical-trend argument that Pr 4f states lie closer to the Fermi level than Nd ones (Fig. S12, missing). The paper itself calls the 4f scenario qualitative and untested. The wording "may play an important role" is hedged (P-12).

**Literature.** Morée and Amadon study the role of self-consistency and screening in lanthanide interaction parameters (abstract only) [C-016].

**Alternatives.** Fermi-surface reconstruction with pressure [C-002, C-012], oxygen or disorder differences, and specimen form are not excluded.

**Standard practice.** A quantitative u(p) with 4f screening, which the paper names as open.

**Strongest reading.** A difference in correlation strength is one consistent possibility, within an assumed scaling relation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4, conclusion; C-002
- **Would settle it:** Independent calculation of u(p) reproducing both Tc(p) curves.
- **Summary:** A possibility within an unvalidated model; the 4f part is untested.

### D-09: both features are of electronic origin

**Claim (verbatim).** "the enhancement is not accompanied by any structural change and must be of electronic origin" (p. 3; also p. 1, both features)

**Internal evidence.** The argument is by exclusion: no structural transition at room temperature (A-08).

**Literature.** Zhao et al. attribute their pressure effects in a related compound to a Fermi-surface reconstruction, with low-temperature diffraction showing no transition [C-002].

**Alternatives.** Excluding a symmetry change leaves low-temperature structural changes, pressure inhomogeneity, domain effects and oxygen-related effects, which are not electronic in the intended sense (P-9).

**Standard practice.** Specimen and cell effects tested by repetition.

**Strongest reading.** No structural transition is seen at room temperature; an electronic origin is likely but not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 2–3; C-002
- **Would settle it:** Reproduction on a second specimen and low-temperature diffraction.
- **Summary:** Ruling out one cause does not establish the other.

### D-10: GGA bands make a Lifshitz transition unlikely

**Claim (verbatim).** "the GGA band structure also makes a pressure-induced Lifshitz transition unlikely, since the highest empty bands are ≃ 2.5 eV above the Fermi level" (p. 4)

**Internal evidence.** The only support is that the highest empty bands lie about 2.5 eV above the Fermi level. A Lifshitz transition is a change of Fermi-surface topology at the Fermi level, which the position of the highest empty bands does not decide. Plain GGA does not capture correlation-driven reconstruction well, and the paper does not say whether magnetic order was included (the supplement was not available). No Fermi surface against pressure is shown.

**Literature.** PCCO films show transport evidence of a quantum phase transition near x = 0.165 [C-012]. Zhao et al. report a Hall sign change near 10 GPa in Pr0.87LaCe0.13CuO4, which they call a Lifshitz transition [C-002]. Neither is a measurement on bulk PCCO under pressure.

**Alternatives.** A pressure-driven reconstruction near 8–12 GPa is a direct candidate for the dome.

**Standard practice.** Hall effect or quantum-oscillation data under pressure, or calculations that include the reconstruction (P-9).

**Strongest reading.** The GGA calculation, as described, does not address the relevant transition.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-002; C-012
- **Would settle it:** Hall coefficient of PCCO against pressure.
- **Summary:** The stated criterion cannot exclude a Fermi-surface topology change.

### D-11: two plausible scenarios

**Claim (verbatim).** "Two scenarios remain plausible: an enhancement of the pairing interaction by fluctuations associated with a nearby phase transition ... and a more complex screening effect of the Pr4f electrons" (p. 4)

**Internal evidence.** Offered without test.

**Literature.** Refs. [37], [38] are general reviews on quantum criticality; [39] concerns lanthanide interaction parameters.

**Alternatives.** A third candidate, Fermi-surface reconstruction [C-002, C-012], is set aside by D-10 only.

**Standard practice.** Scenarios are labelled as such, which the paper does.

**Strongest reading.** Both are possible; the list is not exhaustive.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-002
- **Would settle it:** Transport or spectroscopic data under pressure.
- **Summary:** Possible scenarios, but a plausible third one is set aside without adequate reason.

### D-12: double dome disfavored

**Check.** The examination is in the supplement, which was not supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** The supplementary discussion.
- **Summary:** Evidence is only in the missing supplement.

## Group D summary

- Verdicts: 0 Supported, 7 Partially Supported, 3 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-03, D-05
- Registry changes made in this phase: none
