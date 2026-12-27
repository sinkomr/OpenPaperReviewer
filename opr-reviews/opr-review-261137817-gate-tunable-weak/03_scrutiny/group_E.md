# Group E: Spin-orbit coupling and spin relaxation

Re-read for this group: Sec. III pp. 6-8, Eqs. (3)-(5) and (9), Fig. 5(b,c). Reference [20] (Knap et al.) and [24] (Niu et al.) were read in full before the verdicts (04_references/ref_20.md, ref_24.md).

### E-01: Better ILP residuals indicate SOC, likely Rashba

**Claim (verbatim).** "The smaller fitting residuals of the ILP model compared to the HLN model suggest the presence of SOC, likely of the Rashba type, due to the asymmetric film stack." (Conclusions)

**Internal evidence.** Both models contain a spin-orbit field: HLN has B_so (Elliott-Yafet type) and ILP has B_so (DP type). A smaller residual for ILP than for HLN therefore cannot show that SOC is present, because the alternative being compared also has it. The relevant test for the presence of SOC is a fit with B_so = 0 against one with B_so free, and none is reported. The residuals themselves are in Supplementary Note 2, not supplied (B-04). The sentence does attach the inference to a test of the right kind for EY vs DP type, but the main text calls the difference only "slightly more accurate".

**Literature.** Knap et al. [C-005] give the MC minimum, not residual size, as the "definite sign" of DP relaxation. Ref. [24] infers DP from a better ILP fit and from tau_so vs tau_tr together [C-004].

**Alternatives.** The ILP-HLN difference may come from the different functional forms of the triplet terms, or from parameter count, independently of SOC strength.

**Standard practice.** Nested-model comparison (B_so = 0 vs free) with a stated criterion (P-27, P-36).

**Strongest reading.** The fits use a finite B_so in both models. Whether SOC is required by the data, and of which type, is not shown in the material available.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Conclusions p. 9, Sec. III p. 6; C-005
- **Would settle it:** Fits with B_so fixed at zero compared with ILP and HLN fits on the same window, with residuals and an information criterion.

### E-02: L_so(T) from 39.6 to 28.2 nm

**Claim (verbatim).** "The Lso decreases from 39.6 to 28.2 nm as the temperature increases from 1.7 to 20 K." (Sec. III p. 7)

**Internal evidence.** The data are in Fig. S4, not supplied. A spin-orbit length that changes by 30% between 1.7 and 20 K is not expected for DP relaxation with linear Rashba coupling (where L_so depends only on m* and alpha_R; see E-06), and the paper does not comment on it.

**Strongest reading.** Cannot be judged.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III p. 7 (Fig. S4 not supplied)
- **Would settle it:** Fig. S4 with uncertainties.

### E-03: L_so increases from 38.54 to 44.46 nm with gate

**Claim (verbatim).** "the spin-relaxation length Lso increases moderately from 38.54 nm to 44.46 nm as Vg increases from 0 to 4 V (Fig. 5(b))" (Sec. III pp. 7-8)

**Internal evidence.** The values are ILP fit outputs, shown with small error bars in Fig. 5(b). At every gate voltage L_so < Lphi (38.5 vs 48.1 nm at 0 V; 44.5 vs 67.5 nm at 4 V), so B_so/B_phi = (Lphi/L_so)^2 = 1.55 at 0 V and 2.31 at 4 V. In the temperature series it is (112.1/39.6)^2 = 8.0 at 1.7 K. In spin-orbit WL theory, B_so above B_phi is the condition for weak antilocalization, a low-field negative magnetoconductance. None is shown: the window below 0.12 T is excluded and the data are referenced to 0.1 T. B_so itself (0.08-0.11 T) lies just below the fit window. The fitted L_so is therefore set mainly by the curve shape above B_so, and the fitted parameters predict, in the excluded range, a feature the paper does not show. Either the feature exists and is hidden by the processing, or the L_so values are not physical.

