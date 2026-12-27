# Group F: Heat capacity, entropy and the magnon gap

Figures re-read for this group: Fig. 6(a)-(d) rendered at 300 dpi; Fig. 4(b); Fig. 3(a). Values "read" below are taken from the plots by pixel position and carry roughly ±5-10% reading error.

### F-01: λ-type anomaly at TN

**Check.** Fig. 6(a) shows a sharp peak to ≈ 93 J mol⁻¹ K⁻¹ at ≈ 46 K on a smooth lattice background, coinciding with the χ cusp. How the points near the peak were taken (temperature rise, relaxation analysis) is not stated (P-33), which matters for the peak height (F-05) but not for the observation.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### F-02: Magnetic entropy approaches R ln 8

**Claim (verbatim).** "with the recovered magnetic entropy approaching R ln(2S + 1) = R ln 8, confirming the full degeneracy lifting of the S = 7/2 multiplet." (Abstract; Fig. 6(b))

**Internal evidence.** In Fig. 6(b) Smag/R reaches ≈ 1.80 just above TN (≈ 87% of ln 8 = 2.079) and rises slowly to ≈ 2.0 by 300 K (≈ 96%). The dotted line labelled "ln(8)" is drawn at Smag/R ≈ 2.0, not at 2.08, so the plot suggests closer agreement than there is. The rise between 60 and 300 K comes from a small residual Cmag/T left by the Debye-Einstein subtraction and depends on that background model (P-34); entropy below 2 K is not discussed. No uncertainty is given.

**Literature.** R ln(2S + 1) for full participation of S = 7/2 is standard (C-001: "Smag(T → ∞) = R ln(2S + 1)").

**Alternatives.** A background error of a few percent of the lattice heat capacity would shift the high-temperature part of Smag by a similar fraction; it would not bring Smag far below R ln 8.

**Standard practice.** Entropy balance with a stated background range and its sensitivity (P-34, P-35).

**Strongest reading.** About 87% of R ln 8 is released by just above TN and about 96% by 300 K with the chosen background; this is consistent with all Gd3+ moments taking part, which is what "approaching R ln 8" says. The ln(8) reference line in Fig. 6(b) is misplaced.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(b); C-001

### F-03: Debye-Einstein background and γ = 19.18 mJ mol⁻¹ K⁻²

**Claim (verbatim).** "A satisfactory description of the data in the paramagnetic region is achieved with approximately 75% Debye-type (θD ∼ 170 K) and 25% Einstein-type (θE ∼ 150 K) contributions. The fitting yields the Sommerfeld coefficient γ of 19.18 mJ · mol−1 · K−2." (Sec. III D)

**Internal evidence.** The red curve in Fig. 6(a) follows the data above ≈ 60 K. The fit range, uncertainties and whether m, θD, θE were free are not stated (P-47, P-51, P-52). Above 60 K, γT is 1-6 J mol⁻¹ K⁻¹ on a total of 70-100 J mol⁻¹ K⁻¹, so γ is weakly constrained and correlated with θD, θE (P-48). The paper's second γ (33.18, F-04) differs by 70%, and the paper gives no reason to prefer either.

**Literature.** Combined Debye-Einstein fits are common for Gd compounds (cited [56], record matches; [57] record not found as cited).

**Alternatives.** None that affect the description itself.

**Standard practice.** Background from a non-magnetic analogue (LaIn3 or YIn3) is the usual control (P-5, P-34).

**Strongest reading.** A Debye-Einstein lattice model describes the paramagnetic-region Cp; the four-figure γ is not determined by that fit.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6(a), Sec. III D, Sec. IV
- **Would settle it:** Cp of non-magnetic LaIn3 or YIn3 measured on the same set-up, with stated fit ranges and uncertainties.

### F-04: Low-T γ = 33.18 mJ mol⁻¹ K⁻² and β = 4.4 mJ mol⁻¹ K⁻⁴ (θD = 121 K)

