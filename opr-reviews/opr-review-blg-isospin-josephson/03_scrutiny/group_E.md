# Group E: Fine structure and current distribution on the low-density side of PIP1

Re-read: p.6, Fig. 4a-d, SI VI, Fig. S5, Fig. S7; [64] full text (C-004); Dynes and Fulton record (C-009).

### E-01: Sharp field-independent features are intrinsic isospin transitions

**Claim (verbatim).** "As these features do not respond to the applied flux (...), we attribute them to intrinsic transitions of the isospin-polarized BLG which disperse with density and displacement field (see Supplemental Information), likely reflecting fine structure in the polarized phase such as the appearance of sub-dominant order parameter components." (p.6)

**Internal evidence.** Fig. 4d shows several sharp vertical steps in zero-bias dV/dI between n ≈ -2.8 and -2.6. Field independence is clear. The SI contains no section or figure that tracks these features in (n, D); Fig. S5 shows maps at 24 values of D but does not identify or follow them, so the stated dispersion is not shown. No repeated or reversed gate sweeps are reported (P-33), and no other probe (e.g. RN map at matching resolution) is compared.

**Literature.** Subtle transitions inside the polarized phases were reported in transport [45, 63]; [45] (C-001) was opened but its fine structure was not compared at matching (n, D), so the correspondence is not checked here.

**Alternatives.** (1) Charge switching of traps in the hBN or at the etched edges, which also produces field-independent, density-locked steps; excluded only if the features follow a line in (n, D) set by the BLG and reproduce on sweep reversal: not shown. (2) Switching of the junction's current path between edge and bulk; not excluded. (3) Intrinsic isospin transitions: plausible given [45, 63].

**Standard practice.** Show the features' dispersion in (n, D) with forward and backward sweeps and compare with an independent bulk measurement (P-5, P-33).

**Strongest reading.** Sharp, field-independent switching features appear on the low-density side of PIP1; their origin is not established.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d; SI (no dispersion analysis found)
- **Would settle it:** maps of the features versus n and D (with sweep reversal) showing that they follow lines set by the BLG electrostatics, compared with RN or quantum oscillations.

### E-02: Josephson interference reveals sub-dominant orders

**Claim (verbatim).** "Thus, Josephson interference can both constrain the symmetry of isospin polarized phases as well as reveal other subtle sub-dominant orders." (p.6)

**Internal evidence.** The second half rests entirely on E-01; the first on D-01 to D-03.

**Literature.** none.

**Alternatives.** As E-01.

**Standard practice.** As E-01.

**Strongest reading.** Josephson interference is sensitive to changes in the junction state that correlate with density; whether these are sub-dominant orders is open.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: Fig. 4d
- **Would settle it:** as for E-01.

### E-03: The transition winds Q into a 0 or π state

**Claim (verbatim).** "That is, the isospin transition abruptly winds the pair momentum Q deep into either a 0 or π state." (p.6)

**Internal evidence.** After the first sharp transition, Fig. 4a shows a sign reversal of the centre-lobe contrast, and Fig. 4b (n = -2.90) shows a pattern with missing odd lobes and equal lobe heights. The paper itself then interprets that pattern as non-uniform, edge-dominated current (E-04), which is a change of current distribution, not a uniform junction "deep" in a 0 or π state. The claim does not say which state, so it is hard to test, and no Q is estimated.

**Literature.** none.

**Alternatives.** A change in the current path (edge vs bulk) at the transition, which the paper's own E-04/E-05 analysis implies.

**Standard practice.** P-43 (Q estimate), P-28.

**Strongest reading.** At the first sharp transition the interference pattern changes abruptly to one with a zero-field maximum and missing odd lobes.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a-c
- **Would settle it:** a statement of which state is meant and a DF or phase-sensitive measurement on both sides of the transition.

### E-04: Missing odd lobes indicate edge-dominated transport

**Claim (verbatim).** "These two features both suggest a non-uniform current distribution, with supercurrent transport occurring predominantly along the edges of the sample [37, 64]." (p.6)

**Internal evidence.** Fig. 4b shows lobes at 0 and about ±2.3 mT with comparable heights, and weak or absent lobes in between: period roughly doubled relative to Fig. 2d. Equal lobe heights and missing odd lobes are not what a uniform junction gives, so "non-uniform" is supported. Two parallel channels at ±L/4 (about 1 µm apart) give the same even-odd pattern with the ordinary h/2e kernel, and this is what the paper's own reconstruction finds (E-05, E-06). The two features alone do not distinguish edge channels from two interior channels.

