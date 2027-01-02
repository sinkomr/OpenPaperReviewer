# Phase 3: Group B, Continuum model and spin-orbit coupling

### B-01: λI presented as a model result

**Claim (verbatim).** "Our continuum model calculations, incorporating this orientation-dependent SOC, yield |λI| ≈ 2.0 meV at Φ = 0°and a progressive reduction of |λI| as Φ approaches 30°" (p. 6)

**Internal evidence.** Methods, p. 16: "we adopt representative proximity-SOC parameters λI = 2.0 meV". λI is an input, and its reduction is eq. (12), also an input.

**Literature.** Gmitra and Fabian [C-012] give a spin splitting of about 2 meV for holes in aligned BLG/WSe2.

**Alternatives.** None needed.

**Standard practice.** Label inputs as inputs.

**Strongest reading.** λI = 2.0 meV was chosen from earlier calculations.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods, p. 16
- **Would settle it:** A corrected sentence.
- **Summary:** The Methods show λI is an adopted input, not something the model yields.

### B-02: Spin splitting shrinks with Φ

**Check.** Fig. 1 shows spin-coloured split bands at 0° and 15° and nearly uncoloured bands at 30°, as expected for λI = 2.0, 1.41 and 0 meV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 6; Fig. 1
- **Summary:** Follows from the inputs and is visible in Fig. 1.

### B-03: Ising dominates when aligned

**Claim (verbatim).** "Continuum model calculations reveal that Ising spin-orbit coupling dominates at Φ ≈ 0°" (Abstract)

**Internal evidence.** It is an input: λI = 2.0 meV against λR = 0.5 meV (p. 16).

**Literature.** First-principles studies agree that valley-Zeeman coupling dominates for aligned graphene/WSe2 [C-002].

**Alternatives.** None that changes the verdict.

**Standard practice.** The ratio is taken from DFT, not derived by the continuum model. (P-12)

**Strongest reading.** For the adopted and published parameters, Ising exceeds Rashba at 0°.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 16; C-002
- **Summary:** The adopted parameters, consistent with published DFT, make Ising the larger term at 0°.

### B-04: Ising term produces the valley Chern numbers

**Claim (verbatim).** "giving rise to flat bands with finite valley Chern numbers" (Abstract)

**Internal evidence.** Fig. 2j shows C = +2 at 0° and Figs. 2k-m show C = 0, at one field (D = 0.5 V/nm), with no gap or convergence. Rebuild (Methods topic 1), first valence pair, λR = 0.5 meV, v_F = 1.0e6 m/s, D = 0.5 V/nm: |C| = 2 at λI = 2.0 meV and 0 at λI = 0. The Ising term can therefore produce the Chern number, with Rashba coupling, as the paper's 0° case. The pair is separated from the next one by only about 0.001-0.02 meV. At v_F = 0.87e6 m/s the value is 0, and at D = 0.6 V/nm it is 2 even at λI = 0.

**Literature.** Koshino [C-004] shows that AB-BA TDBG has finite valley Chern numbers without any SOC, set by twist angle and asymmetry.

**Alternatives.** Displacement field, Fermi velocity and twist angle change the Chern numbers without SOC.

**Standard practice.** State the gap that isolates the bands, the mesh and convergence. (P-11)

**Strongest reading.** In this model, at D = 0.5 V/nm and v_F = 1.0e6 m/s, Ising plus Rashba coupling gives the first valence pair a finite Chern number; this is not shown to hold at other fields or for an appreciable gap.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2j-m, eqs. (1)-(13); C-004
- **Would settle it:** The authors' code, the gap separating the counted bands, and C against D, v_F, λI and λR.
- **Summary:** A rebuild gives the finite value at one field and velocity, through a very small gap; at 0.6 V/nm it appears without Ising coupling.

### B-05: Rashba dominates at larger Φ

**Claim (verbatim).** "whereas Rashba coupling dominates at larger Φ" (Abstract)

**Internal evidence.** With λI = 2.0 cos 3Φ meV and λR = 0.5 meV (p. 16), λI > λR for every Φ with cos 3Φ > 0.25, that is Φ < 25.2°. λI(15°) = 1.41 meV, 2.8 times λR.

**Literature.** Naimer et al. [C-002]: Rashba is weaker than valley-Zeeman coupling "except at angles close to 30°". Zollner et al. [C-003] find Rashba insensitive to angle.

**Alternatives.** None.

**Standard practice.** No further requirement. (P-12)

