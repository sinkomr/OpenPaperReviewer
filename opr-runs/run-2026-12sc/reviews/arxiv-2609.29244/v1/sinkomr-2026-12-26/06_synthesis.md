# Review of "Superconducting spin valve as a sensitive probe of spin-orbit coupling anisotropy"

| | |
|---|---|
| Paper | arXiv:2609.29244v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures the zero-bias conductance of an epitaxial Fe/MgO/V/MgO/Fe/Co junction while rotating an in-plane field. It finds an anisotropy of about 9 % below T_C, attributes it to interfering Rashba and Dresselhaus spin-orbit fields, extracts a Dresselhaus/Rashba ratio of 5 ± 1 %, ties the Dresselhaus term to interface dislocations, and proposes this as a method. The measurement itself holds up: the anisotropy is visible in the curves, appears at four fields, leaves the above-gap conductance flat and vanishes above T_C. The interpretation and the number are not yet established. The angular dependence differs from the model the number comes from (unequal lobes, shifted extrema); a perpendicular-field component from about 1.5–4.5° of tilt (the calibration used 1° steps) would give an effect of the same size and is not quantitatively excluded; and the ±1 % omits model uncertainties that are larger than it. A device remounted at 45° or 90° would settle the most important question.

**In plain language.** The authors turn a magnetic field around in the plane of a tiny layered superconducting device and see its electrical response change with direction. That observation looks solid. Whether it measures a particular quantum effect in the interfaces, and how strong that effect is, is not yet shown. A simple misalignment of the field could produce part of it.

## 2. What the paper establishes

- A layered epitaxial stack with visible periodic misfit defects (A-01, D-03), T_C = 4.6 K (A-02) and a film coherence length of 36 nm from the perpendicular critical field (A-06).
- A zero-bias conductance that depends on in-plane field angle while the above-gap conductance does not (B-01); larger-lobe maxima averaging 9.3 % over four fields, with a smaller second lobe (B-02); disappearance above T_C (B-03).
- A roughly half-size anisotropy in an S/F/F junction and nearly none in a V/MgO/Cr junction (B-04, B-05). The Cr control is informative.
- The model is fully written out and its parameter sensitivities are plotted, which is what allows the checks below.

## 3. Main problems

### 3.1 Critical

#### I-1: The spin-orbit origin is not isolated from the angular form and from field tilt (D-01, C-01, C-02, E-03, A-03)

The calculation gives a sin²φ curve with equal maxima at 90° and 270° (Fig. 3(e)). The data (Fig. 2(c)) have maxima near 135° and 290° that differ by a factor of 1.7–2.4, minima at 22–45° and 202°, and a sharp dip at 202° (4–6 % already at ±22.5°). The crystal direction of φ = 0 is not given, so the model axes cannot be tested.

The V film is far more sensitive to perpendicular than to in-plane field. From the paper's Figs. S8(b) and S3(f), 1° of tilt at 0.5 T changes G(0) by about 2–6 %, so 9–11 % corresponds to roughly 1.5–4.5° (order-of-magnitude estimate; the slopes were taken at other fields). The calibration found a 3.5° offset, used 1° steps and states no residual. A form a + b|sin(φ − φ0) + c| (tilt plus a fixed perpendicular offset) describes the 0.5 T points far better than the fixed-axis model; this is suggestive only, since it has more free parameters. Against a pure tilt origin: the Cr control is flat, the anisotropy does not grow in proportion to H, and the calibration minima are sharp in 1° steps, so a residual of 1° or less would explain only part of the effect.

The paper states that its minimal model omits crystal anisotropies and magnetization non-uniformities (p. 4) and offers a lattice twist or imperfect magnetization following for the asymmetry. That caveat does not carry through to the extracted ratio. Also, the model's 0° and 90° differ by 9.7 %, while the data at 0.5 T differ there by about 1 %.

The narrower statement supported is that there is a superconducting-state in-plane anisotropy to which spin-orbit coupling may contribute. The identification of spin-flip Andreev reflection (C-02) and the added evidence for triplet pairing (E-03) depend on this.

**Resolution:** remount a device rotated in the plane, recalibrate and repeat. A spin-orbit pattern rotates with the crystal; a coil or tilt artefact does not. Add a tilt series and state the crystal axes.

#### I-2: The value 5 ± 1 % and the method claim (C-05, E-01, C-03, C-04, C-07)

