# Review of "Effect of Rapid Thermal Annealing on the Superconductivity of ALD-Grown TiN thin films"

| | |
|---|---|
| Paper | arXiv:2611.00424, v1 (30 Oct 2026) |
| Notices on the paper | none found (arXiv landing page checked 2026-12-13) |
| Review | standard; 2026-12-13 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper anneals 60 nm plasma-enhanced ALD TiN films on Si for 30 s in N2 at 400–900 °C and reports higher Tc (≈2.4 → 3.0 K), a halved transition width, lower sheet resistance, higher RRR, sharper XRD peaks, a lattice parameter closer to bulk TiN, and about half the XPS-measured oxygen. These observed trends are well supported by the figures (B-01, B-02, B-04, B-06, C-02, D-02), and the paper's own Conclusion, that the measurements establish a correlation whose individual contributions cannot be isolated, holds (E-09). What does not hold as written goes beyond that correlation: the abstract's causal "these structural and chemical changes result in" (E-01), the two-stage mechanism built on single-sample Tc steps (E-02, E-03, E-07), the abstract's "stronger (111) preferred orientation", which the body itself says is unconfirmed (C-10), "improved magnetic-field tolerance", where the extrapolated upper critical field is about unchanged (B-08), and the fabrication-compatibility framing, given that most of the gain needs 800–900 °C (F-02). Several numbers in the text disagree with the paper's own figures (B-03, B-05, B-07, C-03), and an unindexed XRD peak contradicts "all peaks indexed" (C-01). The single most important reason for the limits: one sample per condition, no uncertainties and no control that varies oxygen or structure separately.

**In plain language.** Heating thin titanium-nitride films briefly in nitrogen makes them better superconductors: they become superconducting at a temperature about a quarter higher and switch more sharply. At the same time their crystals become more orderly and they contain less oxygen. The paper shows these things happen together, but not which one causes the improvement, and the clearest gains need temperatures too high for the last stages of chip manufacturing.

## 2. What the paper establishes

- **The superconducting improvement in this series (B-01, B-02, B-04, F-01).** Raw four-point R(T) curves (Fig. 1(a)) fall to zero and shift monotonically to higher temperature; Tc rises from ≈2.38 to ≈2.94 K (≈24%, fairly rounded to "25%, 2.4 to 3.0 K") and ΔT from ≈35 to ≈17 mK. The six-step monotonic trend gives internal replication even without repeat samples.
- **Normal-state transport (B-06, B-12).** Rs falls and RRR rises monotonically, consistent with reduced elastic scattering; RRR ≈ 1.2 shows the films stay scattering-limited.
- **XRD trends (C-02, C-04, C-05, C-09).** All three apparent lattice parameters fall toward 4.240 Å, the value for TiN1.00 in [25] [C-003]; the as-deposited expansion of ≈0.9% is correct arithmetic; the spread between reflections narrows; 111 narrows most and gains relative intensity. The paper correctly calls the lattice parameters "apparent", the Williamson–Hall analysis "qualitative", and notes that each GI reflection samples a different grain population.
- **XPS trends (D-01, D-02, D-05, D-06).** The measured O/Ti falls from 0.31 to 0.15 (≈52%), most at 800–900 °C, with carbon constant at ≈6 at.%. The paper correctly warns that absolute oxygen is overestimated by re-adsorption and treats the Ti 2p envelope qualitatively.
- **Consistency statements (B-11, E-05, E-06, E-08, E-09).** The data are consistent with reduced disorder and improved uniformity; the largest Tc step and the largest O drop coincide at 800–900 °C; oxygen lowers Tc in epitaxial TiN [C-001].
- **Context citations (F-04, F-05)** match the cited abstracts [C-007, C-008].
- **Method choices done well:** raw data are shown for all three techniques; three independent techniques were applied to the same series; the Conclusion's wording ("correlation", "plausible contributors", "cannot be isolated") matches the evidence.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**Causation stated in the abstract (E-01, F-03).** The abstract says the structural and chemical changes "result in" the Tc increase and narrowing; the Conclusion says only that a correlation is established and that contributions "cannot be isolated because composition, lattice spacing, crystallographic ordering, and texture evolve concurrently" (§4). No control varies oxygen at fixed structure or vice versa, and ordinary alternatives are not tested: relaxation of growth stress from the RF-biased plasma (which also fits the lattice-parameter trend, and to which TiN Tc is sensitive [C-008]), grain growth, N-vacancy changes invisible to sputtered XPS, and surface/interface changes. Resolve with anneals at controlled O2 partial pressure, capped vs uncapped anneals, and stress measurement (sin²ψ).

