# Phase 3: Group E: Temporal stability

### E-01: stability of the structure

**Claim (verbatim).** "combined diffraction and electrical measurements reveal remarkable temporal stability of both the crystal structure" (Abstract, p. 1)

**Internal evidence.** The fcc reflections persist in DAC 1 to day 243 (Fig. 5a); DAC 2 diffraction runs only to about day 103. A 246 K transition, which only this phase gives, persists to day 301 (DAC 1) and 385 (DAC 2). Volume changes are ≤1.04 Å³ (0.8%) and ≤0.5 Å³ per cell.

**Literature.** Minkov et al. report the fcc lattice intact for 55 months [C-013]. Zhou et al. report loss of hydrogen within about 70 days in samples without excess H2 and without diffraction [C-014].

**Alternatives.** Part of the hydride could decompose or turn amorphous away from the probed spots; the paper says maps cannot rule out an amorphous phase. The percolating path and the maps show the bulk of the fcc region remains.

**Standard practice.** Diffraction coverage differs between cells; the abstract's 'about 300 days' rests on diffraction plus transport together, as it says.

**Strongest reading.** As written, with diffraction itself ending at day 243 and day 103.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5(a),(b); C-013
- **Summary:** XRD to 243 days and unchanged Tc beyond 300 days show the phase persisted.

### E-02: stability of Tc

**Claim (verbatim).** "and the high-Tc superconductivity over the full measurement period of about 300 days post laser heating" (Abstract, p. 1)

**Internal evidence.** Tc(50%) stays near 243 K (DAC 1, days 9–301) and 245–246 K (DAC 2, to about day 305); Fig. S16 extends DAC 2 to day 385. DAC 1 rose about 3 K in the first days, as stated. Pressure fell about 5 GPa by the diamond edge.

**Literature.** Agrees with [16] [C-013].

**Alternatives.** Weak pressure dependence of Tc near the dome top means pressure drift does not hide a change.

**Standard practice.** Error bars in Fig. 5(d) are transition widths, stated.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5(c),(d), S16
- **Summary:** Repeated R(T) in two cells shows Tc constant within about 1 K after the first days.

### E-03: phase extents unchanged

**Check.** Fig. S14 pairs agree in outline over 43–103 and 134–195 days, with different beam sizes and intensity scales. The paper calls the comparison qualitative.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S14
- **Summary:** Maps agree qualitatively over the stated interval.

### E-04: volume drift from pressure

**Claim (verbatim).** "This can very likely be attributed to small pressure decreases (∼ 5 − 6 GPa) in both DACs over the measurement period (Figs. S2 and S3)." (§III, p. 12)

**Internal evidence.** The diamond edge falls 168→162 (DAC 1) and 176→171 GPa (DAC 2). The plotted DFT slope, about −0.054 Å³ per La per GPa, predicts +0.27 to +0.32 Å³, close to DAC 1's observed rise (+0.22 from day 84 to 243; +0.26 between the smallest and largest values). But Fig. S2(c), cited here, shows the DAC 1 vibron pressure falling 163→149 GPa, which would predict about +0.75 Å³. This is not discussed. Each cell has pressure readings only near the start and end. §V states that diamond-edge pressures typically read 5–15 GPa above vibron ones; that covers an offset, not the different size of the two changes.

**Literature.** Laniel et al. note diamond-edge and vibron pressures can differ by up to 30 GPa and use two gauges [C-007]. Minkov et al.'s sample V shows the two gauges drifting in different directions [C-015].

**Alternatives.** Hydrogen loss offset by a larger pressure fall would also give a small volume rise. The paper considers hydrogen uptake, not loss.

**Standard practice.** Au reflections in the same patterns could give the pressure at each XRD date (P-20).

**Strongest reading.** The volume drift is consistent with the diamond-edge pressure change; with the vibron change in DAC 1 it is smaller than expected. 'Very likely' is stronger than this allows.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2(c), Fig. 5(b); C-007
- **Would settle it:** Pressure from the Au reflections at each diffraction date.
- **Summary:** The other gauge in the cited figure implies a 14 GPa drop that is not discussed.

### E-05: no dehydrogenation

**Claim (verbatim).** "We find no evidence of dehydrogenation during the 300-day period over which they were monitored following laser-heating" (§IV, p. 13)

**Internal evidence.** Volume, fcc reflections and Tc exclude conversion toward LaH3 (20.8 Å³ per La near 152 GPa in [2], C-017, against 33–34 Å³ here). Sensitivity to small changes is set by pressure: with the diamond edge the DAC 1 volume leaves no deficit; with the vibron there is a deficit of about 0.5 Å³ per La, about 0.3 H at 1.67 Å³ per H (my estimate, assumes the DFT slope). DAC 2 diffraction stops near day 103.

