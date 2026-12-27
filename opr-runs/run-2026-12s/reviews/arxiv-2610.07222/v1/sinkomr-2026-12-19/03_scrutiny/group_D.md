# Group D: Electrical properties

### D-01: Linear I–V response

**Check.** Fig. 8 shows current against applied voltage over ±5 V, dark, room temperature, for all 12 films; every curve is a straight line through the origin to within the plotting resolution (slight curvature in S1 read at the ±10 % level). Currents are of order 10⁻¹¹–10⁻¹⁰ A. The slope readings agree with Table 4: for D1, 4.5 V gives about 1.1×10⁻¹⁰ A, i.e. 4×10¹⁰ Ω (my reading, ±15 %), as listed. A linear response is what the claim says; the label "ohmic" applies to the film plus contacts as measured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 8 shows linear I–V over ±5 V for all films, in agreement with the resistances in Table 4.

### D-02: Negligible Schottky barrier at the electrodes

**Claim (verbatim).** "This linearity suggests a negligible Schottky barrier at the interface between the metal electrodes and the semiconductor thin films." (Sec. 4.4, p. 9)

**Internal evidence.** The paper does not name the electrode metal, geometry or deposition, and does not describe a contact test. The method is described as a "four-probe configuration" (Sec. 3, p. 5), and a four-probe arrangement is used to remove the contact contribution, so it carries no information on a contact barrier. If the plotted voltage is the voltage applied across a two-terminal sample (the axis says "Applied voltage"), linearity at ±5 V for films of 4–7×10¹⁰ Ω shows that the film resistance dominates any contact voltage drop, which is a statement about the total, not about a barrier's absence. The statement is therefore not supported by either reading of the set-up.

**Alternatives.** A contact barrier that is small against 10¹⁰ Ω; a leakage path; probe contact on a rough film surface.

**Standard practice.** Contact quality is shown by two-terminal against four-terminal comparison, by transmission-line patterns, or by an I–V at several spacings (P-6, P-28).

**Strongest reading.** The I–V curves are linear; their resistance is much larger than any plausible contact resistance, so contacts do not limit the measurement. A barrier is not examined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3 p. 5, Sec. 4.4 p. 9; Fig. 8 axis label
- **Would settle it:** Contact material, probe layout, and an I–V at two probe spacings or a transmission-line test.
- **Summary:** Electrodes are not described; linearity of a 10¹⁰ Ω film does not test a contact barrier.

### D-03: ρ about 10⁷ Ω·cm and σ about 10⁻⁸ S/cm

**Claim (verbatim).** "The resistivities of all the investigated thin films were found to be of the order of 10⁷ Ω · cm (Table 4), while their electrical conductivities were of the order of 10⁻⁸ S · cm⁻¹" (Sec. 4.4, p. 10)

**Internal evidence.** Table 4 gives ρ = 2.79–6.70×10⁷ Ω·cm and σ = 1.49–3.59×10⁻⁸ S/cm. σ = 1/ρ holds in every row (recomputed from Table 4 to three figures). The resistance is measured (Fig. 8, D-01), but ρ depends through Eq. 7, ρ = (π/ln 2)(V/I) t, on a thickness the paper does not report (C-05), and that thickness exceeds the source-mass bound by 7–13 times; if t is smaller by that factor, ρ falls to about 3×10⁶ Ω·cm or lower and σ rises to 10⁻⁷ S/cm or more. Eq. 7 is the thin-film form for collinear equally spaced probes with V measured between the inner probes and I passed through the outer pair (C-009, metadata only; recollection); Fig. 8 is labelled "Applied voltage", and the probe spacing, correction factors and sample size are not given. At R = 3–7×10¹⁰ Ω, the input impedance of the voltmeter (typically of order 10¹⁰ Ω; recollection) is comparable to the sample, so a four-point measurement is hard to make. No blank glass slide was measured. The three materials, with gaps from 1.54 to 2.08 eV and one amorphous, have σ within a factor of 2.4 of each other (1.49–3.59×10⁻⁸ S/cm), which is also what a common leakage path (substrate surface, fixture, humid air) at 10⁻¹¹–10⁻¹⁰ A would give. This is an alternative, not shown.

**Literature.** No source needed beyond the formula's origin (C-009, metadata only).

**Alternatives.** Substrate and fixture leakage; surface conduction; wrong thickness; contact effects (D-02). Only the first is testable from the paper: it is not tested.

**Standard practice.** State probe geometry and correction factors, include a blank substrate, report ρ with the thickness and its uncertainty, and measure at a second probe spacing (P-3, P-4, P-6, P-28).

