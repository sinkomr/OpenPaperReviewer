# Group D: vortex-antivortex textures and topology

A geometric note used below (derivation). The in-plane spin field has a winding number of +1 around a skyrmion centre. In a periodic cell the in-plane winding numbers of all zeros sum to zero. A hexagonal cell holds one skyrmion centre, two interstitial points and three edge midpoints, so with +1 at the interstitial points one gets three −1 saddles: 1 + 2 − 3 = 0. Vortex and antivortex textures between skyrmions are therefore expected in any hexagonal skyrmion lattice, including a plain superposition of three helices.

### D-01: vortex-antivortex structures in all reconstructions

**Check.** Fig. 5 and Supp. Fig. 3 show curling and saddle textures between skyrmions in all four states, and each panel shows different data apart from the two that Fig. 5 repeats from Supp. Fig. 3a and c. The geometric note shows they are expected.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5, Supp. Fig. 3
- **Summary:** Present in the reconstructions, as geometry requires.

### D-02: ordered states have trivial vortices, disordered ones fractional

**Claim (verbatim).** "ordered states with higher topological charge saturation ... tend to manifest vortex-antivortex structures with vanishing topological charge. Conversely, disordered reconstructions with lower total topological charge ... tend to manifest vortices which possess some fractional topological charge." (p. 4)

**Internal evidence.** Mean |Q| (calculation from the tables): 0.015 T disordered 0.20 (n = 8), 0.025 T disordered 0.14 (n = 5), 0.025 T ordered 0.03 (n = 4), 0.035 T ordered 0.14 (n = 5: three zeros, 0.32 and 0.38; median 0). Panel e, also 0.035 T ordered, has only zeros (p. 16). Total charge and saturation are not reported for any state.

**Literature.** Charge integrated over an open region is not a topological invariant [C-002].

**Alternatives.** Differences from region placement, from which regions were picked, or from one slice per state: not excluded.

**Standard practice.** All vortices in several slices, with one region rule and the distribution shown (P-19, P-20).

**Strongest reading.** In the boxed regions of one slice each, the ordered 0.025 T state has smaller |Q| than the two disordered states. The ordered 0.035 T slices are mixed: e is all zeros, d has a mean equal to the disordered 0.025 T slice but a median of zero.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I, Supp. Table I; C-002
- **Would settle it:** the charge distribution of all vortices, over several slices and seeds, with a fixed region rule.
- **Summary:** Clear for one ordered slice, mixed for another; rests on 4–8 hand-picked regions per slice.

### D-03: vortex charge and distance from the optimal field

**Claim (verbatim).** "the closer the state is in field to its maximal skyrmion formation value, the lower the associated topological charge of the vortices. That is to say, reconstructions which are either disordered ... or lay close to the boundaries ... tend to exhibit vortices with significant non-trivial topological charge." (SM p. 15)

**Internal evidence.** The SM places Supp. Fig. 3a (0.015 T) and d (0.035 T) near the boundaries. Panel e, also 0.035 T and ordered, has "all calculated topological charge values ... zero" (p. 16), and panel d has three of five regions at zero. At fixed preparation the mean |Q| does move as claimed (disordered 0.20 at 0.015 T against 0.14 at 0.025 T; ordered 0.14 in d against 0.03 at 0.025 T), but on one slice each, with spreads larger than the differences. Panel e, which the SM reads as vortices left in skyrmion-depleted regions (pp. 15–16), is the same state as d and gives a different result.

**Literature.** See [C-002].

**Alternatives.** Region choice and slice choice: not excluded.

**Standard practice.** Several states per field at fixed order (P-19, P-20).

**Strongest reading.** Some slices far from 0.025 T contain regions with |Q| of 0.3–0.4; another at 0.035 T contains none.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Supp. Table I, pp. 15–16; C-002
- **Would settle it:** vortex charge against field at fixed preparation, all vortices counted.
- **Summary:** Means move as claimed on few hand-picked regions; two slices of the 0.035 T ordered state disagree.

### D-04: inverse relation with total charge

**Claim (verbatim).** "we note an inverse relationship between the total topological charge of the skyrmion state and the topological charge of the vortex structures within the state." (SM p. 15)

**Internal evidence.** No total charge is given for any state, so the relation cannot be checked.

**Literature.** None.

**Alternatives.** Not testable from what is shown.

**Standard practice.** A table or plot of total charge against mean vortex charge (P-20).

**Strongest reading.** None beyond the authors' statement.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 15; no total charges anywhere
- **Would settle it:** total charge per slice for each state beside the vortex charges.
- **Summary:** One of the two quantities is never reported.

### D-05: fractional charges of vortices

