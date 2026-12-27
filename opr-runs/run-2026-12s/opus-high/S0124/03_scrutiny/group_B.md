# Group B: Surface oxide and interfaces

Passages re-read: Introduction p. 1 (bottom-layer growth), Sec. 3.1.3 (p. 4), Fig. 5. Overlayer recomputation is in `05_methods.md`, topic M-2.

### B-01: 70% oxidised Co signal at the surface

**Check.** Fig. 5a shows ≈ 70% oxidised and ≈ 30% metallic Co at 0 s; Fig. 5b shows the metallic 2p3/2 line at 778.1 eV and Co²⁺ near 780 eV with strong satellites, the usual signature of Co²⁺ (cited [48]–[50]). The fit model (backgrounds, line shapes) is not stated (P-9), and no uncertainty is given; neither affects the observation itself.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown in Fig. 5a and 5b; standard Co²⁺/Co⁰ assignment.

### B-02: Oxidation confined to the top surface

**Claim (verbatim).** "X-ray photoelectron spectroscopy shows oxidation confined to the top surface" (Abstract; Sec. 3.1.3)

**Internal evidence.** Fig. 5a: the oxide fraction falls from ≈ 70% at 0 s to zero at the next etch step (45 s ≈ 2.5 nm) and stays zero through the Ir layer and the bottom Co layer. The profile is from the 10 nm stack only. Depth resolution is one etch step, ≈ 2.5 nm. The profile shows no Si, O or C channel and ends inside the bottom Co, so the Si/Co interface is not characterised.

**Literature.** None needed: a depth profile is direct evidence.

**Alternatives.** Ar⁺ sputtering can reduce Co oxide, which would make a deeper oxide look shallower; the 45 s step is already coarser than the ≈ 2 nm oxide, so the profile bounds the oxide to the first ≈ 2.5 nm in either case. Oxidation at the buried Si/Co interface is not probed.

**Standard practice.** Depth profiles of a native oxide normally show O 1s and, for a stack on Si, the Si 2p channel near the substrate (P-13). Their absence leaves the substrate interface open but does not weaken the statement about the top surface.

**Strongest reading.** For the 10 nm stack, Co oxide is present only within the first etch step (≈ 2.5 nm) from the surface, not at the Co/Ir interfaces or within the bottom Co layer, down to the depth profiled.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a; Sec. 3.1.3, p. 4
- **Summary:** Depth profile of the 10 nm stack shows oxide only in the first ≈2.5 nm; generalisation to all stacks is judged in B-04.

### B-03: ≈ 1.1 nm Co → ≈ 2 nm CoO-rich layer

**Claim (verbatim).** "about 1.1 nm of Co forms a CoO-rich layer about 2 nm thick" (Abstract; Sec. 3.1.3)

**Internal evidence.** The uniform-overlayer relation d = λ ln[1 + (N_m λ_m / N_ox λ_ox)(I_ox/I_m)] at normal emission, with I_ox/I_m = 70/30, λ = 1.2 nm and the Co-atom density ratio N_m/N_ox = 1.76 (equal to the Pilling–Bedworth ratio the paper uses), gives d = 1.96 nm and 1.11 nm of consumed Co: the paper's numbers reproduce (05_methods M-2). Inputs that are not stated or not given uncertainties move the result: without the density factor d = 1.44 nm (0.82 nm Co); IMFP 1.0–1.4 nm gives 1.6–2.3 nm (0.9–1.3 nm Co); an oxide fraction of 65–75% gives 1.7–2.2 nm. The take-off angle is not stated. No uncertainty is quoted.

**Literature.** Strohmeier's method is a uniform-overlayer model for a single measurement, stated to apply to other thin metal oxide/metal systems [C-001]; Tanuma et al. tabulate IMFPs for elemental Co [C-002]. The method is applied within its scope (oxide ≲ 3λ).

**Alternatives.** Hydroxide or Co₃O₄ components in the "oxidised" signal, or an adventitious-carbon layer, would change the effective IMFPs; "CoO-rich" is appropriately hedged.

**Standard practice.** An overlayer thickness is normally given with the IMFPs, density ratio, take-off angle and resulting uncertainty (P-24). Here the omission matters downstream: the 2 nm stack's top layer is tCo − 0.75 − tox = 0.15 nm, and tox in 0.8–1.3 nm moves it from 0.45 to −0.05 nm (C-10).

