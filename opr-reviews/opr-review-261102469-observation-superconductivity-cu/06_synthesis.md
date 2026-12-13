# Review of "Observation of Superconductivity in a Cu-Rich High-Entropy Alloy"

| | |
|---|---|
| Paper | arXiv:2611.02469, version v1 (2 Nov 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da) |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a Cu-rich Cu–Zn–Sn–Ag–Au alloy that is fcc by synchrotron XRD, metallic down to the lowest measured temperature, and shows a diamagnetic transition near 6.3–6.9 K at 0.01 T. It concludes that the alloy is an intrinsic, type-II, non-percolative superconductor and the first such Cu-rich multielement alloy. The fcc structure, the metallic resistivity with no zero-resistance state, and the existence of a small diamagnetic transition stand. The headline does not, for one main reason: by the paper's own numbers the diamagnetic signal is at most about 0.1% of full superconducting shielding (D-08). The paper calls this signal "strong" and treats it as confirming intrinsic superconductivity (E-02). A signal of that size can come from any superconducting inclusion or contaminant, and the paper reports no test that would tie it to the alloy. The alloy is also not a high-entropy alloy by the definition the paper cites (A-03), and several supporting interpretations (type II, strong pinning, the hysteresis loop) are contradicted or unsupported by the paper's own figures.

**In plain language.** The author melted copper with some zinc, tin, silver and gold and found that a magnetic measurement shows a superconducting-like signal below about 7 K. The signal is tiny, roughly a thousandth of what a fully superconducting sample would give, and the electrical resistance never drops. That pattern fits a speck of some other superconducting material in or on the sample as well as it fits the alloy itself, and the paper does not test which. So the paper shows that something in the sample superconducts, not that this copper alloy does.

## 2. What the paper establishes

- **Structure.** The dominant phase is fcc with a ≈ 3.70 Å, shown by a synchrotron powder pattern with its Rietveld fit and difference curve (B-01). Using synchrotron data on a capillary powder is an appropriate choice.
- **Composition, qualitatively.** The alloy is Cu-rich and contains Zn, Sn, Ag and Au (A-04); Cu and Zn are not grossly segregated at the micrometre scale (narrower reading of B-04).
- **Transport.** Four-probe resistivity is metallic and monotonic from 300 K to the lowest plotted point near 4 K, with residual-resistivity ratio ≈2.5 and no zero-resistance state (C-01, C-02). Any superconducting regions are therefore isolated (C-04).
- **A small superconducting fraction.** ZFC and FC magnetization at 0.01 and 0.03 T both drop below ≈6–7 K and the drop moves down with field (D-01, narrower reading of D-03). Some minority component of the specimen superconducts, and the paper's reading that the superconducting regions are local and do not percolate (E-01, as hedged in the abstract) is correct.
- The paper reports ZFC and FC data at several fields and a full M(H) loop, which is the right set of measurements to start from; the figures are clean enough for the quantitative checks made in this review.

## 3. Main problems

### 3.1 Critical

**Intrinsic superconductivity is not shown (E-02; headline consequences F-01, F-02).**
- *What is wrong.* The only evidence offered for "intrinsic" is the "strong negative MZFC signal" (p. 9). Converting the paper's own values to a shielding fraction gives ≈0.06% (Fig. 3: drop of ≈5.2×10⁻⁴ emu/g at 0.01 T) to ≈0.1% (Fig. 4: ≈9.5×10⁻⁴ emu/g) of the ≈0.9 emu/g full-shielding value. Because a demagnetizing factor only enlarges the measured response [C-004], about 0.1% is an upper bound for any sample shape (D-08). XRD cannot see a phase at this level, the only pattern has an unexplained asterisked feature (B-02), and the EDX maps cannot exclude small inclusions (B-04). There is no second sample, control alloy, empty-holder background, specific heat or measurement below 5 K (Topic 7).
- *Why it matters.* The field dependence is of the kind an ordinary low-field superconductor gives: it lies close to the critical-field curve of elemental Pb (Tc0 = 7.186 K, Hc0 = 803.7 G [C-002]), which predicts ≈6.7 K at 0.01 T, ≈5.7 K at 0.03 T and no transition above 5 K at 0.05 or 0.10 T, against observed ≈6.3–6.9 K, ≈5.9 K and none above 5 K (D-03). Pb is not in the recipe and this review does not claim it is present. The point is that nothing in the data singles out the alloy. Reported fcc high-entropy superconductors have Tc ≤ 1.6 K [C-005], so a 6.8 K intrinsic transition would be exceptional and would need correspondingly strong evidence.
- *What would resolve it.* Independent samples showing the same transition with a stated shielding fraction to 1.8 K; a phase-resolved search for the superconducting component (BSE imaging, EDX point analysis, measurements on separated fragments); specific heat through 7 K.