**Literature.** Zhou et al. report a fall from about LaH10.5 toward LaH3 in cells without excess H2 [C-014].

**Alternatives.** A few tenths of H per La could leave with little change in Tc.

**Standard practice.** A bound on δ against time would be expected.

**Strongest reading.** No large-scale dehydrogenation toward LaH3 occurred; changes of a few tenths of H per La are not excluded.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2(c), Fig. 5(b); C-007; C-014
- **Would settle it:** Au-gauge pressures at each date, then a bound on δ(t).
- **Summary:** Large loss is excluded; the data do not bound small losses.

### E-06: resistance drift attributed to annealing

**Claim (verbatim).** "An overall decrease in the normal state resistance over time was observed for both DACs (see Fig. S16 for DAC 2 curves) while Tc remained stable. Similar changes in the normal state were observed by Minkov et al., for bulk samples [16], and we attribute this behaviour to annealing effects" (§III, p. 12)

**Internal evidence.** DAC 2 falls from 1.49 to 0.81 Ω at onset over 385 days, a 46% change; DAC 1 also falls after day 9. The S16 caption offers annealing or the 5 GPa pressure decrease.

**Literature.** The preprint figures of [16] show resistance falling in one contact pair from about 8.5 to 5.5 Ω [C-015]; neither version's text attributes it to annealing [C-016].

**Alternatives.** Pressure change, contact or geometry evolution under creep, and composition change are not excluded.

**Standard practice.** No test separates them.

**Strongest reading.** The fall is observed and has a parallel in bulk data; annealing is one possibility.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S16 caption; C-015
- **Would settle it:** Track resistance with pressure and a thermal history, or measure at fixed pressure after controlled annealing.
- **Summary:** No test of annealing, and the paper's own caption offers another cause.

### E-07: resistance rules out LaH3

**Claim (verbatim).** "We believe this further rules out the decomposition to LaH3 , since this would be expected to drive an increase in the normal state resistance over time due to its semi-metallic nature at similar pressures [2]." (§III, p. 12)

**Internal evidence.** Resistance falls, but an unexplained fall of up to 46% could mask a rise from partial decomposition.

**Literature.** Drozdov et al. describe LaH3 above 100 GPa as a poor metal or semimetal [C-017].

**Alternatives.** Two opposing effects can net to a fall.

**Standard practice.** Needs the other contributions to be quantified.

**Strongest reading.** Wholesale conversion is excluded by diffraction and Tc (E-01, E-02). The resistance trend adds weak support and rules nothing out by itself.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S16; C-017
- **Would settle it:** Quantify the cause of the drift.
- **Summary:** A falling resistance of unknown cause cannot rule out partial decomposition.

### E-08: thermodynamic stability

**Claim (verbatim).** "reinforcing the claims for the thermodynamic stability of F m3̄m-LaH10±δ in an excess molecular H2 environment" (§IV, p. 13)

**Internal evidence.** Persistence with H2 present for about a year is what a stable phase would do; a metastable one with slow kinetics would do the same.

**Literature.** The stronger evidence is formation from LaH3 in H2 without heating, cited by the paper [C-018][C-019].

**Alternatives.** Kinetic persistence, which persistence alone cannot exclude.

**Standard practice.** Approach from both sides is the usual test, and it comes from the cited work, not this one.

**Strongest reading.** As written: the claim is that the result reinforces earlier claims, not that it establishes stability. About a year without decomposition in excess H2, with formation from LaH3 reported elsewhere and cited in §III, does that.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: §III–IV; C-018
- **Summary:** Persistence in excess H2 adds to the cited evidence, as worded; alone it could not prove thermodynamic stability.

### E-09: spontaneous formation

**Check.** Drozdov et al. report synthesis by keeping LaH3 and H2 at high pressure without laser heating [C-018]; Minkov et al. report a sample at 141 GPa showing 246 K after 17 days [C-019].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-018; C-019
- **Summary:** Both cited sources report it.

### E-10: NMR study had no XRD

**Check.** The preprint of [15] reports NMR and transport and no diffraction of its own samples, and states that the structure of the transport samples is unknown [C-020]; [16] says the same of the NMR cells [C-021].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-020; C-021
- **Summary:** Consistent with the preprint and with a published reply.

## Group E summary

- Verdicts: 6 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
