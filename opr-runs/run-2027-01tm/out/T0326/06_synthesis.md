# Review of "Magnetic field decouples nodeless surface and nodal bulk orders in PdTe"

| | |
|---|---|
| Paper | arXiv:2601.07493v2 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports point-contact Andreev reflection on PdTe at 0.47 K in fields to 5 kG. The measured behaviour stands: a clean zero-field spectrum fitted by one gap of 0.475 meV, a sharp loss of most of the Andreev signal near 0.35 kG, a weak remainder to about 4.5 kG, and strong hysteresis. The reading of this as the decoupling of a nodeless surface condensate from a nodal bulk condensate does not. The most important reason comes from the paper's own fit parameters: in the spectrum captioned "bulk-dominated" (Fig. 3(e)), about 90% of the peak excess conductance comes from the term assigned to the surface gap, while the "bulk" term is broadened almost flat. No fit or measurement tests for gap nodes, and nothing separates surface from bulk. The reviewed version also omits the supplement it cites; the earlier v1 has it, including a bulk Tc of about 4.3 K against 2.7 K at this contact.

**In plain language.** The experiment touches a superconductor with a fine silver tip and watches how its electrical signature changes in a magnetic field. The signature drops suddenly in a weak field and does not come back the same way, and that observation is solid. The paper says this shows two different kinds of superconductivity, one on the surface and one inside, but the analysis does not show that. Much of what remains after the drop looks like a smaller copy of what was there before.

## 2. What the paper establishes

- A high-quality, dip-free zero-field Andreev spectrum with sharp peaks (B-01), fitted by one isotropic gap, Δ = 0.475 meV, Z = 0.58, Γ = 0.08 meV (B-03); this review reproduced the curve from those numbers. Its temperature dependence follows a BCS-shaped curve up to about 2.7 K (B-04).
- The spectrum is unchanged up to about 0.35 kG, then most of the Andreev enhancement disappears abruptly (C-01, C-02), while a weak double-peak remainder survives to several kG (C-04, C-12).
- The effect is strongly hysteretic (C-05, C-07). Flux entry and trapping is the natural reading (C-08, E-14).
- The field dependence of the fit parameters behaves as reported for Δs and the weight ws (E-08), and the broadening of the second term rises with field (E-04).
- The v1 supplement shows jumps of this kind in further contacts [C-011], which is good evidence that the switching is not peculiar to one junction.

## 3. Main problems

### 3.1 Critical

#### I-1: The remaining signal is not shown to come from a bulk nodal gap (E-06, E-01, E-03)

**Calculation (this review).** Using the paper's printed parameters in a standard BTK-Dynes model, which reproduces its zero-field fit, the share of excess conductance from the surface-gap term is:

| Fit | at peak | integrated ±4 mV |
|---|---|---|
| Fig. 3(e), 0.4 kG | 90% | 76% |
| Fig. 2(b) inset, H = 0 after sweep | 65% | 52% |
| Fig. 4(b), 0.4 kG (Γs = 0.088) | 97% | 89% |
| above 0.6 kG (Γb = 2 meV) | about 100% | 98% |