**Two-stage mechanism (E-02, E-03, E-07).** The "first pronounced increase" (400 → 500 °C) is +0.12 K against +0.05–0.07 K for neighbouring steps, from single samples with no uncertainty (Fig. 1(b)). Rs and ΔT barely change in that window, while O/Ti also falls there, so the attribution "primarily to a reduction in crystallographic disorder" is not shown; the structural evolution also continues to 900 °C (Fig. 2(b,c)), so a distinct structural first stage is not established. Only the coincidence of the largest Tc step with the largest O/Ti drop at 800–900 °C is shown (E-05). Resolve with three or more samples per temperature in 400–550 °C and TEM of defects.

**"Stronger (111) preferred orientation" (C-10).** The abstract states it as revealed by GI-XRD; the body says "Confirming a (111) preferred orientation would require additional symmetric θ–2θ scans or pole-figure measurements" and the Conclusion says it "suggests texture evolution". In GI geometry the 111 signal comes from grains tilted by ≈17°, and the intensity change is mostly between as-deposited and 400 °C. Resolve with pole figures.

**"Improved magnetic-field tolerance" (B-08).** Fig. 1(d) shows higher Tc at every field up to 0.6 T, but the slope |dBc2/dT| falls from ≈0.83 to ≈0.65 T/K, so a dirty-limit extrapolation gives Bc2(0) ≈ 1.37 T (as-deposited) vs ≈1.32 T (900 °C): essentially unchanged (reviewer calculation; the WHH source [C-010] was reached only as an abstract). No criterion or Bc2 value is given. Resolve with Bc2(T) to low temperature in the ADR.

**Shift toward a Ti–N-dominated environment (D-04).** Lower measured oxygen is shown, but N/Ti is constant at ≈0.82 (Fig. 3(e)) and the Ti 2p was not fitted, so the "slightly increased Ti–N and N 1s contributions" are unnormalised raw-intensity differences. Resolve with component fits and quantified TiN/TiOxNy fractions.

**Practical, fabrication-compatible route (F-02).** RTA is a standard tool, but at 400 °C (near back-end limits) Tc rises only ≈0.06 K; most of the gain needs 800–900 °C. No device metric (resonator Q, loss, measured kinetic inductance) is reported, and the stability of the reduced oxygen after later processing is untested. Resolve with resonator measurements on annealed films and a stated thermal-budget window.

## 4. Minor and cosmetic points

