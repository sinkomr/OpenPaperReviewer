# Group F: Mechanism, stability and significance

### F-01: Oxide transformed into metallic alloy

**Claim (verbatim).** "chemically transforms the native dielectric oxide on Nb into a metallic Pt–Nb surface alloy through post-oxidation Pt deposition followed by thermal annealing" (Abstract)

**Internal evidence.** Alloy formation is shown by XPS, EXAFS and STEM. But Table S4 gives, in the treated film at 2000 eV, Nb2+ + Nb4+ + Nb5+ = 0.501 of the Nb 3d signal against 0.481 for the two alloys; the bare film has 0.398 (Table S2). At 5500 eV the oxide sum is 0.246 against 0.123. The Nb5+ fraction is 0.253, bare 0.260. **Alternatives.** Fractions are relative and Pt attenuates the Nb below it, so the absolute oxide amount may have fallen; no absolute or thickness analysis is given. The EDX profile (B-03) cannot see less than about a nanometre of oxide. **Strongest reading:** the continuous 2.6 nm oxide seen by TEM and EDX is replaced by a Pt–Nb alloy-containing layer that still contains oxidized Nb. The paper calls Nb2O5 and NbO2 "partially reduced" (p. 8), but the abstract and conclusions drop that qualifier.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Tables S2, S4; Fig. 3d,e
- **Would settle it:** Quantify oxide areal density before and after from XPS intensities with the layer model, plus O K EELS across the interface (EELS is listed in the methods, none shown).
- **Summary:** A Pt–Nb alloy forms, but the treated film still shows oxidized Nb, including Nb2O5.

### F-02: Passivates against further oxidation

**Claim (verbatim).** "thereby stabilizing Nb surfaces against further oxidation" (Abstract)

**Internal evidence.** No measurement follows the surface over time or after a second exposure, and the exposure time before analysis is not stated. The one comparison available shows the same Nb5+ fraction with and without treatment (0.253, 0.260), with Nb5+ the most surface-weighted species in the treated film (C-08). **Literature.** An XPS survey found Pt, Au and Pd caps on Nb poor oxygen barriers after 200 °C anneals [C-007] (as-deposited caps, not this alloy). **Reply from the paper.** The O-rich EDX peak of the bare film is absent in the treated one (Fig. 2b,d), and a surface-weighted metallic alloy component is seen by XPS. This suggests less oxide at the time of analysis, not that growth has stopped: there is one time point, no matched control and a 15-20 at.% O background. **Alternatives.** Nb oxide may sit on or within the alloy after air exposure. **Strongest reading:** no passivation is demonstrated.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Abstract; Tables S2, S4; Methods pp. 12-14
- **Would settle it:** XPS oxide areal density against days in air (and after a re-exposure), for the treated film and a bare film given the same anneal.
- **Summary:** No ageing, re-oxidation or control measurement exists, and Nb2O5 is present on the air-exposed treated film.

### F-03: Chemically stable

**Claim (verbatim).** "Spectroscopic and microscopic analyses confirm the conversion of the native oxide into a chemically stable, metallic alloy-dominated layer" (Abstract)

**Internal evidence.** Spectroscopy and microscopy show composition at one time. The only stability statement is the undocumented aqua regia remark (B-02). "Alloy-dominated" also does not follow from the Nb 3d signal, where oxides (0.50) and alloys (0.48) are equal at 2000 eV; the conversion part is judged in F-01. **Strongest reading:** an alloy-containing layer exists; nothing about its stability.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** B-02
- **Basis:** paper: Abstract; p. 5; Table S4
- **Would settle it:** Stated chemical and ageing tests with before/after XPS.
- **Summary:** The named analyses are single-time snapshots; stability is not measured.

### F-04: Sidewalls

**Claim (verbatim).** "potentially including sidewall regions" (Abstract)