**Claim (verbatim).** "From the linear fit of Cp/T versus T², we obtain γ = 33.18 mJ mol−1 K−2 and β = 4.4 mJ mol−1 K−4." (Sec. III D; Fig. 6(a) inset)

**Internal evidence.** The inset shows Cp/T linear in T² from ≈ 2 to 6.5 K; intercept ≈ 0.033 and slope ≈ 0.0045 J mol⁻¹ K⁻⁴ read from the plot agree with the values. θD = (12π⁴·4·8.314/(5 × 0.0044))^(1/3) = 120.9 K, as stated. But the fit is made deep in the ordered state, where magnetic excitations contribute; the paper's own lattice fit (θD ≈ 170 K, 75% weight) implies a phonon T³ coefficient of only 0.75 × 1.58 ≈ 1.2 mJ mol⁻¹ K⁻⁴ (1.58 for a pure Debye solid). The remaining ≈ 3 mJ mol⁻¹ K⁻⁴ of T³ is most simply magnetic, and γ likewise need not be electronic. The paper does not discuss the 121 K vs 170 K disagreement.

**Literature.** Eq. (16) is the standard Debye relation.

**Alternatives.** A soft low-temperature phonon spectrum could make θD(T) vary; the magnitude (factor 1.4 in θD, 2.8-3.7 in β) is large for that.

**Standard practice.** Separate lattice and magnetic terms with a non-magnetic analogue (P-34).

**Strongest reading.** Cp between 2 and 6.5 K follows γT + βT³ with these coefficients; their identification as electronic and phonon terms is not established.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6(a) inset; Eq. (16); Sec. III D
- **Would settle it:** a non-magnetic reference compound measured to 2 K, giving the true phonon β and electronic γ.

### F-05: Heat-capacity jump exceeds the MFT value

**Check.** Eq. (17) for S = 7/2 gives 2.5R × 63/65 = 2.423R = 20.15 J mol⁻¹ K⁻¹, recomputed and in agreement with Johnston's Eq. (27b) (C-001). Fig. 6(d) shows Cmag peaking at ≈ 41 J mol⁻¹ K⁻¹. The measured peak exceeds the MFT discontinuity, as stated; note that a λ-peak height and an MFT step are not the same quantity, and fluctuations always raise the peak above the MFT step.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### F-06: Excess jump from magnetovolume coupling

**Claim (verbatim).** "The additional contribution to the jump likely arises from strong magnetovolume coupling (e.g., spontaneous magnetostriction) occurring near the transition temperature" (Sec. III D)

**Internal evidence.** No thermal expansion, magnetostriction or field-dependent Cp data. The paper says the point "requires further targeted investigation".

**Literature.** C-006 (abstract) reports a single bulk transition and discusses first-order behaviour in the near-surface region.

**Alternatives.** (1) Critical fluctuations beyond MFT, which produce the λ shape itself and a peak above the MFT step; (2) a weakly first-order component; (3) peak-height artefacts of standard relaxation analysis at a sharp transition (P-33). None is excluded.

**Standard practice.** Thermal expansion through TN, and analysis of the full relaxation curves near TN (P-6, P-33).

**Strongest reading.** The excess is real (F-05); its origin is not identified.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III D
- **Would settle it:** dilatometry through TN and a critical-fluctuation analysis of Cmag near TN.

### F-07: Gapped fit rules out a gapless AFM magnon spectrum

**Claim (verbatim).** "The fit with n = −1/2 describes the experimental data well over the entire low-temperature range, confirming the gapped nature of the spin-wave spectrum and ruling out a gapless antiferromagnetic magnon spectrum in GdIn3." (Sec. III D; Fig. 6(c))