**F-01 (first observation of intrinsic superconductivity in a highly Cu-rich multielement alloy) and F-02 (a new class of Cu-based superconductors)** fall with E-02. F-01 also has no literature comparison behind it.

**The alloy is not a high-entropy alloy (A-03, title).**
- *What is wrong.* The nominal composition corresponds to Cu 74.8, Zn 18.2, Ag 4.4, Sn 2.0, Au 0.6 at%, with ideal mixing entropy 0.77R. The review the paper itself cites [2] defines HEAs as 5–35 at% of each of five or more elements, or ideal mixing entropy of 1.60R or more [C-001]; the alloy meets neither (by the entropy scheme it is a medium-entropy alloy near the lower bound).
- *Why it matters.* The label is in the title, so the title as written does not stand. The superconductivity findings above do not depend on it.
- *What would resolve it.* A measured composition in at% and a title that describes the alloy as Cu-rich multielement (or medium-entropy, if the measured composition supports it).


### 3.2 Major

- **"Strong diamagnetism" (D-08).** Contradicted by the ≤0.1% shielding computed above; this is the step on which E-02 rests.
- **The transition (D-01) and Tc (D-02).** A transition is seen, but only in a ≤0.1% fraction and only down to 5 K. The quoted Tc = 6.81 K is marked at the FC onset, not at the stated maximum-slope criterion, and the 0.01 T curves of Fig. 3 and Fig. 4 differ in onset (≈6.9 vs ≈6.3 K) and normal-state level without explanation.
- **Single phase (B-02) and homogeneity (B-04).** An unassigned asterisked XRD feature and noisy, unquantified EDX maps with truncated labels; neither technique can exclude a ≤0.1% minority phase.
- **Type-II with strong pinning (E-05; D-04 to D-06).** Field suppression of Tc is not specific to type II (pure Pb is type I [C-003] and its Tc is suppressed by field [C-002]). The ZFC/FC splitting at 0.05 and 0.10 T persists to 50 K with no transition visible above 5 K, so it is a normal-state effect, and at 0.01 T the FC expulsion is ≈90% of the ZFC shielding, which points to weak pinning (D-05, Contradicted). The ±7 T loop is dominated by a positive moment that the Fig. 5 caption itself calls "characteristic of magnetic ordering"; the superconducting response ends near 0.03 T (D-06, Contradicted).
- **Mechanism (E-04).** Alloying-induced local superconductivity "by altering the local electronic structure" has no electronic-structure or composition-series evidence behind it.

## 4. Minor and cosmetic points

- Nominal composition sums to 114 wt% (A-01, Contradicted).
- The caption wavelength 0.4957 Å is inconsistent with the plotted peak positions and a = 3.6955 Å; the plot corresponds to λ ≈ 0.70 Å (B-06, Contradicted).
- "Close to pure Cu, suggesting substitution" is not shown: no occupancies or fcc-phase composition (B-03).
- Nanoscale variations near grain boundaries are asserted, not shown, and are beyond SEM-EDX resolution (B-05, E-03).
- Resistivity stated to 2 K, plotted to ≈4 K (C-03).
- The "systematic" field trend rests on two fields; no transition is seen above 5 K at 0.05 and 0.10 T (D-03).
- Hc1 ≈ 0.018 T is an uncorrected first-penetration field on a curve containing an unsubtracted paramagnetic background (D-07).
- "Equiatomic" Ta–Nb–Hf–Zr–Ti: the cited discovery paper's alloy is Ta34Nb33Hf8Zr14Ti11 [C-006] (F-04, Contradicted).
- The survey claim about early transition metals overlooks the many late-transition-metal-containing HEA superconductors in the paper's own reference list (F-03).
- Captions of Figs. 3–6 are missing field, temperature or symbol values; Fig. 2 map labels are truncated; reference [35] is cited but absent; references [24]–[26] are listed but not cited; isolated stray points appear in Fig. 5.
- No uncertainties are given on any quantity; no data availability statement.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- [2] Sun and Cava (full text, arXiv version) supports the HEA definition it is cited for; applied to this alloy it excludes the HEA label (`04_references/ref_2.md`).
- [1] Koželj et al. (abstract) supports superconductivity in a Ta–Nb–Hf–Zr–Ti HEA but in a non-equiatomic composition (`04_references/ref_1.md`).
- [11] Strong and Cava (full text) supports the background statement; it also shows fcc HEA superconductors reach only 1.6 K (`04_references/ref_11.md`).
- All 17 references checked by identifier have matching records and no notices. [4] Yeh et al. and [5] Miracle and Senkov were not read (publisher pages not reachable or closed); [2] gives the same definitions.
- Outside sources added by this review: Suresh and Tallon on Pb critical fields [C-002], Aegerter et al. on type-I Pb [C-003], Prozorov and Kogan on demagnetizing factors [C-004].

