# Scrutiny, group D: Temperature, field and contact-to-contact dependence

### D-01: Features vanish at Tc

**Check.** Fig. 3(a) shows the peak at 3.6 K and a flat trace at 4.3 K; Fig. 4 is consistent. No temperature lies between 3.6 and 4.3 K for #2, so the closing temperature is bracketed, not located.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Spectra are flat at 4.3 K and above.

### D-02: Large gap is BCS-like

**Check.** Figs. 3(c) and 4(c) agree with BCS within the bars. Refit of #5: with Γ, Z fixed, Δ = 0.50, 0.48, 0.46 meV at 2.4, 2.8, 3.2 K against BCS 0.53, 0.50, 0.45. With Γ, Z free the fall is faster (0.36 at 3.2 K), so the agreement depends moderately on the fit choice.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Points follow BCS within their bars, and #5 refits with fixed Γ, Z stay within about 5% to 3.2 K.

### D-03: Small gap deviates from BCS with a long tail

**Claim (verbatim).** "the smaller gap ∆S =0.4 meV deviates from the BCS behavior, and seems to follow a BCS behavior with an assumed Tc ∼ 2.7 K initially but persists up to the authentic Tc ∼ 4.3 K with a long tail" (Results; Figs. 3(c), 4(d))

**Internal evidence.** Refit of contact #1 (Γ, Z free): Δ = 0.33, 0.28, 0.25, 0.24, 0.13 meV at 0.3, 1.0, 2.0, 2.5, 3.2 K, with Γ drifting 0.063→0.011→0.088 meV and Z to 0. With Γ, Z fixed at 0.3 K values: 0.33, 0.31, 0.31, 0.29, 0.18 (BCS with Tc 4.3 K: 0.33, 0.33, 0.32, 0.30, 0.25). The fixed-barrier fits are much worse (rms 4–6 times larger at 1–2 K), so the reduction is favoured. Extracted values end at 3.2 K, but Fig. 4(b) still shows a weak signal at 4 K, above the assumed 2.7 K. The text’s high-temperature fits are called unreliable for #2 two lines earlier.

**Literature.** Daghero and Gonnelli [C-007] show that a small gap in weakly coupled bands can behave this way.

**Alternatives.** Γ–Δ correlation once thermal width exceeds Δ; a lower local Tc for the small-gap region.

**Standard practice.** Δ(T) with Γ, Z policy stated and uncertainties (P-6).

**Strongest reading.** The small gap falls below a single BCS curve from about 1 K and survives past 2.7 K; the shape of the tail is not well determined.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(c), 4(d); C-011
- **Would settle it:** Report Γ(T), Z(T), and Δ(T) under fixed and free barrier parameters.
- **Summary:** The deviation from BCS is supported; the tail’s values carry large, fit-dependent uncertainty and end at 3.2 K.

### D-04: Field dependence of both gaps

**Claim (verbatim).** "complying with the typical … type-II superconductor behavior with ∆(H) = ∆0" (Results; Fig. 3(d))

**Internal evidence.** Curves sit below the zero-field point (0.58 against 0.61 meV) and end at 1600 and 1300 Oe for ΔL and ΔS. A zero-field BTK form is fitted to vortex-state spectra, where broadening and normal-core fraction are not modelled.

**Literature.** Vortex-state PCS is usually modelled with a normal fraction [C-007].

**Alternatives.** Core filling of the contact area mimics a gap reduction.

**Standard practice.** Include a normal-state fraction (P-7).

**Strongest reading.** Superconducting features weaken and narrow with field and are gone by about 1500–2000 Oe.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(d)
- **Would settle it:** Refit with a field-dependent normal fraction.
- **Summary:** Both fitted gaps fall with field; the square-root law is a loose description and uses different Hc2 for the two gaps.

### D-05: Gap histogram

**Claim (verbatim).** "The larger gap ∆L is concentrated in a narrow range around 0.6 meV, while the smaller gap ∆S owns a broad distribution between 0.2 and 0.4 meV." (Results; Fig. 5(a))