**Claim (verbatim).** "disordered reconstructions with lower total topological charge (Fig. 5a) tend to manifest vortices which possess some fractional topological charge." (p. 4)

**Internal evidence.** Table I lists values from −0.22 to 0.31. The regions, drawn by hand, are about 30–50 nm across, about 2 to 3.5 voxels (measured on the Fig. 5 image against the 140 nm lattice spacing). No region rule, boundary condition or uncertainty is given.

**Literature.** Ref. 33, which the paper cites, shows that the integral over a domain "naturally gives non-integer values because it is a topological charge only for π2(S2) classes" and is not an invariant for such textures [C-002]. Fractional charges as such are physical: ref. 32, cited by the paper, finds them where domains set by anisotropy meet [C-017]; the paper shows no such condition for its regions.

**Alternatives.** The value changes with the size and position of a box a few voxels wide, and with the interpolation of the grid: expected and not tested.

**Standard practice.** A stated boundary criterion and the sensitivity of Q to it (P-3, P-26).

**Strongest reading.** The charge density integrated over the drawn regions is non-zero in several of them; it is not shown to be a charge belonging to a vortex.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Table I; C-002; C-017
- **Would settle it:** Q for each vortex as a function of region radius.
- **Summary:** Values are integrals over hand-drawn windows of a few voxels.

### D-06: vortex-antivortex lattices mediate changes in topology

**Claim (verbatim).** "Vortex-antivortex lattices mediate changes in topology" (Abstract; p. 5)

**Internal evidence.** Offered: vortex textures exist in all states; some boxed regions carry non-zero integrated density in disordered states; antivortex textures sit at tube junctions in the reconstruction. No time or field sequence follows one region through a change, no energy is compared, and no case without vortices exists to compare with.

**Literature.** Topology changes in skyrmion tubes are known to proceed through Bloch points [C-011]; a vortex-antivortex bundle (bimeron) transforms to and from skyrmions in a helimagnet where shape anisotropy competes with the field [C-009]. Neither shows that a background lattice mediates transitions in bulk.

**Alternatives.** (1) The textures are the geometric accompaniment of any skyrmion lattice (note above). (2) Where two tubes join, a saddle must appear between their centres; its presence follows from the join rather than causing it. (3) Non-zero window integrals reflect distortion in disordered slices [C-002]. None is excluded.

**Standard practice.** A sequence through a transition, or an intervention that changes the vortex textures (P-6, P-8, P-12, P-13).

**Strongest reading.** Vortex and antivortex textures are present, including beside junctions. That they mediate anything is a hypothesis. The body says as much ("These observations suggest", p. 4); the Abstract states it as a result.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 5, Table I, p. 5; C-002
- **Would settle it:** time- or field-resolved imaging of a transition showing that nucleation or merging starts at pre-existing antivortices more often than their area fraction predicts.
- **Summary:** Coincidence in static reconstructions, with textures expected from geometry, does not show mediation.

### D-07: vortex cores lower nucleation barriers

**Claim (verbatim).** "the vortex cores provide regions of elevated exchange energy and strong magnetization curvature/spin distortion which effectively lower the nucleation energy barriers of singular three-dimensional defects, such as Bloch points, monopoles, and merons." (p. 5)

**Internal evidence.** No energy of vortex cores is computed or mapped, and no barrier is calculated. Fig. 2c is a cut through a skyrmionium. The SM says "may act as transient mediators" (pp. 15–16); p. 5 states the lowering without that hedge.

**Literature.** None cited.

**Alternatives.** Pinning at chemical disorder, or thermal fluctuations, could set nucleation sites.

**Standard practice.** A minimum-energy-path calculation with and without the texture (P-8).

**Strongest reading.** A plausible hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 5, asserted
- **Would settle it:** computed nucleation barriers near and away from vortex cores.
- **Summary:** No barrier or core energy is calculated.

### D-08: meron-monopole coupling enforces conservation

**Claim (verbatim).** "the coupling of merons and monopoles enforces global topological conservation constraints." (p. 5)

**Internal evidence.** No charge balance (change of Q between slices against enclosed monopole charge) is shown.

**Literature.** Monopoles as sources of emergent flux account for changes of Q [C-011]; no separate role of merons in conservation follows.

**Alternatives.** Not applicable.

**Standard practice.** Show ΔQ between slices equals the enclosed charge (P-27, P-28).

**Strongest reading.** Changes of Q along depth require monopole charge; nothing is shown about merons.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, asserted
- **Would settle it:** a slice-by-slice charge balance.
- **Summary:** Too general to test as written and no charge balance is shown.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-05, D-06
- Registry changes made in this phase: none
