# Phase 3: Group C, Spin-phonon model and its conclusions

### C-01: New model explains the renormalization

**Claim (verbatim).** "we propose a new model considering spin-phonon coupling to explain frequency renormalization of the phonon part of the Raman spectrum" (Abstract)

**Internal evidence.** Table 2 gives C > 0 for every affected mode, and <S^z>0 > 0 is needed to match Tg(1), so the spin term of Eq. (4) can only raise a frequency. Below TN the fit also changes Ω (by −0.6, −2.4, −4.5 and −1.8 cm-1) and, for three modes, the sign of the three-phonon constant G. For Eg with S(0)=1.6 (Methods Topic 3), from 80 K to 5 K the G term changes by −0.41 cm-1 and the spin term by +0.08, so the whole observed softening on cooling comes from the 'anharmonic' term with negative G. Eg's 1.3 cm-1 deficit is the −2.4 cm-1 change of Ω offset by +0.95 from G and +0.15 from spin.

**Literature.** Mean-field treatments tie the shift to the nearest-neighbour correlation, approximately (M/Mmax)² [C-009]; a change of sign of the shift then comes from the sign of the coupling constant, not from a refitted baseline.

**Alternatives.** A negative coupling constant C with fixed Ω and G might describe Eg; the paper did not try it, or reports the opposite sign.

**Standard practice.** The anharmonic baseline should be fixed by the paramagnetic data and the magnetic term carry the whole departure (P-10, P-12).

**Strongest reading.** Three-parameter curves can be drawn through most low-temperature data. They do not show that spin-phonon coupling as modelled produces the observed shifts, in particular any softening.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eq. (4); paper: Table 2; C-009
- **Would settle it:** Refit with Ω and G fixed to the PM values and a spin term tied to the measured or mean-field order parameter squared.
- **Summary:** The spin term is positive for every mode; softening comes from refitted Ω and G.

### C-02: Model follows hardening and softening

**Claim (verbatim).** "a simple two-sublattice collinear antiferromagnet approach follows well both spin ordering induced hardening and softening of phonon modes observed in AFM phase of MnTe2" (Abstract)

**Internal evidence.** The red curves follow Tg(1) and Eg closely; they pass through scatter for Tg(2); for Tg(3) the curve is drawn from 0 to 70 K and follows Klemens below 40 K. Ω, G and C are all free below TN (three parameters for 8–12 points per mode).

**Literature.** None needed.

**Alternatives.** A smooth three-parameter function would fit these data whatever its physical origin.

**Standard practice.** Residuals and uncertainties are needed (P-2).

**Strongest reading.** A flexible function fits the Tg(1) and Eg data; the qualifier 'spin ordering induced' is not tested by the fit (C-01).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1C–E, G; paper: Table 2
- **Would settle it:** Show a fit with PM parameters held fixed, with residuals and parameter uncertainties.
- **Summary:** Curves track Tg(1) and Eg, poorly Tg(2); agreement relies on refitted baselines.

### C-03: Correlator linear in <S^z>

**Claim (verbatim).** "The present theory based on zeroth approximation of effective field also gives K12(ri − rα) ~< Sz >0" (Theoretical modelling, p. 5)

**Internal evidence.** Calculation: the paper defines K12 = <Si+Sα− + Si−Sα+> for spins on different sites. In a zeroth effective-field approximation inter-site averages factorize, <Si+Sα−> = <Si+><Sα−> = 0 for order along z. The longitudinal correlator is <SizSαz> = −<S^z>². Neither is linear in <S^z>. A linear form is what a single-site quantity would give.

**Literature.** [C-009] states the mean-field result Δω ∝ (M/Mmax)², for a ferromagnetic double perovskite. [8] was reached only as an abstract [C-016]; [25] was not read.

**Alternatives.** A different approximation (for example Bogolyubov–Tyablikov transverse correlations) has another form, but the paper names the zeroth effective field.

**Standard practice.** The spin function entering Eq. (4) should be given and checked against a known limit (P-11).

**Strongest reading.** The linear dependence is an assumption, not a derived result.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (1), p. 5; C-009
- **Would settle it:** Derive K12 explicitly; refit with a term proportional to <S^z>².
- **Summary:** A mean-field inter-site correlator is quadratic in <S^z>, and the transverse one defined vanishes.

