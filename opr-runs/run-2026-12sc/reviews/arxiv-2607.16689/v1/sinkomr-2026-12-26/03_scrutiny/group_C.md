# Group C: Muon and specific-heat pairing analysis

### C-01: Single Gaussian component

**Claim (verbatim).** "For both compounds, a single oscillation reproduces the experimental data quite well" (Sec. 2.3; Fig. 3a-d)

**Internal evidence.** Fits follow the spectra in Fig. 3a-d.

**Literature.** Shang et al. use multiple components where the applied field is not far below Hc2 [C-003].

**Alternatives.** Asymmetric field distribution hidden by noise.

**Standard practice.** Residuals or χ². (P-4)

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Summary:** Visual agreement.

### C-02: Penetration depths

**Claim (verbatim).** "The (s+d)-wave model yields a zero-temperature effective magnetic penetration depth λ0 = 425 and 680 nm for ScIr2 and ScIr1.82 Si0.18" (Sec. 3, p. 7)

**Internal evidence.** Brandt [C-002] states the field-independent relation used is good only for κ≥70 and near the maximum of σ(b), and gives σ ∝ (1−b)[1+1.21(1−√b)³]λ⁻² for κ≥5 otherwise. At 30 mT, b(0)=0.046 (ScIr2, κ≈19) and 0.0063 (doped). Using that form, λ0 changes to about 351 nm and 634 nm (factors √0.681 and √0.871). Because Hc2 falls on warming, the factor relative to T=0 is 0.89 at T/Tc=0.5, 0.75 at 0.7 and 0.53 at 0.85 for ScIr2 (0.96, 0.91, 0.81 doped), assuming GL Hc2(T). The shape of λ⁻²(T) is distorted accordingly.

**Literature.** The group applied exactly this correction for CuIr2Te4 [C-003].

**Effect on fits.** With the correction, the ScIr2 s-wave gap rises from 1.9 to 2.7 kBTc and the s+d d weight is no longer near 20% (about 40–70%, depending on fit range). Low-T flatness, and so the exclusion of single d, survives.

**Alternatives.** Polycrystalline averaging adds a further uncertainty.

**Standard practice.** Use the b-dependent relation or several fields (P-8). (P-8, P-2)

**Strongest reading.** λ0 of a few hundred nm; values uncertain by about 7% (doped) to 20% (ScIr2) on this account alone, and ScIr2 λ⁻²(T) shape is biased.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 9 (Analysis of µSR spectra); C-002; C-003
- **Would settle it:** Refit σ_sc(T) with the field-dependent relation and Hc2(T).
- **Summary:** A field-independent formula is used outside its stated range.

### C-03: Single d-wave excluded

**Claim (verbatim).** "the fairly weak temperature-dependent superfluid density at low temperatures clearly rules out a d-wave model with line nodes" (Sec. 2.3; Fig. 3e,f)

**Internal evidence.** Refit of the plotted points: d-wave has the largest residual in both (rms 0.135 vs 0.101 µm⁻² for s, ScIr2; 0.089 vs 0.045 doped).

**Literature.** Consistent with [C-002] analysis: the field correction does not flatten the low-T data.

**Alternatives.** Disorder could soften d-wave to T², still a poorer fit.

**Standard practice.** Met. (P-9)

**Strongest reading.** A pure clean d-wave gap does not describe λ⁻²(T).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3e,f
- **Summary:** Flat low-temperature data.

### C-04: Two-gap fits of λ⁻²

**Claim (verbatim).** "All three two-gap models reproduce the experimental data quite well" (Sec. 2.3)

**Internal evidence.** All three curves pass through the data; they differ mainly below the lowest measured temperature.

**Literature.** —

**Alternatives.** A single gap fits the doped data as well.

**Standard practice.** Met. (P-7)

**Strongest reading.** As written; hence the data cannot tell them apart.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3e,f
- **Summary:** Curves overlap the data.

### C-05: One-gap versus two-gap statistics

**Claim (verbatim).** "For ScIr2 , the (s + s)-wave model yields a smaller χr2 than the s-wave model, while both models produce comparable χr2 values in ScIr1.82 Si0.18" (Sec. 2.3; Table 1)