**Strongest reading.** Rashba dominates only close to 30° (above about 25° with the paper's own numbers).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: eqs. (12)-(13), p. 16; C-002
- **Would settle it:** State the crossover angle.
- **Summary:** True only above about 25° with the paper's own parameters, not at the 15° of the measured device.

### B-06: Rashba renders the 15° bands trivial

**Claim (verbatim).** "At Φ ≈ 15°, enhanced Rashba SOC renders the bands topologically trivial" (p. 11)

**Internal evidence.** Eq. (13) holds λR constant, so nothing is enhanced. At 15° λI = 1.41 meV and λR = 0.5 meV, so Ising remains the larger term. The only change from 0° to 15° in the model is a 29% reduction of λI.

**Literature.** [C-002] and [C-003] give Rashba weaker than Ising at intermediate angles and insensitive to twist.

**Alternatives.** A 15° result that differs from 0° has to come from the reduction of λI across a gap closing.

**Standard practice.** No further requirement. (P-11, P-12)

**Strongest reading.** The model assigns C = 0 at 15° (Fig. 2k) because Ising coupling is reduced, as p. 11 says ("suppresses the Ising contribution"); the rebuild gives this at D = 0.5 V/nm with WSe2 on the AB bilayer. The narrower claim stands; enhanced Rashba is not the reason.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: eqs. (12)-(13) and p. 16
- **Would settle it:** Restate the mechanism and show the gap closing between 0° and 15°.
- **Summary:** Narrower form holds: model bands can be trivial at 15° through reduced Ising coupling. The stated cause, enhanced Rashba, is contradicted by eq. (13).

### B-07: Chern numbers of Fig. 2j-m

**Claim (verbatim).** "For Φ = 0° (Fig. 2j), the first valence band carries CK = +2, whereas for Φ = 15° (Fig. 2k), Φ = 30° (Fig. 2l), and the reference structure without WSe2 (Fig. 2m), we obtain CK = 0" (pp. 6-7; Fig. 2)

**Internal evidence.** The equations omit v3 and v4, eqs. (2)-(3) omit Δ', the side carrying WSe2 is stated both ways, and the code is not on arXiv. The rebuild (Methods topic 1) gives the four printed magnitudes (2, 0, 0, 0) at D = 0.5 V/nm and v_F = 1.0e6 m/s with WSe2 on the AB bilayer (p. 5). With WSe2 on layers L3/L4 of the BA side it gives 2 at 15° too. At v_F = 0.87e6 m/s it gives 0 at 0°; at D = 0.6 V/nm it gives 2 in every case. The gap isolating the counted pair at 0° is about 0.001 meV with the reproducing choice (mesh upper bound). The band energies are not reproduced (neutrality level 12.5 against 16.61 meV).

**Literature.** Koshino [C-004] uses the same u, u', Δ' with ħv/a = 2.1354 eV, a velocity near 0.8e6 m/s, not 1.0e6.

**Alternatives.** Unstated parameters could widen the gap or change the integers.

**Standard practice.** Quote the isolating gap, mesh, convergence and parameters. (P-1, P-11)

**Strongest reading.** The printed integers are obtainable from the stated parameters at D = 0.5 V/nm, for one layer placement; they are not a robust property of the system.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Methods pp. 14-17, Fig. 2; C-004
- **Would settle it:** Release the code and all hoppings; show direct gaps and Chern numbers against Φ, D and v_F.
- **Summary:** Reproduced in magnitude for one reading of an incomplete model; they depend on layer side, field and velocity, with a very small gap.

### B-08: Each spin subband carries C = +1

**Claim (verbatim).** "each of the two predominantly spin-polarized subbands in the K valley carries C = +1, summing to CK = +2" (p. 10; Fig. 2 caption)

**Internal evidence.** No per-subband value is plotted; Fig. 2j labels only C = +2.

**Literature.** None found.

**Alternatives.** In the rebuild that reproduces the total (WSe2 on the AB bilayer, D = 0.5 V/nm, refined mesh), the upper subband has C = 0 and the lower has |C| = 2, not 1 and 1.

**Standard practice.** Show the gap between the subbands and each Chern number. (P-11)

**Strongest reading.** The paper asserts the split; it is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2j and caption, p. 10
- **Would settle it:** Per-subband Chern numbers with the direct gap between them.
- **Summary:** Asserted without a figure or gap; the rebuilt model gives 0 and 2 for the two subbands, not 1 and 1.

### B-09: Phase boundary near 9°

**Claim (verbatim).** "This uncertainty is well below the theoretical topological phase boundary at Φc ≈ 9°" (p. 13)

**Internal evidence.** Only 0°, 15°, 30° are shown. λI changes from 2.00 to 1.78 meV between 0° and 9°, so the boundary would rest on a very sensitive gap closing.

**Literature.** None.

**Alternatives.** None that changes the verdict.

**Standard practice.** No further requirement. (P-11)

**Strongest reading.** Cannot be judged from the main text. The rebuild places a transition between λI = 1.41 and 2.0 meV (WSe2 on the AB bilayer), which is compatible with it.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 13
- **Would settle it:** Supplementary Fig. 11 and the gap against Φ.
- **Summary:** The evidence is in supplementary material that is not available.

### B-10: Sublattice asymmetry is subleading

**Claim (verbatim).** "confirms that the topological transition is driven predominantly by the Φ-dependent Ising SOC, with sublattice symmetry breaking playing a subleading role" (p. 11)

**Internal evidence.** Not shown.

**Literature.** None.

**Alternatives.** None that changes the verdict.

**Standard practice.** No further requirement.

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 11
- **Would settle it:** Supplementary Section XI.
- **Summary:** The comparison is only in the missing supplement; the main text does not test sublattice asymmetry.

### B-11: DFT robustness

**Claim (verbatim).** "DFT calculations confirm that the dominance of Ising over Rashba SOC at Φ ≈ 0° is preserved under realistic levels of strain, interlayer distance variation, and displacement field" (p. 12)

**Internal evidence.** Not shown.

**Literature.** Published DFT [C-002] agrees that Ising dominates when aligned, but this does not check the authors' runs.

**Alternatives.** None that changes the verdict.

**Standard practice.** No further requirement.

**Strongest reading.** Plausible; not checkable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 12
- **Would settle it:** Supplementary Figs. 9-10.
- **Summary:** The calculations are only in the missing supplement.

## Group B summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: B-04, B-07, B-08
- Registry changes made in this phase: none
