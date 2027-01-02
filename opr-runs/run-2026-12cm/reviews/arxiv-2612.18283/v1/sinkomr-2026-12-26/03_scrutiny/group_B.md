# Phase 3: Group B, Velocity measurements

### B-01: Profile shape in Fig. 4

**Check.** Fig. 4b,c,d (upper inlet) agree with the text. The lower-inlet median is already about 3.1 mm/s at d_wall ≈ 14.5 µm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4d
- **Would settle it:** Stating the rise position per region.
- **Summary:** Holds for outlet, junction and upper inlet; the lower inlet rises at about 10–15 µm.

### B-02: Profile as blood-flow signature

**Claim (verbatim).** "This is the signature of a blood-like suspension: RBCs concentrate in the core, a cell-free layer forms near the wall, and the shear-thinning behavior of blood allows the core to move almost as a plug" (p. 5)

**Internal evidence.** Medians stay at 1.0–1.4 mm/s from d_wall ≈ 5 to 13 µm, then jump to 3–5 mm/s. In a suspension with a low-viscosity wall layer the shear rate is largest at the wall, so velocity should rise fastest there. Order of magnitude (calculation, Poiseuille, core speed 5.3 mm/s, radius 43 µm): u = 1.2 mm/s at d = 5 µm but 2.7 mm/s at d = 13 µm; a blunter profile makes the difference larger. No CFL width is measured.

**Literature.** [6, 38, 41] concern blood rheology and were not opened; no claim is made about them.

**Alternatives.** Particles rolling or weakly adhering at the wall; out-of-focus particles near the top or bottom wall projected into the XY plane; a linking or velocity-assignment artefact that yields two velocity classes. None is excluded. These are hypotheses.

**Standard practice.** A tracer-only Poiseuille profile is the usual check of the pipeline (P-16). None is shown, and Fig. 4 does not state Ht or ΔP.

**Strongest reading.** The data show two velocity classes, slow near the side walls and fast in the middle.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b–d
- **Would settle it:** Profiles with tracer only (no RBCs) under the same analysis, and images showing the CFL width.
- **Summary:** A flat velocity from 5 to 13 µm followed by a threefold step is not what a cell-free layer with a plug core produces.

### B-03: Flat junction profile

**Check.** Fig. 4c plateau 3.2–3.4 mm/s from about 28 µm, below the 4.1–5.3 mm/s of the other regions. The junction is also the widest region (Fig. 4a), which by itself lowers velocity.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4c
- **Summary:** Fig. 4c shows the lowest, flat plateau of about 3.3 mm/s.

### B-04: Vw rises with pressure

**Check.** Values read from Fig. 5 (00_extraction.md) increase with ΔP at all 20 region–Ht combinations.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** Every Fig. 5 region and Ht shows Vw increasing with ΔP.

### B-05: Inlet Vw rises monotonically with Ht

**Check.** Seven of the eight inlet series rise monotonically; the upper inlet at 15 mbar does not. Separately, the 5 mbar series of the two inlets coincide at Ht 5–20 % (0.85, 0.98, 1.01–1.02, 1.22 mm/s, with matching error bars), which two different channels would not be expected to give; see B-10.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5, upper inlet, 15 mbar
- **Would settle it:** The underlying table with repeat runs.
- **Summary:** At 15 mbar the upper-inlet Vw falls from 2.47 to 2.21 mm/s between Ht 5 and 10 %, well outside its error bars.

### B-06: Junction Vw falls at 15–20 mbar

**Check.** Fig. 5 junction panel. The quoted 2.8 to 2.1 mm/s is the 20 mbar series.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5, junction
- **Would settle it:** Restricting the statement to 20 mbar.
- **Summary:** True at 20 mbar (2.85 to 2.13 mm/s); at 15 mbar the series is flat within error (2.00, 2.02, 2.12, 2.01, 1.90).

### B-07: Ht response depends on branch geometry

**Claim (verbatim).** "particle speeds respond differently to hematocrit depending on local branch geometry" (Abstract; Figs. 5, 6)