- **Lobe choice.** The model's lobes are equal; only the larger measured lobe is used. The smaller (4.6 %) gives β/α ≈ 2.4 %, the mean of both ≈ 3.6 %.
- **Thickness curves disagree.** Fig. 3(e) gives 9.7 % at β/α = 5 % "at d = ξ", but Fig. S5(a)/3(g) give about 7 % there; with those curves 9.3 % needs β/α ≈ 6.6 % (C-04).
- **Model length scale.** Fig. 3(g) places d = ξ at k_F d ≈ 1500, about 190 nm; the V layer is 40 nm (k_F d ≈ 320). Setting d/ξ from the measured 36 nm replaces the model's clean length with a dirty-film one without justification. Taken at k_F d ≈ 320, the model would need β/α well above 20 % (C-07). The clean length ħv_F/(πΔ) from the stated values is also about 195 nm.
- **Barrier strength.** Z was not determined for this sample, and the arXiv version of [46] describes the underlying barrier height as chosen. At β/α = 5 % the curve gives about 5.3, 10.8 and 2.8 % at Z = 1, 1.5 and 3; near the adopted value it changes less (C-03).
- **Error bar.** ±1 % reflects experimental scatter only.

No part of the paper tests the method against a known β/α, so "reliable" and "quantitatively validated" are not supported (E-01).

**Resolution:** compute at the physical thickness (or with disorder), fit the full angular curve, and give an error budget over Z, α, P and d, after I-1.

#### I-3: The dislocations are not shown to break fourfold symmetry (D-04, D-05)

A Dresselhaus-like term requires C2v. A misfit network on a cubic (001) interface is ordinarily square, with two equivalent ⟨100⟩ sets, which keeps C4v. Fig. 4 compares ⟨100⟩ with ⟨110⟩ views, which cannot show that [100] and [010] differ. The defects are real; their role as the origin is a hypothesis. It would be supported by plan-view imaging or anisotropic strain mapping showing inequivalent in-plane directions whose mirror axes coincide with the transport extrema, and ruled out by an isotropic network.

### 3.2 Major

All Major claims are part of I-1 (C-01, C-02, E-03, A-03), I-2 (C-03, C-04, C-07) or I-3 (D-05).

## 4. Minor and cosmetic points

- P "exceeding 0.7–0.8": the cited works give 0.7–0.8, or 0.68 (A-04).
- ΔG_N < 1 % cannot by itself show parallel alignment when the whole magnetoresistance is about 1 %; Fig. S1 is the better evidence (A-05).
- Coherence-peak modulation is under half the calculated size and offset in angle (B-06).
- Lobe-asymmetry explanations are untested (D-02).
- [51] concerns GaInAs/AlInAs interface roughness (D-06); [53] shows V/MgO dominance, not exclusivity (D-07).
- α = 4.6 eV Å² is one of several fitted values in [46] (C-06).
- Applicability to other geometries is untested (E-02).
- Calibration field is 0.3 T in the Fig. S3 caption and 1 T in the text.
- Bias for the R(T) data: ≈ 0.5 mV (Fig. 1) against 2 nA, "≈ 10 µV" (SM II); 2 nA × 52 kΩ ≈ 0.1 mV.
- F1/F2 labels are swapped between main text and SM I; "1NEWREF" and "NEWREF" remain in SM IX; [59] repeats [1]; "orbitroncis"; "quatitative".
- The arXiv listing abstract reads "5 %" where the PDF has "5 ± 1%".

## 6. References

[46], [41] and [48] support the model and mechanism, [46] only in part for the parameter values: α is one of several fits and the barrier height is chosen (arXiv versions read). [53] and [51] support narrower statements than cited. [42] and [43] support P ≈ 0.7. [4] supports the background on triplet signatures. [47] is a loose match: one spectrum is described as asymmetric, with no analysis of coherence-peak bias asymmetry. [50] could not be judged from its abstract, which does not mention dislocations.

## 7. Methods

Sound: the above-T_C and above-gap controls, the Cr junction, structural imaging, and openly plotted model sensitivities. Gaps: residual field tilt, differentiation and G(0) rule, propagation of model uncertainty, a C2v test in microscopy, device statistics, and no data or code availability statement.

## 8. What would settle the open questions

