# Group C: CDW search and interpretation

### C-01: No satellites

**Claim (verbatim).** "No signatures of satellite reflections associated with charge density wave (CDW) ordering are detected at low temperature." (Abstract; p. 3)

**Internal evidence.** The abstract states a null "at low temperature"; the measurement is at 15 K and ambient pressure only. The one figure cited, Fig. S3, is the (h0l) plane (k = 0) of the P21/n cell at 300 K and 15 K. The text says (a*, b*) planes were searched, shows none, and names q1 ≈ (0 1/2 0) and q2 ≈ (1/2 1/2 0) without saying in which cell. Written in the P21/n cell, neither lies in a k = 0 section. Written in the monoclinic setting of Li et al. (b unique), q1 would fall at half-integer h in Fig. S3, where nothing is seen, but q2 still would not. So the figure can speak to one of the two at most.

**Literature.** Charge-order reflections about 1e-4 of Bragg intensity have been reported in La3Ni2O7, and about 1e-5 in La2PrNi2O7, using a more intense beamline after a first beamline did not see them [C-004]. Trilayer satellites of about 1e-4 were seen only at a fourth-generation source [C-002].

**Alternatives.** A modulation that is weak, short-ranged, at zero propagation vector (as in [C-004]), or in an unsearched part of reciprocal space would give the same null.

**Standard practice.** P-4, P-12: no line cuts, no searched q list, no exposure or detection limit for a known weak feature.

**Strongest reading.** No satellite was noticed at 15 K, ambient pressure, in the data the authors examined; the authors state that they searched the (a*, b*) planes, and that search is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S3, p. 3; C-004, C-002
- **Would settle it:** (hk l) sections and line cuts through q1, q2, 2q1, 2q2 at 15 K with the noise level.
- **Summary:** The null is for ambient pressure, and the one figure offered cannot show all the predicted wave vectors.

### C-02: Sensitivity

**Claim (verbatim).** "Despite a sensitivity reaching 5∗10−5 times the intensity of the standard Bragg reflections, no additional reflections were detected at 15 K" (p. 3)

**Internal evidence.** The number 5e-5 is stated with no derivation: not the noise level, the reference reflection, the q region, or the width assumed. Fig. S3 is a saturated colour image of a plane without the predicted wave vectors. The superlattice reflections of about 1e-2 (B-03) show that 1e-2 is visible, not 5e-5.

**Literature.** For comparison, trilayer satellites average about 1e-4 [C-002], only twice this limit, and required a brighter source than the laboratories and beamlines first tried.

**Alternatives.** If the limit is set by diffuse background around strong reflections it varies with q by large factors.

**Standard practice.** P-2, P-4, P-12: a detection limit is normally shown with cuts and a stated criterion.

**Strongest reading.** The limit may be of this order, but the paper does not show it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3, Fig. S3
- **Would settle it:** Line cuts with background standard deviation relative to a named Bragg reflection.
- **Summary:** No data or method supports the stated sensitivity.

### C-03: Displacement bound

**Claim (verbatim).** "the upper bound on any possible CDW atomic modulation must be less than few thousandths of 1 Å." (p. 3; p. 2)

**Internal evidence.** The bound uses I proportional to u². Order-of-magnitude check (this review): I_sat/I_ref ≈ (F_mod Q u / 2 F_ref)², with u = (2 F_ref / Q F_mod) sqrt(5e-5). For Q = 6 Å^-1 and approximate form factors f_La 32, f_Ni 14.6, f_O 2.3, F_ref ≈ 141. If all scatterers move together, u = 2 × 0.0071/6 = 0.002 Å. If only the two Ni of a formula unit move, coherently (F_mod ≈ 29), u ≈ 0.012 Å; if only four planar O, u ≈ 0.036 Å. These are rough: form factors are recalled, the phase sum is taken as fully constructive, and at Q ≈ 10 Å^-1 they become Ni ≈ 0.008, O ≈ 0.02 Å.

**Literature.** A CDW in a NiO2 plane is expected to move mainly O and Ni. No source states that La moves with it.

**Alternatives.** Not applicable beyond the structure factor.

**Standard practice.** P-12: detection limits are converted to displacement with a model of which atoms move.

**Strongest reading.** If 5e-5 holds in the right planes, Ni modulations above about 0.01 Å and in-plane O modulations above a few 0.01 Å are excluded.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: p. 3
- **Would settle it:** Structure-factor simulation of the candidate modulations against the measured noise.
- **Summary:** "A few thousandths of an Å" holds only if the heavy atoms move; for Ni or O the bound is several to ten times weaker.

### C-04: Weaker than canonical CDWs

**Claim (verbatim).** "any CDW-related atomic displacement would be smaller than a few thousandths of an Å weaker than that observed in canonical CDW systems where the modulation is rather 5 ∗ 10−2 Å [28, 37]." (p. 5)

**Internal evidence.** Refers to "canonical" amplitudes of 5e-2 Å from chromium [28] and blue bronze [37].

**Literature.** An x-ray study of a Cr film gives a strain-wave amplitude of 0.5 ± 0.2% of a = 2.9 Å, about 0.015 Å, and calls it slightly higher than the bulk value [C-005]; it cites Tsunoda et al. as a source on the bulk. So bulk chromium is at most about 0.015 Å, three or more times below 0.05 Å. The Tsunoda paper itself was not opened [C-015]; the blue bronze paper could not be opened [C-016].

**Alternatives.** The film value carries a wide uncertainty (about 0.009-0.020 Å) and the bulk comparison is at higher temperature. The paper's inequality survives: a few thousandths of an Å is still below 0.015 Å if the bound itself holds, which is a matter for C-03.