**Internal evidence.** At 20 mbar Vw rises with Ht in the inlets (2.9 to 3.4, 2.7 to 3.6 mm/s) and falls in the junction (2.85 to 2.13), with separated error bars. The text then states that Vc(Ht) 'displays remarkably uniform behavior across all four regions' (p. 8), so the geometry dependence shown is for Vw only. Error bars are undefined and the number of chips and donors is not given.

**Literature.** No outside source is needed.

**Alternatives.** Different widths change which streamlines fall in a fixed wall band; run-to-run variation. Neither is tested.

**Standard practice.** Replication across chips or donors would be normal (P-11).

**Defence.** Vw alone shows the geometry dependence the sentence states, and p. 8 itself says that Vc behaves alike in all regions while Vw does not. What remains is a restriction to near-wall speeds in one confluence, without replicates. The claim is a headline claim that holds in that narrower form, so the rubric makes it Major.

**Strongest reading.** In one confluence, the Ht trend of near-wall particle speed differs between junction and inlets, clearly at 20 mbar.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 5, 6; p. 8
- **Would settle it:** Replicate chips and donors with the per-track table for all four regions.
- **Summary:** The near-wall contrast between junction and inlets at 20 mbar is visible; a geometry dependence of Vc is not shown and the Vc data have a duplication.

### B-08: Vc rises with pressure

**Check.** Monotonic everywhere. It is not proportional: main outlet at Ht 10 % gives 6.0, 7.7, 11.0, 15.0 mm/s for 5–20 mbar. A linear fit has a positive intercept of about 2.5 mm/s, which an unreported hydrostatic head of a few cm of water could produce (hypothesis).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6
- **Summary:** All 20 region–Ht combinations increase with ΔP.

### B-09: Outlet doubles inlet by mass conservation

**Claim (verbatim).** "the relative magnitudes between branches adhere strictly to mass conservation: Vc in the main outlet (∼ 12.5--15.0 mm s−1 at 20 mbar) is roughly double that of either inlet branch" (p. 7; Fig. 6)

**Internal evidence.** Flow conservation: A_out U_out = A_up U_up + A_low U_low. From Fig. 4a (100 µm bar) the inlets are about 50–65 µm wide and the outlet about 85 µm; d_wall in Fig. 4 reaches about 30 µm in the inlets and 42 µm in the outlet. With similar profile shapes and circular sections, U_out/U_in = 2 (W_in/W_out)^2 ≈ 0.9–1.0; with a common height and only width differing, 2 W_in/W_out ≈ 1.4. A ratio of 2 needs an outlet cross-section equal to one inlet's, that is total outflow about twice total inflow for the circular case. Fig. 4 itself shows core speeds 5.3 and 4.1–4.4 mm/s (ratio about 1.27), whereas Fig. 6 gives 1.7–2.5.

No condition plotted in Fig. 6 reproduces the Fig. 4 plateaus (outlet 5.3, junction 3.3, upper inlet 4.3 mm/s); Fig. 4 does not state its Ht or ΔP.

**Defence.** Vc is a particle speed in the core, not a mean velocity, and p. 6 says the outlet profile is the most curved. A more peaked outlet profile with flatter inlet profiles could give a ratio near 2 without breaking conservation. The data therefore do not strictly contradict the claim, but they do not show it: no flow rate or cross-section is measured.

**Literature.** Continuity of an incompressible suspension; no citation needed.

**Alternatives.** Fig. 6 main-outlet and inlet values might come from different runs, frame rates or a scaling error; the paper does not allow a choice.

**Standard practice.** A flow-rate balance from the same data is a standard check (P-15).

**Strongest reading.** The outlet core speed exceeds the inlet core speed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b,d; Fig. 6
- **Would settle it:** Measured cross-sections of the three branches and flow rates from full profiles.
- **Summary:** For similar profile shapes, the figure widths give an outlet/inlet ratio near 0.9–1.4, not 2; Fig. 4 shows 1.27. No flow rate is computed.

### B-10: Uniform Vc(Ht) across regions

**Claim (verbatim).** "Vc (Ht) displays remarkably uniform behavior across all four regions" (p. 8; Fig. 6)

