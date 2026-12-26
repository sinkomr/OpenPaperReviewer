# Group D: Temperature dependence and hyperfine analysis

### D-01: Electron SN fades faster with temperature

**Check.** Fig. 7(a): the electron line near 370 MHz is barely visible by 9–10 K and gone at 11 K, while the hole line persists to 12 K. Shown directly. Ref. [33] (cited for consistency) was not opened; the verdict rests on the paper's data.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-02: Temperature broadening attributable to thermally activated hopping (headline)

**Claim (verbatim).** "The broadening of the spectra with increasing temperature can be attributed to thermally activated hopping of localized holes." (Abstract)

**Internal evidence.** Fig. 7(b): γ + σ0 is flat below about 6–7 K and rises above, and Eq. (5) (three parameters per carrier) follows the points for e (to 11 K), h2 (to 15 K) and h1 (to 15 K). Scatter around the curves is visible (e.g. h2 at 10 K about 43 MHz vs fit about 65 MHz; h1 at 12 K above the fit), and no fit uncertainties are plotted; h1's Ea is 2.3 ± 0.9 meV and its γa 260 ± 190 MHz, i.e. weakly determined. γa for electrons and h2 is the same 5000 ± 2500 MHz (Q-4). The series was taken at 350 W/cm2, the highest power, where hole T2* is already reduced by power (C-05); the sample temperature under illumination is not checked (P-32).

**Literature.** The model is that of Ref. [28] (C-003), developed for donor-bound electrons in CdTe, with an activation prefactor ∝ T^-1/2 there and constant here. Ref. [4] (C-001) also reports thermal delocalization of holes at elevated temperatures.

**Alternatives.** Any activated relaxation (e.g. phonon-assisted spin relaxation through an excited level, or thermally activated motional effects) gives the same Arrhenius form; laser heating would shift the temperature axis. The paper's claim is worded as compatibility ("can be attributed", Sec. IX "compatible with"), which the data do show; they do not exclude the alternatives.

**Standard practice.** P-20, P-21, P-31, P-32: fit uncertainties and a check of sample temperature under the probe are usual. Missing; they would affect Ea values (D-03) more than the qualitative statement.

**Strongest reading.** The low-temperature saturation followed by an Arrhenius-like rise is compatible with thermally activated hopping out of the probed ensemble, which is the claim as worded.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7(b), Eq. (5); C-003

### D-03: Activation energies

**Check.** Table I values are fit outputs of Eq. (5) to Fig. 7(b); the curves drawn match the tabulated parameters visually (e.g. low-T asymptotes σ0 + γ0 = 25, 13 and 42 MHz for e, h1, h2). How the uncertainties were obtained is not stated, and laser heating at 350 W/cm2 (P-32) would bias Ea downward if the sample is warmer than the sensor. As fit values with their stated uncertainties they stand.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-04: Ea as hydrogenic binding energy gives aloc

**Claim (verbatim).** "The activation energies Ea can be interpreted as the binding energies in the model of shallow Coulomb trap states, and thus related to the carrier localization lengths aloc" (Sec. VI, p. 7)

**Internal evidence.** Recomputed with ħ²/2m0 = 3.81 eV Å² and m = 0.2 m0: aloc = 7.5 nm (Ea = 3.4 meV), 9.1 nm (2.3 meV), 6.2 nm (4.9 meV), matching Table I; the quoted uncertainties are δEa/(2Ea) propagated only. Three assumptions are not carried into the uncertainty: m = 0.2 m0 for both electrons and holes (aloc ∝ m^-1/2); that Ea is the binding energy rather than a hopping barrier within the impurity band, which the paper allows in the same section ("or within the broad and shallow impurity bands"); and that the traps are hydrogenic.

**Literature.** Eq. (6) is the hydrogenic relation used in Ref. [28] (C-003) for donors of known Bohr radius in CdTe (there, 4.9 nm and EB = 15 meV with m = 0.1 m0 are consistent with it). In MAPbI3 the nature of the traps is not known.

**Alternatives.** If Ea is a hopping barrier, aloc is not fixed by Ea at all.

**Standard practice.** P-18, P-24: model assumptions in derived quantities.

**Strongest reading.** If Ea is a hydrogenic binding energy with m = 0.2 m0, aloc is about 6–9 nm; the 5–20% uncertainties quoted are lower bounds.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. VI, Eq. (6), Table I; C-003
- **Would settle it:** an independent localization measure (e.g. the HF width at known A, or diffusion/hopping data) or a stated range of aloc for plausible masses and trap models.

### D-05: Agreement of σ from aloc with σ0 for holes