**Internal evidence.** (1) *What was compared.* Eq. (19) for n = −1/2 has three free parameters (γ, βm, ∆); the "T³ fit" in Fig. 6(c) is not specified and shows an offset of ≈ 0.3 J mol⁻¹ K⁻¹ at 2 K that βT³ alone cannot produce. No residuals, criterion or uncertainties are given (P-49, P-50, P-52), and the fit range (≈ 2-14 K) is only read from the plot. (2) *A gapless form fits too.* Cmag read from Fig. 6(c) at 4, 8 and 12 K (≈ 0.4, 1.6, 4.1 J mol⁻¹ K⁻¹) is reproduced by γ′T + bT³ with γ′ ≈ 0.07 J mol⁻¹ K⁻² and b ≈ 2.0 mJ mol⁻¹ K⁻⁴ (0.42, 1.6, 4.3), as good as the gapped curve within reading accuracy. (3) *The paper's own inset points to T³.* Fig. 6(a) inset shows Cp = γT + βT³ from 2 to 6.5 K with β 2.8-3.7 times the phonon value implied by the paper's θD ≈ 170 K (F-04): an excess T³ term, which is what gapless 3D antiferromagnetic magnons give. With ∆ = 28.45 K the magnon term would be suppressed by e⁻¹⁴ at 2 K and e⁻⁴·⁴ at 6.5 K. (4) *Mean-field activation.* The fitted ∆ is close to the molecular-field excitation energy 3kBTN/(S + 1) = 30.7 K (from the paper's own Eq. 22, y0 → 3TN/[(S+1)T]); ∆/TN = 0.62 vs 3/(S+1) = 0.67. Fitting Eq. (19) with n = −1/2 to the MFT Cmag computed here from Eqs. (20)-(23) (S = 7/2, TN = 46 K) over 2-13 K gives ∆ ≈ 20 K, so an "activated" shape with a gap of this order is what MFT produces without any anisotropy.

**Literature.** Johnston (C-001, full text): in MFT "all thermodynamic properties of the system approach their T = 0 values exponentially", and "many spin systems do not show such activated behaviors ... this is a failure of the MFT"; antiferromagnetic spin waves give T³ at low T. The cited [62] (C-005) does not support a frustration-induced gap (F-12).

**Alternatives.** Gapless magnons plus a linear term (magnetic or electronic); a mean-field-like activation at the exchange-field scale; background errors at 2-6 K. None is excluded by a stated test.

**Standard practice.** Fit comparison with equal freedom, residuals, uncertainties, robustness to background and range; for a tier-3 claim, a direct probe (inelastic neutron on 160Gd-enriched sample, ESR/AFMR) (P-8, P-9, P-47-P-52).

**Strongest reading.** Below ≈ 14 K Cmag rises faster than T³ and can be parameterized by an activated form with an energy of order 30 K, close to the molecular-field single-spin excitation energy. A gap in the magnon spectrum is not established, and a gapless spectrum is not ruled out.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a) inset and Eq. (15); Fig. 6(c); Eqs. (19)-(23); C-001
- **Would settle it:** inelastic neutron scattering (160Gd-enriched crystal) or antiferromagnetic resonance measuring the k = 0 magnon energy; failing that, Cmag to 0.4 K with a measured non-magnetic background and a fit comparison with equal parameter counts.

### F-08: Magnon gap ∆/kB ≈ 28.45 K

**Claim (verbatim).** "An analysis of the low-temperature magnetic specific heat suggests a finite magnon excitation gap of ∆/kB ≈ 28.45 K." (Abstract; Sec. III D; title)

**Internal evidence.** Beyond F-07, the value conflicts with the paper's own magnetization. The paper treats ∆ as the anisotropy gap that lifts the Goldstone mode (F-11) and states that a field Bc = ∆/gµB closes it. For an easy-axis antiferromagnet the k = 0 gap is closed at the spin-flop field, so the paper's Bsf ≈ 0.4-0.5 T (Fig. 4(b)) implies gµB·Bsf/kB ≈ 0.54-0.67 K (g = 2), forty to fifty times smaller than 28.45 K. Equally, Fig. 3(a) shows χ already at the perpendicular value χ(TN) by 1 T; with a 28 K anisotropy gap the Néel vector would not rotate until about 21 T. The value is quoted to four figures with no uncertainty (P-3).

