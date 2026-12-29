# Review of "Superconducting dome and field-enhanced superconductivity of PLD synthesized Nd1-xEuxNiO2 thin films"

| | |
|---|---|
| Paper | arXiv:2607.10332v1 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports Nd1−xEuxNiO2 films (x = 0–0.7) made by pulsed laser deposition and CaH2 reduction, a superconducting dome for x = 0.2–0.5 with an onset near 31 K at x = 0.3, field-enhanced and re-entrant superconductivity, and nonlinear Hall resistance. The growth, the dome and the high Tc relative to published MBE and sputtered films stand. The field-dependent and mechanistic claims hold only in narrower forms (E-01, E-03 to E-07, D-07, F-06). The main reason for the field claims is that no resistance-in-field curves are shown, only extracted temperatures: the underdoped enhancement is a 0.25 K excess on one broad transition, and the x = 0.5 axis label conflicts with its values. No finding is Critical.

**In plain language.** The authors made a family of nickel-oxide films that become superconducting, one of them at about 31 kelvin, and that result is well supported by the electrical measurements. They also report that magnetic fields can help the superconductivity. The extracted points show this for two compositions, but the underlying measurement curves are not shown. The explanations offered for the unusual behaviour have not been tested.

## 2. What the paper establishes

- Infinite-layer films across nine nominal compositions, shown by X-ray diffraction (A-01, A-02, A-03), coherently strained at x = 0.3 (A-05).
- Resistive superconductivity for x = 0.2–0.5, with zero resistance for x = 0.3–0.5 and none at x ≤ 0.1 or x ≥ 0.6 (B-01, B-02, B-03, B-05, B-06).
- An onset of 31.3 K and zero resistance at 24.2 K at x = 0.3 (C-02), above the 21 K onset of published MBE films and the 9.5 K midpoint of sputtered ones. The measured doping range is wider than by MBE and similar to chemical-route films (C-01).
- A sign change of the measured Hall coefficient from x = 0.35 (D-02), no kink up to 8 T at x = 0.3 and 0.35 (E-02).
- Several imported statements check out (G-01, G-04, G-06).

Good practice shown: a full composition series on one substrate with zero-field ρ(T) for every member, and both field orientations up to 8 T for x = 0.2–0.4.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Field enhancement below x = 0.5 rests on extracted temperatures and small shifts (E-01, E-03, E-04, E-06)

No ρ(T) or ρ(H) curve in a field is shown. All four Hc2 curves for x = 0.2 and 0.4 change slope (Fig. 4a,b), which work on the same compound counts as enhancement [C-004], but upward curvature can have other causes. Tc itself rises clearly only for x = 0.2 with H∥ab. Its 8 T value exceeds the zero-field one by 2.2% of 11.2 K, about 0.25 K (0.7 K above the minimum), on a transition spanning roughly 5–17 K with a change of slope near 9 K (Fig. 2b). The corresponding rises for x = 0.2 with H∥c and x = 0.4 with H∥ab are about 0.03 K. The inference that Jaccarino–Peter compensation alone cannot explain the effect is logically sound but only as strong as the 0.25 K excess, and no alternative is tested; field suppression of magnetic-moment pair breaking [C-010] is one. Field enhancement on the underdoped side rests on this one film; on the overdoped side the x = 0.5 re-entrance supports it (I-2), so what is not shown is that it is "robust" on both. **To resolve:** overlaid raw curves, a second criterion, a repeat on a film with a sharp transition, and a fit that includes spin scattering.

#### I-2: Re-entrance at x = 0.5 is shown for one orientation, with a conflicting criterion label (E-05)

For H∥ab the points show a low-field and a high-field superconducting branch, and re-entrance near the dome edge is reported elsewhere [C-002] [C-003]. But Fig. 4(c) is labelled with a 90% criterion while (a, b) use 50%, and its zero-field temperatures (7.35 and 7.85 K) sit at the 50% level of Fig. 5 (7.8 K); 90% would be near 8.9 K on Fig. 2(b). The two orientations of one composition disagree by 0.5 K at zero field, and the H∥c high-field branch is one point, with only a dashed guide between it and the low-field points. The label is probably a slip, and neither it nor the offset removes the H∥ab re-entrance. **To resolve:** the ρ(H) curves, the criterion, and which film and cryostat gave each point.

