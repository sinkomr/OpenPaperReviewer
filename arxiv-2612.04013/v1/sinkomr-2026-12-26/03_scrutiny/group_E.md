# Group E: First-principles calculations

### E-01: M2 relaxes to M1

**Check.** Fig. 7 shows the relaxed models; structure files and energies are not given, so this rests on the report.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7
- **Summary:** Reported relaxation outcome; consistent with the merged M1|2 label.

### E-02: preferred configurations vs chemical potentials

**Claim (verbatim).** "First-principles calculations of both interfaces identify the lowest-energy interfacial configurations and their dependence on the Ta and O chemical potentials" (Abstract; Sec. III F; Figs. 9-11)

**Internal evidence.** Eq. (2) puts (E_slab − N μ_Ta)/2A into each interface energy, so dΛ/dμ_Ta = −N/2A: set by how many Ta atoms were put in the cell. For (111), N = 16 and A = 19.95 Å² give 0.40 Å⁻²; Fig. 10 shows M1|2 changing 0.34→3.66 eV Å⁻². Once the film is bulk Ta, its amount cannot change an interface energy. The Al₂O₃-side comparison among the (111) models at μ_Ta = bulk is usable. 'Ta-poor' μ = bulk − E_coh is the free-atom energy, far from any growth condition.

**Literature.** The oxygen-pressure dependence for Nb/sapphire is the cited precedent [32] [C-012], not opened.

**Alternatives.** None; this follows from the equations and the figure.

**Standard practice.** Standard ab initio thermodynamics cancels bulk-like layers against μ_bulk and gives no dependence on metal μ for a fixed stoichiometric film (P-20, unverified judgement as a benchmark; the algebra is checkable).

**Strongest reading.** Among the six (111) models at Ta-rich conditions, relative energies as a function of the Al/O potential.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. (1)-(3); Fig. 10
- **Would settle it:** Recompute with a definition in which the film-side free surface is separated out, report the Ta-bulk-reference values, and use equal Ta thickness or converge it; add a (110) set of configurations.
- **Summary:** Only the (111) models compared at fixed μTa are meaningful; the μTa dependence is a slab-size artefact and only one (110) model exists.

### E-03: phase diagram and model M

**Claim (verbatim).** "When model M is included, as in the phase diagram, it dominates the stability region (dark red) under all but Ta-rich conditions as the chemical potential of Al varies from poor to rich." (Sec. III F; Sec. V; Fig. 11)

**Internal evidence.** Model M: N = 135, A ≈ 327 Å² (3c × √3a), N/2A = 0.21 Å⁻², half the (111) value of 0.40. Fig. 10 shows M going 0.35→2.06 (Δ 1.71 = 0.207×E_coh, E_coh = 8.28 eV) and M1|2 3.32 (= 0.401×8.28). The ratio of the two slopes in the figure (1.94) is the ratio of N/2A of the cells, so the statement that it 'depends more weakly on the Ta chemical potential' (Conclusions) is the cell's atom count. M is also on a different sapphire face, so it cannot compete with (111) models in one phase diagram.

**Literature.** Not needed.

**Alternatives.** No physical alternative.

**Standard practice.** P-20, P-21.

**Strongest reading.** At μ_Ta = bulk, M (0.35) is close to M1|2 (0.34) and M3 (0.36).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 10; Eq. (2); Sec. II C
- **Would settle it:** Remove the cross-orientation comparison, or recompute on a common basis.
- **Summary:** Model M's apparent dominance comes from 3 Ta layers against 16: the two slopes equal N_Ta/2A of the respective cells.

### E-04: M2-Va lowest among (111) models

**Claim (verbatim).** "among the (111) models, the Al‑vacancy configuration M2‑Va has the lowest formation energy over most of the accessible chemical-potential range, giving way to the vacancy-free M1|2 configuration only under extreme Al-rich conditions." (Sec. V; Figs. 10, 11)

**Internal evidence.** Fig. 10: M2-Va runs from 0.02 to 0.42 eV Å⁻², M1|2 about 0.34, crossing near the Al-rich end. All six models hold 16 Ta, so the μ_Ta term is common.

**Literature.** Vacancy termination follows [39] [C-014], not opened.

**Alternatives.** Sensitive to slab thickness, k-points and the single 1×1 cell; no convergence test.

**Standard practice.** P-19.

**Strongest reading.** As written within these models.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 10
- **Summary:** Holds in Fig. 10 along the Al axis at fixed μTa; the same Ta count in all (111) cells cancels the artefact between them.

### E-05: model M has the experimental registry

**Claim (verbatim).** "This is the registry first established for Nb on sapphire [40,41] and inferred for sputtered α-Ta(110) on a-plane sapphire from interfacial geometry [17], and it is the registry of the DFT model M." (Sec. III C; Figs. 4c, 8)

