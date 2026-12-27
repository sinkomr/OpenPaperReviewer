# Phase 3: Group D, Computation and mechanism

### D-01: HT hopping barriers

**Check.** Fig. 4g shows both profiles peaking near 0.43 eV. Vacancy formation, charge compensation and cell-size tests are not reported, so this is the computed migration barrier only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4g
- **Summary:** The NEB profiles give these values, for one path each in a 1x1x3 cell.

### D-02: Why the HT Li+ barrier is lower

**Claim (verbatim).** "The significantly lower value of Ea (Li+ ) in the HT phase is due to a (15%) shorter Li+ ···Li+ distance" (Sec. 2.5, p. 11)

**Internal evidence.** LT 0.9 eV is imported from the earlier study, computed with a different QE version, cell and convergence threshold.

**Literature.** [C-001] gives 0.97 eV (Li+) and 0.63 eV (I-) for LT, so the I- barrier also falls, by 0.21 eV.

**Alternatives.** Volume change (experimental HT cell per formula unit is about 7 % larger than LT) and anion environment.

**Standard practice.** P-12: same protocol for both phases.

**Strongest reading.** The computed Li+ barrier is about 0.5 eV lower in HT than in LT, along with shorter spacing.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.5; C-001
- **Would settle it:** LT and HT NEB under one protocol, with constrained-geometry tests.
- **Summary:** The computed barrier is lower, but the contributions of spacing, dihedral and bending are not separated.

### D-03: Computation and NMR confirm cation selectivity

**Claim (verbatim).** "Computational and NMR analyses further confirm that the reduc- tion of Li+ –Li+ distances to 5.2 Å within these channels lowers the activation energy barrier for cation hopping and higher cation transference." (Conclusions, p. 14-15)

**Internal evidence.** With 0.43 and 0.42 eV and equal prefactors, t+ = 1/(1 + exp(0.01/0.0309)) ≈ 0.42 at 358 K: the anion is slightly favoured. NMR here observes only 7Li and cannot give a cation-to-anion ratio. Sec. 2.7 says the classical simulations do not resolve selectivity and defers to these NEB barriers.

**Literature.** Read as a comparison with LT, 'higher cation transference' is what the barriers give. Against the LT barriers of [C-001] (0.97, 0.63 eV) the change does remove the anion advantage.

**Alternatives.** Unequal prefactors or defect concentrations could favour Li+; neither is computed.

**Standard practice.** P-12.

**Strongest reading.** Computation supports a lower HT Li+ barrier and a move from strong anion preference toward parity.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4g, Sec. 2.5, Sec. 2.7; C-001
- **Would settle it:** Vacancy formation energies and attempt frequencies for both ions in HT, or PFG on both ions.
- **Summary:** The computed barriers support a lower Li+ barrier but give Li+ and I- equal barriers, so they give higher transference than in LT only up to parity, not a cation majority.

### D-04: Bulk MD and NMR diffusion

**Claim (verbatim).** "cage vibrations (10-14 < DLi + < 10-12 in m2 -s-1 ) are much smaller than the diffusion coeﬀicients measured by NMR linewidth analysis, reaﬀirming that the NMR diffusion coeﬀicients come from Li ions in the grain boundaries." (Sec. 2.6, p. 12)

**Internal evidence.** The cell has no vacancies, so vacancy hopping of the kind in Fig. 4 is absent by construction; SI 7.13 says caged values are upper bounds.

**Literature.** None.

**Alternatives.** Vacancy-mediated grain diffusion.

**Standard practice.** P-5.

**Strongest reading.** In the model's defect-free grain, ions do not diffuse measurably in 1 ns.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.6, SI 7.13
- **Would settle it:** Simulation with vacancies, or grain-size-dependent PFG.
- **Summary:** A 1 ns run of a defect-free crystal with a force field that fails near the transition cannot assign the NMR values.

### D-05: Boundary ions diffuse faster

**Check.** Table S8 ratios are 43-86; the SI notes grain values are upper bounds. This is a property of the model at 300 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table S8
- **Summary:** Table S8 gives mean ratios of 43-86.

