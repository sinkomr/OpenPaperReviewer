# Group C: Zero-field µSR

### C-01: KT × exponential describes ZF data

**Check.** Fig. 2a: curves follow the 0.01 K and 2 K data. With σ = 0.20 µs⁻¹, Λ = 0.072 µs⁻¹ I reproduce the 0.01 K curve at 2, 4 and 8 µs to within reading error. No χ² is given (note, P-7).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Model reproduces the plotted spectra.

### C-02: onset of the spontaneous fields

**Claim (verbatim).** "Zero-field µSR reveals spontaneous internal magnetic fields below Tc ≈ 1.6 K" (Abstract; Sec. III.B, Fig. 2b)

**Internal evidence.** σZF clearly rises: 0.108 → 0.202 µs⁻¹ (FLAME, Fig. 2b) and ≈ 0.105 → 0.16–0.17 µs⁻¹ (DOLLY, Fig. S2b). Most of the rise is below ≈ 1 K, where the paper's free-Λ fit line kinks (≈ 0.95 K); the DOLLY guide kinks at ≈ 1.25 K. A weaker elevation reaches higher: with Λ fixed, FLAME points at 1.0–1.2 K sit ≈ 0.013 µs⁻¹ above the 1.4–1.7 K level (about an eighth of the total rise), and the PCA scores (Fig. 2c, not discussed in the text) change continuously up to ≈ 1.4 K. With Λ free the 1.0–1.2 K excess is only ≈ 0.007 µs⁻¹. Zero-field Tc is ≈ 1.5 K (Fig. S1) and even the 60 G transition is ≈ 1.05 K (Fig. 1c). The text calls this an increase 'below Tc', fits no onset temperature and does not discuss the difference.

**Literature.** In the reference cases the onset coincides with Tc: Sr2RuO4, including a sample with reduced Tc [C-001], and LaNiGa2 [C-002].

**Alternatives.** A second transition inside the superconducting state (possible for two order parameters); a low-temperature magnetic or nuclear/muon-site effect unrelated to Tc; poor thermometry (made unlikely by the TF transition landing where Hc(T) predicts).

**Standard practice.** Onset compared with Tc measured on the same piece in zero field, with a fitted onset temperature and uncertainty (P-8).

**Strongest reading.** Additional static relaxation appears inside the superconducting state, mostly below about 1 K, with a weak, analysis-dependent part up to about 1.3–1.4 K. An onset at Tc is not demonstrated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, Fig. 2c, Fig. S2b, Fig. S1, Fig. 1c; C-001; C-002
- **Would settle it:** Dense ZF scan from 0.8 to 1.8 K with Tc measured on the same pellet in the µSR cryostat.
- **Summary:** Most extra relaxation sets in below ≈ 1 K; a weak elevation reaches ≈ 1.3 K; onset at Tc ≈ 1.5 K is not demonstrated.

### C-03: direct evidence for TRSB

**Claim (verbatim).** "providing direct evidence for time-reversal symmetry breaking" (Abstract; Sec. I, III.B)

**Internal evidence.** Support: a rise in static relaxation, seen on two spectrometers, decoupled by longitudinal field. Gaps: an onset at Tc is not demonstrated (C-02); the two instruments differ in onset (0.95 vs 1.25 K) and in σZF near 0.27 K (≈ 0.19 vs ≈ 0.16–0.17 µs⁻¹); the size is several times that of established cases (C-06); no magnetometry or impurity limit.

**Literature.** The standard argument for TRSB is that the field is tied to superconductivity, onset at Tc [C-001], [C-002].

**Alternatives.** Dilute or nuclear-moment magnetism freezing near 1 K (not excluded, C-10); trapped flux (made unlikely by 5 µT compensation); muon hopping changing the nuclear width; a second superconducting transition that does break TRS.

**Standard practice.** Onset at Tc on the same sample; fit of an onset temperature; check of compensation and history (P-8, P-9, P-10).

**Strongest reading.** The ZF data are suggestive of spontaneous fields in the superconducting state; attribution to TRSB of the superconducting order parameter is not yet secured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, Fig. S2b; C-001; C-002; C-003
- **Would settle it:** Show the onset tracks Tc (e.g. a second batch or field-reduced Tc), or find the second transition thermodynamically.
- **Summary:** Suggestive, but onset, instrument agreement and size are unexplained.

### C-04: value of Tc in the abstract

**Check.** Sec. II gives Tc ≈ 1.5 K from ρ and C, and Fig. S1 shows ≈ 1.5 K; prior work gives 1.48–1.5 K [C-007]. In Fig. S1b,c the transition begins near 1.55–1.6 K, so 1.6 K can be read as an onset; it is not the value the text quotes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II, Fig. S1
- **Would settle it:** State one Tc and its definition.
- **Summary:** 1.6 K is at most the transition onset; the paper elsewhere gives 1.5 K.

### C-05: size of the spontaneous field

**Claim (verbatim).** "using Bspont = 2∆σZF /γµ , yielding (Bspont ≈ 0.152 mT)" (Sec. III.B, p. 4 (the radical sign is lost in text extraction))

**Internal evidence.** With γµ = 851 µs⁻¹/T and Δσ = 0.202 − 0.108 = 0.094 µs⁻¹: √2 Δσ/γµ = 0.156 mT (reproduces 0.152). The prefactor is not derived. Treating electronic and nuclear widths as independent gives √(0.202² − 0.108²)/γµ = 0.20 mT; DOLLY (Δσ ≈ 0.06) gives ≈ 0.10 mT. SM quotes γµ = 135.53 MHz/T, which is γµ/2π.