No etched feature is treated. A 750 °C anneal of a patterned device and Pt on the substrate between features raise further questions that the conclusions partly acknowledge.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** F-02
- **Basis:** paper: Conclusions, p. 12
- **Would settle it:** Cross-sections and XPS of treated etched lines.
- **Summary:** No sidewall or patterned structure was made; the paper hedges and says validation is needed.

### F-05: In situ caps leave sidewalls

**Claim (verbatim).** "the in situ encapsulation method cannot prevent sidewall oxidation, thus greatly limiting the overall effectiveness of this strategy." (Introduction, p. 4)

Chang et al. find that loss in subtractively etched encapsulated resonators is dominated by sidewall oxide, and suggest total encapsulation by additive fabrication [C-006] (read as arXiv v1). "Cannot" is too strong. **Strongest reading:** true for cap-then-etch processing.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-006
- **Would settle it:** Reword to the subtractive-etch case.
- **Summary:** Ref. 22 shows sidewall loss under subtractive etching and proposes additive fabrication as a way round.

### F-06: Post-oxidation encapsulation is new

**Claim (verbatim).** "we report a novel encapsulation strategy that addresses the otherwise unavoidable oxidation of device sidewalls." (Introduction, p. 4)

Kalboussi et al. heat air-exposed Nb under a deposited Al2O3 cap and remove the Nb2O5, leaving a 1.5-2 nm suboxide layer [C-002]. I found no earlier report with Pt, in a limited search; ref. 23 could not be opened. **Strongest reading:** applying post-oxidation Pt capping and annealing appears new; it has not been shown to address sidewalls.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-001
- **Would settle it:** Cite the prior work and limit the sidewall wording.
- **Summary:** Vacuum-anneal reduction of Nb oxide under a post-deposited cap is prior art; sidewall protection is untested.

### F-07: Oxygen driven into the Nb film

**Claim (verbatim).** "Subsequent annealing drives oxygen diffusion into the Nb film, effectively reducing the surface oxide while promoting the formation of a Nb–Pt alloy." (Introduction, p. 4; Conclusions)

**Internal evidence.** Loss of the EDX O peak and some oxide reduction support a change; no measurement detects the oxygen in the Nb. **Estimate.** 2.6 nm of Nb2O5 (4.6 g/cm³) holds 2.25×10⁻⁸ mol O/cm²; 108 nm of Nb (8.57 g/cm³) holds 9.96×10⁻⁷ mol Nb/cm², so full dissolution gives 2.3 at.% O. At 750 °C, D ≈ 0.075·exp(−119.9 kJ/mol / RT) = 5.7×10⁻⁸ cm²/s [C-004], so √(4Dt) ≈ 0.4 mm in 2 h: dissolved O would fill the film. At about 0.9 K per at.% [C-003], Tc would fall about 2 K. Observed change < 0.1 K, so at most about 0.1 at.% (roughly 5 % of the oxide’s O) is dissolved. The claim says "into the Nb film", not "dissolved", so oxide held within the film is compatible with it, but none of this is located. **Alternatives.** Oxygen stays as interfacial oxide (XPS shows it), or leaves through the surface or into sapphire. **Strongest reading:** oxygen is redistributed; its destination is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; Fig. 2d; C-003; C-004
- **Would settle it:** O areal-density budget (NRA/SIMS) before and after, with a Pt-free annealed control.
- **Summary:** The oxide-rich layer is altered, but Tc limits how much oxygen can have entered the Nb.

### F-08: O dissolved, no separate oxide

**Claim (verbatim).** "oxygen remains dissolved within the Nb matrix rather than forming a separate oxide phase." (Fig. 6 caption, p. 22)

