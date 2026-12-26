# Review of "Point-contact spectroscopy of electron-phonon interactions and anisotropy of superconducting energy gaps in 2H-NbSe2"

| | |
|---|---|
| Paper | arXiv:2610.37304v1 |
| Notices on the paper | none found (arXiv listing, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports point-contact spectra of 2H-NbSe2 against copper in two orientations. From one ab-oriented contact it reconstructs an electron-phonon-like function with structure to about 64 meV, assigns the part above the phonon cutoff to two-phonon processes, and fits three gaps in the ab plane; from one c-oriented contact it concludes there are two gaps along c. The raw second derivative shows clear, reproducible-looking structure, and the fitted curves follow the low-bias data. The interpretations go well beyond that. The two-phonon assignment rests on a convolution that does not match the data above 33 meV, the gap counts rest on multi-parameter fits without uncertainties or temperature dependence, and the c-contact signal is about 1.9 times larger than the fit model allows.

**In plain language.** The authors pressed a copper point against a crystal and measured how its resistance changes with voltage. The wiggles they see are real features of those two contacts. What the wiggles mean, especially the claim about pairs of vibrations and the number of superconducting energy gaps, is not yet shown.

## 2. What the paper establishes

- Contacts in both orientations were made and measured (A-01).
- After background subtraction the ab contact shows peaks of similar order from 9 to about 60 meV (B-04), and structure to about 64 meV is visible before processing (B-03, in part).
- Two- and three-term BTK curves nearly coincide in dV/dI (C-02), and three terms follow the second derivative better than two (C-03).
- The c-contact curve can be followed to about 3.5 mV with the printed parameters (D-01), with excess current matching within 2% (D-02).
- The BCS temperature correction is computed correctly (C-07), and the quoted mean free path matches its source (A-02).
- Done well: the raw second derivative is shown with its background, and fit parameters are printed completely enough that the fits could be recomputed here.

## 3. Main problems

### 3.1 Critical

#### I-1: The two-phonon explanation is not demonstrated (B-05, B-06, B-07, B-03)

The theory offered is a convolution of a model phonon density of states, with no matrix element or relative weight. It misses the data: at 49 meV the measured curve is about 0.5 Ω while the convolution is about 12 Ω, and the 59 meV peak (about 23 Ω) sits over narrow spikes of about 2-11 Ω (Fig. 3). The 2012 paper cited as [4] and [20] showed the same comparison and judged that the convolution "coincides perfectly in a form" with the data, but said the high two-phonon intensity was "unclear to us" and noted flat branches of a calculated dispersion as another account of the higher peaks (C-001). The present text repeats neither reservation. Structure does reach about 64 meV, also in a second contact shown in [21] (C-012), but calling it electron-phonon structure beyond the phonon cutoff rests on one model density of states, read here only as an abstract (B-03). The link to the short coherence length depends on this assignment and has no calculation. A second-order calculation and temperature and field dependences of the high-energy peaks would resolve it.

#### I-2: "Only two gaps along c" depends on reassigning a fitted third gap (E-02, D-03)

The c curve is fitted with three terms. The third (3.46 meV) is moved to the ab plane because its Z is near 1, using an angle dependence computed for Ta-Cu (Fig. 1). The earlier analysis of this contact used two terms and put the deviation above 2.5 mV down to charge-density-wave phonons at 3-6 mV (C-002); that explanation is not addressed here. In the authors' favour, the moved value (3.46 meV) nearly equals the temperature-corrected third ab term (3.44 meV); neither has an uncertainty, the ab term is not itself established (C-05) and the c fit amplitude is out of bounds.

### 3.2 Major

#### I-3: Three gaps in the ab plane are not identified (C-05, C-01)

What is shown is narrower: for one 4.2 K contact, three BTK terms follow the second derivative better than two, and the two-term set needs a scale factor of 1.39, above the model bound (Fig. 5, p. 9). That does not make the third term a gap. There are seven free parameters, a normal resistance inferred from the fit, no uncertainties, no second contact and no temperature dependence. The third term, 3.1 meV (2Δ/kTc = 10), is far above the tunneling values read in full (about 1.3 meV and below; C-004, C-005), though those are c-axis measurements and do not directly test ab values. A third gap should close at Tc on several contacts.

#### I-4: The reconstructed function is partly drawn and depends on an uncontrolled background (B-01, B-02, A-05, A-06)

From 0 to 8 mV the curve is drawn by hand. The sum rule makes the integral above 8 meV independent of that shape, as the paper says, but below 8 meV the integral is the drawing, including the rise that tracks the density of states. The background has its own maximum at 11 meV (Fig. 2a), although the introduction asks for a structureless one. The 2012 processing of NbSe2 spectra [4], and a later one by the same first author [21] (C-012), show a peak near 4-5 mV and a minimum near 8 mV that are absent now. Peak positions near 12, 18 and 30 meV do match model features, but "agree perfectly" does not hold.

#### I-5: The lattice-quality criterion is not tested (B-09, B-10)

No contacts with and without the criterion are compared against an independent measure of disorder. The 2012 description of these contacts has a distorted core together with phonon features (C-001), so features cannot certify the whole probed volume. The same source assumes, without testing it, that the excess current comes mainly from the ordered edges. That phonon features indicate some contact quality is already known (C-003).

#### I-6: Conclusions that the paper's own numbers contradict (E-03, E-04)

The paper says [26] is confirmed, with a large gap along c. In Table 1 the c contact has 71% of its weight at 0.245 meV and a weighted mean of 0.89 meV, against 1.55 meV for ab. It also says the fits agree quantitatively including the scale. For the c contact R(0)/R0N = 34.3/73, a conductance ratio of 2.13, above the Andreev maximum of 2 (1.71 at Z = 0.237); the recomputed scale factor is 1.95.

#### I-7: Anisotropy from two unlike contacts (E-01)

The two contacts differ in temperature, resistance, scale factor and fit constraints. Direction dependence in NbSe2 is reported elsewhere (C-006, abstract), but these two contacts do not fix its size or sign.

## 4. Minor and cosmetic points

- A-03: Eq. 2 with the quoted inputs gives d = 3.7 nm; 6.33 nm is what results without the factor 3. The area and "sandwich" lengths change by about a factor of 3. The comparison with the coherence length survives (A-04).
- A-07, B-08, C-06: the arguments for needing no correction curve and for non-equilibrium steps are plausible and untested here.
- B-11: nothing tests the hypothesis said to be confirmed.
- C-04: the scale-factor argument for three gaps relies on an inferred normal resistance.
- C-08: BTK self-consistency for the ab contact holds with that same inference.
- D-04, D-05: proximity suppression of the first c gap and pressure enhancement of the second are asserted, not measured or estimated; the abstract and conclusions do not rest on either mechanism.
- D-06: no predicted weight is given for the agreement claimed.
- D-07: Dvir et al. report 1.26 meV and 0-0.3 meV, not 0.7-0.9 meV.
- D-08: the 1.55 meV comparison could not be checked.
- References: [4] and [20] are the same article; [26] is article 134510, not 134516 (reference files).

## 5. Concerns raised at intake

None; standard review.

## 6. References

[18] and [24] support their use. [4], [5], [21], [22] and [23] support it in part: the paper omits the reservations of [4]; [21] shows a second contact with similar structure rather than a variation of the background on the same data (C-012); [5] offers a different account of the c-contact structure; [23] does not report the smaller value attributed to it. [26] is reported correctly but is not confirmed by the paper's own data. [15] and [25] could be read only as abstracts.

## 7. Methods

- EPI reconstruction: clear raw structure; drawn low-energy part, peaked background, no normal-state trace.
- Two-phonon assignment: no quantitative model.
- Contacts: one shown per orientation; no count or selection rule; diameter miscalculated.
- BTK: parameters fully printed and reproducible; no uncertainties; normal resistance inferred; amplitude out of bounds for c.
- Assignments to directions and mechanisms: untested.
- Data availability: none stated.

## 8. What would settle the open questions

Most decisive first; items 1 and 2 are the smallest set that would resolve the Critical findings.

1. Temperature dependence, to above Tc, and field dependence of several ab and c contacts: separates gaps and phonon structure from critical-current effects, and gives a measured normal state.
2. A second-order calculation of the two-phonon term with a predicted relative weight, compared with residuals.
3. A table of all contacts, with resistances, and fits with error maps.
4. The reconstruction repeated with several backgrounds and with 0-8 meV masked.
5. A corrected diameter estimate.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: ab contacts give EPI-proportional dependencies | established in part |
| B-02: these agree perfectly with theory | established in part |
| B-03: features extend to twice the cutoff | established in part |
| B-04: amplitude of the same order throughout | established |
| B-05: two-phonon origin demonstrated | not established |
| B-10: criterion for an undisturbed lattice | established in part |
| C-05: three gaps in the ab plane | established in part |
| E-01: gaps are anisotropic | established in part |
| E-02: only two gaps along c | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Two contact orientations | 1 | Supported | none | High |
| A-02 | Material parameters | 1 | Supported | none | High |
| A-03 | Contact diameter | 1 | Contradicted | Minor | High |
| A-04 | Size against coherence length | 1 | Supported | none | Medium |
| A-05 | Hand-drawn initial segment | 2 | Partially Supported | Major | High |
| A-06 | Background dependence | 2 | Partially Supported | Major | Medium |
| A-07 | No correction curve needed | 2 | Partially Supported | Minor | Low |
| B-01 | EPI-proportional dependencies | 2 | Partially Supported | Major | Medium |
| B-02 | Perfect agreement with theory | 2 | Partially Supported | Major | High |
| B-03 | Features extend to twice the cutoff | 3 | Partially Supported | Major | Medium |
| B-04 | Same order of amplitude | 3 | Supported | none | High |
| B-05 | Two-phonon origin demonstrated | 3 | Unsupported | Critical | High |
| B-06 | Convolution describes the whole range | 3 | Contradicted | Major | High |
| B-07 | Why only NbSe2 | 3 | Unsupported | Major | Medium |
| B-08 | Step above 80 meV | 2 | Partially Supported | Minor | Low |
| B-09 | Features as a condition on gap data | 2 | Unsupported | Major | Medium |
| B-10 | Criterion for an undisturbed lattice | 2 | Partially Supported | Major | Medium |
| B-11 | Confirms the hypothesis of [22] | 2 | Unsupported | Minor | Medium |
| C-01 | ab gap parameters | 3 | Partially Supported | Major | Medium |
| C-02 | Two- and three-gap curves coincide in dV/dI | 1 | Supported | none | High |
| C-03 | Three gaps fit d2V/dI2 better | 1 | Supported | none | High |
| C-04 | Scaling factor selects three gaps | 2 | Partially Supported | Minor | Medium |
| C-05 | Three gaps in the ab plane | 3 | Partially Supported | Major | Medium |
| C-06 | Excess current and break near 80 mV | 2 | Partially Supported | Minor | Low |
| C-07 | Temperature correction | 1 | Supported | none | High |
| C-08 | BTK applicability in ab | 2 | Partially Supported | Minor | Medium |
| D-01 | Fit extends to 3.5 mV | 2 | Supported | none | High |
| D-02 | Excess current agreement | 1 | Supported | none | High |
| D-03 | Origin of the third gap and its Z | 3 | Unsupported | Major | Medium |
| D-04 | Proximity-suppressed first gap | 2 | Unsupported | Minor | Medium |
| D-05 | Second gap raised by pressure | 3 | Unsupported | Minor | Medium |
| D-06 | k1 agrees with geometry | 2 | Unsupported | Minor | Medium |
| D-07 | Tunneling gap values | 1 | Partially Supported | Minor | High |
| D-08 | Second gap above tunneling | 2 | Cannot Evaluate | Minor | Low |
| E-01 | Gaps are anisotropic | 1 | Partially Supported | Major | Medium |
| E-02 | Only two gaps along c | 3 | Unsupported | Critical | Medium |
| E-03 | Conclusion of [26] confirmed | 2 | Contradicted | Major | High |
| E-04 | Quantitative agreement including scale | 2 | Contradicted | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | N.L. Bobrov et al. (arXiv:1207.6486) | full_text | corrected |
| C-002 | N.L. Bobrov et al. (arXiv:2306.02441) | full_text | confirmed |
| C-003 | Yu.G. Naidyuk et al. (doi:10.1063/1.5030447) | full_text | confirmed |
| C-004 | T. Dvir et al. (doi:10.1038/s41467-018-03000-w) | full_text | confirmed |
| C-005 | I. Fridman et al. (arXiv:1110.6490) | full_text | confirmed |
| C-006 | Y. Noat et al. (doi:10.1103/PhysRevB.92.134510) | abstract | confirmed |
| C-007 | A. Sanna et al. (doi:10.1038/s41535-021-00412-8) | abstract | confirmed |
| C-008 | F. Soto et al. (arXiv:cond-mat/0607383) | full_text | confirmed |
| C-009 | G. Sheet et al. (arXiv:cond-mat/0311648) | full_text | confirmed |
| C-010 | G.E. Blonder et al. (doi:10.1103/PhysRevB.25.4515) | abstract | confirmed |
| C-011 | I.A. Gospodarev et al. (doi:10.1063/1.3423025) | abstract | confirmed |
| C-012 | N.L. Bobrov (arXiv:2109.00806) | full_text | confirmed |

## Appendix C: Limits of this review

- [15], [25] and [26] were read only as abstracts, after the searches recorded in their reference files. [9] was read as an abstract.
- [4], [5], [18], [21], [22] and [23] were read as preprints.
- Background references were not opened. [1]-[3], [6]-[8], [10]-[14], [16], [17], [19] were not read.
- The raw data are not available. Values read from plots carry reading uncertainties of a few percent.
- BTK values were recomputed with a standard Dynes-broadened BTK expression written for this review.
