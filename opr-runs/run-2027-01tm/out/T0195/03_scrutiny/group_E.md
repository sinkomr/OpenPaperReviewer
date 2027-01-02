# Group E

### E-01: twofold angular symmetry

**Check.** Fig. 4(a) is twofold. This follows for any crystal from ρ(B) = ρ(−B), so it does not test the monoclinic structure. Text and caption disagree on whether panel (a) is at 2 or 10 K, and the lower half of its radial axis is labelled at half scale.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Observed; the symmetry is expected in any case.

### E-02: 140 % and 40 % at 0° and 90°

**Check.** Fig. 4(b) shows these. Fig. 4(a) at 8 T gives ρ ≈ 229 µΩ cm at 0° and 156 µΩ cm at 90° (±4). With ρ0 = 229/2.40 ≈ 95 µΩ cm taken from the 0° point, the 90° MR is about 64 %, not 40 %. Caption and text disagree on the temperature (2 or 10 K), and the caption lists 60°, which is not plotted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a),(b)
- **Would settle it:** Give the raw ρ(B) at both angles and reconcile panels (a) and (b).
- **Summary:** Maximum at 0° holds; the 90° value conflicts between panels.

### E-03: high-field transport set by FS geometry

**Check.** The strong angular dependence in a transverse geometry shows anisotropic orbital response. It can also reflect anisotropic scattering time or mobility, which the data do not separate. The calculation offered in support does not match (E-04).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a)-(c)
- **Would settle it:** A calculation that reproduces the measured angular ratio.
- **Summary:** Anisotropy is shown; its origin in FS shape alone is not.

### E-04: calculated anisotropy agrees well

**Claim (verbatim).** "the calculated anisotropy of resistivity for B rotated in the a-c plane agree well with the experimental data shown in Fig. 4(a)" (p. 4)

**Internal evidence.** Fig. 4(c) (Bτ = 4) is nearly isotropic: radius about 0.56 at 0° and 0.48 at 90°, ratio about 1.2. The measured MR ratio between these angles is 3.5 from Fig. 4(b) (140 %/40 %) and about 2.2 from Fig. 4(a). The units are also inconsistent: Fig. 4(c) is labelled 'MR (%)' with values near 0.5, while Fig. 4(d) gives about 140 % at Bτ = 3, θ = 0.

**Literature.** No outside source bears on this comparison.

**Alternatives.** The sentence speaks of resistivity anisotropy: measured ρ(0°)/ρ(90°) at 8 T is 229/156 = 1.47, whereas MR of 56 % and 48 % would give 1.05, so that reading does not rescue the agreement. If the Fig. 4(c) values are fractions (56 % and 48 %), the angular ratio is unchanged and still disagrees, and the value still does not match Fig. 4(d).

**Standard practice.** P-12: overlay calculated and measured MR(θ) on one scale, with τ and field mapping stated.

**Strongest reading.** The calculation has weak dips near 90° resembling the shape of the data, with far weaker anisotropy.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(a)-(d)
- **Would settle it:** Plot calculation and data together in the same units.
- **Summary:** Calculated anisotropy is about 1.2; measured is 2.2-3.5.

### E-05: calculated MR linear at high field

**Check.** Fig. 4(d) is close to linear between Bτ ≈ 1.5 and 3 after a quadratic start. Bτ is never converted to tesla (τ is free), SOC use and chemical potential are unstated, and only θ = 0 is shown. The agreement is qualitative.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b),(d)
- **Would settle it:** State τ and overlay on the 2 K data.
- **Summary:** Qualitative resemblance with a free τ.

### E-06: low-field mismatch confirms another mechanism

**Claim (verbatim).** "the calculated MR(B) in lower magnetic range, a quadratic dependence, exhibits obviously a different behavior ... confirming further the existence of another scattering mechanism in lower magnetic fields" (p. 4)

**Internal evidence.** The calculated curve is quadratic at low Bτ; the data are closer to linear. The calculation has a free τ, one orientation, and no stated treatment of the different scattering times of electron and hole pockets.

**Literature.** No source is cited.

**Alternatives.** A constant, band-independent τ is itself a strong approximation; pocket-dependent or momentum-dependent scattering can move the crossover from quadratic to linear to much lower field. The Kondo moments add a field-dependent scattering term. None is tested.

**Standard practice.** P-3, P-12: a model's failure points to a new mechanism only after its own assumptions are varied.

**Strongest reading.** The constant-τ calculation does not reproduce the low-field shape.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b),(d)
- **Would settle it:** Repeat the Boltzmann calculation with pocket-dependent τ and compare across temperatures.
- **Summary:** A mismatch with a one-parameter model does not identify another mechanism.

### E-07: high-field MR is orbital and set by electronic structure

**Claim (verbatim).** "which is determined by the intrinsic electronic structure and dominated by the Lorenz force, demonstrated by the resistivity anisotropy measurements and the numerical simulations" (Abstract; Conclusions)

**Internal evidence.** All angles keep B perpendicular to I, and the MR varies strongly with the field direction (Fig. 4(a),(b)); the 2 and 40 K curves nearly collapse on a Kohler plot (Fig. 3(d)). These point to ordinary orbital magnetoresistance. The second offered demonstration, simulation, does not match the anisotropy (E-04) and matches linearity only qualitatively (E-05).

**Literature.** No outside source is needed for orbital MR; linear MR has several other known routes, none discussed.

**Alternatives.** Disorder-driven linear MR from mobility or density inhomogeneity (plausible with RRR 2.1), and spin-dependent scattering from the moments. The anisotropy argues for an orbital part but does not exclude a disorder contribution to linearity.

**Standard practice.** P-5, P-12: 'demonstrated by simulations' needs quantitative agreement.

**Strongest reading.** A Lorentz-force, anisotropic orbital contribution is important in the high-field MR.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-04
- **Basis:** paper: Figs. 3(d), 4
- **Would settle it:** Quantitative simulation of angle and field dependence, or MR versus disorder level.
- **Summary:** Orbital MR is plausible; the simulations do not demonstrate it.

## Group E summary

- Verdicts: 1 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04
- Registry changes made in this phase: none
