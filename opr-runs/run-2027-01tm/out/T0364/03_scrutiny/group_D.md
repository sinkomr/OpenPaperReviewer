# Group D: Growth, transport and recommendations

### D-01: Five flux-grown samples synthesized

**Check.** Fig. 4c shows five labelled curves at the five ratios. The Fig. 4 caption says that the S74 data (1:300) come from Ref. [55], an earlier publication that shares authors with this paper and reports 1:300 Te-flux growth and a sample S74 [C-008]. The crystal is therefore the authors' own, and its reuse is disclosed. The paper does not say whether the other four growths used the recipe of [55]; that bears on D-02 and D-04, not on this claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Five series members are shown; the 1:300 data were published before [55], as the caption says.

### D-02: Low-temperature resistivity rises systematically with Te content

**Claim (verbatim).** "the normalized resistivity-temperature (R-T) curves, which show a systematic enhancement of low-temperature resistivity with increasing Te content." (p. 6)

**Internal evidence.** Fig. 4c: the 2 K value of rho_T/rho_300K rises from about 6 (1:25) to about 20 (1:300) and is about 18 at 1:400. Only normalized curves are shown (P-8), one crystal per ratio (P-16), so "resistivity" rises only relative to each crystal's own 300 K value.

**Literature.** Flux and CVT crystals differ strongly in ρ(T) [C-004]; carrier density in flux growth depends strongly on source purity [C-005].

**Alternatives.** Purity, growth temperature and cooling rate, crystal-to-crystal scatter, and changes in 300 K resistivity or mobility. None is excluded.

**Standard practice.** Absolute ρ, several crystals per ratio, fixed purity and temperature programme (P-16, P-26).

**Strongest reading.** In these five crystals the resistivity ratio is larger at high flux ratio, up to 1:300.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c,d
- **Would settle it:** absolute ρ(T) of several crystals per ratio from one purity batch.
- **Summary:** A normalized-ratio trend in single crystals, reversing at the highest ratio.

### D-03: The resistivity ratio increases monotonically

**Claim (verbatim).** "the ρ2K/ρ300K ratio increases monotonically with Te/Zr ratio." (p. 6)

**Internal evidence.** Fig. 4d reads 6.2, 9.7, 15.0, 19.6 and 18.4 (±0.3) for ratios 25, 50, 200, 300 and 400. The last step is downward by about 1.2, larger than the reading uncertainty; Fig. 4c and the guide line show the same reversal (P-14).

**Literature.** Not applicable.

**Alternatives.** The drop may be scatter between crystals, which would also mean the other single-crystal differences carry unknown scatter.

**Standard practice.** Report the reversal; repeat crystals (P-17).

**Strongest reading.** The ratio increases from 1:25 to 1:300.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c,d
- **Would settle it:** replicate crystals at 1:300 and 1:400.
- **Summary:** The 1:400 point lies below the 1:300 point.

### D-04: Resistivity confirms defect suppression and a nearly ideal WTI

**Claim (verbatim).** "These results confirm our theoretical prediction that enhancing Te richness effectively suppresses defect formation and drives ZrTe5 toward a nearly ideal weak topological insulator state." (p. 6)

**Internal evidence.** The only data are five normalized ρ(T) curves. No composition or defect measurement (P-25), no Hall or thermopower data for carrier sign or density (P-24), and no probe of topology or gap (P-10). A WTI and an STI with the same carrier density can give similar ρ(T).

**Literature.** Hall data on a 1:300 crystal show holes only, about 3e14 cm^-3 [C-008]; that supports low carrier density in that crystal, not the series trend or a WTI. Flux-grown samples are described as closer to stoichiometry than CVT ones [C-004, C-003], which is a method comparison, not a ratio series.

**Alternatives.** (1) Source purity [C-005]. (2) Lower Zr content lowers the saturation temperature of the melt, so crystals may form at lower temperature with fewer thermally generated defects (hypothesis). (3) A growth recipe for S74 that may differ from the others (the paper states none of them). (4) Fermi-level shift without fewer defects (compensation). (5) Crystal-to-crystal scatter. Nothing in the paper excludes any.

**Standard practice.** Hall, composition or STM, replicates, and an independent topology probe.

**Strongest reading.** Crystals from melts richer in Te, up to 1:300, show a larger ρ(2K)/ρ(300K), which is compatible with, but does not show, fewer carriers.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4c,d; p. 6
- **Would settle it:** Hall density, measured defect density and a topology probe across a replicated, purity-controlled ratio series.
- **Summary:** Normalized resistivity cannot show defect suppression or a weak-TI state.

### D-05: Raising the Te/Zr growth ratio suppresses intrinsic defects

**Claim (verbatim).** "increasing the Te/Zr ratio during crystal growth effectively suppresses intrinsic defects" (Abstract)

**Internal evidence.** The calculation compares Te-rich and Zr-rich limits (Figs. 2d, 4a). The experiment varies the melt from Zr:Te 1:25 to 1:400. Both ends are almost pure liquid Te. Estimate (ideal solution): Δμ_Te = kT ln(x_Te,400/x_Te,25) with x_Te = 400/401 = 0.9975 and 25/26 = 0.9615. At the growth temperatures of cited recipes, 733-933 K (kT = 63-80 meV), Δμ_Te = 2.3-3.0 meV. With ZrTe5 in equilibrium with the melt, Δμ_Zr = -5Δμ_Te = -12 to -15 meV. Boltzmann factors at fixed temperature: Zr_i falls by about 17 % and a neutral Te vacancy by about 4 %. This treats the initial composition as that of the growing melt and so is generous: a melt saturated with ZrTe5 has the same composition at a given temperature whatever the starting ratio, so the ratio acts mainly by changing the temperature range over which crystals form. The paper's Te-rich to Zr-rich span is about 2.7 eV for Zr. So the flux ratio hardly moves the variable the calculation is about. The statement that positive formation energies in the Te-rich regime indicate that raising the ratio suppresses defects (p. 6) does not follow. Raising μ_Te also lowers the formation energy of Te-excess defects.

