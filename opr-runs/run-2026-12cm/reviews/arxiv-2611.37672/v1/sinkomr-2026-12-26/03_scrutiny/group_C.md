# Scrutiny: group C, Diffusion quantification

### C-01: Width at 10 ns

**Claim (verbatim).** "Interestingly, the diffusion distance L = σ reaches during this time interval of ∼ 10 ns a magnitude of ∼ 0.5 µm simultaneously along both axes, as shown in Figure 2b." (p. 3, Fig. 2b)

**Internal evidence.** Digitized medians at 6-12 ns: 0.70 (a), 0.61 um (c); first points 0.20 um. Increases 0.50 and 0.41 um.

**Literature.** None needed.

**Alternatives.** The text may mean the increase.

**Standard practice.** P-14.

**Strongest reading.** Both widths grow by 0.4-0.5 um within about 6 ns and then stall.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Would settle it:** State whether 0.5 um is the width or its increase, with both values.
- **Summary:** The plotted widths at 10 ns are about 0.70 (a) and 0.61 um (c); 0.5 um matches only the approximate increase from 0.2 um.

### C-02: Early-time D values and axes

**Claim (verbatim).** "Fitting this equation to the diffusion for the first 10 ns, the early time diffusion coefficient DT T is obtained as ∼ (2.1 ± 0.1) ×10−1 cm2 s−1 along a-axis and ∼ (3.3 ± 0.08) ×10−1 cm2 s−1 along c-axis." (p. 3, Fig. 2b)

**Internal evidence.** The solid 3.3e-1 curve follows the red (a) points, the dash-dot 2.1e-1 curve the teal (c) points; my fits of sigma = L0 + sqrt(2Dt) to points below 5 ns give 0.27 (a) and 0.24 (c), so the larger value belongs to a. The drawn curves obey that form with L0 ≈ 0.1 um: at 1 ns sqrt(2 × 0.33 × 1e-9 cm^2) = 0.26 um, while the curve is at 0.35 um. At 10 ns the solid curve is at about 0.9 um and the data at 0.70 um, so it does not describe the first 10 ns. The variance-additive form gives 0.38-0.52 (a) and 0.26-0.33 (c) cm^2/s depending on the window.

**Literature.** None needed.

**Alternatives.** A mislabelled legend instead of swapped text is excluded by which points are higher.

**Standard practice.** P-3, P-21.

**Strongest reading.** Early widths grow with an apparent D of a few 1e-1 cm^2/s over less than about 6 ns, slightly larger along a.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Would settle it:** Refit with sigma^2 = sigma0^2 + 2Dt and state the window and the axis of each value.
- **Summary:** Fig. 2b shows the 3.3e-1 curve on the a-axis points and 2.1e-1 on c, the reverse of the text; the curves include an unstated offset and miss the data by 10 ns.

### C-03: Late-time D along a

**Claim (verbatim).** "the diffusion distance along the a-axis continues to increase and is well described by the Fickian diffusion model introduced above, yielding diffusion coefficients in the range of D=(3.5 ± 0.01)×10−3 cm2 s−1 along the a-axis." (p. 4, Fig. 2b; Sec. IV)

**Internal evidence.** The long-dashed curve starts at about 0.63 um, not zero, so it is not Eq. (2). Fits to digitized points above 50, 100 and 300 ns: sigma = L0 + sqrt(2Dt) gives 3.5, 3.3, 3.1e-3 cm^2/s with L0 = 0.63-0.70 um, reproducing the paper. sigma^2 = L0^2 + 2Dt, the form for spreading of an initial distribution, gives 5.8, 5.6, 5.2e-3 with L0 = 0.92-1.05 um; its rms residual is larger (0.04-0.08 against 0.02-0.03 um), so the data are not pure Fickian spreading from a fixed starting width. A Phase 7 reading gave 3.4-3.9e-3 (offset form) and 5.7-6.4e-3 (variance form). The quoted ±0.01e-3 is far below this spread.

**Literature.** PL from fusion scales as the square of density [C-003]. Derivation (mine): for a Gaussian density of variance s^2 and negligible annihilation, the PL ∝ n^2 has variance s^2/2, so a D taken from PL variance as dσ^2/2dt is half the triplet D. Annihilation flattening acts the other way [C-010]. Irkhin and Biaggio obtain 4 um diffusion length [C-002].

**Alternatives.** Residual triplets from the previous pulse (4 us period), background, and annihilation also shape the width.

**Standard practice.** P-21, P-22, P-3.