**Literature.** C-003 (full text): the spin-flop field is H0 = √(2JB1)M0, set by exchange and anisotropy, and "in isotropic systems one has H0 = 0". C-004 (Werner et al., full text): for fields along the easy axis "the excitation gap softens and vanishes at the spin-flop field", which they call "typical for a spin-flop transition".

**Alternatives.** If ∆ is not the k = 0 anisotropy gap but an activation energy of the mean-field type (F-07), the conflict disappears, but then the claim of "a finite magnon excitation gap" lifting the Goldstone mode does not hold either.

**Standard practice.** A tier-3 value needs a direct spectroscopic measurement and an uncertainty (P-9, P-10, P-12).

**Strongest reading.** An activation energy of ≈ 28 K parameterizes the 2-14 K heat capacity; as a magnon (anisotropy) gap it is inconsistent with the 0.5 T spin flop and the χ(T) data at 1-5 T.

- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** F-07
- **Basis:** paper: Fig. 4(b) (Bsf ≈ 0.4-0.5 T); Fig. 3(a); Sec. III D (Bc = ∆/gµB); C-003; C-004
- **Would settle it:** antiferromagnetic resonance or inelastic neutron scattering measuring the zero-field magnon gap directly.

### F-09: Bc = ∆/gµB ≈ 21 T agrees with the 32 T transition

**Claim (verbatim).** "This quantitative consistency between the magnon gap extracted from the low-temperature heat capacity and the metamagnetic transition field observed in high-field magnetometry provides independent experimental validation of the magnon gap ∆ = 28.45 K." (Sec. III D)

**Internal evidence.** ∆/gµB = 2.452 meV/(2 × 0.05788 meV T⁻¹) = 21.18 T, recomputed. The comparison value is 32 T; 21.18 T is 34% below it (32 T is 51% above 21.18 T). This is not "close agreement" or "quantitative consistency". In the paper's own data the field at which the Néel vector reorients is 0.4-0.5 T (D-04), which by the same relation is the field where a k = 0 gap would close (C-004). The cited transition at 32 T is described with M ≈ 3.5 µB, which is where the paper's own linear 2 K M(B) extrapolates (C-05), so its nature is unknown here.

**Literature.** C-004 for gap closing at the spin-flop field; [15] (C-008) not readable beyond its record.

**Alternatives.** None that make 21 T and 32 T agree.

**Standard practice.** Compare with stated uncertainties (P-14, P-54).

**Strongest reading.** The two fields differ by a factor 1.5, and the paper's own spin flop at 0.5 T is the relevant gap-closing field; no validation follows.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III D (21.18 T vs 32 T); Fig. 4(b); C-004
- **Would settle it:** AFMR frequency versus field along [100] at 2 K.

### F-10: Dipolar anisotropy ≈ 0.1 K

**Claim (verbatim).** "far exceeding the contribution expected from dipolar interactions alone (∼ 0.1 K [27])" (Sec. III D)

**Check.** The cited book [27] (C-012) was not opened. The gap of ≈ 0.5-0.7 K implied by the spin-flop field (F-08) is of the scale the paper attributes to weak anisotropy, but the specific value 0.1 K cannot be checked here.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-012
- **Would settle it:** the page of Jensen and Mackintosh giving the dipolar anisotropy for Gd compounds, or a dipolar-sum calculation for C-type GdIn3.

### F-11: The gap comes from weak symmetry-breaking interactions

**Claim (verbatim).** "Consequently, the finite gap inferred from the heat capacity data cannot be attributed solely to the isotropic exchange interactions Jns. Instead, it points to the presence of weak symmetry-breaking interactions in the ordered state ... that lift the Goldstone mode degeneracy." (Sec. III D)

**Internal evidence.** The premise that an isotropic Heisenberg magnet has gapless Goldstone modes is correct. But an interaction that is "weak" cannot produce a k = 0 gap of 0.62 kBTN while letting the Néel vector rotate at 0.5 T (F-08). The argument rests on ∆ being a true anisotropy gap.

**Literature.** C-005 (full text) treats Goldstone modes as protected and notes that an approximation that "opens an unphysical gap for long-wavelength magnons" violates the Goldstone theorem.

