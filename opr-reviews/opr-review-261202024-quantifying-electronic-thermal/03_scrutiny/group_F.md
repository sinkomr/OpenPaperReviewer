# Group F: Headline framing, homogenization and generality

Re-read: Abstract; Sec. I (p. 2); Sec. III E (pp. 8-9); Conclusions; Figs. 4(a), 5, 6(c) (250 dpi); SM Figs. S2-S7.

### F-01: A transferable model separating electronic, thermal and photonic contributions

**Claim (verbatim).** "we use hydrogenated amorphous silicon (a-Si:H) as a model system to develop a transferable model capable of separating electronic, thermal, and photonic contributions to the ultrafast optical response of amorphous semiconductor films." (Abstract; restated in the Conclusions)

**Internal evidence.** The model is built and shown. TMM handles the photonic part (A-05, B-04). The eTTM gives the time evolution (C-group). Three spectral terms give the electronic and thermal parts (Eqs. 5-8; Fig. 5a-d). With fixed parameters it reproduces the shapes of the data from 1 ps to 1-2 ns for two thicknesses (D-08, D-09). Whether the separation is unique is not shown. The electronic and thermal terms both act near the band edge (Fig. 5a,b). Their amplitudes depend on CBF, CS(t), dEg/dT and the N-scaling, which were chosen or fitted against the same data. No correlation analysis or alternative decomposition is shown (P-32). "Transferable" is tested on a second thickness from the same deposition recipe, with the same dielectric function, at one fluence per film (P-39).

**Literature.** Not needed.

**Alternatives.** A different split, for example less band-gap shift with more trapped-carrier absorption, or a different CS/N trade-off, may fit equally well. Nothing in the paper excludes this.

**Standard practice.** Test the separation with an independent handle on one contribution: a static heated-sample measurement for the thermal term, or a fluence series for the electronic terms (P-12, P-31).

**Strongest reading.** The paper presents a model that combines interference, carrier and thermal effects and reproduces the transient spectra of two a-Si:H films with one parameter set. That the contributions are uniquely separated, and that the model transfers beyond these two films, are not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 5(a-f); SM Sec. III A-B; SM Figs. S2-S7
- **Would settle it:** an independent static temperature-dependent R/T measurement fixing the thermal term, plus a fluence series fixing the electronic terms, both fitted globally.

### F-02: Depth-resolved carrier evolution "properly" extracted

**Claim (verbatim).** "our model accounts for progressive carrier localization in time and thermally driven changes to electronic structure near the absorption edge, allowing us to properly extract the temporal and depth-resolved evolution of charge carriers." (Abstract)

**Internal evidence.** The depth profiles in Figs. 4(a), 5(c,d) and 6(c) are model outputs. The measured signals are depth-integrated R and T. Their fringe structure carries some depth sensitivity, and two thicknesses add a little more. The depth evolution depends on the imposed D(t) (C-06), on B and C (E-02), and on the imposed CS(t) for localization (D-03). No independent depth-sensitive measurement, such as front- vs back-side excitation or a varied pump wavelength, tests it.

**Alternatives.** Different depth profiles with the same integrated optical response are possible, given the freedom in D and the recombination terms.

**Standard practice.** An independent line of evidence for an inferred spatial profile (P-12).

**Strongest reading.** The model gives one depth-resolved evolution consistent with the depth-integrated data.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4(a), 6(c); SM Sec. II C, III A
- **Would settle it:** pump-probe with excitation from the substrate side, or at a second pump wavelength with a different generation profile, fitted with the same parameters.

### F-03: Homogenization within ~100 ps by recombination and diffusion

**Claim (verbatim).** "determine that both higher-order recombination and carrier diffusion lead to homogenization of carrier density within 100 ps." (Abstract; Conclusions: "within ∼ 100 ps")

**Internal evidence.** Fig. 6(c) (model) at 1 ps: N ≈ 7 × 10¹⁸ at the surface against ≈ 1 × 10¹⁸ cm⁻³ near 200 nm, a ratio of ~7. At 100 ps it is ≈ 1.6 against ≈ 1.0 × 10¹⁸, a ratio of ~1.6, with a dip to ~0.6 × 10¹⁸ near 205 nm. At 1000 ps the profile is nearly flat at ≈ 0.45 × 10¹⁸. So by 100 ps the profile is much flatter but not homogeneous; it becomes so by ~1 ns. Sec. III E itself says "homogenizes over tens of picoseconds". The two mechanisms are not separated: no run with D = 0 is shown. An estimate from Fig. 6(b): with D ≈ 7 nm²/ps over 1-30 ps, √(2Dt) ≈ 20 nm. That can wash out the ~60 nm-period fringes, but not the ~200 nm surface-to-back gradient, which recombination must reduce. Both mechanisms then plausibly contribute, but D(t) is imposed (C-06) and B, C are not uniquely fixed (E-02).