- B-03: "begins to saturate" at 3.0 K is contradicted by Fig. 1(b), where 800 → 900 °C is the largest step.
- B-05: ΔT "35 to 15 mK" (§3.1) vs "35 to 17 mK" (§4); Fig. 1(b) shows ≈17 mK.
- B-07: Rs at 900 °C is ≈7.45 Ω/□ in Fig. 1(c) (and consistent with Fig. 1(a)), not 7.1 Ω/□; the reduction is ≈29%, not ≈32%. The 7.1 Ω/□ height coincides with the as-deposited RRR marker.
- C-03: the 900 °C lattice parameters in the text (4.231, 4.239, 4.239 Å) do not match Fig. 2(b) (≈4.238, 4.242, 4.243 Å).
- C-01: an unindexed narrow peak at 2θ ≈ 39.5–40° in the 400 °C (and weakly 500 °C) GI-XRD pattern contradicts "All diffraction peaks are indexed to rocksalt TiN"; no detection limit is given.
- B-09: the abstract's "estimated sheet kinetic inductance" appears nowhere in the main text; a dirty-limit BCS estimate from the paper's values (reviewer, formula recalled, source [C-009] abstract only) gives ≈6.1 → ≈3.5 pH/□, so the direction is plausible.
- A-02: improved reproducibility from the conditioning step is asserted without data.
- C-06, C-07, C-08, C-11: broadening attributions are not separated; the Williamson–Hall plot is in missing Fig. S5; stacking faults are one candidate among orientation-dependent size effects; the narrowing of the transition does not coincide with the 500 °C XRD change.
- D-03, D-07: re-adsorption may depend on microstructure; oxygen removal during annealing vs less post-anneal oxidation is not decided (the paper says so).
- C 1s near 282 eV (carbide) is not discussed; N/Ti ≈ 0.82 implies N deficiency or preferential sputtering, not discussed.
- Cosmetic: "the reported the reported" (§3.2); "naroows"; "We attribute that the first…"; Fig. 3(e) axis "(%)" for ratios; reference [9] listed but never cited; [26] (a Nb-ternary paper) cited for the TiN lattice parameter; [35] lacks its article number; author "A. Jakyp" on the title page vs "A. Zhakyp" in the CRediT statement.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- [10] Peng et al. [C-001], abstract: supports in part (oxygen doping lowers Tc, 4.6 → 3.4 K, in epitaxial sputtered TiN on MgO).
- [22] Baeva et al. [C-002], full text: supports in part (width reflects spatial Tc inhomogeneity, but in epitaxial films and attributed mainly to surface magnetic disorder).
- [25] Shin et al. [C-003], abstract: supports (a0 = 4.240 Å for TiN1.00).
- [26] Yen et al. [C-004], abstract: could not access the relevant content; the abstract does not mention lattice parameters.
- [33] Lu and Lo [C-005]: metadata only; could not access.
- [35] Kruhlov et al. [C-006], abstract: could not access the relevant content; the abstract does not mention Coulomb repulsion and reports a dome-shaped Tc vs disorder.
- All 35 references match their Crossref records; none carries a notice.

## 7. Methods

- Replication and uncertainty: one sample per condition, no error bars; overall trends hold, step-size arguments do not (Topic 1).
- Transport: raw R(T) shown and zero resistance reached; geometry, sweep direction and field criterion not stated (Topic 2).
- Internal consistency: four text values disagree with the figures (Topic 3).
- GI-XRD: appropriately hedged in the body; uncalibrated, uncorrected for instrumental width, stress not separated, one unindexed peak (Topic 4).
- XPS: identical conditions and appropriate caution on absolute O; quantification and exposure history not stated (Topic 5).
- Controls for mechanism: none that vary one factor (Topic 6).
- Availability: data on request; SI (Figs. S2, S4, S5) not posted (Topic 7).

## 8. What would settle the open questions

1. Anneals that separate oxygen from structure (900 °C in N2 with controlled O2 partial pressure, or capped vs uncapped), measured by R(T), XRD and XPS (E-01, E-03, E-07, F-03).
2. Three or more samples per temperature, especially 400–550 °C, with uncertainties on Tc, ΔT, Rs and O/Ti (E-02, E-03, C-11).
3. Pole figures or symmetric θ–2θ scans, and a sin²ψ stress measurement (C-10, C-04, E-01).
4. Bc2(T) to low temperature with a stated criterion (B-08).
5. Resonator Qi and measured kinetic inductance on annealed films (F-02, B-09).
6. Fitted Ti 2p/N 1s components and a bulk oxygen measurement (SIMS/ERDA) (D-04, D-07).
7. A table of all extracted values, the indexed 39.5–40° peak, and the SI (Figs. S2, S4, S5) (B-03, B-05, B-07, C-01, C-03, A-03, B-10, C-07).

