# Scrutiny, group F: Two-sector model

### F-01: Two sectors with distinct particle-hole symmetry

**Claim (verbatim).** "Combined with earlier Hall and magnetoresistance results, these data imply that the overdoped cuprate strange metal contains two transport sectors with distinct particle-hole symmetry" (Abstract)

**Internal evidence.** The inference: Hall and S(0) look Fermi-liquid-like, MR does not, so the sector behind MR is nearly particle-hole symmetric. The new data are S(H), which is anomalous. An exactly particle-hole-symmetric sector has no thermopower at any field; a nearly symmetric one could (F-05), but none is computed, so S(H) does not single it out. The S(0) leg holds quantitatively only for one sample (B-01).

**Literature.** Ref. [30] proposes two charge sectors from MR and Hall data [C-014], so the idea has independent motivation. Symmetry considerations give zero thermoelectric αxx at particle-hole symmetry [C-002].

**Alternatives.** A single band with anisotropic or field-dependent scattering, SC fluctuations on a Fermi liquid, or other inhomogeneity models. None is computed and compared.

**Standard practice.** For a tier-3 claim, a quantitative model and a discriminating test (P-7).

**Strongest reading.** The MTEP data are not explained by the authors' simple Boltzmann estimate, and do not contradict a two-sector phenomenology suggested by earlier work.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Eqs. (5); C-002, C-014
- **Would settle it:** A quantitative composite model fitting ρ, Hall, S and S(H) of one crystal, compared with a single-fluid alternative.
- **Summary:** Two sectors remain a possible reading of earlier Hall and MR work; the thermopower data do not by themselves imply them.

### F-02: Symmetry requirement for S(0) and Hall

**Check.** Standard: both vanish at exact particle-hole symmetry [C-002]. "Compensated" must mean particle-hole symmetric, as the paper later specifies.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002
- **Summary:** Both quantities are odd under particle-hole conjugation.

### F-03: Model reconciles S(0) with anomalous MTEP

**Claim (verbatim).** "This picture reconciles conventional zero-field transport with anomalous magnetothermopower and magnetoresistance" (Abstract)

**Internal evidence.** Nothing in the paper computes S, S(H) or a Hall coefficient of the composite, or compares a model curve with data. Eqs. (5) contain no ∇T. Eq. (8) is a resistance only, and the paper calls it qualitative. The paper calls the framework phenomenological and minimal (p.2, p.9).

**Literature.** The linear-MR ingredient is established for charge-neutral two-component systems [C-004]; that source says nothing about thermopower here.

**Alternatives.** A composite could make the Fermi-liquid islands' Seebeck signal field dependent by redistributing the temperature drop between islands and matrix. That is not proposed or computed, and it would be bounded by the islands' own value.

**Standard practice.** A model said to reconcile data is normally solved and compared with them (P-7).

**Strongest reading.** The picture is a hypothesis in which a Fermi-liquid-like Hall and zero-field response coexists with anomalous field response, with a qualitative route to linear MR. This narrower statement is what stands; the thermopower part is not derived.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** F-05
- **Basis:** paper: Eqs. (5)–(8), p.8–9; C-002, C-004
- **Would settle it:** Solve a composite with thermal and electrical transport and show S(H) with the observed sign change for stated parameters.
- **Summary:** Stands only as a qualitative proposal with a route to linear MR; the reconciliation with the magnetothermopower is asserted, with no thermopower derived.

### F-04: Linear MR from the CDL

**Check.** Eqs. (6)–(8) reproduce the recombination mechanism of Ref. [71] [C-004]. Eq. (7) requires (µB)² ≫ W/ℓR ≫ 1. No µ, τR or W is estimated, and adding Eq. (8) in series does not give the quadrature form of A-05 (P-15).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. (6)–(8); C-004
- **Would settle it:** Estimate µ, τR, W and check the window at 10–60 T.
- **Summary:** The known mechanism is invoked, but its window requires μB ≫ 1 in the CDL, not argued, and the observed H/T quadrature form is not derived.

### F-05: Field-dependent thermopower from a compensated sector

**Claim (verbatim).** "Because the CDL remains nearly compensated, the leading zerofield Seebeck contribution stays small, whereas the fielddependent longitudinal component can become large." (Discussion d, p.9)

**Internal evidence.** The paper says the CDL is "nearly" compensated and that the cancellation "need not be exact" (p.8). Eqs. (5) as printed describe the exactly compensated case: no imbalance term and no ∇T. Adding a thermal drive F to Eq. (5a) and setting j = 0, Eq. (5b) gives E = −P × B/ρ0, so E is perpendicular to P. In the uniform bulk that is a Nernst voltage, not a Seebeck one. No S_xx(B) is derived.

**Literature.** At exact particle-hole symmetry the longitudinal thermoelectric response vanishes while the transverse one need not [C-002]; with isotropy or an in-plane mirror, S_xx then vanishes at every field.

**Alternatives.** Away from exact symmetry the statement is possible. In this review's two-carrier check (equal mobilities, 5 % density imbalance, opposite carrier thermopowers), S_xx is about 10 times its zero-field value at μB = 3 and about 95 times at μB = 10, at the price of a growing Hall angle. Whether the CDL has such a residue, and the needed μB, is not shown.