1. **Rotated remount** of a device with recalibration (smallest set for I-1, with item 2).
2. **Tilt series** of the φ sweep at ±1° and ±2°, with fitted residual.
3. Crystal directions of the magnet axes, and theory–data overlay.
4. **Model at the physical d** (or with disorder) and resolution of the Fig. 3(e)/S5(a) conflict, with an error budget (I-2).
5. **Plan-view strain or dislocation anisotropy** along [100] and [010] (I-3).
6. All measured devices reported, including the 12.5 % one; data and code deposited.
7. A junction of known or deliberately different in-plane symmetry as a validation.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: G(0) anisotropic, G_N not | established |
| B-02: asymmetric anisotropy, 9.3 ± 0.8 % highest | established |
| B-03: vanishes above T_C | established |
| C-02: spin-flip AR is the primary source | established in part |
| C-05: D-SOC is 5 ± 1 % of R-SOC | not established |
| D-01: caused by Rashba–Dresselhaus interference | not established |
| D-04: dislocations are the origin of D-SOC | not established |
| E-01: effective method to disentangle | not established |
| E-03: further evidence of triplet pairing | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | STEM confirms structure and epitaxy | 1 | Supported | none | High |
| A-02 | T_C = 4.6 K | 1 | Supported | none | High |
| A-03 | Field-plane calibration | 2 | Partially Supported | Major | Medium |
| A-04 | Spin polarization above 0.7–0.8 | 1 | Partially Supported | Minor | High |
| A-05 | ΔG_N < 1 % shows parallel magnetizations | 1 | Partially Supported | Minor | Medium |
| A-06 | ξ = 36 ± 2 nm | 1 | Supported | none | High |
| B-01 | G(0) depends on φ, G_N does not | 2 | Supported | none | High |
| B-02 | Asymmetric uniaxial anisotropy, highest value 9.3 ± 0.8 % | 2 | Supported | none | High |
| B-03 | Anisotropy weakens with T and vanishes above T_C | 2 | Supported | none | High |
| B-04 | S/F/F shows a similar anisotropy, half as large | 2 | Supported | none | Medium |
| B-05 | Nearly absent in S/AF junctions | 2 | Supported | none | Medium |
| B-06 | Coherence peaks reproduce the predicted modulation | 2 | Partially Supported | Minor | High |
| C-01 | Model MAAR is similar to experiment | 2 | Partially Supported | Major | High |
| C-02 | Spin-flip Andreev reflections are the primary source | 2 | Partially Supported | Major | Medium |
| C-03 | Result depends only moderately on P and Z | 2 | Partially Supported | Major | Medium |
| C-04 | d = ξ was used for Fig. 3(a)–(f) | 1 | Contradicted | Major | High |
| C-05 | D-SOC is 5 ± 1 % of R-SOC | 2 | Unsupported | Critical | High |
| C-06 | α = 4.6 eV Å² from Ref. [46] | 1 | Partially Supported | Minor | Medium |
| C-07 | Measured ξ justifies d ≈ ξ in the model | 2 | Unsupported | Major | Medium |
| D-01 | Anisotropy arises from interfering Rashba and Dresselhaus fields | 2 | Unsupported | Critical | Medium |
| D-02 | Origin of the lobe asymmetry | 2 | Unsupported | Minor | Medium |
| D-03 | Dislocation network along ⟨100⟩, 5–7 nm spacing | 1 | Supported | none | Medium |
| D-04 | Mismatch defects are the origin of D-SOC | 2 | Unsupported | Critical | Medium |
| D-05 | STEM confirms strain lowering the symmetry to C2v | 2 | Unsupported | Major | Medium |
| D-06 | Defects and disorder previously linked with D-SOC | 1 | Partially Supported | Minor | Medium |
| D-07 | V/MgO is the only SOC-active region | 2 | Partially Supported | Minor | Medium |
| E-01 | An effective method to disentangle R-SOC and D-SOC | 3 | Unsupported | Critical | High |
| E-02 | Applicable to F/S/F, S/F/F, S/F, S/F/S, vertical or lateral | 2 | Unsupported | Minor | High |
| E-03 | Further evidence of spin-triplet pairing | 2 | Partially Supported | Major | Medium |
| E-04 | Disentangling the SOC components matters | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Martínez et al. 2020, [46] | full_text (arXiv) | confirmed |
| C-002 | Högl et al. 2015, [48] | full_text (arXiv) | confirmed |
| C-003 | Costa and Fabian 2021, [41] | full_text (arXiv) | confirmed |
| C-004 | Tuero et al. 2026, [4] | full_text (arXiv) | confirmed |
| C-005 | González-Ruano et al. 2025, [53] | full_text | confirmed |
| C-006 | Martínez et al. 2018, [42] | full_text (arXiv) | confirmed |
| C-007 | González-Ruano et al. 2020, [43] | full_text (arXiv) | confirmed |
| C-008 | Yang et al. 2021, [51] | abstract | confirmed |
| C-009 | Serin et al. 2009, [50] | abstract | unverified |
| C-010 | Kalcheim et al. 2015, [47] | full_text (arXiv) | confirmed |

## Appendix C: Limits of this review

- [46], [41], [48], [4], [42], [43], [47] read as arXiv versions; published versions not opened. [50] and [51] read as abstracts only (publisher and repository copies not reachable). The supplement of [53] was not opened.
- Values from figures were read by eye or from pixel positions (about ±0.3 %). The fits in I-1 use those values.
- The tilt estimate uses slopes measured at other in-plane fields.
- The scattering model was not re-run; no code or data are available.
- The benchmark sources of the core checklist cards were not reopened and no finding rests on them.
- The k_F d argument relies on Fig. 3(g)'s top axis and the stated k_F.