**Literature.** Niu et al. [C-004]: "System shows WAL when the phase coherence length is larger than the spin-relaxation length and WL otherwise." Knap et al. [C-005]: a minimum on the sigma(B) curve is the signature of DP relaxation.

**Alternatives.** The B_so parameter may be absorbing other curvature: the empirical prefactor A_ILP, EEI corrections, or multi-subband effects in a 15 nm film. Correlations are not reported (P-25).

**Standard practice.** Show the data through zero field at high resolution, and report the B_phi-B_so correlation (P-19, P-25, P-38).

**Strongest reading.** In the ILP fits, L_so is about 40 nm and changes by about 15% with gate. Its physical meaning is open, because the corresponding antilocalization feature is neither shown nor discussed.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a,b), Sec. III pp. 7-8, Fig. 3(b) window; C-004; C-005
- **Would settle it:** High-resolution magnetoconductance from 0 to 0.2 T at 1.7 K for each Vg, shown without the 0.1 T reference subtraction.

### E-04: tau_so from 5.7 to 4.1 ps

**Claim (verbatim).** "meanwhile the spin-relaxation time τso decreases from 5.7 to 4.1 ps (Fig. 5(c))." (Sec. III p. 8)

**Internal evidence.** By Eq. (5), with the same D for both lengths, tau_so/tau_phi = (L_so/Lphi)^2, whatever D is. With the paper's values:
- 0 V: tau_phi = 12.6 ps (Fig. 5c), (38.54/48.05)^2 = 0.643, so tau_so = 8.1 ps; the paper gives 5.7 ps.
- 4 V: tau_phi = 12.6 ps, (44.46/67.54)^2 = 0.433, so tau_so = 5.5 ps; the paper gives 4.1 ps.
The plotted tau_so values are 0.70-0.75 of what Eq. (5) and the paper's own lengths and tau_phi give. The decreasing trend survives (8.1 to 5.5 ps, -33%, against -28% quoted).

**Alternatives.** A different convention for B_so (e.g. a factor relating B_so to the spin-relaxation rate in the ILP linear limit) could be in use but is not stated. Eq. (5) as printed applies the same formula to both.

**Strongest reading.** tau_so decreases by about 30% from 0 to 4 V. The absolute values are inconsistent with Eq. (5) and the reported lengths.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (5), Fig. 5(b,c)
- **Would settle it:** The tau_so calculation, with the D and the B_so-to-tau_so relation used.

### E-05: Longer L_so with shorter tau_so explained by larger D

**Check.** Since L_so^2 = D tau_so, a doubled D with a 28% shorter tau_so gives L_so x sqrt(1.976 x 0.719) = 1.19, against the reported 1.15. The small difference reflects E-04. The explanation is arithmetic from Eq. (5) and holds.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-06: Headline: gate-enhanced spin-orbit coupling

**Claim (verbatim).** "A decrease in τso also suggests a stronger spin-orbit interaction at a higher gate voltage, which is expected as Rashba-type spin-orbit interaction will be enhanced at higher electric fields." (Sec. III p. 8; Abstract; Conclusions)

**Internal evidence.** Under the paper's own framework, DP relaxation with linear Rashba coupling (Eq. 9), 1/tau_so is proportional to (alpha_R kF/hbar)^2 tau_tr. With D = vF^2 tau_tr/2 and vF = hbar kF/m*, L_so^2 = D tau_so is proportional to (hbar kF/m*)^2 tau_tr x hbar^2/(alpha_R^2 kF^2 tau_tr) = hbar^4/(m*^2 alpha_R^2), i.e. L_so is proportional to hbar^2/(m* alpha_R). This is independent of tau_tr and kF. The spin-orbit field of the linear ILP theory likewise contains Omega_1^2 tau_1/D, which is independent of disorder. A shorter tau_so is therefore not by itself evidence of stronger SOC: under DP it follows from a longer tau_tr (motional narrowing) at fixed alpha_R. The disorder-independent measure of alpha_R is L_so. L_so increases from 38.54 to 44.46 nm (E-03), so at constant m* alpha_R decreases by a factor 38.54/44.46 = 0.87 (about -13%) from 0 to 4 V. A gate-induced increase of m* (non-parabolic Sn 5s band) would make the inferred decrease larger. The paper's own numbers, read through its own Eq. (9), point to weaker, not stronger, Rashba coupling at positive bias. The "expected" enhancement is also not shown: the sign of the gate field relative to the built-in asymmetry of the stack is not discussed.