**Internal evidence.** (Re-measured in Phase 7 from the 45 Ta positions of one layer in a 600 dpi render: ⟨111⟩ rows at 90° and about 22° from [0001], ⟨001⟩ about 33° on the other side.) In Fig. 8a the cell is 39.4 Å (3c, horizontal, [0001] in the figure's axes) by 8.31 Å (√3a, vertical). Read from the Ta positions (19.3 px/Å): atoms stack vertically with 2.79 Å spacing, the second close neighbour is 2.80 Å away at 67-70° to it, and the third direction is 3.1 Å at about 33° to the c axis. The two short vectors are the ⟨111⟩ bonds (2.87 Å, 70.5° apart) and the long one is ⟨001⟩. So one ⟨111⟩ lies along [1-100], the other about 22° from [0001], and ⟨001⟩ about 35° from [0001] where the measured registry needs 54.7°. The caption 'rotated ~35°' fits a 35° rotation taken from the wrong sapphire axis. Fig. 4c shows the same net.

**Literature.** The registry the paper cites has ⟨111⟩ ∥ [0001] [C-010].

**Alternatives.** Mislabelled axes: the cell lengths (≈39.4 and 8.3 Å) identify which side is 3c, independently of the labels.

**Standard practice.** A model must be checked against the measured registry (P-22). The identification from a rendered figure should be confirmed with the structure file, which is not provided.

**Strongest reading.** Model M is a relaxed Ta(110)/sapphire(11-20) cell with a different in-plane rotation. No narrower form of the claim survives, and it is headline because the abstract's 'structurally specified interfaces' for (110) rests on model M.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 8a; Fig. 4c; Sec. II C; Sec. III C
- **Would settle it:** Rebuild model M with ⟨111⟩ along Al₂O₃[0001], test lateral shifts and terminations, and publish the structure file.
- **Summary:** In Figs. 4c and 8a a ⟨111⟩ row of the Ta net runs along Al₂O₃[1-100] and none runs along [0001]; the calculation is of a differently rotated interface.

### E-06: ionic and covalent bonding

**Claim (verbatim).** "show that interfacial Ta–O bonding varies between ionic and covalent character with sapphire termination" (Abstract; Sec. III F; Fig. 12)

**Internal evidence.** ELF minima about 0.15 (2.3 Å) and 0.32 (2.0 Å). Both values are low; 'covalent character' is relative. Only (111) is analysed.

**Literature.** Not needed.

**Alternatives.** No Bader charges or density-difference check.

**Standard practice.** Charge analysis would strengthen it (P-23); optional.

**Strongest reading.** Vacancy termination has shorter, somewhat more shared Ta-O bonds than the intact one, for (111).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 12
- **Summary:** Shorter bonds with higher ELF (0.32 vs 0.15) appear only with the Al vacancy, for the (111) models.

### E-07: oxygen migration unfavorable

**Claim (verbatim).** "find the migration of substrate oxygen into the Ta film to be energetically unfavorable." (Abstract; Sec. III F; Fig. 13)

**Internal evidence.** One O moved per cell into chosen sites; energies relative to the intact interface. It shows these configurations are higher in energy; it says nothing about kinetics, entropy at 1000 °C, or other sites. (110) is not tested.

**Literature.** Ta is an oxygen getter with high O solubility; the dissolution energetics against Al₂O₃ reduction favour sapphire (recalled, not verified).

**Alternatives.** Higher-coverage or other sites could be lower.

**Standard practice.** Nudged elastic band or more sites (P-24); optional for the worded claim.

**Strongest reading.** The tested single-O insertions are unfavourable in the (111) models.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 13; Sec. III F
- **Summary:** Two test insertions cost 2.7 and 1.5 eV in (111) cells at 0 K; no barriers, vacancy-site sampling or (110) test.

### E-08: oxygen source excluded

**Claim (verbatim).** "so any oxygen enrichment of the interfacial layer resolved by XRR must originate from oxygen present at the substrate surface before growth or supplied from the gas phase rather than from decomposition of the sapphire." (Sec. V; Sec. IV D)

**Internal evidence.** The inference uses thermodynamics of two configurations to exclude a route for both films, including (110), for which no test was run.

**Literature.** Reaction at metal/sapphire interfaces depends on temperature and environment; not verified here.

**Alternatives.** Sapphire reduction at defects or steps; aluminium left behind.

**Standard practice.** Chemical depth profile (P-25).

**Strongest reading.** The calculations give no support for spontaneous O transfer in the tested (111) cells.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 13; Sec. IV D
- **Would settle it:** Depth profile (STEM-EELS or SIMS) before and after anneal.
- **Summary:** A 0 K, single-atom, (111)-only energy cannot exclude sapphire as an oxygen source during a 25 h, 1000 °C anneal.

### E-09: larger (110) mismatch

**Check.** With a = 3.306 Å: along [0001], 9 × a√3/2 = 25.77 Å vs 2c = 25.98 Å (0.8%); along [1-100], a√6 = 8.10 Å vs √3·a_s = 8.24 Å (1.8%). Lower-order matches differ, so the sentence is true of the DFT cell but not evidence that the film's mismatch exceeds that of (111).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II C; Sec. IV C
- **Would settle it:** Quote the experimental-lattice mismatch of the measured registry.
- **Summary:** For the measured registry the mismatches are about 0.8% along c and 1.8% along m; the 3.4-3.7% belongs to the supercell chosen.

## Group E summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-05
- Registry changes made in this phase: none
