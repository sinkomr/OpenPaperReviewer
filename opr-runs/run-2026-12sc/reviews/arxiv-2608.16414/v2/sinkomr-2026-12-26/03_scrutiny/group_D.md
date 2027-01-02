# Group D: Model and interpretation

### D-01: Mechanism: flux-dipole focusing plus disorder

**Claim (verbatim).** "The asymmetric pattern arises from the interplay between in-plane-field flux focusing and disorder in the diffusive transport channel." (p. 2; Abstract; Discussion)

**Internal evidence.** Support: the zero-field pattern is symmetric, the asymmetry is odd in the parallel field and absent for the perpendicular one, and a model with a dipole term reproduces these. The paper's own phenomenology (Sec. 5) shows that the needed ingredient is a difference between the two contact regions (JL unequal to JR); disorder is one source of it, unequal contacts another. The dipole strength fB is a free input, and its value for Figs. 2(e,f) and 3(c,d) is not given. No estimate of fB from the NbTi geometry and penetration depth is made. The paper does say that other local variations 'may contribute'.

**Literature.** Suominen et al. proposed and measured this: a Meissner-induced flux dipole, asymmetry linear in the in-plane field, with disorder, contact inhomogeneity or junction shape as symmetry breakers, and a device with flux holes as a control for focusing [C-002]. Rasmussen et al. show that Rashba coupling together with a potential asymmetric along the current direction also gives asymmetry that is largest for the field along the current and vanishes perpendicular to it [C-001].

**Alternatives.** (i) Rashba spin-orbit coupling with contact asymmetry: same angle law, not excluded (D-05). (ii) Asymmetric contacts instead of bulk disorder: not excluded. (iii) Trapped vortices: disfavoured by the reversal with theta.

**Standard practice.** A geometry control that changes the focusing (P-17). (P-6, P-15, P-17)

**Strongest reading.** Flux-dipole focusing acting on an inhomogeneous junction is a plausible and sufficient explanation; it is not shown to be the one at work.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2, Discussion; C-001; C-002
- **Would settle it:** The same junction geometry with a different electrode thickness (or flux-release holes), which changes the dipole but not spin-orbit coupling.
- **Summary:** Consistent with the data, but no measurement separates it from other contact-asymmetry mechanisms with the same angle law.

### D-02: Calculations reproduce the angular dependences

**Claim (verbatim).** "The calculations reproduce the experimentally observed angular dependences of both quantities" (p. 5; Fig. 2(c-f))

**Internal evidence.** Fig. 2(e) has the two-fold shape and A1 about 0.25 at 42 mT, comparable to the data. For the central lobe, calculated I(90)/I(0) is about 0.37/0.09 = 4 at 42 mT and 0.42/0.19 = 2.2 at 28 mT; measured Imax(90)/Imax(0) is about 35/20 = 1.7 at 40 mT and 35/26 = 1.4 at 30 mT (readings +-10 percent). The measured polar axis starts near 16 uA and the calculated one at 0, so the two plots look more alike than they are. The model keeps only the first harmonic (SI Sec. 4.2), so Ic+ = |Ic-| by construction: it cannot test Eq. (1).

**Literature.** None needed.

**Alternatives.** fB may have been chosen to fit A1.

**Standard practice.** Same quantity, same axes. (P-3, P-19)

**Strongest reading.** The model reproduces the two-fold symmetry and the sign of both trends.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(d,f)
- **Would settle it:** Plot measured and calculated A1 and I(theta)/I(90 deg) on the same axes.
- **Summary:** Shapes agree; the calculated central-lobe modulation is about twice the measured one or more.

### D-03: Sufficient without fine tuning

**Claim (verbatim).** "onsite disorder and flux dipoles are sufficient to reproduce the asymmetric interference without requiring fine-tuned disorder or dipole profiles." (p. 7; SI Secs. 4.3-4.5)