**Alternatives.** No gap at k = 0 (F-07): then nothing needs to be lifted.

**Standard practice.** Direct gap measurement (P-10).

**Strongest reading.** Weak anisotropy exists (it is needed for a spin flop at 0.5 T), on a scale of order 1 K, not 28 K.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** F-08
- **Basis:** paper: Sec. III D; Fig. 4(b); C-005
- **Would settle it:** a direct measurement of the zero-field magnon gap.

### F-12: Frustration can open a gap without single-ion anisotropy

**Claim (verbatim).** "In a magnetically frustrated system, the redistribution of spectral weight in the spin excitation spectrum can open a gap ∆ in the magnon dispersion even in the absence of single-ion anisotropy [61, 62]." (Sec. III D)

**Internal evidence.** The paper later states the opposite for its own Hamiltonian: the isotropic Heisenberg model "is therefore expected to support gapless Goldstone excitations" (p. 9).

**Literature.** C-005 ([62], full text) is about spontaneous magnon decays; it does not state that frustration opens a magnon gap in an isotropic magnet, and describes such a gap at long wavelength as unphysical. [61] could not be found as cited (C-011): the work with this title is J. Phys. C 18, 353 (1985), not 12, 1525 (1979).

**Alternatives.** Order-by-disorder can gap accidental (pseudo-Goldstone) modes, but not the true Goldstone modes of a collinear Heisenberg antiferromagnet; not discussed.

**Standard practice.** Cite a source that states the claim for the relevant case.

**Strongest reading.** Not supported by the cited sources, and inconsistent with the paper's own later statement.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III D p. 9; C-005; C-011
- **Would settle it:** a source showing a frustration-induced gap of the true Goldstone mode in an isotropic collinear antiferromagnet, or removal of the statement.

### F-13: MFT reproduces Cmag, confirming a mean-field RKKY framework

**Claim (verbatim).** "The resulting MFT curve reproduces the overall shape of the experimental Cmag anomaly at TN satisfactorily, confirming that the magnetic ordering in GdIn3 is well described within a mean-field RKKY exchange framework [27, 30]." (Sec. III D; Fig. 6(d))

**Internal evidence.** Fig. 6(d): the MFT curve shares the shoulder near 20 K (also visible as the Cmag/T hump in Fig. 6(b)) and the overall scale, but lies above the data between ≈ 10 and 40 K (e.g. ≈ 14 vs ≈ 10 J mol⁻¹ K⁻¹ near 30 K; MFT computed here gives 12.5 at 30 K) and below the peak. The MFT uses only S and TN, so it does not test RKKY or any exchange model.

**Literature.** C-002 (full text) supplies the MFT Cmag formalism used.

**Alternatives.** Any mean-field model with the same S and TN gives the same curve.

**Standard practice.** Not applicable beyond the comparison.

**Strongest reading.** The S = 7/2 mean-field Cmag captures the shape of the anomaly semi-quantitatively; RKKY is not tested. The same MFT also produces activated low-T behaviour (F-07).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6(d); C-002
- **Would settle it:** not needed beyond rewording; an exchange-specific test would need spin-wave or high-field data.

### F-14: ∆/TN ≈ 0.62 consistent with the frustration

**Claim (verbatim).** "The ratio ∆/TN ≈ 0.62 places GdIn3 in the moderately gapped regime, consistent with the degree of frustration inferred from |θCW|/TN ≈ 2.29." (Sec. III D)

**Internal evidence.** 28.45/46 = 0.618, correct. No relation between ∆/TN and f is derived or cited. The ratio is close to the molecular-field value 3/(S + 1) = 0.67 that follows from S alone (F-07).

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** F-08, C-03
- **Basis:** paper: Sec. III D
- **Would settle it:** a model relating gap and frustration ratio, tested against a measured gap.

## Group F summary

- Verdicts: 3 Supported, 3 Partially Supported, 5 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: F-08 (G-05)
- Registry changes made in this phase: none