**Literature.** Knap et al. [C-005], Eq. (38): H_SO^(1) = (c/(4 hbar e D)) 2 Omega_1^2 tau_1, with Omega_1 proportional to alpha_R kF for linear Rashba coupling, so H_SO is independent of tau_1 once D = vF^2 tau_1/2. Niu et al. [C-004] interpret gate-tuned SOI through L_so, which decreases with gate in their Te sample ("spin-relaxation length Lso decreases with gate voltage ... because of the Rashba and Dresselhaus SOI").

**Alternatives.** If cubic-in-k terms dominated, L_so would depend on kF. The paper adopts the linear limit throughout ("linear-SOC limit", Eq. 9), and with the WAL question of E-03 the L_so values themselves are uncertain. Neither possibility rescues the stated inference from tau_so.

**Standard practice.** Extract alpha_R from B_so (or L_so) with m* given, not from tau_so alone (P-36).

**Strongest reading.** tau_so (as computed) shortens with gate. Within the linear-Rashba DP model the paper uses, the reported L_so implies a slightly weaker Rashba coupling at positive bias. Enhanced SOC is not established.

- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Eq. (9), Eq. (5), Fig. 5(b,c), Sec. III p. 8; C-005
- **Would settle it:** alpha_R(Vg) extracted directly from B_so with m* from independent data (e.g. quantum oscillations or optics), together with the low-field data called for in E-03.

### E-07: Headline: DP spin relaxation confirmed

**Claim (verbatim).** "The gate-dependent spin-relaxation time further confirms the existence of the D'yakonov-Perel (DP) spin-relaxation mechanism" / "The linear fitting indicates that τso is inversely proportional to τtr, implying the existence of the DP spin-relaxation mechanism" (Abstract; Sec. III p. 8)

**Internal evidence.** The stated evidence is Fig. S5 (tau_so vs 1/tau_tr) with tau_tr from Supplementary Notes 3 and 5. None was supplied. Two indications can be read from the main text. (i) L_so changes by only 15% while D doubles. That is the DP expectation, where L_so does not depend on disorder; under Elliott-Yafet, tau_so is proportional to tau_tr and L_so would grow roughly as vF tau_tr. (ii) The characteristic DP signature named by Knap et al. [C-005], a magnetoconductance minimum, is not shown (E-03). The main text therefore neither establishes nor rules out DP, and the "confirms" rests on the missing figure. Over the gate range, tau_tr, kF and possibly alpha_R all change together, so tau_so inversely proportional to tau_tr alone would need kF and alpha_R constant (E-06).

**Literature.** The tau_so-vs-tau_tr test is the one used in ref. [24] [C-004] and described in [C-005].

**Alternatives.** EY relaxation; a mixture.

**Standard practice.** Fig. S5 with the tau_tr derivation and n(Vg) (P-20, P-36).

**Strongest reading.** Cannot be judged from the material supplied.

- **Verdict:** Cannot Evaluate
- **Severity:** Critical
- **Confidence:** Low
- **Basis:** paper: Sec. III p. 8 and Abstract (Fig. S5, Supplementary Notes 3 and 5 cited but not supplied)
- **Would settle it:** Fig. S5 and Notes 3 and 5, with n(Vg) from Hall data so that the kF change can be separated from the tau_tr change.

## Group E summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 2 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: E-06, E-07 (F-04)
- Registry changes made in this phase: none
