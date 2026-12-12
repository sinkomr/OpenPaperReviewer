# Group B: Neutron scattering and magnetic structure

Re-read before this group: Secs. III.B, III.C, IV; Figs. 1c, 6, 7, 8, 10; SM S2, S3, Tables S1–S3, Fig. S2.

### B-01: No extra superlattice reflections

**Check.** Fig. 6 shows (h k 0) elastic maps at 1.7 and 15 K that look the same, with no additional peaks; consistent with k = 0 found by Laue and four-circle diffraction in [C-001]. Weak magnetic intensity on top of nuclear peaks is not expected to be visible here, as the text says.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: Magnetic SF intensity at (1 2 0)

**Check.** Fig. 7a: the Px SF peak intensity falls from ~43 cps below ~4 K to ~17 cps above ~7.5 K, while NSF stays at ~66–68 cps; the inset shows a resolved SF peak at 1.6 K and none at 9 K. Temperature dependence plus polarization analysis establishes the magnetic origin (P-23 complies).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-03: (2 0 0) "directly points" to a b-component

**Claim (verbatim).** "in particular (2 0 0), see Fig. 7b. The latter is especially important, as it directly points to the presence of the magnetic moment component along the b-axis." (Sec. III.B, p. 6)

**Internal evidence.** Fig. 7b: the (2 0 0) Px SF intensity drops from ~150 to ~127 cps across TN while NSF (×0.05) is flat, so there is magnetic scattering at Q ∥ a*. Px SF measures the moment component perpendicular to Q, here the components along b and along c (both are ⊥ a*). The text says the Pz data (SM S2) exclude a c-component. However, in this monoclinic cell (β = 103.16°) a moment along a is not parallel to a*: its component perpendicular to a* is |m_a| sin 13.16° = 0.23 m_a, directed along c. The SM itself uses this factor ("the NSF-signal does not contain the c-component only but also a finite a-component equal ≈ 0.23Ma"). So the a-component that all models agree on also contributes SF intensity at (2 0 0), at 0.23² ≈ 5% of its full weight times the (2 0 0) magnetic structure factor. The (2 0 0) signal therefore shows a moment component perpendicular to a*, which may be b, or the c-projection of m_a, or both; the paper does not compute the contribution of an a-only model at (2 0 0).

**Literature.** [C-003] argued from the H∥b metamagnetic transition that "there must also be a spin component along b", which is independent support for a b-component. [C-001] refined only an a-component with two magnetic reflections.

**Alternatives.** The a-moment projection explained above; nothing in the paper excludes it quantitatively. The Pz measurement on (1 2 0) constrains the vertical (c) component of the total moment, which includes the 0.23 m_a projection; it does not separate b from the a-projection at (2 0 0).

**Standard practice.** The usual demonstration is a refinement with and without the b-component, with R-factors (P-24, P-47). Table S3 lists only models that include b-components.

**Strongest reading.** There is magnetic intensity at (2 0 0), which requires a moment component perpendicular to a*; a b-component is plausible and independently suggested by the H∥b transition, but the (2 0 0) data alone do not "directly" show it.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7b; SM S2 (0.23 Ma statement); Sec. I lattice parameters (β = 103.16°); C-003
- **Would settle it:** the calculated (2 0 0) magnetic intensity of the best a-only Γ4 model compared with the observed ΔISF, or a refinement with the b-components fixed to zero and its RwF2.

### B-04: Flipping ratio ~20

**Check.** Stated value at 50 K with corrections per Refs. [38–40]. A flipping ratio of ~20 is ordinary for a Heusler TAS setup. The correction procedure is cited but its parameters are not given (P-13 not enough detail); hydrogen spin-incoherent scattering, which contributes to the SF channel, is not discussed (P-26). These are notes.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-05: 23 reflections

**Claim (verbatim).** "In total, we collected 23 reflections to model the magnetic structure." (Sec. III.B, p. 6)

**Internal evidence.** Fig. 7c is captioned "The (h k 0) color map of all the collected reflections", but it shows 15 markers: (2 0 0); (0 1 0), (1 1 0), (2 1 0), (3 1 0), (4 1 0); (1 2 0), (4 2 0); (0 3 0), (1 3 0), (2 3 0), (4 3 0); (2 4 0), (3 4 0), (4 4 0) (counted on a 200 dpi rendering). The caption says markers are proportional to log ΔISF, so reflections with ΔISF ≤ 0 may not be plotted, but that is not stated. The list of reflections, their intensities and errors is not given in the paper or SM (P-18, P-45).

