# Review of "Superconductivity at the metal-insulator phase boundary in a bulk nickelate at ambient pressure"

| | |
|---|---|
| Paper | arXiv:2609.19686v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports weak, non-percolating superconducting signatures in two substituted trilayer square-planar nickelates, (La1−xPrx)4Ni3O8 (TC about 7 K) and (La1−xYx)4Ni3O8 (about 15 K), near the point where charge/spin-stripe order disappears. The LPNO case holds as "signatures": a resistive drop and a diamagnetic kink at the same temperature, both suppressed by field and removed by mild oxidation. The LYNO case is weaker than presented: its susceptibility shows no identifiable diamagnetic onset, so it rests on transport. The phase-diagram collapse on spacer-layer volume is shown only for intermediate compositions and conflicts with the paper's own values at the boundary. The single most important gap is the missing second, independent line of evidence for LYNO.

**In plain language.** The authors found faint signs that certain nickel oxide crystals conduct without resistance in small parts, at normal pressure. For the praseodymium-substituted crystals two different kinds of measurement agree. For the yttrium-substituted ones only the electrical measurements show it. Where exactly in the crystal it happens is not known, as the paper itself says.

## 2. What the paper establishes

- LPNO signatures (F-02; B-01, B-02): resistive drop near 7.6 K (50 %), anisotropic field suppression, and an AC susceptibility kink at 7 K.
- The superconducting fraction is small and non-percolating (F-05).
- Yttrium suppresses the stripe transition much faster than praseodymium (A-05), with hysteretic mixed-phase behaviour (A-06).
- LYNO shows a weak field-sensitive resistive step (B-01, B-07).
- LPNO onsets are similar across x = 0.525–0.6 (D-02). The ξ of about 6 nm follows from the data (B-05).
- Thick intergrowths exist in an LPNO x = 0.55 crystal (E-05); 10 nm is within their range (E-08). Nucleation at phase boundaries is correctly offered as one possibility (E-09).
- Methods done well: two field orientations and both temperature and field sweeps; a reduction series and a reversible oxidation cycle on susceptibility; atomic-resolution STEM; a stated open question about intergrowths.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: LYNO evidence is transport only; the susceptibility shows no identifiable diamagnetism (C-01, C-03, F-03, F-04)

Fig. 3b rises smoothly with temperature. The local slope varies from 0.0021 to 0.0037 %/K, and the change at 15 K (0.0037 to 0.0029 %/K) is comparable to that drift. Extrapolating the 15–20 K slope to 2 K leaves no deficit. The quoted 0.03 % is close to the whole 2–15 K change (0.035 %), which H//ab, with no claimed diamagnetism, largely shares (0.02 %). The statement that a concomitant diamagnetic response supports superconductivity in both systems therefore holds for LPNO only. **Resolve with:** background-subtracted LYNO data with χ'', bias fields and a non-superconducting control.

#### I-2: The phase-diagram collapse conflicts with the paper's own values (D-03)

Intermediate compositions overlap, but 60 % Pr is plotted at TDW = 0 in Fig. 6c,d while Fig. 6a gives 37 K and Fig. 1c and Extended Data Fig. 1a show hysteretic transitions. Fig. 6a,b and 6c,d give different TDW for the same compositions (45 against 64 K at 50 % Pr). The spacer volume is not derived; the Pr values match ref 39 [C-001]; the superconducting temperatures (7 and 15 K) do not coincide. **Resolve with:** one TDW criterion, coordinates and the volume formula.

#### I-3: The composition window rests on resistance screening of unstated numbers of crystals (D-01)

Downturns are seen near the boundary and not in the metallic compositions. On the insulating side a small superconducting fraction would be hidden in resistance, LYNO has one positive composition, and the number of crystals screened is not given. **Resolve with:** a screening table and susceptibility across the boundary.

#### I-4: Two-dimensionality is concluded for both systems but analysed only for LPNO (F-06)

Page 8 says LYNO 'does not display a distinct 2D-behavior'; the conclusion states two-dimensionality without restriction. **Resolve with:** restrict to LPNO, or show angular dependence.

#### I-5: Self-heating is not excluded in the I–V curves (C-05)