**Internal evidence.** ScIr2: 4.4 vs 7.0, agrees with my refit ordering. Doped: Table 1 gives s 2.5, s+s 3.1. s+s contains s (w=1), so with 24 points its reduced χ² can exceed that of s by at most about 22/20=1.10 (2.75); 3.1 indicates an unconverged or constrained fit. My refit collapses s+s to a single gap with equal residual.

**Literature.** —

**Alternatives.** Fixed parameters not stated.

**Standard practice.** State bounds and fixed parameters. (P-7)

**Strongest reading.** Two gaps help for ScIr2 and are not needed for the doped sample.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1
- **Would settle it:** Publish fit settings and rerun the nested fits.
- **Summary:** Tabulated values are inconsistent with nesting for the doped sample.

### C-06: Solid evidence for unconventional s+d pairing

**Claim (verbatim).** "By combining the temperature-dependent superfluid density and electronic specific heat, both of which are well described by a two-gap (s + d)-wave model, we provide solid evidence for unconventional SC in the ScIr2−x Si x family." (Sec. 2.4, p. 5; also Conclusion)

**Internal evidence.** µSR alone does not prefer s+d: ScIr2 χ² s+s 4.4 beats s+d 5.4; doped s+d and s+p tie at 2.4 against s 2.5 (Table 1). In my refit of the doped λ⁻² the best s+d fit puts 2% weight on d. The case therefore rests on Cp, taken from different samples (C-15), and my refit finds s+s fits Cp at least as well (C-08).

**Authors’ likely reply.** The small gap that lets s+s fit Cp would show in the flat λ⁻². Held at the Cp values it does worsen the λ⁻² fit (SSE 0.13 vs 0.05; 0.065 vs 0.048). But the all-parameter Cp solutions of s+s and s+d both fail on λ⁻². In joint fits with shared parameters, s+s is lower if the small gap may fall below 0.6 kBTc (it goes to ≤0.3, nearly gapless); otherwise s+d is slightly lower.

**Literature.** Ref. 51 itself says its d-wave indication needs other measurements [C-001].

**Alternatives.** Nodeless two-gap s+s; anisotropic s; residual or secondary-phase contribution; spread of Tc.

**Standard practice.** Lower temperatures, several fields, same-sample Cp (P-9, P-10). (P-3, P-5, P-9, P-10)

**Strongest reading.** Both data sets are compatible with s+d, and equally with nodeless gaps.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-08
- **Basis:** paper: Table 1, Figs. 3, 4; C-001; figures/refit_cp.png
- **Would settle it:** Same-pellet Cp to T≲0.1 Tc and TF-µSR at two or more fields, or thermal conductivity κ0/T.
- **Summary:** The data do not discriminate s+d from nodeless models.

### C-07: At least one gap is nodal

**Claim (verbatim).** "Since at least one of the gaps has nodes, this indicates an unconventional SC." (Abstract)

**Internal evidence.** No measurement shows a nodal signature (linear λ⁻² or T² Ce). λ⁻² is flat below T/Tc≈0.35 in both samples (Fig. 3e,f). Nodes are inferred from the ranking of fits, which does not survive (C-06, C-08). The doped sample’s almost temperature-independent resistivity (Fig. 1b) points to disorder-dominated scattering, which would weaken a d-wave component [C-006]; no mean free path is given, so the size of this is unknown.

**Literature.** Non-magnetic scatterers break d-wave pairs [C-006].

**Alternatives.** s+s with a small gap; residual density of states.

**Standard practice.** Direct low-energy probe (P-9). (P-3, P-9, P-13)

**Strongest reading.** Gaps of unknown symmetry; nodes not excluded and not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-08
- **Basis:** paper: Fig. 3e,f, Fig. 1b, Table 1; C-006; figures/refit_cp.png
- **Would settle it:** Thermal conductivity or λ(T) below 0.1 Tc on characterised samples.
- **Summary:** Flat superfluid density and a model ranking that does not hold up.

### C-08: s+d fits Ce/T much better than other models

**Claim (verbatim).** "Conversely, the (s + d)-wave model exhibits a much better agreement with the Ce /T data across the full temperature range, resulting in the smallest deviation" (Sec. 2.4; Fig. 4; Table 1)

