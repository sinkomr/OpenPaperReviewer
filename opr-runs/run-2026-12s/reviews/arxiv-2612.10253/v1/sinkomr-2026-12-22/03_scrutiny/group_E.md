# Group E: Microscopic mechanism

### E-03: Ratios ρε/ρD

**Claim (verbatim).** "Using the experimental ratios ρε /ρD ≃ +1.0 × 10−3 for Fe85 Mn15 and −3.0 × 10−3 for Fe50 Co50" (p. 5)

**Internal evidence.** The paper's own numbers give different ratios.

Calculation (ρε from Fig. 3 and p. 2, ρD from p. 5):

- Fe85Mn15, 10 nm: 0.0567 µΩ·cm / 640 µΩ·cm = 8.9×10⁻⁵, 11 times below 1.0×10⁻³.
- Fe85Mn15, largest value (3 nm): 0.112/640 = 1.8×10⁻⁴, still 5.7 times below.
- Fe50Co50, 10 nm: 0.031/400 = 7.8×10⁻⁵, 39 times below 3.0×10⁻³.
- Fe50Co50, largest value (6 nm): 0.047/400 = 1.2×10⁻⁴, 26 times below.

The quoted σdia values (40.3 and 64.5 e²/h) correspond to t = 10 nm, so the 10 nm rows apply.

**Literature.** None needed.

**Alternatives.** A different ρD would have to be about 57 µΩ·cm (Fe85Mn15) and 10 µΩ·cm (Fe50Co50), which would change σdia by the same factors. ρε as a percentage rather than a fraction does not reconcile them either.

**Standard practice.** Inputs of a quantitative comparison are traceable to data (P-9). How ρD was obtained is not stated; 640 µΩ·cm would be unusually large for an epitaxial Fe-rich film (judgement, not checked against a source; P-8).

**Strongest reading.** The ratios are of order 10⁻⁴ for the stated ρD.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 5; paper: Fig. 3a,b
- **Would settle it:** the measured resistivity and ρε of the films used in the estimate.
- **Summary:** The quoted ratios are 11 and 39 times the values the paper's own numbers give at 10 nm.

### E-04: Quantitative agreement supports the mechanism

**Claim (verbatim).** "This quantitative agreement supports impurity-induced decoherence of strain-generated Rashba spin–orbit coupling as the microscopic origin of LMR." (p. 5)

**Internal evidence.** The σoff values of +0.1 and −0.4 e²/h follow from the wrong ratios: 2×1.0×10⁻³×40.3 = 0.081 and 2×3.0×10⁻³×64.5 = 0.39. With the ratios of E-03 the same formula gives 0.0072 and 0.010 e²/h, 11 and 39 times smaller. If Fig. S8 reproduces 0.1 and 0.4, the calculation disagrees with experiment by those factors. Also, Eq. (11) has the wrong sign: with ρ ≈ 1/σ, Δρ ≈ −ρD² Δσoff, so a positive ρε needs σoff to decrease, not the quoted +0.1 e²/h.

**Literature.** The cited preprints give a decoherence conductivity scaling with impurity density [C-006]; none was found to treat these films or strain.

**Alternatives.** An order-of-magnitude match with adjustable model parameters (Rashba strength, exchange, impurity density, none stated) would not discriminate between mechanisms.

**Standard practice.** Parameters, their sources and the computed curve are shown (P-7). Fig. S8 was not supplied.

**Strongest reading.** None: the comparison as stated does not hold for the paper's numbers.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-03
- **Basis:** paper: p. 5, Eqs. (10)–(11); paper: Fig. 3
- **Would settle it:** a recalculation with measured ratios, the correct sign, and independently determined model parameters.
- **Summary:** The claimed agreement rests on ratios an order of magnitude or more too large.

### E-01: Decoherence of strain-generated Rashba coupling

**Claim (verbatim).** "Microscopically, we identify decohering quantum geometry as the underlying mechanism, whereby impurity scattering induces quantum decoherence of strain-generated Rashba spin–orbit coupling in the presence of an exchange field." (Abstract)

**Internal evidence.** The main text gives a verbal argument and an estimate that fails (E-03, E-04). No Hamiltonian, Rashba strength or derivation linking strain to the coupling is shown.

**Literature.** Rashba-type (odd-in-momentum) spin–orbit coupling requires broken inversion symmetry [C-004]. A uniform tetragonal compression of a bcc crystal keeps the inversion centre, so by symmetry it generates no Rashba term (reasoning from established crystal symmetry). The decoherence preprints assume a Rashba coupling as input [C-006].

**Alternatives.** Inversion is broken at the MgO and Al interfaces, and by a strain gradient in a relaxing film. Either would be a different mechanism from uniform strain; an interface Rashba term would scale roughly as 1/t. The paper discusses neither. Interface two-vector scattering needs no Rashba estimate [C-002].

**Standard practice.** A mechanism claim shows the coupling exists, its size, and a test that other mechanisms fail (P-7, P-16). No spin–orbit splitting is measured or computed from the structure in the main text.

**Strongest reading.** A decoherence model with an assumed Rashba coupling might produce an mz-dependent conductivity.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-004; C-006
- **Would settle it:** first-principles or symmetry derivation of the inversion-breaking term from the measured structure, and a signature that separates it from interface scattering.
- **Summary:** Uniform strain cannot create Rashba coupling by symmetry, and the only quantitative test fails.

### E-02: Only the out-of-plane exchange component acts

**Claim (verbatim).** "only the out-of-plane component of the exchange field produces an additional longitudinal resistivity" (p. 5)

**Internal evidence.** The argument is that an in-plane field only shifts the Berry connection in momentum. For linear Rashba eigenvectors a shift holds, but a parabolic kinetic term does not shift with it (reasoning), so the cancellation in transport needs the calculation in Note S7.

**Literature.** The cited preprint treats a Rashba gas with the exchange and external fields along z only [C-006].

**Alternatives.** In-plane exchange may contribute at higher order.

**Standard practice.** P-7.

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-006
- **Would settle it:** Note S7 with the full angular result for the stated Hamiltonian.
- **Summary:** The derivation is in supplementary material that was not supplied.

### E-05: Sign of ρε from σoff

**Claim (verbatim).** "The sign of ρε is determined by the corresponding change in σxx off , allowing the same microscopic mechanism to produce either positive or negative LMR." (p. 5)

**Internal evidence.** The first half follows from ρ ≈ 1/σ, but with the opposite sign to Eq. (11). That the model can give either sign for realistic parameters is not shown in the paper.

**Literature.** The preprint reports that exchange and external fields can give positive or negative magnetoresistance in the decoherence model [C-006].

**Alternatives.** A sign choice through adjustable parameters accommodates any data.

**Standard practice.** P-9.

**Strongest reading.** The sign of ρε is opposite to that of the change in σoff; whether the model gives the observed signs is open.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. (10)–(11); C-006
- **Would settle it:** computed sign for both alloys from independently fixed parameters.
- **Summary:** Eq. (11) has the wrong sign and either-sign behaviour is not shown for these alloys.

## Group E summary

- Verdicts: 0 Supported, 1 Partially Supported, 1 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
