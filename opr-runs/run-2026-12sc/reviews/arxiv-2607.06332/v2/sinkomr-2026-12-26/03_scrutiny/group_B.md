# Phase 3: Group B, Extracting κ0/T and vF/vΔ

### B-01: Eq. 1 gives vF/vΔ

**Check.** Eq. 1 is the universal-limit result of Durst and Lee [C-002], valid for a clean-enough d-wave state with a known number of nodes (stated in the text). The c parameter used is not printed; c = 9.5 Å reproduces the result.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 1; C-002
- **Summary:** Standard universal-limit relation, with its assumptions stated.

### B-02: κ0/T = 14 ± 2

**Claim (verbatim).** "From the resulting fit shown in Fig. 2, we extract a value for the universal conductivity of κ0 /T = 14 ± 2 mW/K2 m." (Sec. III, p. 3, Fig. 2)

**Internal evidence.** Not marked headline: the title and abstract rest on vF/vΔ (B-07), not on this number. Refitting the four Fig. 2 points with Eq. 2 gives 14.37 mW/K²m and γB = 5.33 meV, reproducing the paper. A + B√B fitted to the same points gives 12.6 (rms residual 0.06 against 0.25); a free power A + BBⁿ gives n = 0.54 and A = 13.0. Changing the temperature-fit window moves the Eq. 2 intercept within 14.2–14.4 and the √B intercept within 12.4–12.7; which form fits better depends on the window. Four points do not select a form. The caption says the ±2 includes geometry; no component is given and model choice is not mentioned.

**Literature.** Kübert and Hirschfeld give this function for current perpendicular to the field, with ρ defined differently in clean and dirty limits, and √B-like behaviour at small ρ [C-007]. The fitted ρ is about 1.3 at 15 T and 5 at 1 T, so the low-field points sit where the model bends away from √B and the intercept is set by that bend.

