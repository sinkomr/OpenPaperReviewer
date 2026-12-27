# Group C: Thickness and strain dependence

### C-01: ρε evolves with strain

**Claim (verbatim).** "In epitaxial ferromagnetic Fe85 Mn15 and Fe50 Co50 films, the magnetoresistance evolves systematically with thickness-dependent lattice strain" (Abstract)

**Internal evidence.** Fig. 3 shows ρε and ε falling together: eight Fe85Mn15 thicknesses (0.112 to 0.044 µΩ·cm) and five Fe50Co50 (0.047 to 0.0015). Calculation from plotted values: a linear fit of ρε on ε has R² = 0.98 (Fe85Mn15) and 0.96 (Fe50Co50). The two y axes have independent offsets, and there are no error bars. The strain values themselves are qualified in A-02.

**Literature.** None needed for the observation.

**Alternatives.** Both quantities depend on thickness (see C-03); that concerns cause, not the co-variation stated here.

**Standard practice.** One device series, uncertainties not given (P-2, P-10). This limits precision, not the trend.

**Strongest reading.** The claim as written: a systematic co-evolution.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both series show ρε and the plotted strain falling together with thickness.

### C-02: ρε vanishes on relaxation

**Claim (verbatim).** "above 26.8 nm, the lattice constant becomes nearly thickness independent, the residual strain approaches zero, and ρε concomitantly vanishes." (p. 4)

**Internal evidence.** Fig. 3b: at 26.8 nm ρε = −0.0048 µΩ·cm (about 10 % of the 6 nm value) with ε ≈ 0; above it there is one point, 43.8 nm, at −0.0015. No uncertainties.

**Literature.** None needed.

**Alternatives.** A 1/t interface term also becomes small in thick films.

**Standard practice.** P-2, P-4. The underlying data are in Note S5.

**Strongest reading.** ρε is near zero at 43.8 nm, where the strain is near zero.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Would settle it:** uncertainties on ρε and a second relaxed film.
- **Summary:** Near-zero values are shown at one thickness above 26.8 nm, without uncertainties.

### C-03: Strain is the controlling parameter

**Claim (verbatim).** "identifies lattice strain as the key structural parameter controlling this MR response." (p. 4)

**Internal evidence.** The only handle on strain is thickness, so strain, interface-to-volume ratio, residual resistivity and crystalline quality change together. Calculation from Fig. 3 values: fitting ρε = a + b/t gives R² = 0.93 for Fe85Mn15 (strain fit 0.98) and 0.98 for Fe50Co50 (strain fit 0.96). One alloy slightly favours strain, the other 1/t. Fe85Mn15 keeps ρε = 0.044 µΩ·cm at 40 nm. Film resistivity against thickness is not reported. The vanishing in thick Fe50Co50 (C-02) does not separate the two.

**Literature.** A cos² term along the normal that scales as an interface effect is established in Pt/Co/Pt [C-003], and single-layer films show an interface-assigned mz² term that varies with thickness [C-001].

**Alternatives.** Interface AMR; thickness-dependent scattering (size effect, roughness); strain relaxation through dislocations changing the scattering. Nothing measured excludes them.

**Standard practice.** Strain is varied at fixed thickness (different substrates or buffers, or piezoelectric straining), or thickness at fixed strain (P-4, P-13).

**Strongest reading.** ρε correlates with the plotted strain across two thickness series. That is C-01, not control by strain.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3; C-003; C-001
- **Would settle it:** ρε for films of one thickness on buffers with different lattice constants, with identical interfaces.
- **Summary:** Strain is confounded with thickness, and a 1/t law describes the data comparably well.

### C-04: Opposite signs from opposite strain states

**Claim (verbatim).** "The opposite LMR signs in Fe85 Mn15 and Fe50 Co50 further reflect their opposite strain states" (Introduction)

**Internal evidence.** Fig. 3 plots ε on positive axes for both alloys, both falling towards zero with thickness, and the text calls the strain out-of-plane compressive (p. 3). Both films are grown on MgO(001) and both relax upward in the same way. No opposite strain state is shown anywhere. Page 5 explains the sign instead through σoff.

**Literature.** None needed.

**Alternatives.** The sign may follow from band structure or interface chemistry of the two alloys.

**Standard practice.** P-9.

**Effect.** The sign is accounted for separately on p. 5 through σoff, and neither the abstract nor the summary (p. 5) uses opposite strain states. Removing the clause leaves the other conclusions as written.

**Strongest reading.** The two alloys have opposite ρε signs.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a,b; paper: p. 3
- **Would settle it:** lattice constants of both series with the sign convention, or removal of the sentence.
- **Summary:** The paper's own figure gives the same strain sign for both alloys.

## Group C summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03
- Registry changes made in this phase: none
