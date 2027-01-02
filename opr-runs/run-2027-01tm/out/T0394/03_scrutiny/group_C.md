# Group C: Metallic-phase topology

### C-01: Weyl points 0.1 eV above EF

**Claim (verbatim).** "we found pairs of Weyl points located close to kc = ±π/c nodal plane 0.1 eV above the Fermi level" (p. 3)

**Internal evidence.** Fig. 3b,c. Table S3 lists six "selected" points without chirality or energy, and they do not form exact inversion pairs (for example (0.0033, 0.2342, 0.4858) has partner candidates differing by 0.01-0.03). SM S3A says positions differ between the primitive cell and the supercell used here, and are sensitive to structure.

**Literature.** Zhao et al. [19] found two pairs of Weyl points near the same planes about 0.02 eV above EF [C-005].

**Alternatives.** Small supercell-induced gaps and shifts (SM S3A) can change which crossings are found.

**Standard practice.** Chirality, energy and position of every node (P-11).

**Strongest reading.** DFT finds band crossings above EF near kc = ±π/c, as reported before.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S3, SM S3A; C-005
- **Would settle it:** a table of all nodes with Chern numbers, computed in the primitive cell.
- **Summary:** Crossings are plausible and previously reported; chiralities and energies are not given.

### C-02: Filling argument

**Check.** 2.25 electrons per Cr is 9 electrons per 4 Cr of the primitive cell (p. 3 itself notes 9 of 12 states). An integer count of spin-polarised electrons permits a band insulator, so fractional site occupation alone does not enforce a metal. No symmetry filling constraint is derived. The calculated bands and experiment do show a metal.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3
- **Would settle it:** the band connectivity in the magnetic group at filling 9.
- **Summary:** Fractional occupation per site does not by itself guarantee a metal.

### C-03: Nodal planes

**Claim (verbatim).** "This protection is a direct consequence of the base-centering in the conventional unit cell, which introduces a fractional translation in the symmetry operation. As a result, the kc = ±π/c planes host symmetry-enforced nodal degeneracies that constrain the electronic band structure and promote the formation of Weyl points." (p. 3)

**Internal evidence.** The algebra (TC2)² = exp(ik_c c) holds. But the paper attributes the degeneracy to the centring of the conventional cell: in the primitive cell of the centred group C2′/m′ there is no screw independent of a lattice translation, so the degeneracy on these planes is a property of the folded (conventional-cell) description.

**Literature.** None needed.

**Alternatives.** Nodes near these planes arise from band inversion, as [19] describes [C-005].

**Standard practice.** Symmetry protection stated for the primitive-cell zone.

**Strongest reading.** In the conventional-cell zone, bands are degenerate on kc = ±π/c; this is folding and does not itself promote Weyl points.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3
- **Would settle it:** the same bands unfolded to the primitive zone.
- **Summary:** The degeneracy comes from band folding, so its physical role in forming nodes is not shown.

### C-04: Robustness against moment direction

**Check.** SM Fig. S8 plots gapless or small-gap points for eight directions; the patterns at 0° and 90° differ greatly from the others, and no chirality is tracked. A rough cross persists in several panels; "always" and "nested" are not demonstrated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM Fig. S8
- **Would settle it:** node positions and charges for each direction.
- **Summary:** The figure shows large changes with moment direction.

### C-05: Nesting by qCDW

**Claim (verbatim).** "we demonstrate that the Weyl fermions of opposite chiralities are in fact nested by qCDW" (p. 2)

**Internal evidence.** qCDW = (1/2, 1/2, 0) (p. 2, p. 4). The paper's nesting vector is qnest = (0.75, 0.75, 0), which p. 4 says "closely match[es]" it. The difference is (0.25, 0.25, 0), half of qCDW's own length, and is not a reciprocal vector of the I-centred tetragonal lattice (integer h, k, l with h+k+l even). The other image in Fig. 3b, the inner cluster at (±0.125, ±0.125), gives a separation of (0.25, 0.25): also not (0.5, 0.5). Adding 0 or ±1 in l for the kc = ±π/c partners does not change this. Table S3 points at monoclinic (0, ±0.25, ∓0.5) correspond to the same ±(0.125, 0.125). SM Fig. S8 equates monoclinic [0.5, 0, 0] with tetragonal [0.5, −0.5, 0]; for a √2×√2 cell it is [0.25, −0.25, 0].

**Literature.** Zhao et al. [19] and Toriyama et al. [17] find the Fermi-surface nesting along kz [C-005, C-002]; SM Fig. S7 itself finds nesting at qCDW "absent or weak".

**Alternatives.** Under the conversion in the SM Fig. S8 caption the inner nodes would be separated by (0.5, 0.5), probably the intended reading. That conversion does not fit the √2×√2 cell or Fig. 3b's own monoclinic zone. There qCDW is a reciprocal vector, so it joins only nodes that fold onto the same point, and the four clusters are distinct points. Chiralities are not given, so opposite charges inside one cluster are not excluded; nothing shows this.

**Standard practice.** Show that node separation equals qCDW modulo a reciprocal vector (P-11).

**Strongest reading.** Node clusters lie along the (110) directions, the direction of qCDW.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 4, Fig. 3b, Table S3, SM Figs. S7, S8
- **Would settle it:** unfolded node positions with chiralities and the difference k+ − k− − qCDW.
- **Summary:** The paper's own nesting vector (0.75) and node positions do not equal qCDW (0.5) modulo any reciprocal vector.

### C-06: Potential axionic properties

**Claim (verbatim).** "Instead, we establish the transition as a topological MIT within the ferromagnetic phase (topological-FM-MIT) with potential axionic properties" (abstract)

**Internal evidence.** The only argument is that qCDW nests opposite-chirality nodes (p. 4), which C-05 finds contradicted. The nodes also sit 0.1 eV above EF. p. 4 says confirmation is future work.

**Literature.** Wang and Zhang [11] obtain an axion insulator when a CDW whose wave vector connects opposite-chirality Weyl points gaps them [C-008].

**Alternatives.** A CDW unrelated to the Weyl nodes, as in the Peierls picture of [17] [C-002].

**Standard practice.** Node separation matching the CDW vector, nodes at EF (P-5).

**Strongest reading.** None specific to this compound.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-05
- **Basis:** paper: p. 4, Fig. 3b,c; C-008
- **Would settle it:** a demonstrated node pair at EF separated by qCDW, then a θ-term or phason signature.
- **Summary:** The premise for an axion state, nesting at qCDW, does not hold in the paper's own numbers.

## Group C summary

- Verdicts: 0 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-05
- Registry changes made in this phase: none