**Alternatives.** The alternative is another field dependence, which gives a lower intercept. The zero-field estimates (13 linear, 11.6 from the decoupling fit's low-T limit) also lie at or below the low side.

**Standard practice.** Quoting the spread between reasonable extrapolation forms (P-8, P-21) is needed; more low-field points would be optional but decisive.

**Strongest reading.** κ0/T(B → 0) is about 12.5–14.5 mW/K²m from the field extrapolations, before geometric uncertainty.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; C-007
- **Would settle it:** Data at several fields below 1 T, and a stated model-dependence term in the error.
- **Summary:** Reproduced, but a √B extrapolation gives 12.6; model dependence is not stated.

### B-03: Impurity bandwidth and scattering rate

**Claim (verbatim).** "Assuming unitary limit scattering with a normal state scattering rate Γ, for which γB ≃ 0.61 √(ℏΓ∆0) [27], this yields ℏΓ/∆0 ≈ 0.12, assuming ∆0 = 4kB Tc = 25 meV." (Sec. III, p. 3)

**Internal evidence.** (5.3/(0.61×25))² = 0.121 reproduces. But 4kBTc at 76 K is 26.2 meV, which gives 0.11. γB comes from the fitted shape of four points; the data also follow √B (B-02), the small-impurity-bandwidth behaviour, so γB is weakly constrained.

**Literature.** The relation γ ≃ 0.61√(ΓΔ0) is Kübert and Hirschfeld's, in their dirty limit, where γ exceeds the Doppler energy scale [C-007]. Whether 5.3 meV exceeds that scale at 1–15 T is not shown.

**Alternatives.** A smaller Γ: the thermal Hall mean free path quoted for this crystal, 1040 Å [C-011], corresponds to ħΓ/kBTc ≈ 0.12 (ħΓ = ħvF/2ℓ = 0.79 meV), about four times below the 0.46 implied here. Against it, the cited quantum-oscillation work gives a mean free path of 85 Å [C-019] and a Dingle temperature of 18 K [C-018], about 0.4 and 0.7. These are normal-state rates that include small-angle scattering, so they probably overstate the relevant Γ.

**Standard practice.** State the uncertainty of γB and that the estimate is model dependent (P-3).

**Strongest reading.** The Eq. 2 fit parameter corresponds to ħΓ/Δ0 of order 0.1 if the dirty-limit relation applies.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; C-007
- **Would settle it:** An independent measure of Γ (Dingle temperature or thermal Hall) set beside the fit value.
- **Summary:** Arithmetic nearly reproduces; 4kBTc is 26 meV and the inferred rate is model dependent.

### B-04: Evidence of cleanliness

**Check.** Ref. 24 reports a mean free path of 1040 ± 150 Å for an Hg1201 crystal with Tc = 76 K [C-011]; refs 13 and 31 report quantum oscillations in Hg1201 [C-018, C-012]; ref 15 reports a Nernst magnitude between YBCO's two in-plane values [C-017]. The paper does not quote the mean free path, its strongest item. The quantum-oscillation papers give much shorter paths (85 Å and about 50 Å) [C-019] [C-018]; see B-06.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-011; C-012; C-018; C-017
- **Summary:** Cited sources show a clean crystal and clean sister crystals.

### B-05: Weak scattering dependence in other nodal systems

**Claim (verbatim).** "have demonstrated only weak dependence of the residual linear term κ0 /T on the scattering rate Γ, at least up to a value of ℏΓ/kB Tc comparable to that found here." (Sec. III, p. 3)

**Internal evidence.** The paper's ħΓ/Δ0 = 0.12 with Δ0 = 25 meV means ħΓ/kBTc ≈ 0.46.

**Literature.** Taillefer et al. find κ0/T unchanged up to Γ/Tc = 0.13, then a rise of 30–55 % across their range, about 40 % near Γ/Tc ≃ 0.6 [C-003]. Suzuki et al. find κ0/T unchanged below ħΓ/kBTc0 = 0.2 and at most 50 % higher at 0.6 [C-004]. Ref. 33 adds one Sr2RuO4 sample and calls the rise over a ten-fold change in Γ modest [C-020].

**Alternatives.** The sources themselves call the rise slight, small or modest, so the paper repeats their wording; the narrowing concerns its size. Definitions of Γ differ between studies (Taillefer et al. allow that theirs may be twice the relevant rate), which could move the comparison point down.

**Standard practice.** Give the number compared and the size of the rise at that number.

**Strongest reading.** At ħΓ/kBTc ≈ 0.46 the cited data allow κ0/T to exceed its universal value by up to roughly 30–50 %.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; C-004; C-020
- **Would settle it:** State the expected excess at the inferred Γ, with a consistent definition of Γ.
- **Summary:** At the inferred rate, the cited data show rises of up to 30–50 %.

### B-06: Sample is in the universal regime

**Claim (verbatim).** "We conclude that the level of scattering in our Hg1201 sample is sufficiently small for Eq. 1 to provide a valid determination of vF /v∆ ." (Sec. III, p. 3)

**Internal evidence.** The argument runs through ħΓ and B-05. By its own numbers the sample sits where the controls show κ0/T above the universal value. A 30–40 % excess would turn 14.3 into 10–11 mW/K²m and vF/vΔ from 23 into about 15–17.

**Literature.** Durst and Lee give the universal value independent of scattering in the weak-scattering limit [C-002]; the experiments show where it starts to fail [C-003, C-004].

**Alternatives.** The rate may be much smaller than the fit implies: the 1040 Å mean free path [C-011] gives ħΓ/kBTc ≈ 0.12, inside the flat range, and the √B-like field dependence also points to weak scattering. The paper does not make this argument, and its cited quantum-oscillation papers point the other way: 85 Å with the pocket velocity ħkF/m* gives about 0.4 [C-019], and a Dingle temperature of 18 K gives ħΓ/kBTc = π·18/76 ≈ 0.7 [C-018]. Those rates include small-angle scattering in the normal state, so they are probably upper estimates. The independent values therefore span about 0.1–0.7 and do not settle the matter.

**Standard practice.** Zn or irradiation series on Hg1201 would be the direct test but is optional if Γ is shown to be small independently (P-20).

**Strongest reading.** A large excess may well be absent, but neither the paper's Γ estimate nor the independent rates show it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3; C-003; C-004; C-011; C-019; C-018
- **Would settle it:** Derive Γ from the measured mean free path and bound the excess in κ0/T at that Γ.
- **Summary:** The paper's own rate estimate falls where its cited controls show a 30–50 % excess.

### B-07: vF/vΔ = 23 ± 3 for one node

**Claim (verbatim).** "Assuming contributions from only a single line node per quadrant on the Fermi surface leads to a value of vF /v∆ = 23 ± 3" (Abstract; Sec. III, p. 3)

**Internal evidence.** With c = 9.5 Å, kB²/(3ħc) = 0.632 mW/K²m, so 14.3 ± 1.75 gives 22.6 ± 2.8: the arithmetic holds. The interval carries the fit's stated error only; a √B extrapolation (12.6) gives 19.9, at the lower edge of 23 ± 3, so the model choice alone barely leaves the interval. The scattering question of B-06 is not included and is the larger term.

**Literature.** Eq. 1 is standard [C-002].

**Alternatives.** The assumption of one node is stated in the claim.

**Standard practice.** Add extrapolation-model and scattering terms (P-3). The abstract states the value without them; it rests on the universal-regime demonstration that B-06 finds incomplete.

**Strongest reading.** For one node per quadrant, vF/vΔ is about 20–23, with further downward room if scattering matters.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 1, Fig. 2; C-002
- **Would settle it:** As for B-02 and B-06.
- **Summary:** Arithmetic holds; the ±3 omits extrapolation-model and scattering uncertainty.

### B-08: Larger than other cuprates at this doping

**Claim (verbatim).** "We can readily see that the value we obtain here for Hg1201 is significantly larger than that of similar compounds near p = 0.11 for which reliable estimates are available." (Sec. III, p. 3, Fig. 3)

**Internal evidence.** Near p = 0.10–0.11, Fig. 3 shows 8.1 (YBCO, p = 0.10), about 6 (YBCO, p = 0.095) and 10.8 ± 2 (Bi2212 ARPES), against 22.5. Even the lower values of B-02 and B-06 (about 15–20) stay above these.

**Literature.** Sutherland et al. tabulate 7.9–8.7 for underdoped YBCO [C-006]. The 'Li 2008' YBCO points come from a phonon study that refits Zn-doping data of Sun et al.; 6.3 and 11.5 mW/K²m reproduce about 6 and 11–12 [C-005]. They are a reanalysis, not a second measurement.

**Alternatives.** The Hg1201 ARPES point at p = 0.144 is already 18 [C-009], higher than the others at that doping. This bears on the interpretation (C-01), not on the comparison as worded.

**Standard practice.** The comparison is across compounds; no other Hg1201 doping measured by κ exists here (P-5).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-006; C-005; C-016
- **Summary:** At p ≈ 0.1 the value is well above the YBCO and Bi2212 estimates shown.

### B-09: Masses suggest smaller vF

**Claim (verbatim).** "from the larger effective masses seen in quantum oscillation measurements of Hg1201 (m∗ = 2.7 m0 ) compared to YBCO (m∗ = 1.9 m0 ) one might instead expect a smaller value of the Fermi velocity (and thus a smaller vF /v∆ ) for Hg1201." (Sec. III, pp. 3–4)

**Internal evidence.** The pocket areas differ too (about 840 T against 530 T), so the pocket-averaged velocity ratio is √(840/530)×1.9/2.7 ≈ 0.89, not 0.70.

**Literature.** A cyclotron mass of the reconstructed pocket [C-019] is not the nodal velocity. ARPES on Hg1201 at Tc = 95 K gives 2.0 eVÅ from a 0–40 meV fit [C-009]; the comparable Bi2212 velocity at 30–40 meV is about 1.8 eVÅ, while the velocity within 7 meV of the Fermi level falls with underdoping [C-016]. None of this is a Hg1201 value near p = 0.11.

**Alternatives.** A larger nodal vF in Hg1201 would itself raise vF/vΔ. The pocket-averaged estimate (0.89) still points slightly downward, but it is not the nodal quantity.

**Standard practice.** Compare nodal velocities measured at the node.

**Strongest reading.** Pocket masses give no reliable expectation for the nodal vF.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-009; C-016; C-019
- **Would settle it:** Near-nodal ARPES vF for Hg1201 at p ≈ 0.1.
- **Summary:** A pocket cyclotron mass does not fix the nodal vF, and the paper offers no nodal velocity for Hg1201 at this doping.

## Group B summary

- Verdicts: 3 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-07, B-08
- Registry changes made in this phase: none