## 7. Methods

- Sample preparation (Topic 1): route reasonable; composition not reconstructible, not measured, single implied specimen.
- XRD (Topic 2): appropriate synchrotron measurement with fit shown; wavelength inconsistency, unassigned feature, no refinement statistics.
- SEM-EDX (Topic 3): qualitative only; cannot support minor-element homogeneity or nanoscale claims.
- Magnetometry (Topic 4): right set of measurements; no mass, shape, background subtraction or shielding fraction; stops at 5 K; unexplained differences between nominally identical runs. This is the central gap.
- Transport (Topic 5): clean four-probe data, adequate for metallic behaviour and absence of zero resistance.
- Consistency (Topic 6): several incomplete captions and one caption contradicting the text.
- Controls (Topic 7): none; no test of the minority-phase alternative.
- Availability (Topic 8): no data statement, no uncertainties.

## 8. What would settle the open questions

1. **(Resolves the Critical findings.)** Sample mass and dimensions, and the ZFC shielding fraction with demagnetizing correction, measured to 1.8 K on at least two independently melted samples.
2. **(Resolves the Critical findings.)** A phase-resolved search for the superconducting component: BSE imaging and quantified EDX point analyses at high magnification, and magnetization of separated or etched fragments, showing whether the superconducting fraction belongs to the fcc matrix or to a minority phase.
3. Specific heat through 4–8 K.
4. Background-subtracted M(H) (5 K minus 10 K) and demagnetization-corrected virgin curves at several temperatures, to decide type and critical fields.
5. **(Resolves the A-03 Critical finding.)** Measured composition in at% and a corrected title.
6. The calibrated XRD wavelength, raw data, refinement statistics and the identity of the asterisked reflection.
7. ρ(T) from 2 to 10 K on an expanded scale.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: the alloy is a "High-Entropy Alloy" (title) | contradicted |
| A-04: Cu-rich alloy containing Zn, Sn, Ag, Au | established |
| B-01: fcc Fm-3m, a = 3.6955 Å | established |
| B-02: single phase, no detectable secondary phases | established in part |
| B-04: homogeneous distribution of all elements | established in part |
| C-02: resistivity metallic, no zero resistance | established |
| D-01: magnetic measurements show a superconducting transition | established in part |
| D-02: Tc = 6.81 K | established in part |
| E-01: superconducting state may be limited to local regions | established |
| E-02: strong ZFC signal confirms intrinsic superconductivity | not established |
| F-01: first observation of intrinsic superconductivity in a highly Cu-rich multielement alloy | not established |
| F-02: may represent a new class of Cu-based superconducting materials | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Nominal wt% composition | 1 | Contradicted | Minor | High |
| A-02 | Vacuum melt and water quench | 1 | Supported | none | High |
| A-03 | "High-Entropy Alloy" (title) | 1 | Contradicted | Critical | High |
| A-04 | Cu-rich alloy containing Zn, Sn, Ag, Au | 1 | Supported | none | Medium |
| B-01 | fcc Fm-3m, a = 3.6955 Å | 1 | Supported | none | High |
| B-02 | Single phase, no secondary phases | 2 | Partially Supported | Major | High |
| B-03 | Lattice close to Cu, substitution | 1 | Partially Supported | Minor | Medium |
| B-04 | Homogeneous element distribution | 1 | Partially Supported | Major | Medium |
| B-05 | Nanoscale variations near grain boundaries | 2 | Unsupported | Minor | Medium |
| B-06 | Wavelength 0.4957 Å | 1 | Contradicted | Minor | High |
| C-01 | Metallic, monotonic ρ(T) | 1 | Supported | none | High |
| C-02 | No zero resistance (abstract) | 1 | Supported | none | High |
| C-03 | No drop down to 2 K | 1 | Partially Supported | Minor | High |
| C-04 | SC regions, if present, isolated | 1 | Supported | none | High |
| D-01 | Superconducting transition in magnetization | 3 | Partially Supported | Major | High |
| D-02 | Tc = 6.81 K | 2 | Partially Supported | Major | High |
| D-03 | Tc and signal decrease systematically with field | 1 | Partially Supported | Minor | High |
| D-04 | Type-II from field suppression | 2 | Unsupported | Minor | High |
| D-05 | ZFC/FC bifurcation indicates pinning | 1 | Contradicted | Minor | High |
| D-06 | M(H) loop: type II with strong pinning | 2 | Contradicted | Minor | High |
| D-07 | Hc1 ≈ 0.018 T at 5 K | 2 | Partially Supported | Minor | Medium |
| D-08 | "strong diamagnetism" | 2 | Contradicted | Major | High |
| E-01 | SC may be limited to local regions | 2 | Supported | none | High |
| E-02 | Intrinsic superconductivity confirmed | 3 | Unsupported | Critical | High |
| E-03 | Origin in nanoscale fluctuations/strain | 2 | Unsupported | Minor | High |
| E-04 | Alloying induces local SC via electronic structure | 3 | Unsupported | Major | High |
| E-05 | Hc1 and hysteresis confirm type II, strong pinning | 2 | Unsupported | Major | High |
| F-01 | First intrinsic SC in highly Cu-rich multielement alloy | 3 | Unsupported | Critical | High |
| F-02 | New class of Cu-based SC materials | 3 | Unsupported | Critical | Medium |
| F-03 | Most HEA SCs early-TM based; little on Cu-rich | 1 | Partially Supported | Minor | Medium |
| F-04 | "Equiatomic" Ta–Nb–Hf–Zr–Ti [1-3] | 1 | Contradicted | Minor | High |