No geometry, current density or pulsed test. A nonlinearity persists at 14 T (H//c), and an order-of-magnitude estimate (assuming that rise is all heating) gives a few kelvin near the dV/dI peak. This does not show heating causes the peaks. **Resolve with:** pulsed I–V with varied duty cycle.

#### I-6: The oxygen-inhomogeneity origin is excluded more firmly than the data allow (E-03)

No oxygen content is measured. The oxidation cycle (Fig. S3) disfavours an over-oxidised carrier but does not exclude local oxygen inhomogeneity. **Resolve with:** oxygen content and its distribution on the superconducting crystals.

#### I-7: Thick intergrowths are not shown to be square-planar (E-06, F-07)

The mean R spacing of 3.61 Å lies about midway between LaNiO2 (3.374 Å) and LaNiO3 (about 3.83 Å, computed here) [C-002]. The 3.56 Å host value cannot be derived from c/2 = 13.05 Å over four R layers (3.26 Å). No oxygen-sensitive measurement is reported. **Resolve with:** EELS or bright-field imaging of oxygen.

## 4. Minor and cosmetic points

- A-03 (Unsupported): The supplied table has no site occupancies or coordinates.
- A-04 (Partially Supported): Ref 39 offers the percolative picture as one of two models it could not distinguish.
- B-03 (Partially Supported): For LPNO the temperature sweeps and field sweeps give resistivities differing by up to about 40 % at the same T and H; this should be explained before absolute values are used.
- B-06 (Partially Supported): The arithmetic is right; that the sample is a single thin film of this thickness is an untested model assumption.
- C-02 (Partially Supported): Fig. 3a supports about 1 % (1.1–1.4 %), before any demagnetisation correction; no procedure is given.
- C-06 (Cannot Evaluate): Intermediate temperatures of the curves are not labelled.
- D-04 (Unsupported): No data for lattice constants, bond lengths or angles are shown against TDW.
- D-05 (Partially Supported): The ground state changes with substitution; the electronic structure itself is not measured.
- E-01 (Unsupported): No crushed-versus-whole data are shown to support the exclusion of surface superconductivity.
- E-02 (Partially Supported): S2 shows diamagnetism appearing only at 48 h; neither growth with time nor saturation is shown.
- E-04 (Partially Supported): Only one LPNO x = 0.55 crystal was oxidised; nothing for LYNO.
- E-07 (Unsupported): No compositional map or spectrum is shown.
- F-01 (Contradicted): The introduction itself cites a report of trace ambient-pressure superconductivity in bulk bilayer nickelate.
- F-08 (Partially Supported): Substitution tunes TDW; a predictive volume law is not established.
- Extended Data Fig. 1 caption swaps panels (a) and (c); the Fig. 1c inset offsets are unstated; Fig. 3a lacks a minus sign on −0.5; Fig. 6a x-label lacks the subscript 4; the SI graphs differ from the SI table for one Y composition; Methods give about 4 days of reduction and the SI series 48 h.
- References: ref 20 identifier should be 2501.15929; refs 3 and 13 have wrong article numbers (13 also year); ref 39 writes composition as the La fraction.

## 6. References

Ref 39 supports the mixed-phase picture only as one of two models (A-04) and appears to be the source of the Pr-series values in Fig. 6c,d (ref_39). Ref 20 supports the introduction's mention of one ambient-pressure report, which contradicts the unqualified abstract sentence (ref_20). Ref 35 supports the parent-compound stripe transition (ref_35). Other references were checked for record only, or not at all.

## 7. Methods

Transport and LPNO susceptibility are a reasonable first demonstration. Gaps: no contact geometry or excitation current, no heating test, no susceptibility background or demagnetisation treatment, no oxygen content, no site occupancies, one STEM crystal, mixed transition criteria in Fig. 6 and no data availability statement.

## 8. What would settle the open questions

No Critical finding. Items 1–5 address the Major findings.

1. LYNO susceptibility with a background-subtracted diamagnetic onset and χ'' (I-1).
2. A consistent TDW table and spacer-volume derivation for both series (I-2).
3. A list of all crystals screened and susceptibility on both sides of the boundary (I-3).
4. Pulsed I–V (I-5) and angular dependence of Hc2 (I-4).
5. Oxygen-sensitive spectroscopy of the intergrowths and the crystals (I-6, I-7).
6. Scanning probes to locate the superconducting regions.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: Superconductivity only in a narrow boundary window | established in part |
| D-03: Phase diagrams collapse on spacer volume | established in part |
| E-09: Nucleation at phase boundaries is plausible | established (as a hypothesis) |
| F-02: Superconducting signatures in bulk LPNO | established |
| F-03: Superconducting signatures in bulk LYNO | established in part |
| F-04: Diamagnetism corroborates both systems | established in part |
| F-05: Low-fraction, non-percolative | established |
| F-06: Superconductivity is two-dimensional | established in part |
| F-07: Intergrowths observed; origin left open | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | LPNO composition is nominal | 1 | Supported | none | Medium |
| A-02 | LYNO composition from XRD | 1 | Supported | none | Medium |
| A-03 | Y sits only in spacer layers | 2 | Unsupported | Minor | High |
| A-04 | Stripe transition is percolative | 2 | Partially Supported | Minor | High |
| A-05 | Stripe transition suppressed faster by Y | 1 | Supported | none | High |
| A-06 | Re-entrant resistance from inhomogeneity | 2 | Supported | none | Medium |
| B-01 | Abrupt drops at 7 K and 15 K | 2 | Supported | none | High |
| B-02 | Field suppresses LPNO drop anisotropically | 2 | Supported | none | High |
| B-03 | Transport data determine Hc2(T) | 2 | Partially Supported | Minor | High |
| B-04 | LYNO anisotropy about 3 | 2 | Supported | none | Medium |
| B-05 | LPNO coherence length 6 nm | 2 | Supported | none | High |
| B-06 | Superconducting layer 10 nm thick | 2 | Partially Supported | Minor | High |
| B-07 | LYNO low-resistance state survives 14 T | 2 | Supported | none | High |
| C-01 | Susceptibility breaks at TC in both | 3 | Partially Supported | Major | High |
| C-02 | LPNO volume fraction about 2 % | 2 | Partially Supported | Minor | Medium |
| C-03 | LYNO volume fraction about 0.03 % | 3 | Unsupported | Major | High |
| C-04 | No in-plane-field diamagnetism, consistent with 2D | 2 | Supported | none | Medium |
| C-05 | Nonlinear I-V shows critical current | 2 | Partially Supported | Major | Medium |
| C-06 | dV/dI peaks vanish at TC | 2 | Cannot Evaluate | Minor | Medium |
| D-01 | Superconductivity only in a narrow boundary window | 3 | Partially Supported | Major | Medium |
| D-02 | Same TC across superconducting LPNO crystals | 2 | Supported | none | Medium |
| D-03 | Phase diagrams collapse on spacer volume | 3 | Partially Supported | Major | High |
| D-04 | Other structural parameters fail to unify | 2 | Unsupported | Minor | High |
| D-05 | Steric parameter modifies electronic structure | 2 | Partially Supported | Minor | Medium |
| E-01 | Surface superconductivity excluded | 2 | Unsupported | Minor | High |
| E-02 | Shielding saturates with reduction time | 2 | Partially Supported | Minor | High |
| E-03 | Oxygen-inhomogeneity origin excluded | 3 | Partially Supported | Major | Medium |
| E-04 | SC sensitive to oxygen in LPNO and LYNO | 2 | Partially Supported | Minor | High |
| E-05 | Intergrowths with n = 7, 31, 44 seen | 2 | Supported | none | High |
| E-06 | Thick intergrowths are square-planar | 3 | Unsupported | Major | Medium |
| E-07 | Phase-separated regions with Ni segregation | 2 | Unsupported | Minor | High |
| E-08 | Layer thickness falls in intergrowth range | 2 | Supported | none | High |
| E-09 | Nucleation at phase boundaries is plausible | 2 | Supported | none | Medium |
| F-01 | No bulk ambient-pressure nickelate superconductivity before | 2 | Contradicted | Minor | High |
| F-02 | Superconducting signatures in bulk LPNO | 3 | Supported | none | Medium |
| F-03 | Superconducting signatures in bulk LYNO | 3 | Partially Supported | Major | Medium |
| F-04 | Diamagnetism corroborates both systems | 3 | Partially Supported | Major | High |
| F-05 | Low-fraction, non-percolative | 2 | Supported | none | High |
| F-06 | Superconductivity is two-dimensional | 3 | Partially Supported | Major | High |
| F-07 | Intergrowths observed; origin left open | 3 | Partially Supported | Major | Medium |
| F-08 | Spacer engineering as a design tool | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Chen et al., Chem. Mater. 34, 4560 (2022), read as arXiv:2202.03479 | full_text | confirmed |
| C-002 | Puphal et al., arXiv:2209.12787 | full_text | confirmed |
| C-003 | Huo et al., arXiv:2501.15929 | full_text | confirmed |
| C-004 | Zhang et al., PNAS 113, 8945 (2016), read as arXiv:1601.03711 | abstract | confirmed |

## Appendix C: Limits of this review

- No raw data; values were read from figures (digitised pixels for Fig. 3b only).
- Most of the paper's references were checked by record only (no claim of this review rests on their content); refs 16, 17, 21 and 23 not at all. Checklist benchmarks for the technique-specific items were not verified.
- A web search returned the title of a third-party listing about this paper; it was not opened.
- No site occupancies, coordinates or spacer-volume calculation were available.