**Strongest reading.** At least 15 reflections with positive ΔISF were measured; the full set of 23 is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7c and caption; Sec. III.B
- **Would settle it:** a table of all 23 reflections with observed and calculated magnetic intensities and errors.

### B-06: Γ4 best

**Check.** SM S3: "Checking all the irreps, only Γ4 was found to describe the experimental data"; Table S2 lists the four irreps. No R-factors for Γ1–Γ3 are given (P-24 partly; P-47 departs), so the statement is asserted. It agrees with [C-001], which narrowed the choice to Γ2 or Γ4 and chose Γ4 from magnetization. Accepted as the paper's result with that note.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-07: "0.45 to 0.9 µB … almost the same reliability factors"

**Claim (verbatim).** "a range of magnetic moments from about 0.45 to 0.9 µB was found to have almost the same reliability factors of the obtained magnetic structures." (Sec. III.C, p. 7)

**Internal evidence.** SM Table S3 gives RwF2 (%) by fixed moment: 0.4 → 36.7; 0.47 → 19.0; 0.5 → 16.2; 0.6 → 15.0; 0.7 → 14.4; 0.8 → 14.2; 0.9 → 14.1; 1.0 → 14.3; 1.1 → 14.6. The 0.47 µB model, shown as Fig. 8a, has RwF2 = 19.0, 35% higher than the minimum (19.0/14.1 = 1.35); the 0.5 µB model is 15% higher. The range of near-equal R (within ~6% of the minimum) is 0.6–1.1 µB, not 0.45–0.9 µB. Also, 1.0 and 1.1 µB fit as well as 0.7 µB, so the upper end is not bounded by the data at 0.9 µB; the main text limits the search to "the Cu2+ theoretical maximum of 1 µB" while Table S3 extends to 1.1 µB.

**Literature.** [C-001] estimated 0.30 ± 0.15 µB from two reflections; Table S3 gives RwF2 = 36.7% at 0.4 µB, so the present data disfavour moments near the earlier value, which the paper does not discuss.

**Alternatives.** None needed: this is a reading of the paper's own table.

**Standard practice.** A moment bound should come with the criterion used (Δχ² or Hamilton R-ratio test) (P-46, P-47, P-48 depart).

**Strongest reading.** Moments of about 0.6–1.1 µB give nearly equal RwF2 (14.1–15.0%); 0.47–0.5 µB fits noticeably worse and 0.4 µB much worse.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SM Table S3; Sec. III.C
- **Would settle it:** a stated statistical criterion applied to Table S3, giving a confidence interval for the moment.

### B-08: Moments 0.47(1) and 0.70(1) µB

**Claim (verbatim).** "The refined Cu moment is reduced to 0.47(1) µB. In the second, the linear chains consist of noncollinear 0.70(1) µB moments" (Sec. III.C, p. 7)

**Internal evidence.** The SM says "The only refinable parameters were the angular moment positions within the ab-plane", and Table S3 lists 0.47* and 0.7* as fixed "Total Moment" values. If the moment was fixed, a ±0.01 µB uncertainty is not a fit result; if it was refined in a further step for these two symmetric configurations, that step is not described. Either way, Table S3 shows the data cannot distinguish moments between 0.6 and 1.1 µB (B-07), so ±0.01 µB greatly understates the uncertainty of the ordered moment. The form factor, extinction and absorption treatment are not stated (P-25).

**Alternatives.** Not applicable.

**Strongest reading.** For the constrained configurations of Fig. 8, moments of ~0.5 and ~0.7 µB are among those compatible with the data; the moment is not determined to better than roughly 0.5–1.1 µB.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SM S3 and Table S3; Sec. III.C
- **Would settle it:** state how the (1) uncertainties were obtained, and quote the moment with an interval derived from the R-factor profile.

### B-09: All refined structures noncollinear within chains

**Check.** Every row of Table S3 has four in-plane moment directions that are not collinear (e.g. at 0.47 µB, Cu1 = Cu2 at (−0.204, 0.428) and Cu3 = Cu4 at (0.444, −0.168), an angle of 137° between them; at 1.0 µB three distinct directions). As a description of the refinement results under the stated constraints (Γ4, equal moments, moments in the ab-plane), the statement holds.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-10: Noncollinear ab-plane ground state (headline)

