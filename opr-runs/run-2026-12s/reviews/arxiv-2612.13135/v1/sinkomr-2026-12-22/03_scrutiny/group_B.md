# Phase 3: Group B, Surface Hall response and hinge channel

### B-01: Integer surface Hall response

**Claim (verbatim).** "The cumulative marker approaches Σl C(l) = 1, corresponding to an intrinsic Hall response close to e2/h." (Sec. III, Fig. 2a)

**Internal evidence.** Fig. 2a. Recomputed from Eq. (7): C(0) = 0.832, C(1) = 0.104, C(2) = 0.037, sum 1.0000, unchanged for 21 and 30 layers, 31 and 61 point grids and EF = 0 or 0.3. The bottom half of the slab contributes less than 0.001.

**Literature.** The marker is cited to the authors' framework [C-011], which was not opened; the recomputation does not depend on it.

**Alternatives.** A bottom-surface contribution could mimic or offset the value; time reversal and the recomputed layer profile exclude it.

**Standard practice.** Convergence in grid and thickness is not reported (P-5); the recomputation shows it holds.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a, Sec. III
- **Summary:** Independently reproduced to the quoted digits.

### B-02: Bottom surface is Hall neutral

**Check.** Ω(k) = −Ω(−k) with equal occupation at ±k gives zero; the recomputed bottom-half marker sum is below 0.001 at EF = 0.3.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Symmetry argument, confirmed numerically.

### B-03: LDOS map

**Check.** Fig. 2b shows a bright bottom row and faint weight at the upper corners. Not recomputed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Figure shows what is described.

### B-04: Strip-integrated hinge current

**Claim (verbatim).** "Figure 2(e) shows that Iy(x̄) rapidly approaches a near-unity plateau once the integration region contains one hinge, demonstrating one unit of chiral current." (Sec. III, Fig. 2e)

**Internal evidence.** Fig. 2e shows a plateau of about 0.97. Recomputed from Eq. (8) with the stated Lx = 40, Lz = 30: 0.90 at E = 0.05, η = 0.02; 0.92 at η = 0.01; 1.01 at E = 0; 0.93 at E = 0.3; 0.96 for Lz = 11. The 7% difference from the figure was not traced (the recomputation may differ in k sampling or potentials).

**Literature.** No outside source is needed.

**Alternatives.** An energy-resolved current at finite broadening is not a topological invariant, so values near but not equal to 1 are expected.

**Standard practice.** Dependence on η and Lz is not shown (P-5).

**Strongest reading.** One hinge carries close to one unit of current at this energy, within roughly 10%. The integer count itself rests on B-01, B-08 and C-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e
- **Summary:** Near-unity, as worded; recomputed values scatter from 0.87 to 1.01.

### B-05: Side-facet decay length

**Claim (verbatim).** "Figure 2(f) further shows that the side-facet current follows Ae−z/ξ, with ξ = 7.3, confirming its exponential confinement below the top hinge." (Sec. III, Fig. 2f)

**Internal evidence.** Recomputed fit over layers 1–15 at η = 0.02, Lz = 30 gives ξ = 7.29, exactly the paper's value. The same fit gives 8.27 at η = 0.005 and 7.68 at Lz = 60, η = 0.02. The fit window is shown only as shading; no uncertainty is given. The plotted |jy| (≈ 0.35 at z = 0) is about twice the current of one edge column in the recomputation (0.17), and its definition is not given.

**Literature.** No outside source is needed.

**Alternatives.** A power law over 15 layers is not excluded by a fit alone; the side gap (A-02) independently implies exponential decay.

**Standard practice.** Broadening and size dependence would be reported (P-5).

**Strongest reading.** The decay is consistent with an exponential whose length is about 7–8 layers and depends on η and Lz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f, caption
- **Would settle it:** Show ξ against η and Lz, and define the plotted |jy(z)|.
- **Summary:** ξ = 7.3 reproduces but shifts by about 13% with broadening.

### B-06: Localized chiral channel

**Claim (verbatim).** "These results establish that the TCI supports an exponentially localized chiral hinge channel despite the coexistence of the metallic bottom surface." (Sec. III)

**Internal evidence.** Fig. 2c-f shows opposite currents at the two top hinges. The channel count agrees with B-01 and with the recomputed four-terminal asymmetry (C-01), two independent calculations.

**Literature.** A gapped side facet implies exponential decay of the boundary mode in standard theory.

**Alternatives.** Coupling to bottom-surface states could broaden the hinge mode into a resonance; for the thicknesses used the recomputed asymmetry stays at 1, so the net chirality survives.

**Standard practice.** Meets P-7.

**Strongest reading.** As written, within the common top and side gap.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2-3
- **Summary:** Two independent calculations agree and both reproduce.

### B-07: Side Chern number

**Check.** Time reversal makes the Berry curvature odd, so a gapped nonmagnetic facet has zero surface Chern response.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Correct symmetry argument.

### B-08: Chern mismatch and chirality

**Claim (verbatim).** "The surface-Chern mismatch fixes the unit net chirality of the chiral hinge channel, while the two facet gaps set its transverse decay lengths [46–49]." (Sec. III, Eq. (9))

**Internal evidence.** Eq. (9) with Ctop = 1 (B-01) and Cside = 0 (B-07). The four mass configurations of Fig. 3b test the counting rule, and all four recompute (C-02).

**Literature.** Standard hinge-from-facet argument; chiral hinge states between surfaces with different magnetic mass signs were described earlier in a ferromagnetic axion insulator [C-009]. References [46-49] were not opened; the finding does not rest on them.

**Alternatives.** None needed for the count.

**Standard practice.** Meets P-3 and P-7.

**Strongest reading.** As written, inside the common facet gap, which the paper states.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (9), Fig. 3b
- **Summary:** Counting rule reproduced for all four mass signs.

### B-09: Semimagnetic contrast

**Check.** The preprint of [30] reports that the edge current decays as a power law [C-004]. [26] was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Matches the opened source.

## Group B summary

- Verdicts: 8 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02
- Registry changes made in this phase: none
