# Group D: gate dependence of spin-orbit relaxation

### D-01: Lso against gate voltage

**Claim (verbatim).** "the spin-relaxation length Lso increases moderately from 38.54 nm to 44.46 nm as Vg increases from 0 to 4 V" (p.8)

**Internal evidence.** With the printed Lφ and Lso and the best prefactor, the ILP form does not reproduce the plotted fit curves of Fig. 5(a) (rms 0.020–0.036 e²/πh). With free parameters it reproduces all six to 0.0006–0.001, giving Lso = 31.5, 32.3, 32.8, 34.4, 35.4, 37.0 nm and Lφ within 2–4% of Fig. 5(b). The same code recovers the temperature-series parameters of Fig. 3 (Lso 38.6 and 27.2 nm against 39.6 and 28.2 nm). The printed gate-series Lso is about 1.2 times what the curves imply. A second implementation (the closed series form of the ILP expression, written from recollection and agreeing numerically with the first; free offset) gives Lso = 31.3–36.7 nm at rms 0.0001–0.0002, against 0.007–0.010 with the printed lengths.

**Alternatives.** A different definition of Bso for Fig. 5 would give a constant factor; it would differ from Fig. 3 and Eq. (5).

**Strongest reading.** Lso rises with gate, by about 15–20%.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a,b); paper: Eq. (5)
- **Would settle it:** The fit code and parameter table, including A.
- **Summary:** The plotted fit curves imply Lso about 20% below the printed values.

### D-02: τso against gate voltage

**Claim (verbatim).** "meanwhile the spin-relaxation time τso decreases from 5.7 to 4.1 ps" (p.8)

**Internal evidence.** Eq. (5) gives Lx = √(Dτx) with one D for both x. So Lso²/τso must equal Lφ²/τφ. From Fig. 5(b,c), in nm²/ps:

| Vg (V) | 0 | 0.5 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|---|
| Lφ²/τφ | 184 | 205 | 227 | 272 | 318 | 362 |
| Lso²/τso | 260 | 295 | 313 | 379 | 437 | 478 |
| ratio | 1.42 | 1.44 | 1.38 | 1.39 | 1.37 | 1.32 |

The differences far exceed the reading error. The plotted fit curves point to Lso as the wrong member (D-01): with the paper's D, the refitted Lso gives τso of about 5.3 → 3.7 ps, near the printed values. With the refit's own Lφ, τso is about 5.1 → 3.4 ps.

**Alternatives.** A separate spin diffusion constant is not defined anywhere.

**Strongest reading.** τso falls with gate by roughly 30%; its exact values cannot be checked against one consistent parameter set.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (5); paper: Fig. 5(a-c)
- **Would settle it:** D at each Vg and the arithmetic behind τ.
- **Summary:** The fall in τso holds; the printed Lso, Lφ and τ together violate Eq. (5).

### D-03: stronger spin-orbit coupling at positive bias

**Claim (verbatim).** "enhanced spin-orbit coupling under positive gate bias" (Abstract)

**Internal evidence.** The inference is from the shorter τso (p.8). In the paper's own ILP description the coupling strength is fixed by the field Bso = ħ/(4eLso²), equivalently α = ħ²/(2m*Lso). Printed Lso rising 38.54 → 44.46 nm means Bso falls 0.111 → 0.083 T and α falls by 13% (about 0.025 → 0.021 eV Å for m* = 0.4 me). The refit (D-01) gives a 15% fall. In DP relaxation 1/τso ∝ α²kF²τtr (Eq. 9): the rate rises because scattering time and kF rise, not because α does.

**Literature.** The spin precession length is ħ²/(2m*α), so a longer length means weaker linear coupling [C-003]. In the tellurium study cited by the paper, Lso decreases with gate [C-012], the signature that is absent here.

**Alternatives.** The paper could mean the splitting 2αkF rather than α. kF of the gated device is not reported, so that cannot be computed; the text ties the claim to Rashba coupling growing with the electric field (p.8). Faster scattering-controlled relaxation at fixed or weaker α explains a shorter τso. An effective mass falling by more than the Lso rise could rescue the claim; nothing suggests it.

**Standard practice.** Report α from Bso against gate (P-17).

**Strongest reading.** The spin-relaxation rate appears to rise with bias; the coupling strength does not.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 5(b); paper: Eqs. (5), (9); C-003
- **Would settle it:** α(Vg) computed from the fitted Bso.
- **Summary:** The paper's longer Lso at higher bias means weaker, not stronger, spin-orbit coupling.

### D-04: confirmation of the DP mechanism

**Claim (verbatim).** "The gate-dependent spin-relaxation time further confirms the existence of the D'yakonov-Perel (DP) spin-relaxation mechanism" (Abstract)

**Internal evidence.** The support is Fig. S5, τso against 1/τtr, not supplied. The main text shows one relevant pattern: τso falls as the conductance doubles, and Lso changes by under 20% while D nearly doubles (Fig. 5b,c). That is what DP relaxation gives when αkF changes little, and it is unlike Elliott-Yafet relaxation at fixed density, where τso would grow with τtr. It does not confirm DP: the test runs across gate voltages, where α (from Lso, D-03), kF and possibly τtr all change; τtr and Hall density for the gated device are not reported; and the Elliott-Yafet rate also depends on density.

**Literature.** For linear Rashba DP relaxation, Lso is set by α alone [C-003]; the 30% temperature change of Lso (B-04) is not explained.

**Alternatives.** A density-dependent Elliott-Yafet rate, a gate-dependent α or kF, or a fit artefact could also lower τso (P-5).

**Strongest reading.** The gate dependence of τso is consistent with DP-type relaxation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b,c); paper: p.8, Eq. (9); C-003
- **Would settle it:** Measured n and μ at each Vg, then 1/τso against α²kF²τtr, with Elliott-Yafet as the alternative.
- **Summary:** The trend is consistent with DP, but the described test does not confirm it.

## Group D summary

- Verdicts: 0 Supported, 2 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02
- Registry changes made in this phase: none