**Strongest reading.** The a-axis PL width grows from about 0.9 to 2.1 um between 0.1 and 4 us, consistent with triplet D of order 1e-3 to 1e-2 cm^2/s.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (2), Fig. 2b; C-003
- **Would settle it:** Fit sigma^2(t) = sigma0^2 + 2Dt, then convert the PL variance to triplet variance with a diffusion-annihilation model; give D with that model uncertainty.
- **Summary:** The value follows only from an offset added to sqrt(2Dt), which is not Eq. (2); adding variances gives 5-6e-3, and PL-to-density conversion can change it further. The order of magnitude stands.

### C-04: Size of the anisotropy

**Claim (verbatim).** "the diffusion in the non-geminate regime is strongly anisotropic, with diffusion coefficients differing by orders of magnitude, depending on the crystallographic direction." (Abstract)

**Internal evidence.** Quoted: 3.5e-3/1.2e-4 = 29 (bright); 3.78e-3/0.67e-3 = 5.6 (dark, but see D-04: with the plotted 0.67e-4 it is 56). Variance-additive refits above 0.1 us: 5.6e-3/4.6e-4 = 12 (bright), 4.1e-3/1.7e-4 = 25 (dark). The text also calls the 29 both "almost one order of magnitude" and "30 times lower". The only figure reaching four orders is a c-axis estimate from literature hopping times (C-06), not a measurement. The conclusion section claims only anisotropy.

**Literature.** Irkhin and Biaggio find long-range diffusion only along the stacking axis [C-002].

**Alternatives.** The c-axis width grows very little, so its D is the most sensitive to offsets and background.

**Standard practice.** P-13, P-15.

**Strongest reading.** Late-time diffusion along a exceeds that along c by about one order of magnitude (factor 10-60 depending on zone and fit).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4, p. 5, Figs. 2b, 3b
- **Would settle it:** One ratio D_a/D_c per zone from a stated model, with uncertainty.
- **Summary:** Anisotropy is clear, but the quoted ratios are 29 and 5.6, and variance-additive fits give about 11 and 25: roughly one order of magnitude, model dependent.

### C-05: Agreement with literature D

**Claim (verbatim).** "A triplet diffusion constant of 3.5 ×10−3 cm2 s−1 is reported for the fast axis [17, 31] of rubrene, which matches the value extracted in the present work." (p. 4)

**Internal evidence.** The present value changes by about 1.6 with fit form (C-03).

**Literature.** [C-011] and [C-012] were reached as abstracts only; neither abstract gives the number, and [C-012] concerns tetracene in its abstract.

**Alternatives.** Agreement may be fortuitous given the fit choice.

**Standard practice.** P-13.

**Strongest reading.** The extracted order of magnitude is that expected for rubrene triplets.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Eq. (2), Fig. 2b; C-011; C-012
- **Would settle it:** Point to the primary measurement behind the 3.5e-3 value and compare using the same definition of D.
- **Summary:** The cited full texts were not reached, and the match depends on the offset fit form; the order of magnitude agrees.

### C-06: Hopping times used

**Claim (verbatim).** "Alternatively, triplet exciton hopping times of 3 ps, 250 ps, and 2.6 µs along the three axes in rubrene, as reported in [5, 32], can be transformed to diffusion constants" (p. 4)

**Internal evidence.** The conversions D = a^2/(2 tau) are arithmetically right: 8.6e-4, 4.1e-5 and 1.4e-8 cm^2/s for 0.72, 1.44 and 2.69 nm.

**Literature.** [C-004] supports 3 ps and 2.6 us and puts the intermediate time at the order of a few ns, not 250 ps. [C-007] estimates hopping between inequivalent sites at the order of 300 ps, close to the quoted 250 ps, but it is not the source the paper cites. [C-013] was reached as an abstract only.

**Alternatives.** [5] may revise the intermediate value.

**Standard practice.** P-15.

**Strongest reading.** Two of the three inputs are supported.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; C-007; C-013
- **Would settle it:** Quote the page of [5] that gives 250 ps.
- **Summary:** Reference [32] (preprint) gives about 3 ps, 2.6 us and only a few ns for the intermediate time; [5] could not be read for 250 ps.

### C-07: Triplet-pair diffusion length

**Claim (verbatim).** "A diffusion length LT T = √Dτ of ≈ 118 nm is obtained." (p. 5)

**Internal evidence.** sqrt(2.6e-1 cm^2/s × 3.5e-9 s) = sqrt(9.1e-10 cm^2) = 3.0e-5 cm = 302 nm. 118 nm would need D = 0.040 cm^2/s.

**Literature.** None needed.

**Alternatives.** None found that gives 118 nm from the stated inputs.

**Standard practice.** P-15.

**Strongest reading.** About 300 nm from the paper's own inputs.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5
- **Would settle it:** Recompute.
- **Summary:** sqrt(0.26 cm2/s x 3.5 ns) is 302 nm, not 118 nm.

## Group C summary

- Verdicts: 0 Supported, 4 Partially Supported, 0 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-03, C-06
- Registry changes made in this phase: none
