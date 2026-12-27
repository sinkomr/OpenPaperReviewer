# Group E: Transport experiments

### E-01: Circuit as low-energy sector

**Claim (verbatim).** "each programmed transport circuit realizes the corresponding low-energy two-band sector of the unified model" (Sec. IV B)

**Internal evidence.** In Eq. 9 the nearest-neighbour term γσ0τx conserves pseudospin. The FM low-energy pair (same pseudospin on A and B) keeps the full γ. The AFM and AM low pairs have opposite pseudospin on A and B, coupled only through t⊥ (splitting about 2γt⊥/M, Eq. 35), and Fig. 4f,j show them nearly or exactly degenerate at Γ. Sec. VII D says the nearest-neighbour connections are unchanged among the three configurations. Accordingly Fig. 4h,l split at Γ by 0.40 mS (0.12, 0.52), the same as FM, 0.42 mS (0.05, 0.47) in Fig. 4d (±0.05 mS). For a 2×2 Laplacian the FM value combines the sublattice grounding difference (the 0.12 mS splitting on X-M-Y, where the nearest-neighbour term vanishes) with the nearest-neighbour term: sqrt(0.42^2 - 0.12^2) = 0.40 mS, equal to the AFM and AM splitting. The inter-sublattice coupling is therefore the same in all three.

**Literature.** Not a literature question.

**Alternatives.** The sentence could mean only that each circuit shares the symmetry pattern of the corresponding sector, with other parameter values. The paper calls t⊥ a weak hybridisation (Sec. IV A), and one physical nearest-neighbour network cannot give both the full coupling of the FM sector and the second-order coupling of the AFM and AM sectors. Changed nearest-neighbour resistors between configurations would give weak coupling, but the methods exclude this. No alternative reading of 'two-band sector' with full coupling matches Fig. 4f.

**Standard practice.** P-20: no component values and no circuit-model overlay.

**Strongest reading.** Each configuration is a two-sublattice, single-orbital resistor lattice whose grounding and diagonal pattern follow the rule; it has the diagonal anisotropy of the model but not the AFM/AM inter-sublattice coupling.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. VII D; Eqs. 9-13; Fig. 4b,d,f,h,j,l
- **Would settle it:** Publish the resistor values and overlay the calculated 2×2 Laplacian bands of the built circuit on the measured ones.
- **Summary:** The same nearest-neighbour network is used in all three, but the AFM and AM sectors of Eq. 9 have only weak inter-sublattice coupling, and the measured splittings do not show it.

### E-02: Spectra reproduce theory

**Claim (verbatim).** "The experimentally reconstructed branches reproduce the characteristic FM-, AFM- and AM-type spectral relations along the Γ–X–M –Y –Γ path" (Sec. IV B; Sec. I)

**Internal evidence.** Seen in Fig. 4: FM branches split by about 0.12 mS along X-M-Y; AFM branches merge there; AM branches separate at X and Y. Not seen: the AFM branches of Fig. 4f are nearly coincident everywhere, whereas Fig. 4h splits by 0.40 mS at Γ. No theory curve is drawn on the data, and the units differ.

**Literature.** Not a literature question.

**Alternatives.** Merging of the AFM branches on X-M-Y follows from band folding alone when A and B are identical, which they are for Q and P constant (D-05); it does not test the antiunitary symmetry of Eq. 15.

**Standard practice.** P-12: the step from 2×2 eigenvalues to a 'spectral intensity' image is not described.

**Strongest reading.** The measured Laplacians differ among configurations in the way their resistor patterns require: boundary degeneracy, boundary splitting, and X/Y anisotropy.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b,d,f,h,j,l
- **Would settle it:** Plot calculated circuit bands over the data, with branches weighted by sublattice eigenvector.
- **Summary:** Boundary degeneracy (AFM), boundary splitting (FM) and X/Y anisotropy (AM) appear; weak AFM splitting does not, and no branch carries a pseudospin label.

### E-03: Measured pseudospin polarisation

**Claim (verbatim).** "The FM-type response is pseudospin-polarized" (Fig. 4 caption)

**Internal evidence.** Fig. 4d is two curves of one colour. The circuit 'realizes the corresponding low-energy two-band sector' (Sec. IV B): there is no second sector whose absence or weight could be measured.

**Literature.** Not a literature question.

**Alternatives.** The polarisation is assigned by construction from the TB model.

**Standard practice.** P-5.

**Strongest reading.** The FM-type lattice shows two sublattice branches split along X-M-Y.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4d; Sec. IV B
- **Would settle it:** Either build and measure both pseudospin sectors or state that the label is assigned from the model.
- **Summary:** The measured lattice has one two-band sector and the spectra carry no pseudospin information.

