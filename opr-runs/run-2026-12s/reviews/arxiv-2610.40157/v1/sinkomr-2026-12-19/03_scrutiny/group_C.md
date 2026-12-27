# Group C: Ab initio calculation

### C-01: Local compression around an isolated Mn

**Check.** Fig. 2b (read at 300 dpi, ±0.003 Å) shows a main Zn-Te bond-length peak at ≈ 2.619 Å, a shoulder at ≈ 2.614 Å, and the Mn-Te peak at ≈ 2.641 Å. The sign of the effect (Zn-Te bonds next to Mn shorter) is shown. The size is small: the relaxed Mn-Te bond is 0.02 Å (0.8%) longer than Zn-Te, whereas the parent-compound mismatch quoted is 2.75% (about 0.07 Å in bond length); these are different quantities (relaxed impurity bond versus parent lattices, see B-01), so the comparison shows only that the impurity bond is strongly compressed. The functional, basis, treatment of Mn 3d electrons, k-mesh and convergence are not given (P-29). The qualitative statement stands; the numerical size cannot be judged.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** sign of the Zn-Te compression shown in Fig. 2b; computation details missing and the size is small.

### C-02: ~5 cm-1 gap and its visibility by RS and INS

**Claim (verbatim).** "Small as it is (~5 cm-1), the mTOMn(Zn-Te) − mTOZn(Zn-Te) frequency gap is a priori visible by RS (~0.3 cm-1) and possibly also by INS away from Γ (~13 cm-1 at ~160 cm-1~20 meV), thanks to the high spectral resolutions of both techniques" (p. 4)

**Internal evidence.** Fig. 2a: the Zn-projected main peak is at ≈ 191 cm-1 and the small upper peak at ≈ 197 cm-1 (±2 cm-1), so a gap of 5 to 6 cm-1 is shown. Visibility is another matter: the full widths of the alloy Zn-Te mTO band in Fig. 2c are roughly 12 to 20 cm-1 at x = 0.37 to 0.67 (read, ±3 cm-1), well above 5 cm-1 and far above the 0.3 cm-1 instrument resolution, and the quoted INS resolution (≈ 13 cm-1) is itself larger than the gap. What limits visibility is the intrinsic linewidth of the alloy band, not the spectrometer. The paper concedes later that the duo "can hardly emerge in ab initio nor in experiment" (p. 4) and "can hardly be resolved ab initio or experimentally" (p. 8).

**Literature.** Not needed.

**Alternatives.** Not applicable (a calculation).

**Standard practice.** Compare predicted splitting with the measured linewidth, not the resolution (P-3, P-26).

**Strongest reading.** A single Mn in a 64-atom cell is calculated to raise nearby Zn-Te mTO frequencies by about 5 to 6 cm-1. The experimental visibility of such a splitting is not established by the quoted resolutions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, 2c, p. 19; pp. 4, 8
- **Would settle it:** a calculation with several Mn atoms in a random 64-atom or larger cell and a comparison of the computed splitting with the measured linewidth.
- **Summary:** the 5-6 cm-1 gap is calculated; the gap being "a priori visible by RS (~0.3 cm-1)" ignores a 12-20 cm-1 intrinsic linewidth.

## Group C summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: none