**Internal evidence.** SI Eq. (S28) with Asim/A = 0.0324/2.2 = 0.0147 (or 0.014 as labelled) converts simulated to effective field. Figs. S8-S13 use Bsim = 0.005 to 0.25 T, that is 0.07 to 3.5 mT effective, mostly 0.02 or 0.04 T (0.3 to 0.6 mT); the experiment uses 5 to 70 mT. Their A1 values are 0.001 to 0.04, against about 0.25 in Fig. 2(e) and 0.14 to 0.3 in the data. The linear scaling in nx fB Bsim (Figs. S15, S16) is tested up to about 0.13 T (axes to 0.3 T), while Bsim = 3 T is used for 42 mT. The SI says that there the dipole flux becomes comparable to the background flux and the angular profile becomes distorted. At experimental strength, the angle dependence is shown only for the realization Dis. A (Figs. 2(e,f), 3(c,d)); Fig. S17 gives a central-to-side lobe ratio for three realizations at Bsim = 0.5 to 4.5 T but not the asymmetry. fB, nx and g for the main figures are not given.

**Literature.** None needed.

**Alternatives.** The trends may well persist at large field; that is not shown.

**Standard practice.** Robustness is tested in the regime of the claim (P-18). (P-18, P-19)

**Strongest reading.** In the weak-dipole limit, several disorder realizations and dipole profiles give a two-fold asymmetry along the current axis that scales linearly with the dipole flux, and three realizations show the orientation-dependent SQUID-like crossover at large field (Fig. S17). That much needs no fine tuning; asymmetries of experimental size are not shown to be equally robust.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI Figs. S8-S13, S15, S16; Eq. (S28)
- **Would settle it:** Repeat Figs. S9-S13 at Bsim = 0.5 to 4.5 T for several disorder realizations and state fB, nx and g for the main figures.
- **Summary:** Shown for weak dipoles (A1 0.001 to 0.04); at experimental strength the angle law is shown for one disorder realization.

### D-04: Zeeman coupling must be weak

**Claim (verbatim).** "These results suggest that the effective low-field Zeeman coupling relevant to the junction is smaller than that inferred from the large values g" (p. 9, Methods; SI Secs. 4.3, 4.4)

**Internal evidence.** Eq. (S14) couples g to the B of Eq. (S4), which contains Bsim. Eq. (S28) sets Bsim = Bexp A/Asim, about 71 Bexp. Zeeman splitting g muB B: in the simulation at g = 2 and Bsim = 3 T it is 2 x 57.9 ueV/T x 3 T = 0.35 meV (39 percent of Delta = 0.9 meV); in the device at 42 mT and g = 2 it is 4.9 ueV. The main-text calculation with g near 2 (value not stated; g = 2 is used in the SI) therefore already carries the Zeeman energy of g about 140 at 42 mT, above the bulk range quoted. The scan of g in Fig. S12 is at Bsim = 0.04 T, where g = 18 corresponds to 42 ueV, equivalent to g about 17 at 42 mT. The inference that the real g must be small does not follow. If Eq. (S14) is meant to use an unscaled field, the paper does not say so.

**Literature.** Suominen et al. treat Zeeman and spin-orbit terms at the device field [C-002]. The comparison value is also misdescribed: in Sivakumar et al. the g of order 10 to 100 is an estimate from the diode effect at small fields in a 17.5 nm flake, which the authors call hard to make precise, not a high-field measurement of bulk PtTe2 [C-003].

**Alternatives.** The lattice Zeeman term may have been rescaled in the code; nothing states it.

**Standard practice.** Keep all energy scales physical when shrinking a lattice, or state the rescaling. (P-12, P-18)

**Defence.** The statement is hedged ('suggest'), sits only in Methods (p. 9), and neither the abstract nor the Discussion rests a conclusion on the value of g; the exclusion of spin-orbit coupling is judged under D-05. Withdrawing it leaves the other conclusions standing, hence Minor.

**Strongest reading.** Within the simulation, a large Zeeman energy rotates the asymmetry axis; what that implies for g in the device is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. (S4), (S14), (S28); Methods; C-003
- **Would settle it:** Zeeman energy computed with the experimental field (decoupled from the orbital field used for the dipole flux), then g varied from 2 to 100.
- **Summary:** The simulation applies the Zeeman term at the scaled field, about 70 times the experimental one, so g values do not transfer.

### D-05: Spin-orbit plus disorder is unlikely

