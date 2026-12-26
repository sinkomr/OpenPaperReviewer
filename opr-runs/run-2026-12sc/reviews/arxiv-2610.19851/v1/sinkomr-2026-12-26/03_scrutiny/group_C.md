# Group C: fits and gap

### C-01: single s-wave gap fits the high-resistance contacts

**Claim (verbatim).** "In contacts with high resistance, where the dips fall sufficiently far from the gap features, the conductance curves can be well fitted with a single isotropic s-wave gap." (Abstract)

**Internal evidence.** Fits follow the data closely inside the fit window (Fig. 4) and not outside it, where the data fall to 0.915 while the model stays above 1; with the critical-current term the full raw range is reproduced (Fig. 6). Review check: the PC2 4.37 K data were extracted from the vector paths of Fig. 8 and refitted with an independent 2D-BTK code. Over |V| ≤ 2.0, 2.5 and 3.0 mV it gives Δ = 1.757, 1.765, 1.748 meV, Γ = 0.424, 0.428, 0.418 meV, Z = 0.357, 0.356, 0.358, rms residual 0.0007–0.0019: the paper's values are reproduced.

**Literature.** 2D-BTK [18, 19] is standard.

**Alternatives.** An anisotropic or two-gap form may fit equally well (D-02, D-04); a good s-wave fit does not single out s-wave.

**Standard practice.** Window dependence shown (P-9). The window is chosen by how well the fit reproduces maxima and minimum, and is narrowed with temperature by an unstated rule (P-8).

**Strongest reading.** A single s-wave gap fits the low-bias part of PC2 and PC1.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The fit is reproduced independently; it shows adequacy of s-wave, not uniqueness.

### C-02: BCS-like Δ(T)

**Claim (verbatim).** "The temperature dependence ∆(T ) of the gap amplitude extracted from the fit is in good agreement with the one predicted by the BCS theory" (Abstract)

**Internal evidence.** PC2 follows Eq. 2 closely with Δ0 = 1.88 meV, TcA = 8.4 K (recomputed: 1.77 meV at 4.37 K against 1.77 plotted), and the dip-including fit gives the same trend (Fig. 7a). PC1 is noisier: at 6.02 and 6.40 K it lies about 0.08 meV below the PC2 curve, and above 6 K follows a lower curve, as the paper says. PC3 does not follow BCS and is excluded as dip-affected. The paper also uses BCS-likeness as the test of whether maxima are intrinsic (p.5), so for the selection of contacts the agreement is partly built in; the dip positions give an independent reason to prefer PC1 and PC2.

**Literature.** Eq. 2 is the usual closed form.

**Alternatives.** Window narrowing with temperature also shapes Δ(T); no test with a fixed window is shown.

**Standard practice.** State the selection rule before comparing with BCS (P-7).

**Strongest reading.** In the two contacts with the farthest dips, Δ(T) is BCS-like.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** PC2 is clearly BCS-like and PC1 nearly so; contact selection is not fully independent of this test.

### C-03: Δ(0) = 1.88 ± 0.08 meV

**Claim (verbatim).** "with a zero-temperature mean value ∆(0) = 1.88 ± 0.08 meV" (Abstract)

**Internal evidence.** As the value of the two analysed contacts it is supported: the review refit gives 1.75–1.77 meV at 4.37 K, which extrapolates on a BCS curve to about 1.87 meV. The ±0.08 is the half-width of the band between curves at 1.96 meV (8.4 K) and 1.80 meV (8.3 K) drawn around PC1 (Fig. 5b); 1.88 is the PC2 curve and the band centre. It is neither a standard uncertainty nor a mean over a stated set. Data start at 4.3 K (0.5 Tc), where BCS Δ is already 0.94 of Δ(0), so extrapolation adds little. All PC1–PC3 data come from one crystal (p.3), which the abstract and conclusions describe as "single crystals".

**Literature.** Ref. [1] found 1.85 meV from specific heat [C-001]; ref. [5] about 1.55–1.58 meV [C-003].

**Alternatives.** Surface or orientation-dependent gap; series resistance stretching the voltage scale (A-04), which would raise Δ slightly.

**Standard practice.** More crystals and a stated error budget (P-3, P-14).

**Strongest reading.** Δ(0) ≈ 1.8–1.95 meV for the two analysed contacts on one crystal.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The mean value describes the analysed contacts; its sample basis and error meaning are judged in C-07.

### C-04: gap ratio 5.2 ± 0.2

**Claim (verbatim).** "and a mean gap ratio 2∆/kB Tc = 5.2 ± 0.2." (Abstract)

