# Group E

### E-01: Computed splitting

**Claim (verbatim).** "the nominally zero-energy mode consists of two peaks separated by δϵ = 16.8 µeV." (p. 3; S5)

**Internal evidence.** S5 states that at a Dynes width of 5 µeV the zero mode splits into two peaks 16.8 µeV apart. No spectrum is shown, the site is not given, and peak positions cannot be checked against any figure.

**Literature.** Not applicable.

**Alternatives.** The two peaks could be two other levels.

**Standard practice.** Plot the spectrum, and the splitting against length.

**Strongest reading.** The text reports a small computed splitting.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, S5
- **Would settle it:** A figure of the computed end spectrum at 5 µeV.
- **Summary:** The computed spectrum behind the number is not shown.

### E-02: Localization length from Eq. (1)

**Claim (verbatim).** "Using the calculated splitting yields ξM ≃ 10.5 Å" (p. 3)

**Internal evidence.** Headline flag set to no: the abstract states the length in sites (E-03), and 10.5 Å is the intermediate step. Arithmetic, with ħ²/me = 7.62 eV·Å², kF = 0.340 Å⁻¹, L = 57 Å: Eq. (1) at ξ = 10.5 Å gives 9.5 µeV. With δε = 16.8 µeV, the peak separation p. 3 defines, it gives ξ = 11.1 Å; with half that value (8.4 µeV, each level's offset from zero) it gives 10.4 Å, which matches the quoted 10.5 Å. The paper does not say which it used. cos(kF L) = cos(19.4) = 0.86, set to 1. Twelve atoms span 11 spacings (52 Å), not 57. Each of these moves ξ by under 10%. The larger problem: Eq. (1) takes the band velocity as ħkF/me with the host kF, while p. 3 says the Shiba-band velocity is "strongly renormalized".

**Literature.** Eq. (1) matches ref. 19 [C-001] apart from a factor 2; its source, Das Sarma et al. [C-002], states that the mass and wave vector are those of the nanowire's effective band.

**Alternatives.** Reviewer's order-of-magnitude estimate (heuristic): replacing the prefactor ħv/ξ by the gap scale, δε ≈ 2Δ e^(−nL/ξ), with Δ = 84–204 µeV, n = 1 or 2, δε = 8.4 or 16.8 µeV and L = 57 Å gives ξ = nL/ln(2Δ/δε) ≈ 15–50 Å (3–10 sites). The result depends strongly on the prefactor, so one splitting at one length does not fix ξ.

**Standard practice.** Extract ξ from computed splitting against length, or from the spatial decay of the computed wave function (P-8, P-14).

**Strongest reading.** The measured and computed profiles decay over roughly 5–10 Å from their maxima; that, not Eq. (1), supports a short length.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (1), p. 3, S5; C-001; C-002
- **Would settle it:** Computed splitting for several chain lengths, fitted to an exponential with free prefactor.
- **Summary:** Eq. (1) returns about 10.5 Å only with a host velocity the paper says does not apply to the Shiba band. Short profile decay is visible.

### E-03: Three lattice sites

**Claim (verbatim).** "corresponding to an edge-state localization of three lattice sites" (p. 3)

**Internal evidence.** 10.5 Å / 4.75 Å = 2.2 spacings (three atoms fall within that distance). The number rests on E-02. Independently, Fig. 4b,c show end weight concentrated within about two to three atoms of each end region.

**Literature.** No source gives the value.

**Alternatives.** Profile width in STM includes tip and substrate spread and is not by itself the Majorana decay length.

**Standard practice.** Fit the decay of measured and computed profiles, with uncertainty (P-2).

**Strongest reading.** End weight is confined to a few sites; a localization length of about three sites is not extracted by a valid method.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Fig. 4b,c, Eq. (1)
- **Would settle it:** Exponential fit to the end profiles and a length series of the splitting.
- **Summary:** A few-site confinement is visible; the stated derivation does not hold.

### E-04: Agreement with the measured extension

**Claim (verbatim).** "in very good agreement with the edge-mode extension shown in Fig. 4(b)." (p. 3)

**Internal evidence.** Fig. 4b maxima are about 10 Å wide at half height; for |ψ|² ∝ e^(−2x/ξ) this is the order of ξ ≈ 10 Å. The maxima sit inside the chain ends and no decay is fitted.

**Literature.** Not needed.

**Alternatives.** Width can be set by the atomic orbital extent and tip convolution.

**Standard practice.** Fit the decay.

**Strongest reading.** The profile width and 10.5 Å are of the same order.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Would settle it:** A fitted decay length with uncertainty.
- **Summary:** "Very good agreement" is an unfitted order-of-magnitude match.

### E-05: Consistency with velocity renormalization

**Claim (verbatim).** "The independently extracted value ξM ≃ 10.5 Å is therefore consistent with the velocity-renormalization mechanism [24] expected for magnetic-atom Shiba chains." (p. 4)

**Internal evidence.** ξ comes from Eq. (1) with the bare host velocity, so it cannot test renormalization. No veff of the computed band is given, and the splitting and the Shiba band come from one calculation, so the value is not independent of it.

**Literature.** Peng et al. [C-006] derive ξ = ħṽF/Δtop with ṽF reduced by Z = (1 + Γ/Δ)⁻¹ for a chain of Anderson impurities. It supports the mechanism in that model, not a number for Cr/Bi2Pd.

**Alternatives.** Short profiles could also come from local YSR character.

**Standard practice.** Report veff from the computed band and compare ħveff/Δ with ξ.

**Strongest reading.** Renormalization is a known route to short Majorana lengths.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3–4, Eq. (1); C-006
- **Would settle it:** veff and Δ from the infinite-chain band structure.
- **Summary:** Neither independent nor a test of renormalization.

### E-06: Different from Nb-based chains

**Claim (verbatim).** "The large ∆topo gap and consequently the short zero-energy mode localization length places Cr/β-Bi2 Pd in a regime distinct from Nb-based Shiba chains [11, 33]" (p. 4)

**Internal evidence.** Only one length (12) shows separated end modes, so no length dependence of the splitting is measured. Splitting below the feature width of order 0.1 meV would not be seen.

**Literature.** Refs. 11 [C-007] and 10 [C-011] study Mn/Nb chains over many lengths; ref. 11 finds oscillating end-state energies. Ref. 33 is the preprint of ref. 11.

**Alternatives.** At some Mn/Nb lengths the splitting also vanishes; one length cannot tell suppression from such a node.

**Standard practice.** Same measurement at many lengths (P-12).

**Strongest reading.** Cr12 shows end weight at zero bias within resolution.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2a, 4b; C-007
- **Would settle it:** End-mode energies for, say, Cr10 to Cr20.
- **Summary:** A contrast in length dependence needs a length dependence.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
