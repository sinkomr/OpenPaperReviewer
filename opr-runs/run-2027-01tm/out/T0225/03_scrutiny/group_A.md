# Group A: Samples and structure

### A-01: (00l) reflections

**Check.** Fig. 1b shows (001)/(002) film intensity for SL5 and a (002) peak for bare SNO near 45°. No separate LFO peak from the 5 nm layer is resolved in SL5, only a broad shoulder, so c-axis growth of LFO rests on the thicker bare film and the φ scan. The left segment of the 2θ axis is wrong: STO (001) is drawn near 25.6° where Cu Kα and a = 3.905 Å give 22.75°.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1b
- **Would settle it:** Replot with a correct axis and a fit or simulation that locates the LFO peak.
- **Summary:** SNO orientation shown; LFO peak not resolved in SL5; low-angle axis mis-scaled.

### A-02: fourfold φ scans

**Check.** Fig. 1c shows four reflections 90° apart, aligned with STO, for SNO and LFO. This is what cube-on-cube epitaxy gives. It does not measure in-plane lattice constants, so it says nothing about strain.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** φ scans show the stated in-plane alignment.

### A-03: c-axis parameters

**Check.** The values are printed in nm; they must be Å (4.10 nm is not a perovskite c axis). The bare SNO (002) peak at 45.0° gives c ≈ 4.03 Å and the SL5 shoulder at 44.3° gives ≈ 4.09 Å, but no LFO peak at 4.03 Å is resolved. For a coherently strained film of a = 3.93 Å on 3.905 Å, elastic theory (assumed Poisson ratio 0.3) gives c ≈ 3.95 Å, not 4.03 Å.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III A p. 4; Fig. 1b
- **Would settle it:** Peak fits with uncertainties and a reciprocal-space map.
- **Summary:** Units wrong; the LFO value has no resolved peak in Fig. 1b.

### A-04: conduction confined to SNO

**Claim (verbatim).** "The insulating nature of LFO ensures that charge transport is primarily confined to the SNO in SNO/LFO bilayer." (Sec. I, p. 2)

**Internal evidence.** Asserted from LFO being insulating. No transport of bare LFO, of STO after the same process, or of any substrate control is reported. An insulating LFO layer does not keep the STO substrate insulating: SNO is grown at 650 °C and 2×10⁻⁶ mbar. Sheet resistance implied by ρ0 = 0.102 µΩ cm and 9 nm is about 0.11 Ω per square. Order-of-magnitude checks (calculation): with n ~ 1×10²⁷ m⁻³ and µ ~ 1 m²/Vs, k_F = (3π²n)^(1/3) = 3.1×10⁹ m⁻¹ and the mean free path ħk_F µ/e ≈ 2 µm, about 200 film thicknesses. With B in plane the cyclotron radius ħk_F/(eB) is ≈ 0.4 µm at 5 T, about 45 film thicknesses, so a 9 nm layer cannot complete the orbits that an orbital MR needs; yet Fig. 4b shows 865 % for in-plane transverse B. Lowering n to 1.5×10²⁴ m⁻³ still gives ≈ 47 nm.

**Literature.** Herranz et al. find that oxides grown on STO at low oxygen pressure give high-mobility, three-dimensional conduction from oxygen vacancies in the substrate [C-001]. Oka et al. suggested that a 1 µΩ cm value at 40 K for SNO on STO came largely from the substrate [C-002]. Ok et al. argue the opposite for their SNO/STO films, using an STO-on-STO control that was insulating [C-003], and Zhang et al. attribute large MR there to the heterostructure [C-004].

**Alternatives.** Parallel or dominant conduction in reduced STO: not excluded by anything in the paper. Thickness used for ρ wrong or not the conducting thickness: same. Film conduction with very specular surfaces: would not account for the in-plane-field MR.

**Standard practice.** P-11 and P-3: same-condition control, post-annealing, film removal, or a KTaO3/LSAT reference. None is given. This is needed, not optional.

**Strongest reading.** A conducting layer on the SNO/LFO/STO stack was measured; where in the stack the current flows is not shown.

**Reply considered.** The LaFeO3 underlayer (5 or 22 nm) separates SrNbO3 from the substrate and might limit its reduction; no measurement tests this, and the SL22 and bare-SrNbO3 data that could bear on it are in the unavailable supplement.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Sec. I p. 2, Figs. 2a and 4b; C-001; C-002
- **Would settle it:** Transport of an STO (and LFO/STO) substrate taken through the same growth sequence, or the MR after mechanically removing the film.
- **Summary:** Nothing excludes substrate conduction, and the in-plane-field MR is hard to reconcile with a 9 nm conductor.

## Group A summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: none