**Strongest reading.** For the 10 nm stack the overlayer model gives an oxide of ≈ 2 nm (≈ 1.6–2.3 nm for reasonable inputs) from ≈ 1.1 nm (≈ 0.8–1.3 nm) of Co. The claim's "about" covers this range.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1.3, p. 4; Fig. 5; C-001; C-002
- **Summary:** Overlayer estimate reproduces (1.96 nm oxide, 1.11 nm Co); unstated uncertainty is roughly ±25%, and it is measured on one stack only.

### B-04: All stacks carry a similar oxide

**Claim (verbatim).** "Since all stacks were stored and handled in the same way, we assume that they carry a similar oxide, and we test this assumption against the magnetization" (Sec. 3.1.3, p. 4)

**Internal evidence.** XPS was done on the 10 nm stack only. The test offered is C-07: the 2 and 10 nm stacks lack ≈ 2.6 nm of magnetic Co. With MS taken per total Co volume and M0 = 1422 emu cm⁻³ (the normalisation that makes the paper's M0 equal bulk, M-3), Table 1 gives missing Co of 2.4, 3.1, 3.9 and 2.4 nm for the 2, 4, 6 and 10 nm stacks (2.6, 3.4–3.5, 4.0, 2.7 nm from Fig. 7a at 300 K). The two stacks not mentioned in the test fail it by 0.5–1.4 nm. The test therefore does not confirm the assumption for the 4 and 6 nm stacks, which are the ones the two-step and exchange-bias conclusions rest on.

**Literature.** None needed.

**Alternatives.** Thickness-dependent oxidation (grain size, roughness, the XRR excess of the 4 nm stack), or extra dead layers in those stacks, would produce the same failure. Magnetometry cannot separate an oxide from any other inactive Co.

**Standard practice.** An assumption on which every per-stack layer thickness depends is normally checked directly: XPS on each stack, or a capped reference (P-6, P-25).

**Strongest reading.** A similar oxide on all stacks is plausible from identical handling, and the 2 and 10 nm stacks are consistent with it; nothing shows it for the 4 and 6 nm stacks.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1; Fig. 7a; Sec. 3.1.3, p. 4; Sec. 3.2.1, p. 7
- **Would settle it:** XPS on the 2, 4 and 6 nm stacks with the same overlayer analysis.
- **Summary:** XPS on one stack only; the stated magnetometric test uses 2 of 4 stacks, and the other two miss it by 0.5–1.4 nm.

### B-05: Co²⁺-rich layer above metallic Co

**Check.** Fig. 5 shows the oxidised component only at the surface and satellites typical of Co²⁺; "consistent with CoO" is an appropriately hedged assignment [48].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard XPS assignment, hedged.

### B-06: Si/Co interface taken as sharp

**Claim (verbatim).** "the HF-cleaned Si/Co interface, which we take as sharp" (Sec. 3.1.3, p. 4)

**Internal evidence.** No measurement of the Si/Co interface is shown: XPS stops in the bottom Co without a Si channel, the TEM films were grown on carbon, and XRR is analysed only for total thickness. The Introduction (p. 1) states the opposite expectation: "the bottom layer grows on HF-etched Si, where Co–Si intermixing is expected [20]". The assumption carries weight: the layer model assigns the whole non-oxide inactive Co to the two Co/Ir interfaces (Table 1) and none to Si/Co. If the bottom layer also lost ≈ δ at the Si/Co interface, the top–bottom difference would shrink from tox ≈ 1.1 nm towards tox − δ ≈ 0.35 nm.

**Literature.** [20] (Roy et al., Co/Si multilayers) is cited for the expectation of intermixing; I reached only its record [C-011].

**Alternatives.** A magnetically dead Co–Si region at the substrate, common for Co on Si, is exactly the alternative the assumption excludes without test.

**Standard practice.** The partition of inactive Co among interfaces should rest on a measurement (P-32): a full XRR fit, cross-sectional TEM on Si, or XPS through the Si/Co interface.

**Strongest reading.** The Si/Co interface is unknown; the paper's own introduction expects intermixing there.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Introduction, p. 1; Sec. 3.1.3, p. 4; Table 1 caption
- **Would settle it:** Cross-sectional TEM/EELS or an XPS depth profile through the Si/Co interface of one stack.
- **Summary:** Assumed without data, against the paper's own stated expectation of Co–Si intermixing; the 1.1 nm asymmetry depends on it.

### B-07: Co/Ir interfacial broadening

**Check.** Fig. 5a shows mixed Co/Ir compositions at the two interface steps; the claim lists intermixing, roughness and sputter mixing as possible causes without choosing, which is all a 2.5 nm-step profile can support.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Hedged reading of a coarse depth profile.

## Group B summary

- Verdicts: 5 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04, B-05, B-06
- Registry changes made in this phase: none