**Internal evidence.** I refitted the Fig. 4 markers (vector coordinates from the PDF) with Eq. 4 and the stated Δ(T), unweighted. For T/Tc<0.9 the residual sum of squares is: ScIr2 s+s 0.0488, s+d 0.0549; doped s+s 0.0090, s+d 0.0131. Over T/Tc<0.31: 0.0086 vs 0.0133 and 0.0009 vs 0.0031. The s+s solution has a small gap ≈0.4–0.5 kBTc with weight ≈0.1; with that gap held ≥0.6 kBTc, s+s still wins for ScIr2 and ties for the doped sample (0.0135 vs 0.0131). Over all points every two-gap model is equal to within 1–2%, set by the rounded transition. The ScIr2 data also give S(1.09 Tc)/γnTc(1.09)=1.06 instead of 1 (doped 1.01), a systematic as large as the model differences.

**Table 1 itself.** Its two-gap Cp fits are worse than the single gaps they contain: s+p >20 against p 6.9 (ScIr2) and 16.0 (doped); s+s Cp gaps are both large (0.30/0.40 meV). Free nested fits cannot do this.

**Robustness.** Weighting by relative error (T<0.9 Tc), s+s still beats refitted s+d (0.027 vs 0.049; 0.0046 vs 0.033). On ScIr2 below 0.31 Tc the paper’s own s+d curve (0.0047) does beat the unweighted s+s fit (0.0086).

**Literature.** Ref. 51 used a different normal-state subtraction (6 T data) [C-001].

**Alternatives.** Residual γ term: s plus residual 0.095γn fits the doped data almost as well as s+d (0.0139 vs 0.0131, T<0.9 Tc).

**Standard practice.** Weighted fits with error bars, residual term, entropy check (P-10). (P-7, P-10)

**Strongest reading.** s+d describes Ce/T no better than a nodeless s+s.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4, Table 1; figures/refit_cp.png
- **Would settle it:** Publish the Cp table, errors and fit code; refit s+s with a free small gap.
- **Summary:** Table 1’s two-gap comparisons violate nesting, and a free s+s fit matches the plotted data better than s+d.

### C-09: Same parameters in µSR and Cp fits

**Claim (verbatim).** "with w, ∆1 , and ∆2 being the same parameters as for the superfluid-density fits in Figure 3e,f." (Sec. 2.4, p. 5)

**Internal evidence.** Table 1 contradicts this: ScIr2 s+d µSR 0.27/0.35 meV, w=0.8; Cp 0.39/0.40 meV, w=0.63. Doped s+d 0.60/0.73, w=0.8 vs 0.47/0.54, w=0.6. Single s ScIr2 0.26 vs 0.36 meV. So the d weight is 20% in µSR and 37–40% in Cp. Different Tc does not explain it: with Tc≈2.4 K for the Cp sample, ScIr2 s+d gaps are about 1.9/1.9 kBTc against 2.0/2.5 from µSR.

**Literature.** —

**Alternatives.** The sentence may mean only the same symbols; the tabulated fits are then separate and the text should say so.

**Standard practice.** A joint fit with shared parameters. (P-6)

**Strongest reading.** The two analyses use independent, discrepant parameters.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1
- **Would settle it:** Joint fit of both data sets, or state and explain the difference.
- **Summary:** Table 1 lists different values.

### C-10: Field dependence of γ supports s+d

**Claim (verbatim).** "The (s + d)-wave pairing is also consistent with the nonlinear field-dependent electronic specific heat coefficient in the superconducting state" (Sec. 2.4, p. 5)

**Internal evidence.** Ref. 51 measured γ(H) for Sc2Ir3.5Si0.5 only, compared H with H^0.5 (not s+d), said the extrapolation has large errors and needs other measurements [C-001]. Multigap nodeless superconductors also give sublinear γ(H) (field knowledge, not checked here).

**Literature.** Ref. 51 [C-001].

**Alternatives.** Two nodeless gaps.

**Standard practice.** Quantitative two-gap model. (P-10)

**Strongest reading.** Sublinear γ(H) in the doped compound, not specific to nodes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** γ(H) to lower temperature with a two-gap comparison.
- **Summary:** Source covers one composition and is tentative.

