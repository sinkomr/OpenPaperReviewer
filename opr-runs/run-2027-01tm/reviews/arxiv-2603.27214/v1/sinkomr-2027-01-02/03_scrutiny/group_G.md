# Group G: Exchange estimate and generalisation

### G-01: Exchange law J0 exp(-2kd)

**Claim (verbatim).** "J ~ J0exp(-2kd), here J0, k, and d represent the in-plane nearest-neighbor magnetic exchange coupling strength in the magnetic layer, the decay constant and the interlayer distance" (IV, p. 9)

**Internal evidence.** J0 is defined as the in-plane Cr-Cr exchange of the magnetic layer. That number describes superexchange between two localised Cr spins through Br; it does not determine the prefactor for coupling a Cr moment to NbSe2 conduction electrons, which is what sets YSR or Shiba physics. No derivation is given.

**Literature.** Ref. 58 treats exchange coupling between two ferromagnetic metals across a barrier, with strength set by barrier height and Stoner splitting [C-009]; its abstract gives no such prefactor.

**Alternatives.** Not applicable to a model statement.

**Standard practice.** A coupling estimate normally uses DFT or a measured bound-state energy (P-14).

**Strongest reading.** Tunnelling-type coupling falls off roughly exponentially with distance, with a prefactor not fixed by J0.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: IV; C-009
- **Would settle it:** A first-principles calculation of the Cr-Nb exchange or induced splitting for this interface.
- **Summary:** The prefactor is the wrong exchange constant for a moment-to-conduction-electron coupling.

### G-02: |J0| = 1-1.5 meV from neutrons

**Check.** CrBr3: J1 = -1.485 meV [C-011]. CrCl2 neutron work reports quasi-one-dimensional exchange [C-010]. Narath and Davis is an NMR analysis, not neutron scattering, and gives J_T/kB = 5.25 K (0.45 meV, convention dependent) for CrCl3 [C-012]. Ref. 28 for CrBr2 gives only a ratio J1/J2 ~ 3.35 from the spiral angle [C-007]; ref. 27 exchange values are from DFT [C-018].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-007; C-010; C-011; C-012; C-018
- **Would settle it:** A table of the J value taken from each reference.
- **Summary:** Order of magnitude is reasonable, but not all cited works are neutron measurements of this value.

### G-03: J_Cr-Nb much below 0.1 meV

**Claim (verbatim).** "the exchange coupling between Cr and Nb atoms in the topmost layer of NbSe2 is JCr−Nb ≪ 0.1 meV, much smaller than the superconducting gap size" (IV, p. 9)

**Internal evidence.** With the stated ranges: J0 exp(-2kd) is 1.5 x exp(-4) = 0.027 meV at k = 0.5 Å⁻¹, d = 4 Å and 1 x exp(-18) = 1.5e-8 meV at k = 1.5, d = 6. The arithmetic gives below 0.03 meV, but spans six orders of magnitude and inherits the prefactor problem of G-01. k has no source.

**Literature.** A DFT study of CrCl3/NbSe2 finds Cr-Nb pair exchange of about 0.05 meV in island interiors and 0.2 meV at edges [C-005], relying only on their relative size. A disputed model for CrBr3/NbSe2 uses a magnetisation of 100 meV [C-001]. These are different quantities and films, but neither supports a general "≪0.1 meV" bound.

**Alternatives.** Not applicable.

**Standard practice.** The quantity to compare with Δ is the dimensionless JSπρ or the induced band splitting, summed over neighbouring moments (P-14, P-15).

**Strongest reading.** The data, not this estimate, show the coupling is weak.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: IV; C-005; C-001
- **Would settle it:** DFT of this interface, or a bound on JSπρ from the measured gap spectra.
- **Summary:** The estimate rests on an inappropriate prefactor and an unsourced decay constant.

### G-04: J > Δ criterion

**Check.** For a spiral magnet on an s-wave film, ref. 30 gives a window sqrt(Δ² + (a+b)²) > B > sqrt(Δ² + (a-b)²), with B the s-d exchange field [C-008]: B > Δ is necessary, not sufficient. Refs. 31-34 treat nodal, skyrmion, chiral d-wave and heterostructure models [C-014] [C-015] [C-016] [C-017]; their abstracts do not state this criterion.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-008; C-014; C-015; C-016; C-017
- **Would settle it:** The equation in each cited work that gives J > Δ.
- **Summary:** J above Δ is a necessary condition in ref. 30 only, for the s-d exchange field, not a Cr-Nb Heisenberg constant.

### G-05: All these heterostructures couple weakly

**Claim (verbatim).** "These materials with completely different crystal structures and magnetic structures, when coupled with NbSe2 superconductor, result in similar weak interfacial coupling effects, indicating that the structural and magnetic properties are not the primary factors." (IV, p. 8)

**Internal evidence.** MnSe: ref. 53 reports an unchanged gap and no edge states [C-006]. CrCl3: ref. 50 reports edge YSR states, trivial [C-005]. CrBr3: ref. 47 reports trivial edge states [C-002], but ref. 46 reports topological superconductivity with Shiba bands and edge modes [C-001]; the paper cites ref. 46 only for the shift and does not mention this. MnTe: ref. 48 reports a double-gap spectrum on the film that is absent on bare NbSe2 [C-004]. CrI2/NbSe2 (ref. 49), cited elsewhere in the paper, reports edge in-gap states [C-003].

**Literature.** See above; the CrBr3 case is disputed in the literature.

**Alternatives.** The reports may differ through growth, moiré, resolution or interpretation; the paper does not discuss this.

**Standard practice.** A general statement should state and answer contrary reports (P-7).

**Strongest reading.** Several NbSe2-based films show no clear topological state; not all show unchanged superconductivity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001; C-002; C-003; C-004; C-006
- **Would settle it:** A discussion of refs. 46, 48 and 49 against this conclusion.
- **Summary:** Contrary reports for CrBr3, MnTe and CrI2 on NbSe2 are not addressed.

### G-06: Suggested route: metals or narrow-gap magnets

**Check.** A hedged design suggestion; a metallic overlayer would permit proximity pairing, which is standard physics. Whether that gives topological superconductivity is not claimed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** Reasonable hedged suggestion.

## Group G summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: G-03 (F)
- Registry changes made in this phase: none