**Claim (verbatim).** "Polarized neutron diffraction reveals a noncollinear magnetic ground state confined to the ab-plane." (Abstract; Secs. III.B–C, IV, V)

**Internal evidence.** What the data show: magnetic intensity on ~15–23 (h k 0) reflections (Fig. 7c); a component ⊥ a* at (2 0 0) (B-03); small vertical component at (1 2 0) in Pz (Fig. S2). What the refinement does: Γ4 assumed best (B-06), all four Cu moments fixed equal, moments constrained to the ab-plane, four angles refined at each fixed moment (Table S3). Under these constraints all solutions are noncollinear (B-09); since the four-angle space contains collinear arrangements as a special case, convergence to noncollinear solutions is evidence in their favour, but its weight cannot be judged without the R-factor of the best collinear point. The only collinear alternative reported, a P-1 model with collinear AFM-coupled chains, is "significantly worse" with no number (B-12). A collinear arrangement within Γ4 with the common moment direction free in the ab-plane (i.e. the earlier model rotated toward b, which Sec. I mentions) has no reported R-factor. The paper itself says "Although neither of these structures is a unique solution" and "The exact type of magnetic order is impossible to deduce based purely on the measured neutron scattering data, but all the refinements point to a noncollinear magnetic structure" (Sec. IV). The RwF2 values (14–19%) are fairly high, and the ab-plane confinement is an input to the refinement, supported by Fig. S2 and by H∥c showing no transition (A-05).

**Literature.** [C-001] proposed a collinear structure with a-moments and said "the unique determination of the magnetic structure is impossible". The DFT model of [C-004] states that "the frustration by J4A does not lead to a departure from collinearity", i.e. the calculated exchange set favours collinear order; the paper cites [C-004] but does not address this. [C-003] argued that a collinear structure rotated toward b cannot explain the H∥[100] transition and that the moments "most likely lie in the ab plane", which supports the in-plane part and motivates noncollinearity on independent grounds.

**Alternatives.** (1) Collinear order tilted in the ab-plane (not quantitatively excluded). (2) Unequal moment sizes on the four sites, which could reproduce intensities with a collinear arrangement (excluded only by assumption). (3) Twin/stacking domains [C-001] redistributing intensity among reflections (not modelled). (4) Small c-component, consistent with the "small moment canting off the ab-plane" the Discussion invokes for H∥c (Sec. IV), which sits uneasily with "confined".

**Standard practice.** Symmetry analysis is done (P-24 partly); alternatives within the same irrep are not refined against the same data with reported R-factors (P-47 departs); parameter correlations are acknowledged but not quantified (P-46); the number of parameters (4 angles + scale) is small relative to 23 reflections (P-45 complies). Polarized analysis is a strength (P-23).

**Strongest reading.** The ordered moment has components along a and, very probably, b (polarized data plus the H∥b transition), lies mainly in the ab-plane, and constrained Γ4 refinements with equal moments favour noncollinear arrangements; a collinear arrangement has not been excluded quantitatively, and the structure is not determined.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III.C; Sec. IV; SM S3, Table S3, Fig. S2; C-001; C-003; C-004
- **Would settle it:** RwF2 (with a significance test) for the best collinear Γ4 model with the common moment direction free in the ab-plane, refined against the same 23 reflections.

### B-11: "Unambiguously demonstrates"

**Claim (verbatim).** "Their outcome unambiguously demonstrates that the ground state in brochantite is a noncollinear magnetic order constrained in the ab-plane." (Sec. I, p. 2)

**Internal evidence.** The same evidence as B-10. The paper's own Sec. III.C ("neither of these structures is a unique solution") and Sec. IV ("impossible to deduce") are more cautious than "unambiguously".

**Strongest reading.** As for B-10; "unambiguously" is not supported.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-10
- **Basis:** paper: Secs. I, III.C, IV
- **Would settle it:** as for B-10.

### B-12: P-1 collinear-chain model "significantly worse"

**Claim (verbatim).** "Refinement using this model resulted in reliability factors that were significantly worse than that in the models presented in Fig. 8." (Sec. III.C, p. 7)

**Internal evidence.** No R-factor, parameter count comparison or criterion is given, here or in the SM. The model has eight parameters versus four for the Γ4 models, so a worse fit with more parameters would be informative if quantified.