**Standard practice.** The comparison needs amplitudes per atom from the cited works.

**Strongest reading.** Blue bronze may well reach 0.05 Å (not checked); chromium does not. The quoted chromium amplitude needs correcting; the statement that the paper's bound is below canonical systems then stands with a smaller margin.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-005
- **Would settle it:** The refined Cr amplitude from the cited paper, set against a per-sublattice bound.
- **Summary:** The 0.05 Å given for chromium is contradicted; its strain wave is about 0.015 Å.

### C-05: Consistent with La3Ni2O7

**Claim (verbatim).** "we demonstrate the absence of any sizeable displacive CDW in La2 SmNi2 O7 , consistent with findings in pristine La3 Ni2 O7 [14]." (p. 5)

**Internal evidence.** The null is C-01 to C-03. "Consistent with findings in pristine La3Ni2O7 [14]" attributes an absence to [14].

**Literature.** Khasanov et al. (muSR) conclude that the ground state has magnetic order and a second order "most likely" a charge density wave; they report no diffraction bound on displacements [C-003]. Misawa et al. report charge-order reflections in La3Ni2O7 [C-004].

**Alternatives.** The two materials could differ. The very weak charge order of [C-004] is itself compatible with "no sizeable modulation" in La3Ni2O7; the fault is in the source cited and in what is shown here.

**Standard practice.** P-7.

**Strongest reading.** No large displacive modulation was seen here; [14] does not supply a matching null.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-003; paper: p. 5
- **Would settle it:** As for C-01 and C-03; cite a diffraction study of La3Ni2O7.
- **Summary:** The absence of a large modulation holds only in the narrowed sense of C-01 to C-03, and the cited pristine result is not a null.

### C-06: Meaning of small amplitude

**Check.** Follows from the amplitude of C-03 being small in comparison with other systems (C-04); the bound is not established per sublattice, and the chromium figure used for comparison is wrong. The paper lists further options (electronic CDW, disorder), so the "either ... or" is not exclusive. No calculation of electron-phonon coupling or nesting for this compound is given.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** C-03
- **Basis:** paper: p. 5
- **Would settle it:** Calculated phonon softening and a per-sublattice amplitude bound.
- **Summary:** The inference rests on a bound that is not established for Ni or O.

### C-07: Trilayer CDW contrast

**Claim (verbatim).** "in n = 3 Ruddlesden–Popper (RP) nickelates, a sizeable displacive CDW coupled to the SDW via exchange-striction has been reported [30, 39]." (p. 5)

**Internal evidence.** Cited to [30] and [39] as a "sizeable displacive CDW" via exchange-striction.

**Literature.** Zhang et al. report an incommensurate density wave with strong CDW peaks in La4Ni3O10 and state there is no evidence that the CDW amplitude is secondary to the SDW, which is what exchange-striction would imply [C-006]. Ramakrishnan et al. report weak satellites, about 1e-4 of Bragg intensity, and write that the modulation is likely weak and the lattice essentially undistorted [C-002]. Neither gives a displacement in Å in the text read. So [39] does support a strong CDW signal, but not an exchange-striction origin, and [30] does not support "sizeable".

**Alternatives.** Not applicable.

**Standard practice.** P-12.

**Strongest reading.** A CDW coexisting with an SDW, with clear diffraction peaks, has been observed in La4Ni3O10 [39]; its mechanism is not exchange-striction according to that study, and its size is called weak in [30].

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-002; C-006; paper: p. 5
- **Would settle it:** Refined amplitudes for La4Ni3O10 compared with the present limit.
- **Summary:** [39] finds strong CDW peaks but argues against a secondary, strain-wave origin; [30] calls its modulation likely weak.

### C-08: Smaller SDW

**Check.** Plokhikh et al. (preprint) report ordered moments of 0.87 and 0.16 μB in La3Ni2O7 [C-011]; the text read makes no comparison with n = 3 amplitudes. The step from a smaller moment to a smaller lattice response is not quantified, and depends on C-07.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-011; paper: p. 5
- **Would settle it:** Moments for both families on one footing and a magnetoelastic estimate.
- **Summary:** No comparison or estimate connects the moment to the missing modulation.

### C-09: Weaker interactions in n=2

**Claim (verbatim).** "one can infer that it is electron–electron interactions which are intrinsically weaker in the n=2 family." (p. 6)

**Internal evidence.** An inference by elimination: bulk moduli and electron-phonon coupling are said comparable for n = 2 and 3, so electron-electron interactions must be weaker.

**Literature.** Bulk moduli: La3Ni2O7 143.6 GPa [C-007]; this paper 147.3 GPa; La4Ni3O10 155(4) GPa at 300 K [C-002], so that premise roughly holds. The reference given for couplings, Kumar et al. on La4Ni3O10, concerns n = 3 only and was confirmed by record, not read [C-014]; Zhan et al. compute coupling for n = 2 only, λ = 0.11 [C-012]. Neither alone compares the two families.

**Alternatives.** The premise (a weaker displacive CDW in n = 2 than n = 3) is not established (C-03, C-07); matrix elements, nesting, oxygen content and disorder are not eliminated, and the paper itself names disorder.

**Standard practice.** P-7: elimination needs all alternatives excluded.

**Strongest reading.** Nothing about relative interaction strength follows from these data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-07
- **Basis:** paper: p. 6; C-012; C-002
- **Would settle it:** Spectroscopic or calculated interaction strengths for both families.
- **Summary:** A tier-3 statement about correlations rests on elimination from unestablished premises.

## Group C summary

- Verdicts: 0 Supported, 3 Partially Supported, 4 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03
- Registry changes made in this phase: none