Table S4 gives Nb2+, Nb4+ and Nb5+ fractions of 0.086, 0.162 and 0.253 at 2000 eV, which the paper itself assigns to NbO, NbO2 and Nb2O5; a 210 eV oxide peak is visible directly. Dissolved-oxygen Nbδ+ is 0.000(5) at 2000 eV and 0.081(13) at 5500 eV. With the Tc estimate of F-07, the statement is contrary to the paper’s data. The oxides could have regrown in air, which the caption does not say and F-02 would then count against passivation.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table S4; Fig. 3d,e; Fig. 1d
- **Would settle it:** Same as F-07.
- **Summary:** The treated film has fitted Nb2+, Nb4+ and Nb5+ oxide components, and Tc excludes much dissolved O.

### F-09: Pt treatment causes the oxide removal

**Claim (verbatim).** "this work establishes post-oxidation interfacial reconstruction as a materials strategy for converting native oxide-covered Nb into a chemically robust alloyed surface" (Conclusions, p. 12)

**Internal evidence.** The only comparison is an unannealed bare film against a Pt-coated film annealed at 750 °C for 2 h, which changes two things at once. **Literature.** Nb2O5 is fully reduced by vacuum baking at 400 °C [C-001], and annealing at 650 °C under an Al2O3 cap removes Nb2O5, leaving 1.5-2 nm of suboxide [C-002]. Re-exposure to air regrows oxide on an uncapped film, so the control must be measured after the same exposure. **Alternatives.** The loss of the 2.6 nm oxide layer may be the anneal; Pt may add only alloying. **Reply from the paper.** DFT finds O dispersion unfavourable without Pt (Fig. 4d), and the Introduction says annealed oxide regrows in air. Static models do not replace a measured control, and regrowth after the Pt treatment was not measured. "Chemically robust" is not tested (F-03). **Strongest reading:** Pt deposition plus annealing produces a Pt–Nb alloyed surface.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** F-02, F-03
- **Basis:** paper: Conclusions; Methods pp. 12-13; C-001; C-002
- **Would settle it:** Anneal an oxidized film without Pt under the same conditions, then expose and measure both.
- **Summary:** No Pt-free annealed control, and robustness is untested; heating alone is known to reduce Nb2O5.

### F-10: Coherence

**Claim (verbatim).** "chemically transforming this layer into an inert metallic region may offer a promising strategy for improving coherence times." (Results, p. 11)

The paper says device-level loss measurements are future work. A metallic surface layer brings its own loss channel, which ref. 22 had to characterize for Au caps [C-006]. **Strongest reading:** a hypothesis to test.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Conclusions, p. 12; C-006
- **Would settle it:** Resonator loss with and without the treatment.
- **Summary:** A stated prospect; no microwave data, and normal-metal or proximity loss is not discussed.

### F-11: Thermal time evolution

**Claim (verbatim).** "As the interfacial evolution approached a near-steady state after approximately 1 h, a duration of 2.0 h was adopted" (Results, p. 5)

Nothing in the figures or appendices shows the series.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5
- **Would settle it:** Show the series.
- **Summary:** No data for the 0.5-2 h series are shown.

### F-12: DFT gives mechanism and driving force

**Claim (verbatim).** "Structural and chemical characterization, together with density functional theory calculations, establishes the atomic-scale evolution of the interface and the thermodynamic driving force for the Pt–Nb alloy formation and the inward oxygen diffusion" (Conclusions, p. 12)

**Internal evidence.** Static relaxations show Pt lowers the cost of moving O inward (D-04) and that Pt–Nb mixing is exothermic (Fig. 4f,g). They give a driving force for alloying, but for inward O motion only that it is cost-neutral, which is no driving force. They have no kinetics or temperature, do not compare alloy formation against competing oxide states, and random starting structures are not an evolution. The experiment does not locate the oxygen (F-07). **Strongest reading:** the calculations show a thermodynamically allowed route for these models.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; SI D; Fig. 1d
- **Would settle it:** Ab initio or nudged-elastic-band pathways, and an experimental O budget.
- **Summary:** DFT gives plausible energetics; the atomic-scale evolution is not established experimentally.

## Group F summary

- Verdicts: 0 Supported, 7 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