### D-06: Boundaries carry most conductance

**Claim (verbatim).** "so that a boundary population of 5-10% carries most of the ionic conductance." (Conclusions, p. 15; Sec. 2.7)

**Internal evidence.** With f = 0.05-0.10 and ratio 40-90, fD/(fD + 1 - f) = 0.68-0.91, which reproduces 70-90 %. Fig. S5b shows a simulated spectrum at 85 °C, but no component fractions are given for the 5-10 % estimate. Sec. 2.7 also says this supports the assignment 'in both phases' although SI 7.13 says no HT grain was simulated. The model's tLi+ ≈ 0.55 disagrees with 0.12 measured at room temperature, and this is not reconciled.

**Literature.** Consistent in outline with [C-002] for the LiPF6 analogue.

**Alternatives.** Grain vacancy conduction, absent from the model.

**Standard practice.** P-5.

**Strongest reading.** In the LT model at 300 K, a connected boundary fraction of 5-10 % would dominate conduction.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.7, SI 7.13
- **Would settle it:** Simulate an HT grain and show the line-shape fit.
- **Summary:** Holds for a Nernst-Einstein extrapolation of the LT model at 300 K; the fraction is unshown and the HT phase was not simulated.

### D-07: NEB reproduces the glide

**Claim (verbatim).** "The derived minimum energy path reproduces the essential features of the proposed glide mechanism without imposing them (Figure 5b)." (Sec. 2.8, p. 13)

**Internal evidence.** NEB connects given endpoints with a given atom correspondence. SI 7.7 describes interpolation of internal coordinates but not the choice of correspondence or alternatives tried. Largest force 0.12 eV/Å, iteration stopped before runaway.

**Literature.** None.

**Alternatives.** A different atom mapping might give a lower path with no ±c/2 exchange.

**Standard practice.** P-12.

**Strongest reading.** A path with the ±c/2 slide and gauche-to-trans rotation exists with a 0.96 eV/f.u. maximum.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.8, SI 7.7-7.8
- **Would settle it:** Compare alternative endpoint mappings.
- **Summary:** The path has the column slide and rotation; how endpoint atoms were matched, which fixes which columns move, is not stated.

### D-08: Rod-by-rod favoured

**Claim (verbatim).** "show that rod-by-rod conversion through LT/HT interfaces is favored over a concerted transformation (≈ 0.7 vs ≈ 1.0 eV/f.u.)." (Conclusions, p. 15; Sec. 2.8)

**Internal evidence.** Table S7 peaks at 43.4 eV per 64-f.u. cell (0.68 eV/f.u.); the concerted path scaled to that cell is about 63 eV. SI 7.10 lists non-convergence and unvalidated interfaces; the conclusion omits them. Tens of eV is not a thermally crossable barrier, so neither path is the kinetic route.

**Literature.** None.

**Alternatives.** MLIP error at interfaces.

**Standard practice.** P-12.

**Strongest reading.** Sequential conversion costs less than concerted within this potential.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI 7.10
- **Would settle it:** DFT checks of interface images and a nucleation-scale path.
- **Summary:** Lower by the MLIP, on an unconverged band with interfaces not checked against DFT, as the SI states.

### D-09: Growth along c

**Claim (verbatim).** "indicate that it proceeds by growth of HT domains along c rather than by a concerted transformation of the whole crystal." (Sec. 2.8, p. 14)

**Internal evidence.** SI 7.9: the four rods are each 1×1×2 LT cells in a 2×2×2 supercell, so each is continuous along c under periodic boundaries. Conversion proceeds across a and b.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** P-12.

**Strongest reading.** Laterally sequential conversion of c-oriented rods is cheaper than concerted conversion.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI 7.9
- **Would settle it:** A path with a finite HT domain extending along c.
- **Summary:** The computed rods span the periodic cell along c and convert side by side, so growth along c was not probed.

## Group D summary

- Verdicts: 2 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