### C-04: Table 2 parameters

**Claim (verbatim).** "Values of parameters Ωqλ, C and G derived from fitting Equation (4) to experimental data." (Table 2, p. 6)

**Internal evidence.** With hc/k = 1.4388 cm K (not stated) the PM rows reproduce the black curves for Tg(1), Eg, Ag and Tg(2). The Tg(3) row gives 109.44 at 0 K against 110.0 plotted. The AFM rows need <S^z>0(0) between about 1.4 and 1.8 to hit the plotted values. The paper gives TN of about 90 K (p. 3) and names a zeroth effective-field approximation (p. 2), but neither S, the amplitude nor <S^z>0(T).

**Literature.** [C-001] is the source of the Tg(3) paramagnetic points (claim B-06).

**Alternatives.** Rounding of parameters cannot explain a 0.56 cm-1 miss.

**Standard practice.** Parameter uncertainties and correlations are needed, above all for Ω and G, which trade off (P-2).

**Strongest reading.** The table is roughly consistent with most plotted curves.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 2; paper: Eq. (4); paper: Fig. 1E
- **Would settle it:** Give <S^z>0(T), S, TN, the unit conversion, uncertainties and the fit ranges.
- **Summary:** Not reproducible without S and <S^z>(T); no uncertainties; Tg(3) PM row misses its curve.

### C-05: Spin term scales as 1/Ω

**Check.** A coupling quadratic in displacements carries ⟨u²⟩ ∝ 1/(MΩ), so the 1/Ω factor is expected. [21] was not read.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. (4)
- **Summary:** Quantizing the displacement gives a 1/Ω factor for a second-order coupling.

### C-06: No Ag spin-phonon binding

**Claim (verbatim).** "for Ag mode the spin-phonon binding is absent" (Discussion, p. 7)

**Internal evidence.** Ag deviates from Klemens by up to about 0.1 cm-1.

**Literature.** None needed.

**Alternatives.** A small coupling, or cancellation between exchange paths, gives the same data.

**Standard practice.** State a bound (P-2).

**Strongest reading.** No Ag anomaly larger than about 0.1 cm-1 (0.06%).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1F
- **Would settle it:** Give an upper bound on the Ag shift.
- **Summary:** No shift above about 0.1 cm-1 is resolved; that is a bound, not absence.

### C-07: Symmetry reason for the Ag null

**Claim (verbatim).** "Evidently, it relates to magnetic order, which has the same Ag symmetry" (Discussion, p. 7)

**Internal evidence.** No derivation is given. Calculation: a totally symmetric mode coordinate Q multiplies any invariant, including the exchange energy Σ<Si·Sj>, so a term Q·Σ<Si·Sj> is allowed.

**Literature.** [C-006] gives the magnetic space group as Pa-3, the full crystal symmetry, consistent with an Ag-invariant order.

**Alternatives.** A small derivative of J with respect to the Ag coordinate would explain the null.

**Standard practice.** A symmetry claim needs the invariant written down (P-11).

**Strongest reading.** The data show no Ag anomaly; the reason is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7; C-006
- **Would settle it:** Give the invariant analysis for the magnetic space group.
- **Summary:** Sharing the order's symmetry permits coupling rather than forbidding it.

### C-08: Strong spin–lattice interplay

**Claim (verbatim).** "The observed renormalization of phonon frequencies provides clear evidence of a strong interplay between lattice vibrations and magnetic ordering in MnTe2." (Conclusions, p. 8)

**Internal evidence.** The Eg departure sets in near TN and grows on cooling. Other modes move by 0.2 cm-1 or by amounts comparable to scatter.

**Literature.** [C-003] independently reports a change in the Eg region below TN, though it reads it differently.

**Alternatives.** Magnetostriction changes the lattice constant at TN and shifts phonons without phonon-modulated exchange; no thermal-expansion data are given.

**Standard practice.** An independent observable (linewidth, expansion, field) would help (P-7).

**Strongest reading.** Magnetic ordering measurably affects the Eg frequency, by about 1%.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1D
- **Would settle it:** A same-instrument series with uncertainties through TN, plus linewidths.
- **Summary:** Eg supports a coupling of about 1%; 'strong' for several modes is not shown.

## Group C summary

- Verdicts: 1 Supported, 4 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03, C-04
- Registry changes made in this phase: none