**Literature.** Flux versus CVT differences (Zr intercalation only in CVT [C-003]; Te deficiency in CVT [C-004]) support Te-rich growth being better than Zr-rich or vapour growth. The STM study also finds Te vacancies no rarer in flux than in CVT samples ((5.2±0.4)e-3 against (4.5±0.4)e-3 per cell, for the chain site it sees) [C-003]. A flux study using 1:100 and 1:200 names purity as the key variable [C-005].

**Alternatives.** As in D-04. A ratio effect could act through growth temperature or kinetics, which the paper does not discuss.

**Standard practice.** Link the ratio to chemical potential and growth temperature (P-19) and measure defects (P-25).

**Strongest reading.** In the calculation, Te-rich conditions strongly raise the Zr-interstitial formation energy relative to Zr-rich ones. This does not extend to a dependence on flux ratio within Te-flux growth.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2d, 4a; p. 6; C-003
- **Would settle it:** measured defect densities versus ratio at fixed growth temperature.
- **Summary:** Te-rich beats Zr-rich in the model, but the tested flux ratios barely change the chemical potential.

### D-06: Flux-grown samples are mostly hole-doped

**Claim (verbatim).** "in the previous report, most of the observations in flux-grown samples are associated with hole-doped cases [32, 33, 51–53]." (p. 6)

**Internal evidence.** Citation only.

**Literature.** Hole-type at low temperature: [32] (small hole pocket) [C-013], [51] [C-018] (growth method not stated in the version read). Electron-type at low temperature: [33] [C-006], [53] (whose methods list both flux and CVT growth) [C-007]. [52] describes tiny hole and electron pockets varying with temperature [C-020]. Other flux studies do report holes [C-008, C-004].

**Alternatives.** Not applicable.

**Standard practice.** Cite works that report the stated carrier sign, with temperature.

**Strongest reading.** Several flux-grown samples are hole-type, but flux growth also gives low-temperature electron-type crystals.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-006; C-007; C-018
- **Would settle it:** Hall data on the samples of this paper.
- **Summary:** Two of the five cited works report electron-type low-temperature transport.

### D-07: Slight hole pockets remain at very high ratios

**Claim (verbatim).** "slight hole pockets remain unavoidable in samples with very high Te/Zr ratios." (p. 6)

**Internal evidence.** No carrier measurement on the series; "unavoidable" follows from the argument that a defect-free crystal is impossible.

**Literature.** A 1:300 crystal has holes at about 3e14 cm^-3 [C-008]; flux crystals with very low densities are reachable through purity [C-005].

**Alternatives.** Compensation, or electron-type residual doping [C-006].

**Standard practice.** Hall measurement (P-24).

**Strongest reading.** Residual holes have been seen in a 1:300 crystal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-008
- **Would settle it:** Hall data at 1:300 and 1:400 over several crystals.
- **Summary:** Holes are seen in one high-ratio crystal; unavoidability is not shown.

### D-08: Iodine doping would move the Fermi level into the gap

**Claim (verbatim).** "incorporating iodine … into the flux during crystal growth under Te-rich conditions allows iodine to substitute for a small number of Te sites [54]…" (pp. 6-7)

**Internal evidence.** Proposal; the authors say it needs further study.

**Literature.** [54] made polycrystalline ZrTe5-xIx by solid-state reaction and found a change to n-type at low temperature [C-015]. It did not grow crystals from a Te flux.

**Alternatives.** Iodine may not incorporate from a Te melt.

**Standard practice.** A stated proposal with its source scope.

**Strongest reading.** Iodine substitution acts as a donor in polycrystals.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-015
- **Would settle it:** an iodine-doped flux growth with composition analysis.
- **Summary:** The donor effect is shown in polycrystals, not in flux growth.

### D-09: External strain on high-ratio samples could give a nearly ideal STI

**Check.** A hedged proposal. Strain control of the gap in Te-flux ZrTe5 is shown in [32], where compression nearly closes the gap [C-013], and a strain-tuned transition is reported in [C-017]; the direction agrees with Fig. 3b.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A reasonable proposal backed by published strain experiments.

### D-10: A clear practical strategy for stabilized, well-defined states

**Claim (verbatim).** "our work establishes a clear and practical strategy for preparing ZrTe5 samples with stabilized and well-defined electronic states" (p. 7)

**Internal evidence.** The strategy is to raise the flux ratio. Its support is D-04 (normalized resistivity only) and D-05 (model does not separate the tested ratios). No sample's electronic state (carrier sign, density, gap, topology) is determined, and no reproducibility is shown; the series reverses at the top ratio.

**Literature.** Source purity is a competing control variable [C-005].

**Alternatives.** As in D-04.

**Standard practice.** Replicated growths with measured electronic parameters (P-9, P-11, P-16).

**Strongest reading.** High flux ratios (near 1:300) are a candidate recipe worth testing.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-04
- **Basis:** paper: Fig. 4c,d; p. 7
- **Would settle it:** reproducible Hall densities and gap/topology measurements from repeated growths with this recipe.
- **Summary:** No sample's state is measured and no reproducibility is shown.

## Group D summary

- Verdicts: 2 Supported, 5 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
