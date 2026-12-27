# Phase 3: Group A, Exchange model and magnetic ground state

### A-01: Order from frustrated interchain couplings

**Claim (verbatim).** "The frustrated interchain interactions, while weaker than the dominant intrachain exchange, are sufficient to stabilize a long-range-ordered state" (Abstract)

**Internal evidence.** Table I gives every interchain coupling smaller in magnitude than |J1a| = 26.7 K (largest J1e = 21.5 K). Symmetry-breaking DMRG on a 17x8 cluster converges to a commensurate noncoplanar order (p.4, Fig. 1b). Long-range order itself is measured (Bragg peaks, Fig. 2b; Ref. [6]). Which numerical couplings the DMRG used is uncertain (see A-03, D-03).

**Literature.** Ref. [6] reports the order [C-002]. The NMR study cited as confirming it [C-009] also concludes that Dzyaloshinskii-Moriya terms appear important for stabilizing the structure, which the isotropic model omits.

**Alternatives.** Anisotropic or Dzyaloshinskii-Moriya terms could select the order; the calculation shows isotropic terms suffice for its qualitative form but not that they are what selects it in the material.

**Standard practice.** P-9: the couplings are not self-consistent across the paper, which weakens the quantitative chain but not the qualitative result. (P-7, P-9)

**Strongest reading.** An isotropic Heisenberg model with DFT-derived couplings yields an order of the observed qualitative type.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table I; p.4 DMRG; Fig. 2b
- **Summary:** Measured order plus a DMRG calculation that reproduces its qualitative form.

### A-02: Failure of classical calculations

**Claim (verbatim).** "a long-range-ordered state that is not reproduced by classical calculations" (Abstract; p.4 "too fragile to be captured by classical energy minimization")

**Internal evidence.** No classical energy minimization over noncollinear states (Luttinger-Tisza or iterative) is shown anywhere. The only classical energies are 48 collinear configurations (Table S3), and p.2 says the lowest one is "very similar to the experimental ground state". So the paper shows neither the classical noncollinear ground state nor that it differs from experiment.

**Literature.** No cited source supplies the classical calculation.

**Alternatives.** A classical noncollinear minimization of the same couplings might well give a canted state close to the observed one; nothing in the paper excludes this.

**Standard practice.** A claim that classical theory fails needs the classical result shown beside the quantum one. (P-7)

**Strongest reading.** The quantum DMRG reproduces the order. The paper's defence, that its DFT method is restricted to collinear magnetism (p.2), explains why the 48 energies are collinear but is not a classical minimization of the spin model. Not marked headline.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.2 Table S3 discussion; p.4; no classical minimization shown
- **Would settle it:** Publish the classical (noncollinear) minimum of the Table I Hamiltonian and compare its structure with experiment.
- **Summary:** No classical noncollinear calculation is shown, so its failure is only asserted.

### A-03: Table S3 energies do not follow from Table I

**Claim (verbatim).** "The last three columns show the energy of the classical S = 1/2 Heisenberg model computed with the solution from Table I" (Table S3 caption)

**Internal evidence.** Recomputed: E = sum over the eight columns of (multiplier x J). First row with Table I values: -128.0 K; printed -168.60 K. Last-but-one all-parallel row: +97.6 K; printed 173.54 K. A least-squares solve of the 48 printed rows reproduces the classical energy column to rounding (rms 0.002 K) with J1a, J1b, J1d, J1c, J1f, J1e, Jnnn, Jx = -29.5, 42.2, 5.1, 1.85, 17.0, 27.3, 23.8, -0.95 K. The same values are the least-squares fit of the GGA+U column (rms 0.93 K). So the table is self-consistent but belongs to a different coupling set from Table I. The ratios of fitted to Table I values run from -1.0 (J1c) through 1.8 (J1b) to 5.7 (J1d), so no single unit or convention factor reconciles them.

**Literature.** Not a literature matter.

**Alternatives.** A transcription error in Table I, or a Table S3 from another calculation (different U or structure). The paper does not allow these to be told apart.

**Standard practice.** Tables that define a model should reproduce one another (P-9). (P-8, P-9)

**Strongest reading.** Table S3 and Table I describe two different sets of couplings; at least one does not correspond to the stated calculation.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I; Table S3 rows and caption
- **Would settle it:** State which coupling set the DMRG and DDMRG used, and correct Table I or Table S3.
- **Summary:** Table I values give -128 K where Table S3 prints -168.6 K; the table implies J1b of 42 K, not 23 K.

### A-04: Completeness of the eight-coupling model

**Claim (verbatim).** "the large number of computed configurations (48) and small uncertainties (see also the last column of Table S3) obtained in our bootstrapping procedure practically guarantee the completeness of the spin model" (p.2)

**Internal evidence.** Residuals in Table S3 reach 1.84 K (rms 0.93 K) although Table I quotes uncertainties of 0.1 K. Bootstrapping measures the stability of a fit within the chosen terms; it does not test omitted terms. No fit with extra exchanges is shown.

**Literature.** None cited.

**Alternatives.** Omitted longer-range or higher-order terms could be absorbed into the fitted values.

**Standard practice.** Completeness is normally shown by fitting a larger set of exchanges and reporting the extra ones. (P-2, P-9)

**Strongest reading.** The eight-term model fits the 48 energies to about 1 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.2; Table S3 last column
- **Would settle it:** Show a fit including the next exchanges with their fitted values.
- **Summary:** Bootstrap errors cannot show that omitted exchanges are small.

### A-05: Robustness over U

**Claim (verbatim).** "this magnetic order — too fragile to be captured by classical energy minimization — is robustly reproduced over the entire realistic range of the Coulomb parameter U used in DFT+U calculations (U = 7–10 eV)" (p.4)

**Internal evidence.** Fig. 4a,b show moments and canting angles from 7 to 10 eV (moment at three marked points). Couplings at U other than 9.5 eV are not tabulated for this structure. Fig. S7 and Sec. S5 show that a second refinement of the same material gives "large, qualitative changes" in several couplings, and the order is not reported for those.

**Literature.** No external check.

**Alternatives.** Robustness in U is not robustness against structural input, which S5 shows to be the larger sensitivity.

**Standard practice.** Tabulate couplings at each U and test the alternative structure. (P-8, P-13)

**Strongest reading.** The order appears for the single-crystal structure over U = 7-10 eV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b; Sec. S5
- **Would settle it:** Run DMRG with the powder-structure couplings.
- **Summary:** Holds for one structural input; the paper shows couplings are very sensitive to that input.

### A-06: Static quantities versus experiment

**Claim (verbatim).** "These values reproduce the noncollinear character of the experimental magnetic structure, although both the moment and the canting angles are larger than the neutron-diffraction estimates" (p.4)

**Internal evidence.** The stated numbers show exactly what is claimed: noncollinear, but 28% larger moment and about 1.7 times larger angles.

**Literature.** Experimental values are attributed to diffraction; not re-checked in the Ref. [6] text read.

**Alternatives.** None needed for the limited claim.

**Standard practice.** Discrepancy is disclosed. (P-8)

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.4
- **Summary:** The claim states both the agreement and the discrepancy.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-03
- Registry changes made in this phase: none