**Claim (verbatim).** "a mechanism dominated by Rashba spin-orbit coupling and disorder [29, 30] is unlikely to account for our observations." (p. 6, Discussion)

**Internal evidence.** The argument offered is that strong spin-orbit or Zeeman coupling rotates the asymmetry axis by about 90 deg. No calculation with fB = 0 and Rashba coupling is shown, and the Zeeman part is affected by D-04.

**Literature.** Rasmussen et al.: with a potential asymmetric along the current (Vx), an asymmetry in Bz develops for Rashba coupling and finite Bx, and for disorder across the width the symmetry for By can also be broken; their example with V(x) is maximal for the field along the current and vanishes perpendicular to it [C-001]. The 90 deg axis arises when disorder across the width combines with By and Rashba coupling, as reported for Bi2Se3 [C-005]. Beach et al. find that geometry alone can dominate asymmetric patterns in a Bi2Se3 junction [C-006].

**Alternatives.** This claim is itself the exclusion of an alternative.

**Standard practice.** An alternative is excluded by a test whose outcome differs between the two (P-6). (P-6, P-15)

**Strongest reading.** Bulk centrosymmetric PtTe2 should have little Rashba splitting (p. 6; SI 4.1), and a spin-orbit mechanism whose asymmetry is led by the perpendicular field is disfavoured by the data. One led by contact asymmetry and the parallel field is not excluded by any test.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6; C-001; C-005
- **Would settle it:** Simulations with fB = 0, Rashba coupling and contact-asymmetric potential at physical Zeeman energy; or an electrode-geometry control.
- **Summary:** Weak bulk spin-orbit coupling makes it implausible, but Rashba coupling with contact asymmetry gives the same angle law and is not tested.

### D-06: Disorder strength estimate

**Claim (verbatim).** "This range motivates the choice Wdis /t = 1.1 as a representative value for intermediate disorder" (SI Sec. 4.1, Eq. (S18), Table S2)

**Internal evidence.** Eq. (S18) is Wdis/t = (48 a0/le)^(1/2) (mu/t)^(1/4), a0 = 3 nm. Rows (le in nm, mu/t): (356, 2.8) gives 0.82, table 0.45; (225, 2.2) gives 0.97, table 0.44; (80.7, 2.9) gives 1.74, table 0.97; (218, 6.4) gives 1.29, table 1.3; (115.9, 6.6) gives 1.79, table 1.84. All five tabulated values equal (48 a0/le)^(1/2) mu/(4t) to within rounding. So the range is 0.82 to 1.8 by the printed formula, not 0.44 to 1.84; 1.1 lies inside it and 1.95 above it.

**Literature.** The formula is attributed to [S11]; it was not traced there.

**Alternatives.** A misprint in Eq. (S18).

**Standard practice.** Numbers follow from the stated formula. (P-12)

**Strongest reading.** 1.1 is a reasonable intermediate value under either form.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (S18), Table S2
- **Would settle it:** The formula actually used.
- **Summary:** Three of five Table S2 values do not follow from Eq. (S18) with the tabulated inputs.

### D-07: Effective field range

**Claim (verbatim).** "Using A = 0.9 × 2.9 µm2 and Asim = 90 × 360 nm2" (SI Sec. 4.5; Methods)

**Internal evidence.** Asim = 0.0324 um2. With A = 2.61 um2 (SI) the 0.5 to 4.5 T range converts to 6.2 to 55.9 mT and 3 T to 37 mT. With A = 2.2 um2 (Methods; 0.8 x 2.75 um in Table S1) it gives 7.4 to 66 mT and 44 mT. The quoted 7 to 63 mT (and 28, 42 mT) correspond to A = 2.31 um2.

**Literature.** None needed.

**Alternatives.** Rounding does not cover a 20 percent spread.

**Standard practice.** One value per quantity. (P-11, P-12)

**Strongest reading.** The calculated fields are comparable to the experimental ones within about 20 percent.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Sec. 4.5; Methods; Table S1
- **Would settle it:** One device area, and labels recomputed from it.
- **Summary:** That area gives 6 to 56 mT, not the quoted 7 to 63 mT; Methods and Table S1 give other areas.

## Group D summary

- Verdicts: 0 Supported, 4 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03
- Registry changes made in this phase: none