![Decomposition of two of the paper's fits](figures/fit_decomposition.png)

*The dashed (surface-gap) curve supplies the sharp peaks. Redrawn by this review from the parameters printed in Figs. 3(e) and 2(b) of Mishra et al., arXiv:2601.07493v2; not the authors' curves.*

Estimates at fields up to 5 kG, with values read from Fig. 4, give the surface term about 99% of the peak excess.

The "bulk" weight 1 - ws is large, but its term has Γb 1.7 to 20 times Δb. That also leaves Δb weakly determined: at 0.4 kG the paper gives 0.2, 0.13 and about 0.11 meV. A one-gap model (Δ = 0.50 meV, Z = 0.59, Γ = 0.11 meV) covering 13% of the contact, with the rest flat, reproduces the two-gap curve of Fig. 4(b) to within 0.0008 at all biases (peak excess 0.047), so a second gap is not required there. The Fig. 4(b) legend prints Γs = 0.88 meV, which cannot produce its curve; 0.088 meV does.

Bulk Hc2 reported for PdTe is 1.4 to 2.4 kG at Tc 4.3 to 4.6 K [C-002, C-004, C-006]. The signal persists to 4.5 kG at a contact with Tc 2.7 K. **What would resolve it:** term-by-term plots of every fit, parameter confidence regions, and a residual comparison with the gap-fraction model.

#### I-2: Neither the surface origin nor the nodes are tested (E-07, F-01, F-02, B-06)

Each fit uses one isotropic gap per term. The nodal angle average of Eqs. (8) and (11) is written but never evaluated, one unidentified face is probed, and the clover-shaped gap of Fig. 3 is a drawing. Which term is "surface" is a label. The surface-state result the paper builds on is specific to the (010) face [C-001]. Nodeless multigap bulk superconductivity has been reported from thermal conductivity [C-006] and would also give multiple gaps. The zero-field spectrum does establish one nodeless-looking gap at this contact, which is the narrower form of B-06. **What would resolve it:** directional spectra on oriented (010) and (001) faces, fitted with explicit nodal and nodeless forms.

#### I-3: The link from nodes to early vortex entry is not established (E-11, D-06)

There is no nodeless reference, no entry-field estimate and no bulk flux-entry measurement. The source opened for the nonlinear Meissner effect does not state that nodes lower the surface barrier [C-009]. Hen = 0.35 kG is about twice the bulk Hc1 of 0.165 kG [C-002]. **What would resolve it:** a barrier calculation for nodal and nodeless cases and a contact-size dependence of the suppressed fraction.

### 3.2 Major

#### I-4: The literature premise is presented as one-sided (A-03)

Of the three works cited for a nodal bulk gap, one argues the opposite, multigap superconductivity in contrast to the bulk-nodal claim [C-004], a second reads its own low-temperature specific heat as fully gapped in one section and repeats the nodal scenario in its conclusion [C-003], and the direct thermal-conductivity evidence for nodeless gaps is not cited [C-006]. Specific heat does support point nodes [C-002]. The paper should present the question as open.

#### I-5: Contact-regime dependence cannot identify a surface gap (C-10)

The regime data are not in v2. In v1 they show jumps in ballistic and intermediate contacts and no field sweep of a thermal one [C-011]. Even a clean regime dependence would not say which condensate is suppressed.

#### I-6: The analysis is less constrained than stated (F-03, F-04)

No angle-projected calculation was fitted, no direction was varied, and parameters quoted for the same field differ between figures.

## 4. Minor and cosmetic points

- PdTe in P63/mmc is centrosymmetric (A-01).
- The ARPES source does not state s-wave or mixed parity (A-04); it already claimed selective evidence (A-05).
- Dip-free spectra do not ensure ballistic transport, and no mean free path is given for the contact (B-02).
- Z(T) is not shown (B-05). The BCS fit does not confirm s-wave (B-07).
- No low-energy shoulder is visible (C-03). The recovery field is -0.1 kG, not -1 kG (C-06).
- The transition temperatures at zero field and 0.4 kG are about 2.7 and 2.5 K, not the same (C-11), which also removes the stated premise for proximity coupling (E-12).
- Eq. (2) uses a different Z convention from the fits (D-01). Equal surface and bulk amplitudes and a negligible Doppler shift are asserted without estimates (D-04, D-05).
- A large Γ is not evidence of nodes (E-05). Δb's large change is a step below Hen, not a gradual decrease above it (E-09).
- At low bias and small Γ the conductance does not depend on the gap size (computed 0.955 to 0.957 for Δ from 0.475 to 0.13 meV); a smaller gap lowers the peaks only through finite Γ and T (D-02).
- A shorter coherence length raises the orbital critical field (Hc2 = Φ0/2πξ²), so it cannot explain a surface condensate more fragile to orbital depairing (E-13).
- The one-vortex area argument is possible in size but not estimated (E-10).
- The contact-regime comparison needs to be in the paper (C-09).
- The supplementary file named in the data statement is absent from v2 (F-05).

## 6. References

Supports: [8] for point nodes from specific heat, [12] for a suggested unconventional order parameter. Supports in part: [9], [10], [20], [22], [24], [34]. Does not support: [33] for the barrier argument. Contradicts: [11], cited for nodal bulk superconductivity. [31] was not opened and no finding rests on it. All 34 records match; [7] carries two corrections and no claim leans on it. Details are in `04_references/`.

## 7. Methods

Sound: dip-free spectra with a large Andreev signal; a zero-field fit that reproduces independently; full up and down field cycles; hysteresis seen on all branches. Gaps: no sample section in v2 (structure, face, bulk Tc); no fitting procedure, uncertainties or normalization; no simpler comparison model; one contact shown in v2; no magnet remanence or field calibration; no comparison with bulk Tc or Hc2; no deposited data.

## 8. What would settle the open questions

Smallest set for the Critical findings: items 1 to 3.

1. Decompose every fit into its two terms and compare, on the raw data, with "one gap × area fraction + background", with confidence regions.
2. Directional PCAR on identified (010) and (001) faces with explicit nodal and nodeless fits.
3. Contacts of several sizes, including soft contacts that keep the bulk Tc, to test the suppressed fraction and the critical field.
4. A calculated vortex-entry field, or a nodeless reference material measured the same way.
5. Hall-probe calibration of the field at the sample and stated thermal history.
6. Restore the supplement; deposit spectra and fit code; correct the legend of Fig. 4(b), the -1 kG value and the symmetry statement.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-06: zero field probes a nodeless surface-state gap | established in part |
| C-02: weak field abruptly suppresses the Andreev signal | established |
| C-04: a residual signal persists to much higher fields | established |
| C-07: pronounced magnetic hysteresis | established |
| C-08: hysteresis points to vortex dynamics | established |
| E-06: the residual signal comes from the bulk nodal gap | contradicted |
| E-07: nodeless surface and nodal bulk condensates coexist | not established |
| E-11: the nodal gap eases vortex entry | not established |
| F-01: the components are spectroscopically disentangled | not established |
| F-02: field-tunable surface-bulk decoupling is established | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystal symmetry | 1 | Contradicted | Minor | High |
| A-02 | Topological surface states | 1 | Supported | none | Medium |
| A-03 | Bulk nodes in the cited thermodynamic and transport work | 2 | Partially Supported | Major | High |
| A-04 | What ARPES reported | 2 | Partially Supported | Minor | High |
| A-05 | No previous selective evidence | 2 | Partially Supported | Minor | Medium |
| B-01 | Zero-field spectrum | 1 | Supported | none | High |
| B-02 | Ballistic or diffusive contact | 2 | Partially Supported | Minor | Medium |
| B-03 | Single-gap fit | 1 | Supported | none | High |
| B-04 | BCS temperature dependence | 1 | Supported | none | Medium |
| B-05 | Z and Γ constant | 1 | Partially Supported | Minor | High |
| B-06 | Zero field probes a nodeless surface-state gap | 3 | Partially Supported | Major | High |
| B-07 | s-wave confirmed | 2 | Partially Supported | Minor | Medium |
| C-01 | Unchanged up to 0.35 kG | 2 | Supported | none | High |
| C-02 | Abrupt suppression by weak field | 2 | Supported | none | High |
| C-03 | Broadening and shoulder | 1 | Partially Supported | Minor | Medium |
| C-04 | Residual AEC persists | 2 | Supported | none | High |
| C-05 | Zero-field spectrum not recovered | 2 | Supported | none | High |
| C-06 | Field of recovery | 1 | Contradicted | Minor | High |
| C-07 | Hysteresis | 2 | Supported | none | High |
| C-08 | Hysteresis indicates vortex dynamics | 2 | Supported | none | Medium |
| C-09 | Jump strongest in ballistic contacts | 2 | Partially Supported | Minor | Medium |
| C-10 | Regime dependence establishes a surface-gap origin | 3 | Unsupported | Major | High |
| C-11 | Same Tc in field | 2 | Contradicted | Minor | High |
| C-12 | Signal gone at 4.5 kG | 2 | Supported | none | Medium |
| D-01 | Angle-dependent transmission | 1 | Contradicted | Minor | High |
| D-02 | AEC set by the projected gap | 2 | Contradicted | Minor | High |
| D-03 | Projected nodal gap is reduced | 1 | Supported | none | High |
| D-04 | Surface and bulk amplitudes equal | 2 | Unsupported | Minor | Medium |
| D-05 | Doppler shift negligible below Hen | 2 | Unsupported | Minor | Medium |
| D-06 | Nodal Meissner softening lowers the surface barrier | 3 | Unsupported | Major | Medium |
| E-01 | Two gaps needed in field | 2 | Partially Supported | Major | High |
| E-02 | Printed two-gap parameters | 1 | Contradicted | Minor | High |
| E-03 | Gap values versus temperature in field | 2 | Unsupported | Major | Medium |
| E-04 | Broadening rises with the weight transfer | 1 | Supported | none | High |
| E-05 | Large Γ reflects a nodal gap distribution | 2 | Partially Supported | Minor | High |
| E-06 | Residual signal comes from the nodal bulk gap | 3 | Contradicted | Critical | High |
| E-07 | Nodeless surface and nodal bulk condensates coexist | 3 | Unsupported | Critical | High |
| E-08 | Δs and ws steady below Hen | 1 | Supported | none | High |
| E-09 | Both gaps decrease gradually above Hen | 1 | Partially Supported | Minor | Medium |
| E-10 | First vortex removes the surface channel | 3 | Unsupported | Minor | Medium |
| E-11 | Nodal gap eases vortex entry | 3 | Unsupported | Critical | High |
| E-12 | Surface gap is proximity induced | 3 | Unsupported | Minor | Medium |
| E-13 | Smaller coherence length makes the surface gap fragile | 2 | Contradicted | Minor | High |
| E-14 | Hysteresis from trapped vortices | 2 | Supported | none | Medium |
| F-01 | Surface and bulk disentangled | 3 | Unsupported | Critical | High |
| F-02 | Field-tunable decoupling established | 3 | Unsupported | Critical | High |
| F-03 | Angle-projected framework captures the data | 2 | Partially Supported | Major | High |
| F-04 | Parameter-level precision | 3 | Unsupported | Major | High |
| F-05 | Data availability | 1 | Contradicted | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | X. P. Yang et al., Coexistence of Bulk-Nodal and Surface-Nodeless Cooper Pairings in a Superconducting Dirac Semimetal, Physical Review Letters 130, 046402 (2023) | full_text | confirmed |
| C-002 | C. S. Yadav et al., Signature of point nodal superconductivity in the Dirac semimetal PdTe, Physical Review B 110, 054515 (2024) | full_text | confirmed |
| C-003 | R. Chapai et al., Evidence for unconventional superconductivity and nontrivial topology in PdTe, Scientific Reports 13, 6824 (2023) | full_text | confirmed |
| C-004 | A. Vashist et al., Multigap superconductivity with non-trivial topology in a Dirac semimetal PdTe, arXiv:2408.06424 (2024) | full_text | confirmed |
| C-005 | P. Das et al., Evidence of unconventional superconductivity in Dirac semimetal PdTe via point contact spectroscopy, Journal of Physics: Condensed Matter 38, 015601 (2025) | full_text | confirmed |
| C-006 | C. Zhao et al., Multigap nodeless superconductivity in the topological semimetal PdTe, Physical Review B 109, 174502 (2024) | full_text | confirmed |
| C-007 | F. Shi et al., Multigap nodeless superconductivity in the Dirac semimetal PdTe, Physical Review B (2025); arXiv:2601.04712 | full_text | confirmed |
| C-008 | D. Daghero and R. S. Gonnelli, Probing multiband superconductivity by point-contact spectroscopy, Superconductor Science and Technology 23, 043001 (2010) | full_text | confirmed |
| C-009 | J. A. Wilcox et al., Observation of the non-linear Meissner effect, Nature Communications 13, 1201 (2022) | full_text | confirmed |
| C-010 | P. Raychaudhuri et al., Evidence of Gap Anisotropy in Superconducting YNi2B2C Using Directional Point-Contact Spectroscopy, Physical Review Letters 93, 156802 (2004) | full_text | confirmed |
| C-011 | A. Mishra et al., Magnetic field decouples nodeless surface and nodal bulk orders in PdTe, arXiv:2601.07493v1 (2026; earlier version, with Supplementary Information) | full_text | confirmed |
| C-012 | G. Sheet et al., Role of critical current on the point-contact Andreev reflection spectra between a normal metal and a superconductor, Physical Review B 69, 134507 (2004) | full_text | confirmed |
| C-014 | N. S. Mehta et al., Topological surface states host superconductivity induced by the bulk condensate in YRuB2, Physical Review B 109, L241104 (2024) | full_text | confirmed |

## Appendix C: Limits of this review

- v2 has no supplement. Supplement-based statements use v1, which the authors may have changed or withdrawn for reasons not stated.
- Published versions of the sources were not opened; arXiv copies were read. Preprint and published text may differ.
- [31] and [29] were not opened; no finding rests on them.
- No raw spectra: the decomposition and the gap-fraction comparison use printed parameters and values read from plots. The gap-fraction refit matches the paper's model curves, not its data.
- The BTK calculation is one-dimensional, like the paper's fits; the weights are taken as plain mixing weights of normalised conductances, as in Eq. (1).
- Mean-free-path and coherence-length estimates assume values noted where used.
- No systematic novelty search. No web search for other commentary on this paper was made.