Totals: 7 Supported, 9 Partially Supported, 8 Unsupported, 7 Contradicted, 0 Cannot Evaluate (31 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Sun & Cava, Phys. Rev. Materials 3, 090301 (2019); arXiv:1907.06195 | full_text | confirmed |
| C-002 | Suresh & Tallon, Thermodynamic properties of Pb determined from pressure-dependent critical-field measurements, arXiv:0704.2077 | full_text | confirmed |
| C-003 | Aegerter et al., Transition from type-I to type-II superconducting behaviour with temperature observed by µSR and SANS, arXiv:cond-mat/0305595 | full_text | confirmed |
| C-004 | Prozorov & Kogan, Phys. Rev. Applied 10, 014030 (2018); arXiv:1712.06037 | full_text | confirmed |
| C-005 | Strong & Cava, arXiv:2301.09678 (2023) | full_text | confirmed |
| C-006 | Koželj et al., Phys. Rev. Lett. 113, 107001 (2014) | abstract | confirmed |

## Appendix C: Limits of this review

- No supplementary material exists; none was needed for any verdict.
- No raw data: all values were read from figures rendered at 150–300 dpi (about ±0.2 K, ±0.3×10⁻⁴ emu/g). The shielding-fraction bound assumes a density of 8.5–9.0 g/cm³, since the paper gives no mass, volume or density; a density anywhere between 7 and 10 g/cm³ would not change the conclusion.
- References [4] Yeh et al. and [5] Miracle & Senkov could not be read (publisher not reachable or closed access); [3] Ye et al. likewise. [1] was read as abstract only.
- The priority claim (F-01) was not tested against a full literature survey of superconductivity in Cu-based alloys; the verdict rests on E-02.
- The comparison with elemental Pb identifies a quantitatively consistent ordinary alternative; it is not evidence that Pb is present.
- The run was carried out in a single agent; no sub-agent tool was available.