**Literature.** [64] (C-004, full text) obtains an even-odd effect for edge channels in a quantum spin-Hall junction when a non-helical pathway along the superconductor couples the edges ("Ic ∝ |cos(eΦ/ħ) + f|"), i.e. an h/e-periodic contribution from inter-edge Andreev processes. This supports the paper's reading only if such inter-edge coupling exists here, which the paper does not discuss.

**Alternatives.** Two interior channels about 1 µm apart (e.g. along density inhomogeneities or domain walls); excluded by nothing in the paper.

**Standard practice.** Compare the interference period with the device area (P-26) and test the edge hypothesis by a method that does not depend on the kernel (e.g. SQUID-type imaging, or patterns versus width) (P-28, P-46).

**Strongest reading.** At n = -2.90 × 10¹¹ cm⁻² the supercurrent is strongly non-uniform; it may be edge-dominated with inter-edge coupling, or carried by two interior channels.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, 4c; C-004
- **Would settle it:** a reconstruction that allows an h/e component (or imaging of the current), deciding between edge channels coupled by inter-edge Andreev processes and two interior channels.

### E-05: Dynes-Fulton reconstruction shows edge transport

**Claim (verbatim).** "This is presented in Fig. 4c, where we see that the Dynes-Fulton procedure also suggests that supercurrent is primarily transported along the edges of the BLG sample." (p.6)

**Internal evidence.** Fig. 4c and the caption: vertical lines "mark the ends of the 2 µm lead" at y = ±1 µm; at n = -2.90 the reconstructed J(y) has two peaks "1.1 µm apart", i.e. at y ≈ ±0.55 µm, about 0.45 µm inside each end, and falls to near zero at the ends. Fig. S7 row n = -2.90 shows the same. The reconstruction, as performed, places the current in two interior channels, not at the edges. The text's statement is not what the figure shows (P-8). If the true current were at the edges with an h/e-periodic component, as [64] describes (E-04), a standard h/2e Dynes-Fulton inversion would place peaks at about half the edge separation (≈ ±0.5 µm), matching the plot; but then the reconstruction is invalid for this pattern and cannot be cited as independent support.

**Literature.** Dynes and Fulton [65] (C-009, record only) is the standard inversion; [64] (C-004) shows that edge-channel junctions can carry h/e components that this inversion does not include.

**Alternatives.** The edge interpretation could survive with a different kernel or a different field-to-flux conversion; the paper states neither the effective area nor the flux calibration (P-18, P-46).

**Standard practice.** State the flux calibration and test the reconstruction's assumptions (real, symmetric J(y), h/2e kernel, sign alternation) (P-46).

**Strongest reading.** The Dynes-Fulton reconstruction at n = -2.90 gives two current channels about 1.1 µm apart, inside the 2 µm lead; it does not by itself indicate edge transport.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c and caption; Fig. S7
- **Would settle it:** a reconstruction with the stated flux calibration that allows h/e components, or direct current imaging.

### E-06: Two in-phase regions 1.1 µm apart

**Claim (verbatim).** "At n = −2.90 × 10^11 cm−2 the current is carried by two in-phase regions 1.1 µm apart." (Fig. 4 caption)

**Internal evidence.** The plotted reconstruction shows peaks at about ±0.55 µm, so 1.1 µm agrees with the figure. The value depends on the field-to-flux conversion, which is not stated, and on the assumptions of the inversion (sinusoidal CPR, real symmetric J(y), lobe signs alternating at each minimum) (SI VI). The Fig. S7 caption notes that for n ≥ -2.60 the result depends on the sign placement; the n = -2.90 row is outside that range. No uncertainty is given (P-16).

**Literature.** C-009 (record only).

**Alternatives.** As E-05: with an h/e component the true separation could be about twice the value.

**Standard practice.** P-12, P-18, P-46.

**Strongest reading.** Under the standard Dynes-Fulton assumptions and the (unstated) flux calibration, the reconstruction at n = -2.90 gives two in-phase channels about 1.1 µm apart.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; SI VI; Fig. S7
- **Would settle it:** the effective area used and a check of the reconstruction against a forward model including an h/e term.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04 (G-03)
- Registry changes made in this phase: none