No Critical finding was made, so no minimal set is needed for one.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Tc rises monotonically, transition narrows | established |
| B-02: Tc +25%, 2.4 → 3.0 K | established |
| B-04: significant narrowing of the transition width | established |
| B-06: lower sheet resistance, higher RRR | established |
| B-08: improved magnetic-field tolerance | established in part |
| C-02: reduced peak broadening, smaller lattice parameter | established |
| D-02: measured O/Ti down ≈50% | established |
| D-04: shift toward Ti–N-dominated environment | established in part |
| E-01: the changes "result in" the Tc increase and narrowing | established in part |
| E-08: consistent with reduced disorder and improved uniformity | established |
| E-09: correlation established | established |
| F-01: RTA is an effective post-deposition treatment | established |
| F-02: low thermal budget, fabrication-compatible, practical route | established in part |

The kinetic-inductance statement (B-09, not established) and the two-stage mechanism (E-02 and E-03 not established, E-07 established in part) are discussed above but are not headline claims: no conclusion in the title, abstract or Conclusion depends on them (see `07_verification.md`, correction 2).

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 60 nm thickness, 0.59 Å/cycle | 1 | Supported | none | Medium |
| A-02 | Conditioning improves reproducibility | 1 | Unsupported | Minor | High |
| A-03 | Depth profile steady, no peak shifts | 1 | Cannot Evaluate | Minor | High |
| B-01 | Tc rises monotonically, narrows | 1 | Supported | none | High |
| B-02 | Tc +25%, 2.4 → 3.0 K | 2 | Supported | none | Medium |
| B-03 | Tc begins to saturate | 1 | Contradicted | Minor | High |
| B-04 | Significant narrowing of width | 2 | Supported | none | Medium |
| B-05 | ΔT 35 → 15 mK | 1 | Contradicted | Minor | High |
| B-06 | Rs down, RRR up | 1 | Supported | none | High |
| B-07 | Rs 10.5 → 7.1 Ω/□ (32%), RRR 1.140 → 1.215 | 1 | Contradicted | Minor | High |
| B-08 | Improved field tolerance | 1 | Partially Supported | Major | Medium |
| B-09 | Reduced estimated kinetic inductance | 1 | Unsupported | Minor | Medium |
| B-10 | 20 nm film: two-step → single | 2 | Cannot Evaluate | Minor | High |
| B-11 | Consistent with reduced spatial disorder | 1 | Supported | none | Medium |
| B-12 | Consistent with reduced scattering | 1 | Supported | none | High |
| C-01 | All peaks rocksalt TiN, no secondary phases | 1 | Contradicted | Minor | Medium |
| C-02 | Less broadening, smaller lattice parameter | 1 | Supported | none | Medium |
| C-03 | Lattice parameter values | 1 | Contradicted | Minor | Medium |
| C-04 | 4.240 Å reference, 0.9% expansion | 1 | Supported | none | Medium |
| C-05 | Spread between reflections narrows | 1 | Supported | none | High |
| C-06 | Narrowing from growth, strain, defects | 1 | Partially Supported | Minor | Medium |
| C-07 | Excess (200) broadening disappears ≥500 °C | 2 | Partially Supported | Minor | Medium |
| C-08 | Stiffness argument → stacking faults | 2 | Partially Supported | Minor | Low |
| C-09 | (111) narrows most, gains intensity | 1 | Supported | none | Medium |
| C-10 | Stronger (111) preferred orientation | 2 | Unsupported | Major | High |
| C-11 | Structural change coincides with Tc and width | 2 | Partially Supported | Minor | Medium |
| D-01 | Carbon ≈6 at.%, unchanged | 1 | Supported | none | Medium |
| D-02 | Measured O/Ti down ≈50% | 2 | Supported | none | Medium |
| D-03 | Relative O trend meaningful | 1 | Partially Supported | Minor | Medium |
| D-04 | Shift toward Ti–N-dominated environment | 2 | Partially Supported | Major | Medium |
| D-05 | O/Ti drops sharply 800–900 °C | 1 | Supported | none | Medium |
| D-06 | O decrease accompanied by RRR increase | 1 | Supported | none | High |
| D-07 | Annealing removes interstitial oxygen | 2 | Unsupported | Minor | Medium |
| E-01 | Changes "result in" Tc rise and narrowing | 2 | Partially Supported | Major | High |
| E-02 | Two Tc steps → different mechanisms | 2 | Unsupported | Major | Medium |
| E-03 | First step from crystallographic disorder | 2 | Unsupported | Major | Medium |
| E-04 | Mean free path weakens Coulomb repulsion [35] | 2 | Cannot Evaluate | Minor | Low |
| E-05 | Second step coincides with chemical change | 1 | Supported | none | Medium |
| E-06 | Oxygen lowers Tc [10] | 1 | Supported | none | Medium |
| E-07 | Two-stage response | 2 | Partially Supported | Major | Medium |
| E-08 | Consistent with reduced disorder, uniformity | 1 | Supported | none | Medium |
| E-09 | Correlation established | 1 | Supported | none | Medium |
| F-01 | RTA effective post-deposition treatment | 2 | Supported | none | Medium |
| F-02 | Low thermal budget, fab-compatible, practical | 2 | Partially Supported | Major | Medium |
| F-03 | Addresses oxygen disorder, unlike strain engineering | 2 | Partially Supported | Minor | Medium |
| F-04 | Xue et al.: oxygen, Tc 2.53 K | 1 | Supported | none | Medium |
| F-05 | Zhang et al.: strain, record 5.7 K | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Peng et al., AIP Adv. 10, 055113 (2020) | abstract | confirmed |
| C-002 | Baeva et al., Supercond. Sci. Technol. 37, 105017 (2024) | full_text | confirmed |
| C-003 | Shin et al., J. Appl. Phys. 95, 356 (2004) | abstract | confirmed |
| C-004 | Yen et al., J. Appl. Phys. 38, 2268 (1967) | abstract | unverified |
| C-005 | Lu and Lo, J. Eur. Ceram. Soc. 22, 1367 (2002) | metadata | unverified |
| C-006 | Kruhlov et al., APL Mater. 14, 101102 (2026) | abstract | confirmed |
| C-007 | Xue et al., Appl. Phys. Lett. 129, 032604 (2026) | abstract | confirmed |
| C-008 | Zhang et al., Phys. Rev. B 112, 045403 (2025) | abstract | confirmed |
| C-009 | Annunziata et al., Nanotechnology 21, 445202 (2010) | abstract | unverified |
| C-010 | Werthamer, Helfand, Hohenberg, Phys. Rev. 147, 295 (1966) | abstract | unverified |

## Appendix C: Limits of this review

- Supplementary Information (Figs. S2, S4, S5) is referred to but not supplied; arXiv lists no ancillary files. A-03 and B-10 are Cannot Evaluate; C-07 and C-08 are judged only on main-text data.
- Publisher full texts on pubs.aip.org returned a bot-check page and linkinghub.elsevier.com was not reachable, so [10], [25], [26], [35] were read only as abstracts and [33] only as a record. The relations used by the reviewer for kinetic inductance (ħRs/πΔ) and Bc2(0) (≈0.69 Tc|dBc2/dT|) were recalled, and their sources [C-009, C-010] reached only at abstract level; statements that rest on them (B-08, B-09) are marked as reviewer calculations.
- The elastic-anisotropy and stacking-fault broadening facts used in C-08 are recalled and unverified; the verdict there has Low confidence.
- Values were read from figures rendered at 300–600 dpi; reading uncertainty is about ±0.01 K in Tc, ±1 mK in ΔT, ±0.05 Ω/□ in Rs and ±0.001 Å in lattice parameter.
- No raw data were available ("Data will be made available on request").
- The whole review was done by one agent in one context; no sub-agent or fresh-context verifier was available.