**Strongest reading.** The films' resistance between the probes is 3–7×10¹⁰ Ω. ρ of the order of 10⁷ Ω·cm follows if t is 1–2 µm, which the mass balance questions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: Table 4 (p. 11), Eq. 7 (pp. 9–10), Fig. 8 (p. 10), Sec. 4.2 and Table 1 for t
- **Would settle it:** Resistance of a blank glass slide under the same fixture, and ρ with a stated thickness for one film.
- **Summary:** R is measured and σ = 1/ρ holds; the absolute ρ rests on an unreported thickness and a leakage path is not excluded.

### D-04: Electrical characterisation confirms semiconducting nature

**Check.** The electrical evidence is a room-temperature conductivity of about 10⁻⁸ S/cm for every film. This value lies between metals and insulators by itself, and one room-temperature number cannot separate a semiconductor from an insulator or a leakage-limited film (no T-dependence, no carrier type, no gap from transport). The optical gaps of 1.5–2.1 eV (C-09) do indicate semiconductors, but that is not an electrical result. The text's wording in Sec. 4.4 ("consistent with the semiconducting nature") is supported; the abstract's "confirmed" is stronger.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-03
- **Would settle it:** σ against temperature for one film of each material, and a blank-substrate control.
- **Summary:** σ ≈ 10⁻⁸ S/cm is consistent with high-resistivity semiconductors; it does not by itself confirm a semiconductor.

### D-05: Highest conductivity at D3, S1, B1

**Check.** Table 4 and Fig. 9 give σ(D1–D4) = 2.82, 2.51, 3.27, 2.94; σ(S1–S4) = 3.59, 3.16, 3.04, 3.29; σ(B1–B4) = 2.19, 1.92, 1.49, 2.15 (×10⁻⁸ S/cm). The highest in each series is D3, S1 and B1, as stated. Table 4 labels the 3.27 row "D4" (and then again "D4" for 2.94); Fig. 9a shows 3.27 at D3. The ranking rests on single measurements with no uncertainty (see D-06).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The stated maxima match Table 4 and Fig. 9, with a D3/D4 mislabel in Table 4.

### D-06: Conductivity strongly depends on SSD

**Claim (verbatim).** "These results indicate that the electrical conductivity of the thin films is strongly influenced by the SSD." (Sec. 4.4, p. 11; Conclusion: "showed a clear dependence on the SSD", p. 11)

**Internal evidence.** Max/min of σ across the four SSDs is 1.30 (CdTe), 1.18 (CdSe) and 1.47 (Sb2S3); the series are non-monotonic (D: 2.82, 2.51, 3.27, 2.94; S: 3.59, 3.16, 3.04, 3.29; B: 2.19, 1.92, 1.49, 2.15; ×10⁻⁸ S/cm), with sample standard deviations of 0.31, 0.24 and 0.32 (my calculation), i.e. 7–17 % of the mean (CdTe 11 %, CdSe 7 %, Sb2S3 17 %). The resistance, in contrast, rises monotonically in every series (Table 4: D 3.97→7.09, S 3.12→5.46, B 4.33→7.46 ×10¹⁰ Ω, factors 1.8, 1.75, 1.7 from 15 to 24 cm), which follows from the thickness falling (R = ρ ln 2/(π t)). The conductivity values are the ratio of two trends, R(SSD) and t(SSD), and the one that is not shown (t) carries no uncertainty; for B4 the thickness used is 34 % below B3's, while R is 6 % higher, so the σ of B4 is as sensitive to t as its change itself. No film was repeated, no uncertainty is given, and Fig. 9 joins categorical sample codes with lines.

**Literature.** None needed.

**Alternatives.** Film-to-film scatter at a fixed SSD of the same size (not measured); thickness errors; leakage (D-03); humidity; contact variation.

**Standard practice.** A dependence needs a monotonic or modelled trend larger than the reproducibility between nominally identical films, with the thickness's uncertainty propagated (P-3, P-4, P-19, P-20, P-22).

**Strongest reading.** In all three materials, resistance increases with SSD by a factor of about 1.7–1.8 (as expected for thinner films), while conductivity varies by 18–47 % without a monotonic trend and without an uncertainty that allows the variation to be told from scatter.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: Table 4 (p. 11), Fig. 9 (p. 10)
- **Would settle it:** σ for at least three nominally identical films at each of two SSDs, with the thickness and its uncertainty, to give the reproducibility against which a change can be judged.
- **Summary:** R rises with SSD as thickness falls; σ varies by ≤ 47 % non-monotonically, with no uncertainty or replicate.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-06
- Registry changes made in this phase: none