**Claim (verbatim).** "We consider the agreement as reasonable and conclude that the experimental data consistently point on the HF-dominated hole spin dephasing." (Sec. VI, p. 7)

**Internal evidence.** Eq. (7) recomputed with A = 72 µeV, I = 1/2, x = 0.22, vc = 0.25 nm3: σh1 = 14.8 MHz (aloc = 9.1 nm), σh2 = 26.4 MHz (6.2 nm), matching 15 ± 4.5 and 26 ± 3 MHz. Compared with σ0 = 8.5 ± 3.5 and 25 ± 7 MHz: h2 agrees; h1 is a factor 1.8 higher (difference 6.5 MHz, combined uncertainty 5.7 MHz). Inputs: σ ∝ A; σ ∝ aloc^-3/2 ∝ m^3/4 (m = 0.15–0.25 m0 changes σ by −19% to +18%); vc is the cubic-phase value. None is propagated.

**Literature.** The value A_Pb = 72 µeV is attributed to [3, 4, 6]. Ref. [3] (C-006, full text) gives "about A = 100 µeV"; the Ref. [4] preprint (C-001) gives no explicit value; Ref. [6] was reached only as an abstract (C-008), which does not give it. With 100 µeV, σh1 ≈ 20.6 MHz and σh2 ≈ 36.7 MHz, against σ0 = 8.5 and 25 MHz. Ref. [28] (C-003) found measured HF widths 1.5 times its estimate in CdTe, which indicates the size of model uncertainty to expect.

**Alternatives.** The comparison tests an order of magnitude: given the factor-of-1.5–2 spread from A, m and model, agreement within a factor 2 would also be found for many non-HF mechanisms that happen to give widths of tens of MHz. The independent HF fingerprint (B-05: low-field shifts) is stronger evidence for HF dominance than this comparison.

**Standard practice.** P-14, P-18: comparisons with uncertainties that include model inputs.

**Strongest reading.** The hydrogenic-plus-HF estimate gives hole Gaussian widths of the same order as σ0 (agreement for h2, factor about 2 for h1), with an input constant whose cited source gives a different value.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: Sec. VI, Eq. (7), Table I; C-006; C-003
- **Would settle it:** the source and convention of A_Pb, and a σ estimate with uncertainty that includes A, m and vc.

### D-06: Hole relaxation at ≈ 4 K dominated by HF interaction (headline)

**Claim (verbatim).** "At low temperatures (T ≈ 4 K), hole spin relaxation is dominated by the hyperfine interaction with nuclear spins." (Abstract)

**Internal evidence.** Three observations point the same way: (1) low-field upward shifts of both hole lines, of different size for h1 and h2, which a common residual field cannot produce (B-03); (2) the Gaussian (HF) part dominates the low-temperature width: for h2 the Gaussian FWHM 2.355σ0 ≈ 59 MHz against a Lorentzian FWHM 2γ0 ≈ 34 MHz, for h1 about 20 against 9 MHz (Table I, T-dependence values); (3) the order-of-magnitude agreement of D-05. The widths saturate at low T (Fig. 7b). Note that σ0 is fixed in all fits from f0, so (2) depends on (1).

**Literature.** Ref. [4] (C-001) concludes from Hanle/PR in a similar crystal that spin dynamics of localized holes are controlled by HF interaction; the paper agrees.

**Alternatives.** Hole g-factor dispersion would give a field-proportional Gaussian width, not a low-field offset; the frozen-field picture is the standard explanation (C-004) though the regime δe τs ≈ 2–3 is only marginally "frozen" (ref_30). DP for delocalized holes (Ref. [7], C-002) is excluded by the absence of diffusive broadening in back-scattering (E-01). Nothing in the paper conflicts with HF dominance.

**Standard practice.** P-9: two partly independent lines of evidence within the paper plus a different technique in the literature.

**Strongest reading.** At 3.5 K the hole widths are mainly Gaussian and the lines show low-field nuclear-field offsets: HF-dominated dephasing, with a Lorentzian (irreversible) FWHM of about 45–60% of the Gaussian FWHM.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b), Table I, Fig. 7(b); C-001; C-004

### D-07: Localization lengths consistent with both HF dephasing rates and zero-field shifts (headline)

**Claim (verbatim).** "From the thermal activation energies, we estimate hole localization lengths that are consistent with both the hyperfine-induced dephasing rates and the zero-field frequency shifts measured at low temperature." (Abstract)

