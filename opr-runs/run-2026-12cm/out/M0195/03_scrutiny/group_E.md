# Group E: First-principles calculations

### E-01: finite calculated bulk AHC

**Check.** Fig. 4c shows a nonzero intrinsic σxy over ±0.5 eV, small (about −120 to +100 Ω⁻¹cm⁻¹ within ±0.05 eV) near E_F, with meshes 41-251 overlaid. The calculation is for a FM reference with U fixed at 6 eV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Summary:** Calculation shows a finite, small intrinsic value near E_F.

### E-02: calculated bulk value much smaller than measured

**Claim (verbatim).** "First-principles calculations yield a bulk Hall conductivity considerably smaller than the experimentally observed anomalous Hall effect" (Abstract, sentence 5; Conclusion)

**Internal evidence.** Near E_F |σxy| ≲ 100 Ω⁻¹cm⁻¹ (Fig. 4c); measured thin-flake σxy is 6×10⁵ and the 580-µm sample 5×10² Ω⁻¹cm⁻¹ at 8 T (Fig. S7c). The inequality holds by a wide margin.

**Literature.** The calculation gives only the intrinsic anomalous part; the measured number is the total Hall conductivity [C-002].

**Alternatives.** Chemical-potential shifts within ±0.5 eV (values up to about 400 Ω⁻¹cm⁻¹) do not close a gap of 10³.

**Standard practice.** Comparison with the extracted anomalous part would be needed to say anything about mechanism (P-22).

**Strongest reading.** The calculated intrinsic bulk value is far smaller than the measured total Hall conductivity of the thin samples.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4c; paper: Fig. S7c
- **Summary:** More than 1000 times between calculation and thin-flake data.

### E-03: surface-derived mechanism

**Claim (verbatim).** "further supporting a surface-derived mechanism" (Abstract, sentence 5; p. 3; Conclusion)

**Internal evidence.** The step is by elimination: the bulk intrinsic value is too small, so the signal is from the surface. No surface Hall conductivity is calculated, and the paper says the slab calculation does not show the surface states are responsible (p. 3). A surface Hall sheet conductance of 1×10⁷ e²/h (C-03) is beyond what any surface band can give.

**Literature.** Intrinsic anomalous Hall conductance of a two-dimensional band is its Berry phase in units of e²/h [C-002], of order unity per band.

**Alternatives.** Ordinary Hall effect in the measured total; a different effective current path or thickness in the flakes; extrinsic scattering in the bulk. Each gives a gap between intrinsic calculation and data without any surface.

**Standard practice.** Elimination needs the other explanations excluded (P-22, P-13).

**Strongest reading.** The data differ from the intrinsic bulk calculation; this does not point to the surface.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-03
- **Basis:** paper: Fig. 4c; paper: Sec. on first-principles; C-002
- **Would settle it:** Test the surface origin directly as under C-03, after ordinary Hall separation.
- **Summary:** A gap to the intrinsic calculation does not locate the signal at the surface.

### E-04: surface-weighted states in slab calculation

**Check.** Fig. S14 shows surface-weighted bands and surface spectral weight near E_F. Slab thickness and construction are not stated. The paper draws no quantitative conclusion from it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S14
- **Summary:** Slab plots show surface-weighted states.

## Group E summary

- Verdicts: 3 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