### C-11: Borrowed Cp samples are equivalent

**Claim (verbatim).** "Since the same method was used to prepare the ScIr1−x Si x samples, comparable Si concentrations are expected in both cases." (Fig. 4 caption)

**Internal evidence.** Ref. 51 arc-melted and then annealed at 800 °C for 4 days, with 99.5% Ir [C-001]; this work states arc melting only (Sec. 5). Pristine Tc is 2.4 K in Ref. 51 (their Fig. S4; also the diamond in Fig. 1a) against 1.5–1.8 K here. The ScIr2 Cp points at T/Tc=0.174 correspond to about 0.42 K only if Tc≈2.4 K.

**Literature.** Ref. 51 [C-001].

**Alternatives.** Annealing, impurity content and Tc differ.

**Standard practice.** Cp on the µSR pellets. (P-6, P-10)

**Strongest reading.** The samples are nominally related but demonstrably not equivalent for x=0.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 5, Fig. 1a; C-001
- **Would settle it:** Measure Cp on the same pellets.
- **Summary:** Preparation differs and pristine Tc differs by about 0.7 K.

### C-12: Two-gap description in both compounds

**Claim (verbatim).** "the superconducting pairing of ScIr2−x Si x remains well described by a two-gap model" (Abstract)

**Internal evidence.** Two-gap forms describe both data sets. For doped λ⁻² one gap is enough; “described by” does not claim necessity.

**Literature.** Ref. 51 used single-gap and anisotropic forms [C-001].

**Alternatives.** One gap plus residual or anisotropy.

**Standard practice.** Joint fit. (P-7)

**Strongest reading.** Two-gap models are adequate descriptions, not required ones.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4
- **Summary:** Adequacy holds; uniqueness is not claimed here.

### C-13: No time-reversal symmetry breaking

**Claim (verbatim).** "The absence of an additional µSR relaxation below Tc rules out the possibility of TRS breaking in the superconducting state of ScIr2−x Si x ." (Sec. 2.5; Fig. 5)

**Internal evidence.** Doped: ΔΛ=0.001±0.004, Δσ=0.004±0.004 µs⁻¹. ScIr2: ΔΛ=−0.006±0.006, Δσ=−0.013±0.004 µs⁻¹ (3σ, in the opposite sense to a new field). Two temperatures only. The normal-state temperature is given as 4 K in text and 2 K in Fig. 5.

**Literature.** Standard µSR practice [C-003].

**Alternatives.** Fields below resolution or compensated at muon sites.

**Standard practice.** Temperature scan of Λ. (P-2)

**Strongest reading.** No increase of relaxation below Tc at roughly the 0.01 µs⁻¹ level.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5, Fig. 5
- **Would settle it:** Λ(T) through Tc with a stated upper bound on the field.
- **Summary:** A bound, not an exclusion.

### C-14: TRS excludes p and s+p

**Claim (verbatim).** "the (s + p)-wave model is inconsistent with the preserved time-reversal symmetry (TRS) in the superconducting state of ScIr2−x Si x" (Sec. 2.3; also Secs. 2.4, 2.5)

**Internal evidence.** Sec. 2.5 words the exclusion as chiral p or s+p, which holds within the bound. But the fits use |g|=sinθ and cannot fix phase: a time-reversal-invariant triplet can have |Δ|∝sinθ (planar state; textbook knowledge), and Sec. 2.4 applies the exclusion to p and s+p generally. The paper later proposes TRS-preserving mixed-parity pairing for ScIr2 (p. 8).

**Literature.** Mixed singlet-triplet states with accidental nodes need no TRS breaking [C-004].

**Alternatives.** TRS-preserving triplet or mixed states.

**Standard practice.** Symmetry analysis. (P-13)

**Strongest reading.** Chiral (TRS-breaking) states are disfavoured; non-chiral p or s+p are not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 4, 5, 8; C-004
- **Would settle it:** Symmetry-allowed gap functions for the point group, with TRS behaviour of each.
- **Summary:** Only chiral variants are excluded, yet p and s+p are dismissed outright.

## Group C summary

- Verdicts: 4 Supported, 5 Partially Supported, 2 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-07
- Registry changes made in this phase: none