**Internal evidence.** The "hyperfine-induced dephasing rates" are σ0, which the paper defines as f0/√2 (Eq. 2) and fixes in every fit (Table I caption; Sec. VI). They are not measured independently of the zero-field shifts f0, so "both" is one comparison, not two. That comparison is D-05: agreement for h2, a factor about 1.8 for h1, with A_Pb unverified and model inputs not propagated.

**Literature.** As D-05.

**Alternatives.** As D-05.

**Standard practice.** P-10: an abstract statement should match the scope of the result.

**Strongest reading.** Hole localization lengths from Ea give HF widths of the same order as those deduced from the zero-field shifts (one comparison), close for h2 and within a factor 2 for h1.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-05
- **Basis:** paper: Eq. (2), Table I caption, Sec. VI
- **Would settle it:** an independent measurement of the Gaussian width (e.g. fitting σ freely at each field, or spectra at B = 0 with separated components).

### D-08: Electron σ from aloc is 3 times smaller than σ0

**Claim (verbatim).** "On the basis of the HF interaction theory in perovskites developed in Refs [4, 6] and electron localization length aeloc = 7.5 ± 0.5 nm we obtain σe = 6 ± 3 MHz, 3 times less the value deduced from f0 using Eq. (2), σ0 = 18 ± 7 MHz." (Sec. VI, p. 7)

**Internal evidence.** 18/6 = 3. The electron hyperfine constants (Pb and I contributions) used to obtain 6 MHz are not given, so σe cannot be recomputed from the paper. The difference (12 MHz) is about 1.6 times the combined stated uncertainty (7.6 MHz). σ0 for electrons comes from a single low-field point (B-03), which is equally consistent with a sub-millitesla residual transverse field (0.68 mT gives 25 MHz). The T-dependence was taken at 350 W/cm2, where electron T2* is power-dependent (C-06), and Ea (hence aloc) comes from that series.

**Literature.** Ref. [3] (C-006) gives an electron HF constant "of the order of several µeV", consistent with a small σe, but not the value used.

**Alternatives.** Residual field; power-dependent electron state; uncertain m for electrons.

**Standard practice.** P-4, P-18: constants needed to recompute.

**Strongest reading.** For electrons, the HF estimate from aloc is smaller than σ0 by a factor about 3, a difference of about 1.6 combined standard uncertainties, with inputs not fully stated.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. VI, Table I, Fig. 3(b); C-006
- **Would settle it:** the electron hyperfine constants used, and an electron f0 measured over several low fields with a field-offset check.

### D-09: Electron dynamics not explained by HF alone; affected by probe light (headline)

**Claim (verbatim).** "By contrast, the electron spin dynamics cannot be explained by the hyperfine interaction alone: even at the lowest excitation powers, it is affected by the probe light" (Abstract)

**Internal evidence.** The HF contribution of a frozen nuclear field does not depend on probe power, whereas electron T2* changes from about 3.1 to 4.3 ns between the two lowest powers (7 and 18 W/cm2) and to about 7 ns at 210 W/cm2 (Fig. 6a; C-06). If these changes exceed fit uncertainty, which is shown for one point only, HF alone cannot account for the electron linewidth. The σ comparison (D-08) adds weak support.

**Literature.** Ref. [4] (C-001) assigns its 9 mT Hanle component to localized electrons interacting with nuclei; it does not test power dependence of the electron width at below-gap probing.

**Alternatives.** A low-power fit artefact could exaggerate the change between 7 and 18 W/cm2 (C-06). Otherwise, the claim is a logical consequence of the power dependence.

**Standard practice.** P-40.

**Strongest reading.** Electron widths depend on probe power from the lowest power used, so a power-independent HF mechanism cannot be the whole story.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a), Sec. V

### D-10: Exchange interaction as a plausible candidate

**Claim (verbatim).** "A plausible candidate is the exchange interaction with other electrons or with holes, which should be more efficient for electrons than for holes, since the HF coupling of the former is weaker [4, 6]."

**Internal evidence.** No calculation, carrier density or power dependence prediction is given; the argument is qualitative.

**Literature.** Ref. [28] (C-003) includes an exchange term γexch for donor electrons in CdTe, so the mechanism is a recognized one, but no estimate is made for MAPbI3.

**Alternatives.** Light-induced changes of localization (offered in Sec. V), residual field (D-08), heating.

**Standard practice.** P-8. Testable form: predict T2*(P) for exchange with photocarrier density ∝ P and compare with Fig. 6(a).

**Strongest reading.** Exchange is offered as a hypothesis.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. VIII; C-003
- **Would settle it:** a quantitative exchange model fitted to the electron power dependence with an independently estimated carrier density.

## Group D summary

- Verdicts: 5 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-06 (F-02)
- Registry changes made in this phase: none