**Alternatives.** Convergence to a local minimum (eight coupled angle/moment parameters, 23 reflections) could make the model look worse than it is; the starting points are not described.

**Standard practice.** P-47 departs (no criterion), P-8 (alternative tested but not shown).

**Strongest reading.** A collinear-chain model was tried and, by the authors' account, fitted worse.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III.C (no value given)
- **Would settle it:** the RwF2 of the P-1 collinear model and of the Fig. 8 models on the same reflections, with the number of free parameters.

### B-13: Gap closes at TN (not shown)

**Check.** "additional measurements … show" is asserted with no data, here or in the SM (P-14). The statement is plausible and only supports the reading of the gap as an anisotropy gap.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV (no figure)
- **Would settle it:** the temperature dependence of the gap energy with error bars.

### B-14: Jb ≈ 1.5 meV, Ja < 0.5 meV

**Claim (verbatim).** "a much smaller inter-chain coupling roughly along b, Jb ≈ 1.5 meV, and a very weak coupling roughly along a, Ja < 0.5 meV" (Sec. IV, p. 9)

**Internal evidence.** The text calls Figs. 1c and 10 "Experimental dispersion bandwidths". Fig. 10b shows the mode along (0 k 0.2) between roughly 1 and 2 meV; Fig. 10a along (h 2 0.2) is flatter. So the numbers are bandwidth-scale estimates read from dispersions, not fitted exchange constants, and no spin-wave fit is shown. The ordering (k-dispersion larger than h-dispersion) is visible.

**Literature.** The cited work [C-001] reports "little dispersion ... in other, h and k directions", adds "the weak dispersion along the h direction can be the result of structural disorder", and gives no values for Jb or Ja; I did not find 1.5 meV or 0.5 meV there. [C-004] gives DFT interchain couplings J3 ≈ 28 K (~2.4 meV) and J⊥ ≈ 10 K, a different decomposition.

**Alternatives.** A bandwidth is not equal to an exchange constant: the relation depends on the number of bonds, spin and the model.

**Strongest reading.** INS shows weaker dispersion along a than along b, with bandwidths of order 1 meV and less; the specific exchange values are not derived.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 1c, 10; Sec. IV; C-001
- **Would settle it:** a spin-wave fit of the h and k dispersions giving Jb and Ja with uncertainties.

### B-15: Hb agrees with Zeeman energy of the gap

**Claim (verbatim).** "the transition along the b-axis looks as a spin-flop transition since the value of Hb agrees well with a Zeeman energy of 1.5 meV corresponding to the observed gap" (Sec. I, p. 2)

**Internal evidence.** Recomputed: gµBµ0Hb = 2.03 × 0.05788 meV/T × 13.9 T = 1.63 meV (with g = 2: 1.61 meV). So 13.9 T corresponds to ~1.6 meV, close to 1.5 meV. The question is the gap value. Fig. 1c (same data as [C-001] Fig. 5a) shows the magnon intensity beginning near ~1 meV at l ≈ ±0.19.

**Literature.** The cited source reports "A finite spectral gap ∆ = 1.0(1) meV was observed in zero-field spectra" [C-001]; [C-003] quotes the same "1.0(1) meV [18]". A 1.0 meV gap corresponds to µ0H = 1.0/(2.03 × 0.05788) = 8.5 T, not 13.9 T. The erratum [C-002] could not be read beyond its record, so whether it changed the gap is unknown; the arXiv version of [C-001] that was read was posted on the date the erratum was received, and [C-003] (2025) still quotes 1.0(1) meV.

**Alternatives.** "1.5 meV" might refer to another energy (e.g. the top of the k-dispersion, which the Discussion links to Jb ≈ 1.5 meV); then the sentence misnames it as "the observed gap".

**Strongest reading.** Hb corresponds to a Zeeman energy of ~1.6 meV, which is comparable to the interchain bandwidth along b; it does not match the gap reported in the cited work.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-003; paper: Fig. 1c, Sec. I
- **Would settle it:** state the gap value used and its source; if 1.0(1) meV, revise the spin-flop argument.

## Group B summary

- Verdicts: 5 Supported, 5 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-10 (D-08, E-03, E-04, E-05), B-14 (D-06, E-03), B-15 (D-01)
- Registry changes made in this phase: none