**Internal evidence.** Recomputed with kB = 0.08617 meV/K: 2×1.88/(0.08617×8.4) = 5.19; ±0.08 meV alone gives ±0.22. With the bulk Tc = 8.6 K that the abstract quotes, the ratio is 5.07; over the two band curves it is 5.03 (1.80, 8.3) to 5.42 (1.96, 8.4). The abstract gives Tc = 8.6 K but the ratio uses 8.4 K without saying so. The strong-coupling conclusion (well above 3.53) holds for any of these.

**Literature.** Ref. [1] about 5 [C-001]; ref. [9] Migdal–Eliashberg 4.06 [C-005].

**Alternatives.** As C-03.

**Standard practice.** Say which Tc enters (P-13).

**Strongest reading.** 2Δ/kBTc ≈ 5.0–5.4 for the analysed contacts, strong coupling.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The arithmetic is right with TcA = 8.4 K; the sample basis is that of C-03.

### C-05: PC1 as proof of intrinsic values

**Claim (verbatim).** "This equality, despite the large difference in the contact resistances, is a proof that these values are intrinsic, i.e. they do not depend at all on the occurrence of dips" (p.7)

**Internal evidence.** PC1 and PC2 gaps agree roughly below 6 K, on the same crystal. PC1 has Γ ≈ 0.9 meV against 0.43, and the same paragraph reports a dip influence on PC1 above 6 K. At 5.06 K PC1 is 1.665±0.01 meV against 1.70 on the curve.

**Literature.** Not needed.

**Alternatives.** Coincidence of two contacts with different broadening and different dip effects.

**Standard practice.** Two contacts support consistency, not proof (P-10).

**Strongest reading.** Two contacts with different resistance give gaps consistent to within about 0.1 meV at low temperature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.7, Fig. 5b
- **Would settle it:** more contacts over a range of RN and on other crystals.
- **Summary:** Agreement of two contacts supports, but does not prove, independence from dips.

### C-06: dips always well above the gap in PC2

**Claim (verbatim).** "The almost identical trend of ∆, Γ and Z as a function of temperature obtained with the sole 2D-BTK model or with the model that accounts for the dips is a further proof that in PC2 the dips systematically occur at energies sufficiently larger than the gap amplitude." (p.8)

**Internal evidence.** Agreement of the two Δ(T) sets (1.75 against 1.77 meV at 4.37 K) is shown and is good evidence that the dips bias Δ little. But the series resistance in Eq. 3 starts at I = Ic, not at the dip minimum. Review estimate: with Ic from Fig. 7b and the raw conductance of Fig. 6/2 (≈0.08 S at low bias, 4.37 K; ≈0.066 S, 8.12 K), V(Ic) ≈ 0.19 mA / 0.08 S ≈ 2.4 mV at 4.37 K and ≈ 19 µA / 0.066 S ≈ 0.3 mV at 8.12 K, the latter below Δ/e ≈ 0.6 mV. By the form of Eq. 3 the term starts from zero at Ic, and the paper does not report its size; the small change in Δ suggests it is small at low bias. The minima themselves are above Δ/e. The paper’s own criterion (p.5) is that an onset voltage below Δ/e makes extraction unreliable.

**Literature.** Ref. [21] defines the model with further sigmoid and linear terms [C-002] that Eq. 3 omits.

**Alternatives.** Correlated parameters absorbing a small series term.

**Standard practice.** Report the onset bias of the fitted resistance (P-19).

**Strongest reading.** In PC2 including the dip term changes Δ by about 0.02 meV at 4.37 K and leaves its trend unchanged.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 3, Figs. 6, 7a, 7b
- **Would settle it:** the fitted R_M(V) at each temperature.
- **Summary:** Δ is insensitive to the dip term, but the fitted resistance switches on below the gap voltage near Tc.

### C-07: gap of SrPt3P single crystals

**Claim (verbatim).** "we can conclude with confidence that the low-temperature gap in SrPt3P single crystals is ∆0 = 1.88 ± 0.08 meV and the gap ratio is 2∆/kB Tc = 5.2 ± 0.2." (p.7)

**Internal evidence.** PC1–PC3 are on one crystal (p.3); the value rests on PC1 and PC2. The ±0.08 is a band half-width, not a combined uncertainty, and there is no measure of crystal-to-crystal spread.

**Literature.** Ref. [1], polycrystal, 1.85 meV [C-001]; ref. [5] about 1.55 meV [C-003].

**Alternatives.** Surface or facet dependence on other crystals.

**Standard practice.** Several crystals and a stated error budget (P-3, P-14).

**Strongest reading.** Two contacts on one crystal give Δ0 ≈ 1.8–1.95 meV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.3, p.7, Fig. 5b
- **Would settle it:** contacts on several crystals with a stated error budget.
- **Summary:** One crystal and two contacts carry the value; the quoted error is a drawn band.

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