#### I-3: Re-entrance is not seen on the underdoped side (E-07)

The abstract and conclusion put field-enhanced and re-entrant superconductivity on both sides of the dome. The results section says re-entrance occurs only at x = 0.5 (p. 7). **To resolve:** reword.

#### I-4: The origin of the nonlinear Hall term is not tested (D-07)

The conclusion says it likely comes from scattering by local moments; the discussion calls it open and the abstract says "may". No magnetization or scaling is shown, and the amplitude is largest at x = 0.1, not at high Eu content. A contribution tied to moments is consistent with the data and with other work [C-003], among other mechanisms [C-012]. **To resolve:** M(H,T) on the same films and ΔRxy against M and ρxx.

#### I-5: The extended strange-metal regime is not shown (F-01)

The quantity coloured in Fig. 5(a), "α = ∂ρ/∂T", has units and cannot be an exponent bounded by ±1. No fits are given. Fig. 2(a) does show nearly straight ρ(T) from about 50 to 300 K up to x = 0.6, but at x = 0.5 and 0.7 the slope falls by a factor of about 1.7–2 toward low temperature. Overdoped Sr-doped films are also not T² at all temperatures [C-007], so the comparison needs low-temperature behaviour, which is not fitted. Near x = 0.3 ρ(T) is close to linear down to Tc. F-02 depends on this. **To resolve:** fit ρ0 + AT^n over stated windows.

#### I-6: The role of Eu2+ is not isolated (F-06)

Eu content changes doping, disorder and moment density together; Eu valence and film composition are not reported; Nd3+ is magnetic; no Eu-free control is measured in field. Published work supports a role for Eu moments [C-003] [C-004]. **To resolve:** a Sr-doped Nd film from the same process, XAS and composition analysis.

## 4. Minor and cosmetic points

- Strain is shown for x = 0.3 only (A-05); the stacking-fault explanation needs the missing Fig. S1 (A-04).
- Onset temperatures differ between text and Fig. 5(a) by up to 1.6 K (B-04). The text's "~30 K" midpoint is plotted at 27.8 K (C-03).
- Jc cannot be checked (B-07). Taking the stated value, it exceeds the La2PrNi2O7 film's about 10 kA/cm² at 1.4 K [C-014], but Li et al. report 170 kA/cm² at 2 K for a Sr-doped film [C-008], so that comparison holds only at 20 K (B-08).
- The optimum is lower in nominal x than for chemical films, a doping shift not established (C-04). "Ideal" should be "effective" (C-05).
- The CaH2 and oxygen-pressure explanations have no controlled comparison (C-06, C-07).
- |R_H| does not fall progressively: it rises from about 0.25 (x = 0.35) to 0.56 (x = 0.5) at 300 K (D-01). Linearity of the sign-change temperature (D-03) and the Fermi-surface reading (D-04) are not shown.
- The unit m²/C on Fig. 3(a) is not that of R_H. Fig. 3(g) is probably in Ω, not mΩ (D-05). Hysteresis data are missing (D-06).
- One composition cannot show a tail or a quantum critical point (F-03). The comparisons with co-doped Sm films are qualitative (F-04, F-05).
- Cited ranges: the chemical-route dome is x = 0.25–0.55 in the version read, not 0.2–0.6 (G-02); [17] is a Ca-doped film without Sr (G-03); "consistent" with [17] applies to the Hall response, not to hysteresis (G-05). The 7.8 K value has no reference (G-07).
- Cosmetic: [8] and [17] are one work, as are [11] and [18]. Fig. 1(b) caption says x = 0–0.6 and calls c "d"; Fig. 1(d) axis says nm for nm⁻¹; "04" for 0.4 on p. 6.

## 6. References

