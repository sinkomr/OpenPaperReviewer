# Phase 3: Group B, Transmission, refractive index and comparisons

### B-01: Pristine film constants

**Claim (verbatim).** "The pristine film has a refractive index of about 1.53 and an absorption coefficient of about 13 cm−1 at 1 THz" (Abstract; Sec. 3; Sec. 4)

**Internal evidence.** Curve values at 1 THz: n = 1.533, κ = 0.0302, α = 12.8 cm−1, matching Table 2. |T|² recomputed from n, κ and d (two Fresnel factors and exp(−4πνκd/c)) is 0.678 against 0.677 plotted.

**Literature.** Table 2 transcribes ε1 = 2.56 at 1 THz for bulk PMMA from [19] (n ≈ 1.60); the abstract of [19] does not give this value [C-004]. Other literature values in Table 2 were not verified from their sources.

**Alternatives.** A thickness error of 20 µm moves n by ±0.045, which the paper states.

**Standard practice.** One film; no replicate (P-13).

**Strongest reading.** As written, for this film at this spot.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 2, Fig. 3
- **Summary:** Figures, table and transmittance are mutually consistent and close to reported values for PMMA.

### B-02: Index of the doped films

**Claim (verbatim).** "Incorporating the complex lowers the refractive index to about 1.34 and 1.28 at 1 and 10 wt%, with most of the reduction already at 1 wt%." (Abstract; Sec. 3.1; Sec. 4)

**Internal evidence.** The values follow from the measured delays and Table 1 (curve values 1.353 and 1.270 at 1 THz). Every value rests on d: restoring n = 1.53 would need d = 132 µm instead of 205 µm (1 wt%) and 66 µm instead of 124 µm (10 wt%), far outside ±20 µm, so a random error of the stated size cannot explain the result, but a systematic one (A-01) could. If instead the thicknesses are right, a Lorentz–Lorenz estimate, (n²−1)/(n²+2) proportional to density, gives the doped films densities of 0.68 and 0.57 of the pristine film: voids of about 32% and 43%. A 1 wt% additive producing a third of void volume needs independent evidence; residual acetone or water, or bubbles from casting, would be film-preparation effects, not effects of the complex as such.

**Literature.** Effects of low filler content on PMMA have been reported for BN nanotubes, raising n rather than lowering it, per the present paper's account; the abstract of that work speaks only of a significant effect [C-005].

**Alternatives.** Porosity; thickness bias; film-to-film casting variability (no replicate pristine or doped films). None is tested.

**Standard practice.** Replicate films per composition and a density measurement (P-13, P-18). Transparency in the visible would constrain pore size, but transmittance of these films is not shown.

**Authors' reply considered.** Thickness was measured at the probed centre (Sec. 2.1), and the pristine index agrees with literature. That agreement checks the pristine film only; the doped films have no independent check.

**Strongest reading.** The three films measured have apparent indices 1.53, 1.34 and 1.28 when their micrometer thicknesses are used.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1, Table 2, Fig. 3(c); Sec. 2.1
- **Would settle it:** Cast several films per composition, measure mass density, and repeat n extraction.
- **Summary:** Holds as apparent indices of three particular films given micrometer thicknesses; one film each, and porosity or thickness bias are not excluded as causes.

### B-03: Changes exceed measurement uncertainty

**Claim (verbatim).** "Incorporating the Eu(III) complex changes this response well beyond the measurement uncertainty, even at the lowest concentration." (Sec. 4, p.12)

**Internal evidence.** For n and for κ below 1 THz the separations are many times the plotted bands. The bands contain only δd (A-03). Film-to-film scatter, which the large spread in (n−1)d at equal cast mass suggests could be substantial (A-01), is not measured.

**Alternatives.** Casting variability alone.

**Standard practice.** At least two or three films per composition (P-13).

**Strongest reading.** The three films differ from each other by more than the thickness-reading uncertainty.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-02
- **Basis:** paper: Sec. 2.1–2.2, Figs. 3–4
- **Would settle it:** Replicate films and remounted measurements.
- **Summary:** The differences exceed the thickness-reading band, which is the only uncertainty evaluated; reproducibility between films is unknown.

### B-04: Pristine α at the low end of literature

**Claim (verbatim).** "At 1 THz, α of the pristine film is about 13 cm−1 , at the lower end of the range reported for PMMA, from about 13 to 23 cm−1 [14, 15, 27] (Table 2)." (Sec. 3.2, p.8; Sec. 4)

**Internal evidence.** Table 2 gives for [16] at 1 THz ε1 = 2.63, tan δ = 0.022, so ε2 = 0.058, n = 1.62, κ = 0.018 and α = 4πνκ/c ≈ 7.5 cm−1. The same conversion reproduces [16]'s listed 2.5 and 22 cm−1 at 0.5 and 2 THz. Page 10 itself says the [16] sample has lower absorption. The quoted 13–23 range omits [16]; with it the values span about 7.5–23 (a factor of 3, against "almost a factor of two" on p.2) and 13 is not at the lower end.

**Literature.** [16] was not reached [C-008]; this rests only on the paper's transcription.

**Alternatives.** A transcription error in the tan δ row.

**Strongest reading.** 13 cm−1 is within the reported range.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 2, p.10
- **Would settle it:** Check Ref. [16] and state the full range.
- **Summary:** The paper's own Table 2 data for Ref. [16] imply about 7.5 cm−1 at 1 THz, below the pristine film.

### B-05: Dispersion of doped films

**Check.** Curve ranges: 1 wt% 1.303–1.355 (0.052), 10 wt% 1.268–1.300 (0.032), pristine 1.474–1.538 (0.064). "About 0.05 or less" holds.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 3(c)
- **Would settle it:** Quote the spans.
- **Summary:** The 1 wt% curve spans 0.052; the pristine span is 0.064.

### B-06: Raw transmittance, 10 wt%

**Check.** Read from the vector curve of Fig. 3(b): 0.534 at 3.29 THz, 0.436 at 5 THz. The minimum position is as stated.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 3(b)
- **Would settle it:** Correct to about 0.53, within the band region.
- **Summary:** The plotted curve reaches 0.53 at 3.3 THz and 0.44 at 5 THz.

### B-07: Transmittance order above 1.5 THz

**Check.** From Fig. 3(b) the pristine transmittance exceeds the 1 wt% one up to 1.89 THz and again above 4.94 THz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 3(b)
- **Would settle it:** State the crossing frequency.
- **Summary:** The 1 wt% and pristine curves cross at 1.89 THz, not 1.5 THz.

## Group B summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02
- Registry changes made in this phase: none
