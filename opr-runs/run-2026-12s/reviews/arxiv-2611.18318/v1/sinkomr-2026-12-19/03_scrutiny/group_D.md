# Group D: Outlook and significance

### D-01: pnJ nodes "eliminate" parasitic contact resistances and thermal EMFs

**Claim (verbatim).** "they eliminate the parasitic contact resistances and thermal EMFs that typically accumulate in multi-element arrays" (pp. 10–11)

**Internal evidence.** Asserted; no calculation, measurement of contact resistance or thermal EMF, or star-mesh example. The devices shown carry metallic (NbTiN) contacts at every terminal (Figs. 1(a), 2(a)), and a star-mesh network of pnJ nodes would need interconnects between nodes, so the parasitics of those junctions would remain. What is internal to a pnJ device (no metal between regions) is a narrower point.

**Literature.** [18, 19] are cited for "without internal metallic contacts"; I could not read [18] [C-008]; the Crossref abstract of [19] [C-004] describes measurement of fractional multiples and does not mention parasitic contact resistances or thermal EMFs. Not a deep-dive of full text.

**Alternatives.** Contact resistance of superconducting contacts to quantized Hall devices can be very small already; the benefit relative to arrays is unquantified.

**Strongest reading.** Within a single pnJ device there are no metallic contacts between regions; whether that removes parasitic contributions at the level of a star-mesh network is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 10–11, no data
- **Would settle it:** an uncertainty budget comparing a pnJ-node star-mesh network with a uniform array.
- **Summary:** "Eliminate" parasitics is asserted without calculation or data.

### D-02: Star-mesh tuning reduces deviations from decadic values

**Claim (verbatim).** "significantly reducing deviations from nominal decadic values of resistance typically preferred in standards laboratories" (p. 11)

**Internal evidence.** Asserted. No network is synthesised, and the paper itself says the spectrum has gaps and finite density; no target decadic value is shown to be reachable to a stated tolerance. Measured plateaus also differ from predictions by 0.3–0.6% (A-04, A-05), a larger error than any tolerance on a nominal decade.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: p. 11, no network example
- **Would settle it:** a worked star-mesh design reaching a decadic target with a stated tolerance.
- **Summary:** The benefit for decadic values is asserted; no design or calculation shown.

### D-03: "Operational boundaries for any" pnJ standard (headline)

**Claim (verbatim).** "this systematic evaluation defines the operational boundaries for any quantized Hall resistance standards based on pnJ devices" (p. 11)

**Internal evidence.** What was evaluated: the ideal-LB CER spectrum for three topologies on grids up to 7 × 7 and L = 7 with at most 6 terminals (Fig. 4(g)) or 5 (Supplement), compared at different contact counts (C-04), checked against two small rectangular devices (A-07/A-08). Not evaluated: grids or terminal counts beyond these, non-ideal effects (the measured traces overshoot by up to 8% at 2–5 T and the high-field plateaus are 0.3–0.6% off), breakdown current, and any actual standard-level uncertainty. The upper bound on q is shown only for tested grids (C-08). The sentence is conditional ("Coupled with knowledge of the full range of available CERs for any given configuration", p. 11), but the paper computes that range only for the grids listed above, and "any" and "defines the operational boundaries" outrun that.

**Strongest reading.** The paper maps the ideal-model fraction spectra of three tilings for modest grid sizes and shows a few of them in measurements; it does not define operational boundaries for pnJ standards in general.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 11; Fig. 4; C-04, C-08 findings
- **Would settle it:** a narrowed statement, plus measured non-ideal limits (current, field window) and larger-grid scaling.
- **Summary:** Ideal-model spectra for small grids are shown; "operational boundaries for any" is not.

### D-04: Penrose, Voronoi and polygon tilings would raise entropy

**Claim (verbatim).** "Shannon entropy could be increased even further by deploying asymmetric polygon tessellations, Penrose tilings, or randomized Voronoi grids" (p. 11)

**Internal evidence.** No such tiling is computed. The paper requires that alternating p and n regions have "an even number of tiles meet at every vertex" (p. 7). A generic random Voronoi diagram has three cells at each vertex, and Penrose tilings include vertices with odd numbers of tiles; I did not open a source for the Penrose vertex statistics, so that part is my recollection and unverified. Given C-04, higher entropy would also follow from more contacts alone.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: p. 7 (even-vertex condition) and p. 11, no calculation
- **Would settle it:** compute the entropy for one admissible aperiodic tiling at matched contact count.
- **Summary:** A suggestion with no calculation; it appears to conflict with the paper's own tiling rule.

### D-05: High-resistance standards need values beyond R_H

**Check.** The introduction states that "modern instrumentation found in industry typically requires calibration at higher resistance values, reaching into the MΩ regime and beyond", and the star-mesh references [7–12] concern arrays for such values. The statement is a motivation, consistent with common metrology practice (recollection, not verified here).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Motivation is stated and uncontroversial.

## Group D summary

- Verdicts: 1 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
