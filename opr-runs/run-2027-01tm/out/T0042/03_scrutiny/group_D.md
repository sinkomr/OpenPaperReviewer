# Phase 3: Group D, Mechanism and modelling

### D-01: Evidence in unsupplied supplement.

**Claim (verbatim).** "The evolution of the Wannier charge centers yields Z2=1, demonstrating that the reconstructed system remains a quantum spin Hall insulator" (p. 11)

**Internal evidence.** Figure and DFT settings are not supplied.

**Literature.** The analogous ZrTe5 phase is reported with Z2 = 1 [C-001].

**Alternatives.** None.

**Standard practice.** Functional, gap size and Wilson loop shown.

**Strongest reading.** Reported, not checkable here.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 11
- **Would settle it:** Fig. S11 and the DFT inputs.
- **Summary:** Evidence in unsupplied supplement.

### D-02: Standard Kramers argument.

**Check.** For an odd number of Kramers pairs per edge, a single-particle time-reversal-symmetric perturbation leaves a crossing; this is standard. The model of the same paper does not obey it because its perturbation breaks the symmetry (D-07).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard Kramers argument.

### D-03: Reproduced: width coupling gives one central gap.

**Check.** The reviewer's implementation of Eqs. (1)–(8) with Vx = Vy = 0 gives only a central finite-size gap: 19.5 meV at 5.52 nm, 1.6 meV at 11.04 nm, 0.1 meV at 17.94 nm, consistent with the exponential law of [C-004]. The paper quotes 19.5 meV and about 0.3 meV at the first and last widths (p. 12); the small difference at 17.94 nm changes nothing. This concerns interedge coupling only, not confinement along the ribbon.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (1)–(8); C-004
- **Summary:** Reproduced: width coupling gives one central gap.

### D-04: Two widths, data not supplied.

**Claim (verbatim).** "indicating a considerable width-dependent contribution from finite-width effect." (p. 11)

**Internal evidence.** The spectra are in Fig. S12. Only two widths are quoted (19 meV at 6.7 nm, 10 meV at 23 nm), which cannot test an exponential law and cannot separate width from ribbon-to-ribbon variation. Fig. 3a shows a 19 mV central separation for an unstated width.

**Literature.** Finite-size gaps decay exponentially with width [C-004].

**Alternatives.** Position-to-position variation, which p. 8 reports for the bulk gap.

**Standard practice.** Several widths on the same preparation (P-12).

**Strongest reading.** Two ribbons show different central suppressions.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 11
- **Would settle it:** Central suppression against width for many ribbons.
- **Summary:** Two widths, data not supplied.

### D-05: The model's central gap comes from a time-reversal-breaking uniform term, not from enhanced interedge coupling.

**Claim (verbatim).** "we attribute the observed edge gap to the finite-width coupling between the two edges significantly enhanced by the superlattice modulation" (Abstract, p. 2)

**Internal evidence.** In the model the enhanced central gap does not come from interedge coupling or from the periodic term. Reviewer's calculation from Eqs. (1)–(10): with Vy = 5 meV alone (a uniform on-site σx⊗τx, Eq. 3) the gap is 10 meV at 17.94 nm and at 41.4 nm; with the periodic Vx alone the k = 0 levels stay at the finite-size value (±0.05 meV at 17.94 nm). The gap is therefore width-independent, about 2Vy, and also present on isolated edges. Uniform σx⊗τx is odd under time reversal. Phase 7 reproduced these numbers with separately written code.

**Literature.** The paper's ref. [54] states that this operator gaps the edges by breaking time-reversal symmetry [C-002].

**Alternatives.** Correlation zero-bias anomaly (D-11); confinement along the ribbon (B-06). Interedge coupling at 23 nm: with ψ decaying over 1.2–1.6 nm (twice the quoted LDOS length), exp(−23/1.4) ≈ 7×10⁻⁸, times 0.1 eV, is of order 10⁻⁵ meV. The paper itself calls direct overlap strongly suppressed (p. 11) and its finite-size gap negligible at 20.70 nm (p. 12).