**Internal evidence.** The bars total 47 small-gap and 26 large-gap entries. The number of contacts is only “dozens”. The deposit [C-011] holds a few tens of spectra and no table of fitted gaps. Refits of eight deposited “spatial homogeneity” spectra give single gaps of 0.51–0.63 meV.

**Literature.** Not applicable.

**Alternatives.** The distribution may reflect contact selection or the allowed fit ranges.

**Standard practice.** List of contacts, fitted parameters and inclusion rule (P-3).

**Strongest reading.** A large-gap scale near 0.55–0.6 meV recurs.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5(a); C-011
- **Would settle it:** Deposit the per-contact fit table.
- **Summary:** The fit values, number of contacts and selection behind the histogram are not given or deposited.

### D-06: Four contacts without the large gap

**Claim (verbatim).** "Four representative G(V) curves from mechanical PCS are shown in Fig. 5(b) in the absence of the larger gap ∆L . The ∆S gap value can be obtained by optimally ﬁtting the G(V) curves with a single-gap BTK model, ranging from 0.2 to 0.4 meV." (Results; Fig. 5(b))

**Internal evidence.** Refits: #6 0.28, #8 0.32, #9 0.49 meV. For #9, fixing Δ = 0.40 meV raises rms from 0.0097 to 0.044 (Γ, Z free); its peaks sit at ±0.42 mV against ±0.26–0.29 for the others; a two-gap fit (0.63 and 0.43 meV) halves rms. In the deposit the files “Figure5/#7”, “Figure2/#1” and “Figure4/#1/0.3k” are byte-identical, and the Fig. 5(b) #7 trace matches Fig. 2 #1. So “#7” is not an additional contact.

**Literature.** Not applicable.

**Alternatives.** A different BTK implementation or normalization could shift #9 somewhat; it would need to shift it by 0.09 meV or more. Contact #1 may indeed be mechanical; the paper does not say.

**Standard practice.** Contacts should be identified consistently (P-12) and fit values printed.

**Strongest reading.** #6 and #8 have gaps near 0.3 meV; #1 is shown twice under two numbers.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b); C-011
- **Would settle it:** Print Δ, Γ, Z for #6–#9 and state that #7 is #1.
- **Summary:** Contact #9 fits with Δ ≈ 0.49 meV, and panel #7 is the same data file as contact #1.

### D-07: Same temperature evolution for all contacts

**Claim (verbatim).** "the normalized gap ∆S /∆0S for all contacts follow the same temperature evolution as shown in Fig. 5(c)" (Results; Fig. 5(c))

**Internal evidence.** Read from Fig. 5(c): Δ/Δ0 at 2 K is 0.45 (#6), 0.72 (#7), 0.47 (#8), 0.74 (#9, at 1.9 K); near 3 K 0.15 (#8), 0.31 (#7 at 3.2 K), 0.42 (#9). All lie below the BCS line, which the panel does show.

**Literature.** Not applicable.

**Alternatives.** Different local Tc or fit degeneracy (D-03).

**Standard practice.** Error bars and a stated criterion for “same” (P-6).

**Strongest reading.** All four extracted series fall below BCS(4.2 K); they do not coincide.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5(c)
- **Would settle it:** Uncertainties on the points and the underlying spectra.
- **Summary:** At 2 K the plotted values split into about 0.46 (#6, #8) and 0.73 (#7, #9), with no error bars.

### D-08: Common origin of the small gaps

**Claim (verbatim).** "We thus conclude that the smaller gaps ∆S within the range of 0.2-0.4 meV should share a common origin." (Results; Discussion)

**Internal evidence.** Depends on D-07.

**Literature.** Not applicable.

**Alternatives.** Different bands, directions or degraded surfaces.

**Standard practice.** A test that separates these (P-7).

**Strongest reading.** A common origin remains possible.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-07
- **Basis:** paper: Fig. 5
- **Would settle it:** Directional contacts on oriented crystals.
- **Summary:** Rests on a common temperature dependence that the figure does not show.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-03, D-05, D-06
- Registry changes made in this phase: none