Deep-dives: [5], [6], [7], [11], [19] support their use; [10], [17], [21] and [29] support it in part (see G-02, G-03, G-05, F-01); [1] does not support the Jc comparison as an unqualified one; [23] supports it; [22] could not be accessed. Several were read as preprints.

## 7. Methods

Structure by XRD is sound for phase formation and, at x = 0.3, for strain. Zero-field transport is clear. Gaps: no film thickness, composition or replicate count; no numerical Tc criteria; R_H from a linear fit to nonlinear data; no curves in field; no mechanism fit or magnetization; no data statement or posted supplement.

## 8. What would settle the open questions

1. Raw ρ(T, H) and ρ(H, T) for x = 0.2, 0.4 and 0.5, with criteria, sample identity and repeats (I-1, I-2). Together with item 2 this is the smallest set that addresses most Major findings.
2. Corrected wording on re-entrance and on the Hall origin (I-3, I-4).
3. M(H,T) and film thickness, then a two-term Hall analysis and Tc(H) fits (I-1, I-4).
4. Exponent fits (I-5).
5. Composition, Eu valence and a Sr-doped control (I-6).
6. The three supplementary figures.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: films grown for x = 0–0.7 | established |
| B-06: dome for x = 0.2–0.5 | established |
| C-01: wider than MBE, comparable to chemical | established |
| C-02: Tc ≈ 31 K at x = 0.3, above other vacuum-grown films | established |
| D-07: nonlinear Hall from local-moment scattering | established in part |
| E-03: x = 0.2 Tc at 8 T above zero field | established in part |
| E-04: Jaccarino–Peter alone insufficient | established in part |
| E-05: re-entrance at x = 0.5 | established in part |
| E-06: field enhancement on both sides | established in part |
| E-07: re-entrance on both sides | established in part |
| F-06: crucial role of Eu2+ | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Films made by PLD and CaH2 reduction | 1 | Supported | none | High |
| A-02 | Peak shift on reduction | 1 | Supported | none | High |
| A-03 | Non-monotonic c(x) | 1 | Supported | none | High |
| A-04 | Anomaly ascribed to Ruddlesden-Popper faults | 2 | Cannot Evaluate | Minor | High |
| A-05 | Films fully strained | 1 | Partially Supported | Minor | High |
| B-01 | Underdoped upturn | 1 | Supported | none | High |
| B-02 | Superconductivity first at x = 0.2 | 2 | Supported | none | High |
| B-03 | Zero resistance and metallic normal state for x = 0.3–0.5 | 2 | Supported | none | High |
| B-04 | Tabulated transition temperatures | 2 | Partially Supported | Minor | High |
| B-05 | Overdoped upturn | 1 | Supported | none | High |
| B-06 | Dome for 0.2 ≤ x ≤ 0.5 | 2 | Supported | none | High |
| B-07 | Jc at 20 K | 2 | Cannot Evaluate | Minor | High |
| B-08 | Jc surpasses other films | 2 | Partially Supported | Minor | Medium |
| C-01 | Dome width against MBE and chemical films | 2 | Supported | none | Medium |
| C-02 | Tc ≈ 31 K at x = 0.3 | 2 | Supported | none | High |
| C-03 | Midpoint Tc against other routes | 2 | Partially Supported | Minor | High |
| C-04 | Optimum shifted to lower x | 2 | Partially Supported | Minor | Medium |
| C-05 | PLD as an ideal approach | 2 | Partially Supported | Minor | High |
| C-06 | CaH2 removes oxygen more effectively | 2 | Unsupported | Minor | High |
| C-07 | Role of high-pressure oxygen | 2 | Unsupported | Minor | Medium |
| D-01 | |R_H| falls with doping | 1 | Contradicted | Minor | High |
| D-02 | Sign reversal for x > 0.3 | 2 | Supported | none | Medium |
| D-03 | Sign-change temperature linear in x | 2 | Partially Supported | Minor | Medium |
| D-04 | Distinct Fermi-surface evolution | 2 | Unsupported | Minor | Medium |
| D-05 | Nonlinear Hall resistance | 2 | Partially Supported | Minor | High |
| D-06 | No hysteresis | 2 | Cannot Evaluate | Minor | High |
| D-07 | Origin of the nonlinear Hall term | 2 | Partially Supported | Major | Medium |
| E-01 | Field enhancement at x = 0.2 and 0.4 | 2 | Partially Supported | Major | Medium |
| E-02 | No kink at x = 0.3 and 0.35 | 1 | Supported | none | High |
| E-03 | Tc at 8 T above zero field (x = 0.2) | 3 | Partially Supported | Major | Medium |
| E-04 | Jaccarino–Peter alone is not enough | 3 | Partially Supported | Major | Medium |
| E-05 | Re-entrance at x = 0.5 | 2 | Partially Supported | Major | Medium |
| E-06 | Field enhancement on both sides | 2 | Partially Supported | Major | Medium |
| E-07 | Re-entrance on both sides | 2 | Partially Supported | Major | High |
| F-01 | Extended strange-metal regime | 2 | Unsupported | Major | Medium |
| F-02 | Dopant species decides linear-in-T | 2 | Unsupported | Minor | Medium |
| F-03 | Tail and hidden quantum critical point | 3 | Unsupported | Minor | High |
| F-04 | Alkaline earths shift the dome | 2 | Partially Supported | Minor | Medium |
| F-05 | Weak exchange field explains the Sm result | 2 | Unsupported | Minor | Medium |
| F-06 | Crucial role of Eu2+ | 2 | Partially Supported | Major | Medium |
| G-01 | MBE and sputtering domes | 1 | Supported | none | High |
| G-02 | Chemical-route dome | 1 | Partially Supported | Minor | Medium |
| G-03 | No underdoped field enhancement in co-doped Sm films | 2 | Partially Supported | Minor | Medium |
| G-04 | Co-doped films at x = 0.06 and optimum 0.2 | 1 | Supported | none | Medium |
| G-05 | Consistency with Yang et al. | 2 | Partially Supported | Minor | Medium |
| G-06 | Near 40 K in Sm-based films | 1 | Supported | none | Medium |
| G-07 | Sm0.8Eu0.2NiO2 at 7.8 K | 1 | Cannot Evaluate | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wei et al., Sci. Adv. 9, eadh3327 (2023) | full_text | confirmed |
| C-002 | Han et al., arXiv:2511.22026v3 | full_text | confirmed |
| C-003 | Varbaro et al., arXiv:2601.19473v1 | full_text | confirmed |
| C-004 | Vu et al., arXiv:2508.15968v2 | full_text | confirmed |
| C-005 | M. Yang et al., arXiv:2508.14666v3 | full_text | confirmed |
| C-006 | M. Yang et al., arXiv:2503.18346v2 | full_text | confirmed |
| C-007 | Lee et al., arXiv:2203.02580v1 | full_text | confirmed |
| C-008 | D. Li et al., Nature 572, 624 (2019) | full_text | confirmed |
| C-009 | Chow et al., arXiv:2410.00144v1 | full_text | confirmed |
| C-010 | Rogachev et al., arXiv:cond-mat/0604351 | full_text | confirmed |
| C-011 | Escote et al., arXiv:cond-mat/0606573 | full_text | confirmed |
| C-012 | Nagaosa et al., arXiv:0904.4154 | abstract | confirmed |
| C-013 | Q. Zhao et al., Phys. Rev. Lett. 133, 036003 (2024) | none | unverified |
| C-014 | Y. D. Liu et al., Nat. Mater. 24 (2025); arXiv:2501.08022v2 | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary Figs. S1–S3 were not supplied; A-04, B-07 and D-06 cannot be evaluated.
- Ref. [22] was not accessed (publisher refused; no open copy found), so the part of B-08 that cites it is unverified. Most outside sources were read as preprints, and only the passages bearing on the claims were read in several of them. C-012 was read at abstract and introduction level.
- Refs. without identifiers ([6], [11], [17]) were matched by search and arXiv records.
- No underlying data were available. Values read from plots carry the reading uncertainty stated.
- A search of the literature for work not cited was limited.