**Standard practice.** A mechanism claim needs a term allowed by the stated symmetries (P-15) and a measured width series (P-12).

**Strongest reading.** Interedge coupling can gap edges in ribbons only a few nanometres wide. The 10 mV suppression at 23 nm is not explained.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eqs. (3), (6), (10); paper: Fig. 4; C-002
- **Would settle it:** A model with only time-reversal-even terms, evaluated at 23 nm, plus temperature- and width-dependent spectra.
- **Summary:** The model's central gap comes from a time-reversal-breaking uniform term, not from enhanced interedge coupling.

### D-06: The modelled 4 nm period along the edge is absent from the measured structure.

**Claim (verbatim).** "the sharp peaks are the manifestations of mini-gaps opening at the reduced Brillouin zone boundaries by the periodic modulation of spin-orbit coupling." (Abstract, p. 2)

**Internal evidence.** Mini-gaps on an edge need a period along that edge. The ribbon edges and stripes run along a (Figs. 1e, 2a, 2f), where the measured period is still 4.0 Å; the doubling to 27.3 Å is across the ribbon. The model instead puts a cosine of period nx·ax = 4 nm along x, the edge (Fig. 4: ax = 0.4 nm, nx = 10), which no structural data show, and uses ay = 1.38 nm, the unreconstructed c. With the real edge period the first zone boundary is π/0.4 nm = 7.9 nm⁻¹, against 0.79 nm⁻¹ in the model, which sets the mini-gaps at about ±22 meV. Even with that period, the gaps need broken time-reversal symmetry: the reduced-zone boundary is a Kramers point, and in the reviewer's calculation time-reversal-even cosine potentials open no gap there. The paper's Fourier analysis also reports no additional periodic modulation of the edge DOS (p. 13).

**Literature.** The cosine term is also odd under time reversal, like [54]'s operator [C-002]; [55] uses a cosine potential of a different operator [C-008].

**Alternatives.** Confinement along a finite ribbon (B-06); inelastic or correlation features (D-11).

**Standard practice.** The modulation period and direction taken from the measured structure (P-15).

**Strongest reading.** A hypothetical 4 nm perturbation along a QSH edge that also breaks time-reversal symmetry would produce these mini-gaps. Nothing shows HfTe5 has one. Fig. 2e (1.6 nm) could not show a 4 nm edge period, but none is reported.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 2a–c; paper: Fig. 4; paper: Eq. (6)
- **Would settle it:** Identify a period along the edge experimentally, or quasiparticle interference showing the reduced zone.
- **Summary:** The modelled 4 nm period along the edge is absent from the measured structure, and the model's mini-gaps also require broken time-reversal symmetry.

### D-07: No control shows causation, and the model breaks time-reversal symmetry.

**Claim (verbatim).** "We have realized a monolayer superlattice-modulated QSHI nanoribbons and revealed that a periodic potential modulation induces controlled gaps opening in the topological edge states." (Conclusions, p. 14)

**Internal evidence.** No experiment varies or removes the modulation, so nothing shows that it induces any gap, or controls one. The link runs only through the model, whose terms break time-reversal symmetry (unitary part iσy: σx changes sign, τx does not). Reviewer's check: the only on-site antiunitary symmetry of the unperturbed model with T² = −1 is iσy K, and σx⊗τx is odd under it. The text says the gap opens with the symmetry preserved (p. 3 motivation; p. 11).

**Literature.** Ref. [54] states that the operator breaks time-reversal symmetry [C-002]. ZrTe5 with the same kind of doubling is reported with gapless edges [C-001].

**Alternatives.** Correlation anomaly; finite-length confinement.

**Standard practice.** A control edge without the reconstruction (P-3).

**Strongest reading.** Reconstructed HfTe5 ribbons show suppressions in the edge spectrum.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 2, 4; paper: Eqs. (3), (6); C-002; C-001
- **Would settle it:** The same spectroscopy on unreconstructed HfTe5 edges, or on ZrTe5 phase I and II, with identical conditions.
- **Summary:** No control shows causation, and the model breaks time-reversal symmetry.