**Internal evidence.** Read from the native bitmaps: junction and upper-inlet Vc agree within 0.02 mm/s at all five Ht for 15 and 20 mbar and at Ht 10–30 % for 10 mbar (14 of 20; e.g. 15 mbar: 5.70, 5.81, 4.87, 4.76, 3.65 against 5.69, 5.82, 4.86, 4.76, 3.65). Their error bars differ. The 5 mbar points differ. Fig. 4c,d, by contrast, shows the junction core (3.3) well below the upper inlet (4.3). The junction region overlaps the inlet boxes (Fig. 4a), but also receives the lower inlet, so partial overlap is not expected to give equal medians. Image: figures/fig6_upper_inlet_vs_junction.png.

**Literature.** Not applicable.

**Alternatives.** Plotting or data-file mix-up; overlapping selections; coincidence (implausible at 14 points). The paper does not say.

**Standard practice.** Separate regions should show separate data (P-10).

**Defence.** The upper-inlet, lower-inlet and main-outlet panels of Fig. 6 are three distinct series that show the same fall, so the uniformity holds for them whatever the junction panel contains. The junction panel is what remains in doubt.

**Strongest reading.** Vc falls with Ht above 10 % in the inlet and outlet series as plotted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6, upper-inlet and junction panels; Fig. 4c,d
- **Would settle it:** Per-region velocity tables with track identifiers, regenerated from raw tracks.
- **Summary:** The inlets and outlet share the trend; the junction medians equal the upper-inlet medians at 14 of 20 conditions, so the junction cannot be counted as independent.

### B-11: Vc peaks at Ht 10 % everywhere

**Check.** Series peaking at Ht 5 %: junction 5 and 10 mbar, main outlet 10 mbar, lower inlet 15 mbar. From 10 to 30 % nearly all series fall (junction 5 mbar rises slightly from 15 to 20 %).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6
- **Would settle it:** Stating the exceptions.
- **Summary:** The fall from 10 to 30 % holds; 4 of 16 series peak at 5 %, not 10 %.

### B-12: Fåhræus–Lindqvist boost at Ht 10 %

**Check.** Pries et al. describe relative apparent viscosity as depending on both diameter and hematocrit [C-006]; a simulation study reports flow properties for Ht 0.15–0.45 [C-007]. Neither opened text supports lower resistance at higher Ht. The Vc peak is also absent in 4 series (B-11).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006; C-007
- **Would settle it:** Flow rate against Ht at fixed ΔP with a plasma-only reference.
- **Summary:** The effect compares tube diameters; it does not show resistance falling when hematocrit is raised from 5 to 10 %.

### B-13: Velocity ratio falls with Ht

**Claim (verbatim).** "the velocity ratio Vc /Vw decreasing from ∼4 to ∼1.5 as hematocrit rises" (Abstract; p. 8; Conclusion)

**Internal evidence.** Recomputed from Figs. 5 and 6 (16 series): at Ht 5 % the ratio is 2.3–4.6 (median 2.9); at 30 % it is 1.1–2.9 (median 1.8). Junction at 20 mbar goes from 2.55 to 2.85. The conclusion's '3–4' and '1.5–2' are also narrower than the data. No uncertainty is given.

**Literature.** Not applicable.

**Alternatives.** The ratio is of two particle-speed medians in selected bands, not of fluid velocities.

**Standard practice.** A summary number should state which regions and pressures it describes (P-2).

**Strongest reading.** In most series the ratio falls with Ht, typically from about 3 to about 2 or below.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 5, 6
- **Would settle it:** Tabulated ratios with uncertainties per region and pressure.
- **Summary:** The median ratio falls from about 2.9 to 1.8; ranges are 2.3–4.6 and 1.1–2.9, and one series rises.

### B-14: Ratio drop proves profile flattening drives margination

**Check.** The median ratio is lower at 30 % than at 20 % in most series, yet every MI row in Fig. 7 is lower at 30 %. The two-number ratio cannot fix the near-wall gradient, and Fig. 4 is flat near the wall (B-02).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 5–7
- **Would settle it:** Measured fluid velocity profiles (tracer PIV) and a test that varies flattening independently of Ht.
- **Summary:** MI falls from Ht 20 to 30 % while the ratio keeps falling, and no shear gradient is measured.

## Group B summary

- Verdicts: 3 Supported, 6 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