**Alternatives.** With a smaller D, or no diffusion, recombination alone would still compress the gradient (τc ∝ 1/N² at high density). The relative role of diffusion is therefore model-dependent.

**Standard practice.** Show the result with each mechanism switched off (P-6, P-7).

**Strongest reading.** In the model, the initial ~7-fold depth contrast falls to ~1.6-fold by 100 ps and to near uniformity by ~1 ns, mainly through density-dependent recombination plus smoothing of the fringes by the assumed diffusion.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-06
- **Basis:** paper: Fig. 6(b,c); SM Sec. II C
- **Would settle it:** model runs with D = 0 and with constant D, and a quantitative homogeneity metric against time.

### F-04: Surface density ×4 vs integrated ×2.4 by 100 ps

**Check.** From Fig. 6(c): 7 × 10¹⁸ / 1.6 × 10¹⁸ ≈ 4.4 at the surface. The average goes from ≈ 3.3 × 10¹⁸ (stated ⟨N0⟩) to ≈ 1.35 × 10¹⁸ read from the 100 ps profile, a factor ≈ 2.4. Both agree as statements about the model output.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### F-05: Net rise at 200 nm after 100 ps

**Claim (verbatim).** "As a consequence, we observe that the local carrier density in this region instead exhibits a net rise after 100 ps." (Sec. III E, p. 9)

**Internal evidence.** No time trace at 200 nm is shown. In Fig. 6(c), the density near 200 nm is ≈ 1.0 × 10¹⁸ at 1, 10 and 100 ps and ≈ 0.45 × 10¹⁸ at 1000 ps, so it falls after 100 ps. A transient rise at that depth may occur between the plotted delays or within the first 100 ps. The text's "after 100 ps" is not visible in any figure. The rise would also be a product of the imposed D(t) (C-06).

**Strongest reading.** Not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(c)
- **Would settle it:** N(t) at fixed depths (e.g. 0, 100, 200 nm) from the model.

### F-06: Single-wavelength kinetics can mislead

**Claim (verbatim).** "Our results demonstrate that interpreting single-wavelength decay kinetics to infer carrier dynamics without explicit consideration of a temporally evolving effective carrier mobility and temperature-dependent changes near the absorption edge can lead to erroneous conclusions." (Sec. III E, p. 8)

**Internal evidence.** Fig. 5(a,b) shows that at a single probe wavelength, Δε2 holds free-carrier, band-filling and band-gap-shift terms with different time dependences, and that their relative weight changes sign with wavelength. A single-wavelength decay is then not proportional to N. That establishes "can". What is not demonstrated is that the paper's own data, analysed at a single wavelength, give erroneous B or C, or that the spread of literature values [21, 24, 29] comes from this effect. No such re-analysis is shown. The evolving-mobility part rests on an imposed D(t) and CS(t) (C-06, D-03).

**Alternatives.** The literature spread may come from different density regimes and samples (E-08).

**Standard practice.** Demonstrate it on the authors' own data with a single-wavelength analysis (P-7, P-11).

**Strongest reading.** In this model, thermal and band-filling terms contaminate single-wavelength free-carrier kinetics, so single-wavelength analyses can be biased.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a,b); Sec. III E p. 8
- **Would settle it:** B and C extracted from single-wavelength kinetics of the same data, compared with the full-model values.

### F-07: Applicable to films of different thickness and growth conditions

**Claim (verbatim).** "Hence, our approach is applicable to various thin films of different thickness and grown under different conditions." (Sec. I, p. 2)

**Internal evidence.** Two thicknesses (233 and 355 nm) were tested, deposited with one recipe and described by one dielectric function (Table I). No other growth condition was tested (P-39, P-40, P-41). The Conclusions say the parameters "depend on the deposition conditions" and must be extracted per film set.

**Strongest reading.** Applied successfully to two thicknesses from one recipe.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II A; Table I; SM Figs. S2-S7
- **Would settle it:** application to films grown under different conditions (e.g. different hydrogen dilution or defect density), with re-extracted parameters.

### F-08: Extendable to nanoresonators and heterostructures

**Claim (verbatim).** "Furthermore, this methodology can be extended to treat more complex photonic systems such as nanoresonators and multilayer heterostructures." (Conclusions, p. 9)

**Internal evidence.** Asserted without evidence. It is an outlook, and the review does not count it against the paper's results. In principle a 1D TMM-based model extends to multilayers. Nanoresonators would need 3D field solutions and lateral transport, which the 1D eTTM (C-02) does not include.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Conclusions; Sec. III C (1D restriction)
- **Would settle it:** a demonstration on one multilayer or nanostructured sample.

## Group F summary

- Verdicts: 1 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01 (F-02, F-07, F-08)
- Registry changes made in this phase: none