### D-08: The matched energies are the chosen inputs.

**Claim (verbatim).** "These characteristic energy scales are comparable to the central and additional suppressions observed experimentally." (p. 12)

**Internal evidence.** The two scales, 9.4 and 5.1 meV, equal about 2Vy and Vx for the chosen Vx = Vy = 5 meV (reviewer reproduces 9.9 and 5.0 meV). No independent estimate of V is given, so the agreement follows from the input. The model's finite-energy gaps near ±22 meV follow from the assumed 4 nm period. Fig. 2d's dips are near −20, −8, +10, +21, +38, +52 mV.

**Literature.** None.

**Alternatives.** Any energy can be matched by choosing V.

**Standard practice.** Parameters fixed from DFT or structure before comparison.

**Strongest reading.** The model can be tuned to gaps of a few meV.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4; paper: p. 12
- **Would settle it:** V and the period derived from the DFT bands.
- **Summary:** The matched energies are the chosen inputs.

### D-09: Evidence in unsupplied supplement.

**Claim (verbatim).** "Fourier analysis of the edge-state DOS reveals no additional periodic modulation (Figure S17), providing no evidence for an edge-localized electronic order." (p. 13)

**Internal evidence.** Data not supplied. A null Fourier result would not exclude a uniform correlation gap (Coulomb or Luttinger-liquid).

**Literature.** None.

**Alternatives.** Orderless interaction gaps.

**Standard practice.** Temperature dependence.

**Strongest reading.** Reported, not checkable here.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 13
- **Would settle it:** Fig. S17 and temperature-dependent spectra.
- **Summary:** Evidence in unsupplied supplement.

### D-10: The model matches the data only qualitatively, as the paper's next paragraph says.

**Claim (verbatim).** "the experimentally observed edge spectrum is well captured by the effective model based on periodic modulation of the spin–orbit coupling" (p. 13)

**Internal evidence.** Fig. 4h has gaps at about 0 and ±22 meV. Fig. 2d has dips near −20, −8, 0, +10, +21, +38, +52 mV: three lie close to model gaps, four (including the deep one at +10) have no counterpart, and Fig. 3a has features up to +94 mV. The same page 13 states that the model is not intended to reproduce the spectrum quantitatively, and p. 12 calls the resemblance qualitative.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** Overlay of calculated and measured DOS.

**Strongest reading.** The model shows several suppressions, some near measured ones; "well captured" holds only in that qualitative sense.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d; paper: Fig. 4h
- **Would settle it:** An overlay with parameters fixed independently.
- **Summary:** Only qualitative agreement: three of seven dips in Fig. 2d lie near model gaps; the paper itself disclaims quantitative reproduction.

### D-11: Interaction zero-bias anomalies are neither discussed nor tested.

**Claim (verbatim).** "without invoking any correlation-driven order parameter." (p. 13)

**Internal evidence.** The paper discusses charge-density-wave and excitonic order but not interaction-induced zero-bias anomalies. No temperature or lineshape test is reported.

**Literature.** A Fermi-level dip is reported on ZrTe5 edges and tentatively assigned to correlations [C-001]; a Coulomb gap pinned at E_F in WTe2 [C-005]; Luttinger-liquid suppression on bismuthene edges [C-006].

**Alternatives.** Those three; the central suppression sits symmetrically at zero bias (peaks at −5 and +6 mV), as an interaction anomaly would and a Dirac-point gap need not.

**Standard practice.** Temperature dependence and power-law test (P-11).

**Strongest reading.** No order with a new spatial period was detected.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-001; C-005; C-006
- **Would settle it:** Central-dip spectra from 0.4 to 10 K and at several setpoints.
- **Summary:** Interaction zero-bias anomalies are neither discussed nor tested.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 3 Unsupported, 2 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: D-05, D-06, D-07
- Registry changes made in this phase: none