**Literature.** Other works use Δλ/γµ or similar [C-003].

**Alternatives.** Not applicable: a conversion.

**Standard practice.** Uncertainty and the model behind the prefactor (P-2).

**Strongest reading.** A field of order 0.1–0.2 mT.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III.B, Fig. 2b, Fig. S2b
- **Would settle it:** Quote a range with the conversion model.
- **Summary:** Order of magnitude holds; value is convention- and instrument-dependent with no uncertainty.

### C-06: comparison with other TRSB superconductors

**Claim (verbatim).** "This spontaneous field is comparable in magnitude to those reported for several established TRSB superconductors, including Sr2 RuO4 [44] and multiband iron-based superconductors [45]" (Sec. III.B, p. 4)

**Internal evidence.** 0.152 mT is the comparison value.

**Literature.** Sr2RuO4: 0.05 mT [C-001] and 0.031(2) mT [C-003]. Ba1−xKxFe2As2: ≈ 0.01 mT (0.1 Oe) [C-004]. The ratios are about 3–5 and 15.

**Alternatives.** Conventions differ (C-05); even Δσ/γµ = 0.11 mT stays well above both.

**Standard practice.** State the factor and discuss why it is large (P-10, P-5).

**Strongest reading.** The field is larger than in the two cited systems.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; C-003; C-004
- **Would settle it:** Quote the literature values beside this one.
- **Summary:** It is 3–15 times the values in the cited kinds of system.

### C-07: no long-range order

**Check.** Fig. 2a shows no oscillation down to 0.01 K; 'within the sensitivity of the measurement' is stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** No precession is visible.

### C-08: LF decoupling shows static fields

**Check.** Fig. 2a: at 20 mT the 0.01 K asymmetry is flat; DOLLY at 9 mT likewise (Fig. S2a). Both fields exceed the ≈ 0.2 mT internal width by far, so this shows the relaxation is static or slow on the muon timescale. The in-panel legend of Fig. 2a swaps the labels of the zero-field and LF data relative to the caption.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Flat LF spectra show quasi-static origin.

### C-09: hump in ΛZF 'around Tc'

**Claim (verbatim).** "A broad hump in λZF around Tc , as shown in Fig. 2(b), is also observed" (Sec. III.B, p. 4)

**Internal evidence.** Fig. 2b: ΛZF has a broad maximum ≈ 0.087 µs⁻¹ at 0.7 K and is back near its base value by ≈ 1.1–1.3 K. Tc is 1.5 K (1.6 K in the abstract). ΛZF and σZF are correlated in this model.

**Literature.** The paper cites analogues [46]–[48]; their content was not read, so no comparison is made.

**Alternatives.** Parameter correlation between Λ and σ.

**Standard practice.** Fit correlation or global fit (P-7).

**Strongest reading.** A broad hump centred near 0.7 K, inside the superconducting state.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Would settle it:** Show the hump with σZF globally constrained.
- **Summary:** The maximum is near half Tc, not at Tc.

### C-10: LF test excludes impurities

**Claim (verbatim).** "the decoupling of the additional ZF relaxation under a weak longitudinal field supports an intrinsic origin of the observed relaxation and argues against extrinsic effects such as dilute magnetic impurities" (Sec. III.B, p. 4)

**Internal evidence.** The only argument is that a weak LF removes the relaxation.

**Literature.** LF decoupling separates static from fluctuating fields [C-001]; it does not identify what produces a static field.

**Alternatives.** Frozen or slowly fluctuating dilute moments, or nuclear/muon-site effects, are also decoupled by 9–20 mT. The authors could reply that the extra width is Gaussian and grows only at low temperature, unlike the exponential form usual for dilute moments; the paper does not make that argument, and Λ also varies (Fig. 2b).

**Standard practice.** Magnetisation or susceptibility to low T, impurity phase limit, a second sample (P-9, P-3). Needed for the TRSB attribution.

**Strongest reading.** The relaxation is quasi-static. Its origin is not identified by the LF test.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III.B; C-001
- **Would settle it:** Low-temperature susceptibility of the same pellet and a second batch.
- **Summary:** Static impurity fields decouple just as intrinsic ones do.

### C-11: Λ as dynamic electronic relaxation

**Claim (verbatim).** "The term exp(−Λt) represents exponential damping due to dynamic electronic spin relaxation" (SM VII.B, p. 9)

**Internal evidence.** SM calls Λ (≈ 0.07 µs⁻¹) dynamic. In Fig. 2a the 0.01 K signal in 20 mT is flat over 8 µs; a Λ of 0.072 µs⁻¹ surviving the field would lower the signal to e^(−0.58) = 0.56 of its start.

**Literature.** Fast fluctuations are not decoupled by fields of this size [C-001].

**Alternatives.** Slow fluctuations (rate below γµB ≈ 17 µs⁻¹) could be decoupled, but are then quasi-static rather than established dynamic.

**Standard practice.** LF dependence fitted with a dynamic model (P-9).

**Strongest reading.** Λ describes relaxation that 20 mT removes at 0.01 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, SM VII.B; C-001
- **Would settle it:** LF series at several fields.
- **Summary:** The LF spectrum shows no surviving exponential relaxation.

## Group C summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: none