### E-04: AFM degeneracy observed

**Check.** Read at 500 dpi: single line at 1.12, 5.12 and 4.32 mS at X, M, Y. As all sites are equivalent in this configuration, the degeneracy also follows from band folding (D-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4h
- **Summary:** Fig. 4h shows one line along X-M-Y.

### E-05: Measured AM splitting

**Claim (verbatim).** "The AM-type response instead shows momentum-dependent pseudospin splitting, with the two sectors related by a C4z rotation." (Fig. 4 caption)

**Internal evidence.** Fig. 4l: branches at 1.12 and 4.32 mS at both X and Y, meeting at M. Only two eigenvalues along one path are plotted, without eigenvector weights. The sublattice assignment is nevertheless supported by Fig. 5c, where A and B injection spread along perpendicular diagonals, as the C4z relation between sublattices requires. What no panel measures is a pseudospin: that label is the model's name for the sublattice in its low-energy sector.

**Literature.** Not a literature question.

**Alternatives.** A lattice with rotated diagonals on two sublattices gives this spectrum without any spin degree of freedom; the labels come from the model.

**Standard practice.** P-5.

**Strongest reading.** Two branches of the AM-type lattice split at X and Y, and its two sublattices spread voltage along rotated directions, as expected for rotated diagonals.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4l; Fig. 5c
- **Would settle it:** Show the sublattice weight of each measured eigenvector over the k plane, and state that the pseudospin label is assigned from the model.
- **Summary:** Momentum-dependent splitting and rotation-related sublattices are seen; a pseudospin splitting is not measured, the label being assigned from the model.

### E-06: FM voltage profiles

**Claim (verbatim).** "excitation at neighboring A- and B-sublattice sites produces voltage profiles with different amplitudes but the same preferred spreading direction" (Sec. IV C)

**Internal evidence.** Fig. 5a: both injections spread along the anti-diagonal. Colour bars read only max and min, so a difference in amplitude cannot be read. How the polar lobes are computed is not described.

**Literature.** Not a literature question.

**Alternatives.** None for the direction.

**Standard practice.** P-5, P-17.

**Strongest reading.** Both sublattices share the preferred direction.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5a
- **Would settle it:** Give colour scales in volts.
- **Summary:** The direction is visible; amplitudes cannot be compared with max/min colour bars and unlabelled polar plots.

### E-07: AM orthogonal spreading

**Check.** In Fig. 5c the bright neighbours of the A site lie on the anti-diagonal and those of the B site on the diagonal. Values are not given, but the pattern is plain.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5c
- **Summary:** A and B maps lie along perpendicular diagonals.

### E-08: AFM versus AM spreading

**Claim (verbatim).** "Although the antiferromagnetic and altermagnetic encodings share a compensated pattern, their distinct voltage spreading illustrates how programmed circuit symmetry affects transport." (Abstract)

**Internal evidence.** Fig. 5b,c use the same checkerboard input; B injection spreads along the anti-diagonal in AFM and along the diagonal in AM.

**Literature.** Anisotropic conduction along the stronger bond is expected from Kirchhoff's laws.

**Alternatives.** The difference is set by which resistors the rule selects, which is what the claim says.

**Standard practice.** One board, one representative site per sublattice, no values; sufficient for a qualitative contrast.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5b,c
- **Summary:** Measured maps differ as the two selector rules require.

### E-09: Three signatures resolved

**Claim (verbatim).** "Reconstructed spectra and measured voltage distributions resolve the distinct signatures of these three transport analogs in momentum and real space." (Sec. I)

**Internal evidence.** Fig. 5a and 5b look alike for both injection sites: same anti-diagonal spreading, similar lobes. The text's only real-space difference for FM is amplitude, which cannot be read (E-06). In momentum space FM and AFM differ by the roughly 0.12 mS splitting on X-M-Y (Fig. 4d,h).

**Literature.** Not a literature question.

**Alternatives.** Grounding disorder could also give a small boundary splitting; tolerances are not stated.

**Standard practice.** P-17: no uncertainties.

**Strongest reading.** Real space separates AM from the other two; reconstructed spectra separate all three, FM from AFM by a small splitting.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a,b; Fig. 4d,h
- **Would settle it:** Give voltages with scale and uncertainty and show a real-space quantity that differs between FM and AFM.
- **Summary:** Spectra differ for all three; the real-space maps show FM and AFM with the same pattern and direction.

### E-10: SVD cutoff check

**Check.** The analysis is referred to the supplement. A resistive lattice with every node grounded is normally well conditioned, so little depends on it.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. VII E; Ref. [46]
- **Would settle it:** Report the singular-value spread of Z.
- **Summary:** The analysis is in the unsupplied supplement.

## Group E summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
