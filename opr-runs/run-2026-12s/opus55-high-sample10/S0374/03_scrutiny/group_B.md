# Phase 3, Group B: First-principles calculations

### B-01: Metallic band structure

**Check.** Fig. 2c shows several bands crossing EF along Y2–Γ–M2. The calculation is GGA-PBE (SI p. 2). This agrees with the metallic R(T) above TICDW (Fig. 2b).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2c shows bands crossing EF, consistent with metallic transport.

### B-02: Orbital character

**Check.** In the Fig. 2c projection, Se-p (green) dominates below EF, Ta-d (red) dominates above, and Ni-d (blue) lies mostly below −1.5 eV. This matches the description. It is also consistent with the Ta 5d conduction-band picture in the ARPES study [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c; C-001
- **Summary:** The orbital projection in Fig. 2c shows what the text says.

### B-03: Small, anisotropic Fermi surface

**Check.** Fig. 2d shows small pockets around Γ, plus thin sheets, in a plainly anisotropic shape. The colour bar for the Fermi velocity has no units. The k-mesh (4×16×3) is coarse for drawing a Fermi surface, though adequate for its gross topology.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 2d shows small anisotropic pockets, as the text says. The velocity units are missing.

### B-04: Ta–Se chain network enhances e-ph coupling along b

**Claim (verbatim).** "Therefore, the dominance of the Ta-Se chain network in the electronic structure facilitates the enhancement of e-ph coupling along the Ta chains parallel to the b-axis, providing a plausible origin for the pronounced anisotropic e-ph coupling observed in this material system." (p. 5)

**Internal evidence.** No e-ph matrix element, no phonon linewidth and no mode-resolved coupling is calculated. The orbital character (B-02) and the shape of the Fermi surface (B-03) do not by themselves say in which direction e-ph coupling is stronger. The "anisotropic e-ph coupling observed" refers to E-06, which is not established.

**Literature.** Johannes & Mazin [C-003] identify the q-dependent e-ph coupling as the quantity that decides such questions. It has to be computed.

**Alternatives.** Strong anisotropy in the electronic structure alone, without any anisotropy of the coupling.

**Standard practice.** DFPT e-ph coupling λ_qν or phonon linewidths (P-29). Not done.

**Strongest reading.** The states near EF are of Ta-d/Se-p chain character, which makes a chain-related coupling plausible.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** E-06
- **Basis:** paper: Sec. 2.2, p. 5; C-003
- **Would settle it:** DFPT e-ph coupling resolved by mode and wavevector.
- **Summary:** No e-ph quantity is computed. The "observed" anisotropy it would explain is not established (E-06).

### B-05: Imaginary phonon branches

**Check.** Fig. 3a (300 dpi crop) shows one branch at about −70 cm⁻¹ at Γ. The same branch also sits at about −70 cm⁻¹ over a flat stretch next to both ends of the path (Y2, M2), and is positive (≤ +40 cm⁻¹) in between. Table S1 lists the Γ mode as −70.51 cm⁻¹ (Bg). The figure shows what the text says. What the Γ instability means is taken up under B-06.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3a shows the stated imaginary branches, at Γ and towards the ends of the path, at about −70 cm⁻¹.

### B-06: DFT instability connected to q_CDW

**Claim (verbatim).** "Notably, this finite-𝑞 instability occurs close to the experimentally reported CDW modulation vector, … ≈(0, 0.483, 0), suggesting a direct connection between the calculated lattice instability and the observed incommensurate CDW modulation." (p. 6)

**Internal evidence.** The phonons were computed on a "1 × 2 × 1 supercell" (SI p. 2). Such a supercell gives exact force constants only for wavevectors commensurate with it: along b, qb = 0 and 0.5. Everything in between is interpolation. A calculation of this size cannot place an instability at 0.483 rather than at 0.5. "Close to" 0.483 is therefore forced by the cell choice and is not a result.
- The calculation predicts an equally deep instability at Γ (−70 cm⁻¹, Bg). That would imply a q = 0 distortion of the C2/m structure, which is not observed: the paper's own room-temperature XRD and the Raman selection rules fit C2/m.
- The instability at the ends of the path has the same depth as at Γ (Fig. 3a). That would be consistent with the 1×2×1 cell folding qb = 0.5 onto Γ, but the q coordinates of Y2 and M2 are not given.
- The paper does not discuss whether the instabilities depend on smearing, relaxed or experimental lattice constants, or a vdW correction. No vdW correction is stated for a layered material.

**Literature.** For imaginary DFT modes to support a CDW at q, the q-dependent coupling and susceptibility have to be examined [C-003]. That was not done.

**Alternatives.** The instabilities may be artefacts of the PBE structure or smearing (the Γ instability suggests this). There may be a doubling instability at exactly qb = 0.5, unrelated to the incommensurate value.

**Standard practice.** Supercells large enough to resolve q, or DFPT on a dense q-grid. The dependence on smearing or electronic temperature, which in metals usually controls whether CDW soft modes appear (P-28). Neither is shown.

**Strongest reading.** The DFT lattice is unstable at the commensurate qb = 0.5, within about 4% of q_CDW, with Ta2-dominated displacements. That is consistent with a lattice instability near the CDW wavevector. It is not a resolved connection to 0.483, and the Γ instability is left unreconciled.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; SI p. 2 (1×2×1 supercell); Table S1; C-003
- **Would settle it:** a phonon calculation on a dense q-grid along b (or a larger supercell), with its dependence on smearing and on the lattice constants, showing where the instability is deepest.
- **Summary:** A 1×2×1 supercell samples only qb = 0 and 0.5, so "close to 0.483" is set by the cell choice. The equally deep Γ instability is not reconciled with experiment.

### B-07: Ta2-dominated unstable modes

**Check.** In Fig. 3b, the Ta2 PDOS (red) carries most of the weight below 0 cm⁻¹, and the Ta1 weight there is small. Se contributes too (Fig. 3d). This matches the text.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3b shows the imaginary-frequency PDOS dominated by Ta2.

### B-08: DFT identifies the channels mediating the anisotropic e-ph interaction

**Claim (verbatim).** "First-principles calculations identify Ta(2)–Se octahedral vibrations and Ta–Se electronic states near Fermi level as dominant channels mediating the anisotropic e–ph interaction." (Abstract)

**Internal evidence.** Two calculations are shown, as separate quantities. One is that the unstable modes are mostly Ta2–Se (B-07). The other is that the states at EF are Ta-d/Se-p (B-02).
- No calculation connects the two. There are no e-ph matrix elements, no λ_qν and no phonon self-energy.
- Nothing computed is anisotropic in the sense of the Raman claim. "Mediating the anisotropic e-ph interaction" therefore goes beyond what was calculated.
- The anisotropy to be mediated is itself not established (E-06).

**Literature.** Identifying an e-ph channel normally means computing the mode- and q-resolved coupling [C-003].

**Alternatives.** The unstable modes could come from local bonding (Ta2 octahedral distortion) rather than from coupling to states at EF.

**Standard practice.** DFPT/Wannier e-ph calculation; χ(q) against λ_q (P-29). Not done.

**Strongest reading.** DFT shows that the modes driving the lattice instability are mostly Ta2–Se, and that the states at EF are Ta–Se. Both are consistent with a Ta2–Se chain e-ph mechanism, but neither tests it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2c, 3b–d; SI I.G (no e-ph calculation listed); C-003
- **Would settle it:** a mode- and q-resolved e-ph coupling calculation (DFPT), compared with the bare susceptibility χ0(q).
- **Summary:** DFT shows Ta2-dominated unstable modes and Ta–Se states at EF, but computes no e-ph coupling and nothing anisotropic.

## Group B summary

- Verdicts: 5 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-06, B-08
- Registry changes made in this phase: none