**Standard practice.** A claimed response is derived from the transport equations with its drive (P-14).

**Strongest reading.** A nearly, not exactly, compensated sector could have a small zero-field Seebeck coefficient and a much larger one in a strong field.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. (5a–d), p.8–9; C-002
- **Would settle it:** Derive S_xx(B) from Eqs. (5) with a ∇T drive and an explicit imbalance term, and show that the required μB and Hall angle agree with the data.
- **Summary:** Possible for an imperfectly compensated sector, but not derived: Eqs. (5) have neither thermal drive nor imbalance, and as written give no longitudinal Seebeck response.

### F-06: CDL governs anomalous MR and MTEP

**Claim (verbatim).** "the surrounding phase-incoherent CDL governs the anomalous MR and magnetothermopower." (Discussion summary, p.9)

**Internal evidence.** Support is the qualitative argument of the discussion. The paper labels the model phenomenological but still states that the CDL governs both responses. The MR half is at most a qualitative possibility (F-04); for the MTEP half no response is derived (F-05).

**Literature.** No source opened shows a CDL thermopower.

**Alternatives.** Fluctuating vortices in the islands or a Fermi liquid with field-dependent scattering.

**Standard practice.** P-7.

**Strongest reading.** A CDL-containing composite is one candidate origin of the anomalous MR, and possibly of the MTEP; neither assignment is demonstrated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** F-05
- **Basis:** paper: Eqs. (5)–(8), Fig. 6; C-002, C-004
- **Would settle it:** As for F-03, plus an independent measure of the paired volume fraction that tracks the MR and MTEP.
- **Summary:** The CDL is at most a candidate for the anomalous MR; no calculation or measurement shows that it governs the magnetothermopower.

### F-07: Nodal quasiparticles are particle-hole symmetric

**Check.** Eq. (4) gives ±E symmetric pairs by construction; linearisation at a node gives a Dirac cone.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. (4)
- **Summary:** Follows from the Bogoliubov spectrum linearised at the nodes.

### F-08: Resonant scattering gives τ ∝ 1/|ε|

**Check.** Ref. [35] derives τk ∝ 1/k for a weak short-range potential and τk ∝ k for Coulomb impurities [C-003]. That resonant phase slips give 1/|ε| is not shown for this system. Only the qualitative µ(T) of the model depends on it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.8; C-003
- **Would settle it:** Give the T-matrix calculation or a reference for resonant scattering in this state.
- **Summary:** No derivation is given; in the graphene source cited for the analogy, τ ∝ 1/k arises from short-range potential scattering.

### F-09: FL islands in a paired background

**Claim (verbatim).** "disconnected FL islands embedded in a surrounding compensated Dirac liquid (CDL) of phase-incoherent Bogoliubov quasiparticles." (Introduction, p.2; Fig. 6)

**Internal evidence.** Fig. 6 is a sketch. The paper calls this the simplest nonpercolating realisation, more generally a resistor network (p.2, p.7), and notes that Ref. [26] has the opposite arrangement. It cites Ref. [38] for persistent pairing and inhomogeneity (p.6–9), without saying that the arrangement seen there is opposite.

**Literature.** Ref. [38] finds "puddled superconductivity, featuring nanoscale superconducting islands in a metallic matrix" in overdoped (Pb,Bi)2201 [C-005], with a gap persisting beyond the dome inside an inhomogeneous state.

**Alternatives.** SC islands in a metal (Ref. [38]) would put the Fermi liquid on the percolating path, and Eq. (3) would no longer apply.

**Standard practice.** A topology asserted for a material is normally reconciled with its local-probe data.

**Strongest reading.** Some real-space mixture of paired and metallic regions is plausible; which is connected is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; C-005
- **Would settle it:** Local spectroscopy at T > Tc showing connected gapped matrix and disconnected metallic regions, or a reason the 4 K topology inverts.
- **Summary:** No measurement here probes real space, and a tunnelling study of this material that the paper cites reports superconducting puddles in a metallic matrix.

### F-10: Model may account for all transport data

**Check.** The discussion itself defers quantitative modelling to future work. "May" softens the wording but the statement says more than any result shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** F-05
- **Basis:** paper: Discussion, Eqs. (3)–(8)
- **Would settle it:** A quantitative effective-medium or network calculation against ρ(T,H), Hall, S and S(H).
- **Summary:** No transport quantity, including T-linear resistivity, is computed from the model and compared with data.

### F-11: Pairing survives far above Tc in Hubbard calculations

**Check.** Ref. [40], read as a preprint, gives a pair binding energy of about 0.7t, much larger than kB Tc, and says pairs "should probably exist" above Tc [C-016]. It is a small-cluster result, not specific to overdoped Bi2201. Ref. [41] was not read.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-016
- **Summary:** Ref. [40] reports a two-hole binding energy far above the experimental Tc in cluster calculations.

## Group F summary

- Verdicts: 3 Supported, 4 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
