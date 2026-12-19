# Group A: Samples, instruments and context

### A-01: Co-alignment of the unpolarised-experiment crystals

**Check.** The Methods (p. 14) give 27 pieces, 0.9 g, aligned in the [H,K,0] plane with Laue checks; this is the same assembly as in the earlier Nature paper [25], from which part of Fig. 2 is taken. Nothing in the later results depends on the numbers beyond counting statistics. The Tc and mosaic of the pieces are not stated (noted in `05_methods.md`).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Sample mounting is stated plainly and is routine.

### A-02: Co-alignment of the polarised-experiment crystals

**Check.** The Methods (p. 14) give "around 111 pieces" in the [0,K,0]×[0,0,L] plane. No total mass, mosaic spread, crystal Tc or counting time is given, and the alignment figure is in the missing supplement (Fig. S1a). The statement itself is a plain description; whether a 111-piece assembly with unknown mosaic affects the l-dependence (through different resolution volumes at different l) is a methods question, taken up in `05_methods.md` (Topic 1).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The mounting statement is plain; the missing sample details are a methods gap, not a claim failure.

### A-03: Solving M_x,y,z without separate background measurements

**Claim (verbatim).** "Nevertheless, we can conclusively solve Mx,y,z without the need to measure the NC, NSI, BG separately." (p. 5)

**Internal evidence.** The argument on p. 5 is that raw σx^SF > σy^SF ≈ σz^SF at l = 0 gives M_y ≈ M_z ≈ M_x/2, and σx ≈ σy at l = 3 gives M_y ≈ 0. I took these differences from the 400-dpi crop of Fig. 3d–f: at l = 3, σx − σy = +0.03, −0.03, −0.03 (±0.15) at 1.0, 1.6, 2.8 meV, and σy − σz = 0.45, 0.53, 0.55. These differences are independent of the BG line only if the non-magnetic spin-flip background is the same in the x, y and z channels. The paper measures R ≈ 46 for the x channel only (p. 5), and the y and z flipping ratios are not given. The BG line is used for the derived M_y, M_z of Fig. 3g–i ("estimated nonmagnetic scattering … see supplementary").

**Literature.** The method the paper cites for the l-dependence, Liu et al. [C-004], assumes backgrounds B1, B2, B3 that may differ between polarisations and removes them by combining SF and NSF cross sections (their Eqs. 2–3); they measured the flipping ratios for all three polarisations. Here NSF data are in the supplement, which was not supplied.

**Alternatives.** A channel-dependent background of size ΔB shifts M_c − M_a by ΔB and M_y(l = 3) by ΔB. Quantitatively, ΔB would need to be ≳ 0.9–1.5 (a.u.) to mimic an Ising-like Mc = 0, which is 18–30 % of σy(l = 0) and an order of magnitude above the ≈ 2 % leakage at R = 46.

**Standard practice.** Per-channel flipping ratios and SF+NSF combination (P-23); both are not shown in the main text.

**Strongest reading.** For differences of order the plotted error bars (≈ 0.2 in the units of Fig. 3d–f) the raw cross sections determine the in-plane isotropy and the near-zero b component without a separate background measurement, if the three SF backgrounds are equal. "Conclusively" holds to that accuracy, not as an exact statement.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, Fig. 3d–f; C-004
- **Would settle it:** the NSF raw data and the flipping ratios for the y and z polarisations, with the SF+NSF background-free combination applied.
- **Summary:** The raw-difference argument holds to about ±0.2 if the SF backgrounds are equal across channels; the y and z flipping ratios and NSF data are not shown.

### A-04: Anisotropy of χ, Hc2 and Knight shift suggests spin-triplet pairing

**Check.** A standard motivation, supported in the paper's introduction by refs. 19–21. I opened Butch et al. [C-007], whose introduction states that the "large and anisotropic upper critical fields that all exceed the paramagnetic limit" point to "unconventional spin-triplet pairing". Refs. 19–21 themselves were not opened (record check only). The word "suggests" is accurate; spin-singlet alternatives are discussed later by the paper itself.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A standard, hedged motivation, consistent with a source opened in this run.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03 (B-01 to B-03)
- Registry changes made in this phase: none
