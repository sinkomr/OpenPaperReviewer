# Group B: Hall signal and topological-Hall extraction

### B-01: a sharp low-field Hall peak exists

**Check.** Figs. 1c,d and 2a,b show an antisymmetric peak near 0.5 T of 0.20 Ω cm (bulk) and 0.77 Ω cm (device). A comparable low-field feature in bulk crystals is reported by [48] [C-008] (which attributes the low-field rise to the anomalous Hall effect), and a current-sensitive peak by [41] [C-004]. The raw field sweeps are not shown (P-12) and only one device is shown (P-7).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The peak is plainly present in one bulk crystal and one flake.

### B-02: absence of hysteresis

**Claim (verbatim).** "The absence of hysteresis in the Hall resistivity arises from the hard-axis measurement configuration (B ∥ c), where magnetization evolves continuously via spin canting rather than domain switching." (p.2)

**Internal evidence.** Only antisymmetrized curves are plotted; no up and down sweeps, sweep protocol or raw voltage.

**Literature.** [41] [C-004] reports strong hysteresis in ρxy and ρxx for H ∥ c in this compound, ascribed there to orbital-current domains, and treats field-rising and field-falling branches separately before antisymmetrizing. [54] [C-002] finds magnetic-twin domains removed near 1 T with the field close to c.

**Alternatives.** Samples or currents may differ from [41]; antisymmetrizing a single sweep, or averaging branches, would hide a loop.

**Standard practice.** Show both sweep directions before processing (P-12).

**Strongest reading.** The processed curves as plotted show no loop.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.2, Figs. 1-2; C-004
- **Would settle it:** raw ρ(B) for both sweep directions at 5 K.
- **Summary:** No sweep-direction data are shown, and a cited study reports strong hysteresis.

### B-03: carrier effects would persist to high field

**Claim (verbatim).** "If the observed low-field nonlinearity were dominated by field-induced changes in carrier density or mobility, one would expect a comparable nonlinearity to persist or evolve continuously into the high-field regime." (p.2)

**Internal evidence.** The expectation is asserted. The inset of Fig. 1b shows that the field-induced change of ρxx is concentrated at low field: about -50% at 1 T, -93% at 3 T (±5 points), flat on that linear scale beyond about 5 T. A change in carrier density or mobility that drives this CMR would also be concentrated below a few tesla and leave a linear ρxy above it, which is what is seen.

**Literature.** [48] [C-008] describes the nonlinear Hall curves of this compound above TC with two hole bands, and states that below TC that simple model is not sufficient because of the anomalous Hall rise at small fields; [41] [C-004] finds a carrier density that depends strongly on current and temperature.

**Alternatives.** Field-dependent carrier density or mobility, including multiband transport, is not excluded.

**Standard practice.** A model of ρxx(B) and ρxy(B) together (P-9).

**Strongest reading.** The high-field ρxy is linear; this does not bear on low-field carrier effects.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1b inset, Fig. 1c,d; C-008
- **Would settle it:** a joint two-carrier or field-dependent-density analysis of ρxx(B) and ρxy(B).
- **Summary:** The paper's own resistivity changes mainly at low field, so high-field linearity does not exclude carrier effects.

### B-04: unchanged high-field slope

**Claim (verbatim).** "The high-field Hall slope also remains linear and unchanged, ruling out the possibilty of carrier-based nonlinear Hall mechanisms" (p.2)

**Internal evidence.** In Fig. 2a the 5-20 K bulk traces fall with B at +4 T, while the 70 K trace rises up to about 2 T and is flat above. In Fig. 2b the 5-20 K device traces fall at high positive field, while the 30, 40 and 70 K traces rise across the whole ±4 T window. The units are arbitrary and the traces offset, but neither changes the sign of a slope.

**Literature.** [41] [C-004] reports changes of slope sign with current and temperature in this compound.

**Reply considered.** "Unchanged" could mean only that each trace keeps one slope at high field. The sentence follows one about "a broad temperature range", so it is read here as unchanged with temperature.

**Alternatives.** A temperature-dependent carrier density or two-carrier balance gives exactly such a change.

**Standard practice.** Tabulate R0(T) with its fit window (P-2, P-9).

**Strongest reading.** At a fixed low temperature the Hall curve is roughly linear at high field.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,b
- **Would settle it:** R0 against T from fits to the 9 T data.
- **Summary:** Fig. 2a,b show the slope changing with temperature, including a change of sign in the device.

### B-05: temperature up to which the peak persists

**Check.** The bulk trace keeps a weak feature up to 70 K (Fig. 2a). The device peak is broad at 20 K and no peak is visible at 30 K (Fig. 2b), so it has died out by 30 K rather than starting to above it. The Fig. 2f map disagrees strongly with this (see B-10).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,b
- **Would settle it:** the traces with their fitted backgrounds at 20, 25 and 30 K.
- **Summary:** The device peak is already gone at 30 K in the plotted traces.

### B-06: how the anomalous Hall term was separated

**Claim (verbatim).** "For bulk, RS is isolated by fitting with the magnetization curve. For the device, it is separated by fitting with a step-like function" (p.3)

**Internal evidence.** Fig. 2c shows a bulk background that rises linearly to ±0.098 Ω cm by about 0.2 T and is then linear; Fig. 2d shows a device background that jumps by ±0.17 Ω cm at B = 0. Fit parameters and fit windows are in SM Table I, which was not supplied. No device magnetization is reported. A vertical step does not follow from B-02, which says the magnetization evolves continuously by canting, nor from the bulk M(B ∥ c), which is only about 0.2 µB/Mn near zero field and about 1.0 at 5 T.

**Literature.** A preprint by the authors of [52] on Fe4GeTe2 [C-013] (its title differs from the cited article, which was not opened) uses a step function "to model the typical AHE signal in soft ferromagnets". Here B ∥ c is the hard axis. In Fig. 2d the data pass through zero while the step already stands at 0.17 Ω cm, so data minus background is about -0.17 Ω cm as B approaches zero from above.

**Alternatives.** Other backgrounds (ρxx-weighted M, see B-07) give a different excess.

**Standard practice.** Use the measured M of the same piece and show parameters (P-8, P-10).

**Strongest reading.** A step-plus-line and an M-shaped-plus-line background were subtracted.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.3, Fig. 2c,d; C-013
- **Would settle it:** the fit table, fit windows and M(B) used for each sample.
- **Summary:** Parameters are in missing material, and the device step is not tied to any measured magnetization.

### B-07: RS·Ms cannot make a low-field peak

**Claim (verbatim).** "even if RS were allowed to vary smoothly with field, the product RS Ms would not be able to generate a sharp, symmetric peak localized near zero field." (p.3)

**Internal evidence.** RS of a material with large MR depends on ρxx(B); the paper's own alternative form on p.3 has (aρxx + bρxx²)M. Estimate from Fig. 1 (read values, about ±20%): ρ(B)/ρ(0) = 0.75, 0.50, 0.18, 0.07, 0.01 and M(B ∥ c) = 0.22, 0.35, 0.52, 0.70, 1.0 µB/Mn at 0.5, 1, 2, 3, 5 T. Then (ρ/ρ0)M = 0.17, 0.18, 0.09, 0.05, 0.01 and (ρ/ρ0)²M = 0.12, 0.09, 0.017, 0.003, 0.0001. Both are largest below about 1 T and fall by one to three orders of magnitude by 5 T. The product is odd in B, like the observed feature. The same data therefore show that RS·M can be localized at low field. This is a shape estimate, not a fit: ρxx was measured at 100 nA, not necessarily at the Hall current.

**Literature.** The intrinsic anomalous Hall resistivity scales as ρxx² [C-012], the reference cited as [53].

**Alternatives.** This is itself the ordinary alternative to a topological term.

**Standard practice.** Fit the background with ρxx(B) and M(B) and show the residual (P-8).

**Strongest reading.** A field-independent RS times the bulk M cannot make the peak.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a inset, Fig. 1b inset, p.3; C-012
- **Would settle it:** a plot of (aρxx + bρxx²)M(B) against the data for both samples.
- **Summary:** With the paper's own ρxx(B) and M(B), the product is concentrated at low field.

### B-08: excess survives a ρxx-dependent AHE fit

**Check.** The only evidence is SM-Fig. 5a,b, which was not supplied (reference [49] gives a placeholder address). No coefficients, residual size or fit window appear in the text. This is the test the THE identification most depends on (P-8).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.3, ref. [49]
- **Would settle it:** the fit, its coefficients and residuals for both samples.
- **Summary:** The decisive robustness test is in material that is not available.

### B-09: the excess is a topological Hall effect

**Claim (verbatim).** "The sharp peak region, in excess of the ordinary and anomalous Hall contribution, is attributed to the THE" (p.3)

**Internal evidence.** The excess over the chosen backgrounds at 0.5 T and 5 K is about 0.10 Ω cm (bulk) and 0.61 Ω cm (device) (Fig. 2c,d). Its size rests entirely on the background: for the device, an imposed step at B = 0 (B-06). The exclusions offered are the high-field linearity (B-03, B-04), the RS·M argument (B-07) and an unseen fit (B-08). The first three do not hold; the fourth cannot be checked.

**Literature.** [48] [C-008] and [41] [C-004] see low-field Hall structure in this compound and do not identify it as a topological Hall effect on the strength of a subtraction; [48] attributes the low-field Hall rise below TC to the anomalous Hall effect and notes only that a Nernst excess is "reminiscent" of a topological one.

**Reply considered.** p.3 calls the RS·Ms term "an effective phenomenological description" and reports that an excess survives a ρxx-dependent fit. The first concedes that the background is not derived; the second is in SM-Fig. 5, which is not available (B-08).

**Alternatives.** (i) AHE weighted by ρxx(B): not excluded in anything readable. (ii) Field-dependent carrier density or two bands: not excluded. (iii) Mixing of ρxx into ρxy under a 10² MR with hysteresis: antisymmetrization is stated, raw data are not shown. (iv) Canted ferrimagnet with field-dependent Berry curvature ([54] reports canting from 10° to 33° by 4.75 T [C-002]): not examined.

**Standard practice.** Residuals under several backgrounds, magnetization of the measured piece, and evidence for a chirality source (P-8, P-10, P-11).

**Strongest reading.** There is a low-field Hall feature that a constant-RS background does not reproduce. Its identification as topological is not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 1b, 2c,d, p.3; C-008; C-004
- **Would settle it:** a ρxx(B)- and M(B)-based anomalous and multiband ordinary background fitted to both samples, with the residual and its uncertainty.
- **Summary:** The signal is a subtraction residual whose alternatives are not excluded.

### B-10: amplitudes of the extracted signal

**Claim (verbatim).** "Contour plots of the THE contribution (ρTHE xy ) for (e) Bulk and (f) Device of MST, respectively, as a function of temperature and magnetic field." (p.3; also Fig. 3)

**Internal evidence.** The maps of Figs. 2e,f and 3a,f reach 1.9-2.0 Ω cm (colour bar 0-2.00, reading ±0.1). The total ρxy in the same paper peaks at 0.20 Ω cm (bulk) and 0.77 Ω cm (device), and the excess over background at 5 K is 0.10 and 0.61 Ω cm (Figs. 1c,d, 2c,d). The maps are thus about 19 times (bulk) and 3 times (device) the excess they should show, and exceed the whole Hall signal. The two factors differ, so one common unit error does not explain both. The device map also shows about 1.8 Ω cm at 30 K and 1.5 T, nearly equal to its 5 K maximum, while the 30 K trace in Fig. 2b has no visible peak, and Fig. 4b puts the relative signal at 30 K at 18% against 66% at 5 K.

**Literature.** Not needed; the comparison is internal.

**Reply considered.** A colour-scale error would leave the conclusions: the 5 K excess can be read from Fig. 2c,d, the flake current dependence from Fig. 4c,d, and the p.4 text uses the maps for regions and trends, not values. This is why the severity is Major and not Critical. The bulk current dependence still rests on the maps alone.

**Alternatives.** A mislabelled or per-panel normalized colour scale, or maps made from a different data set or processing. The paper states none.

**Standard practice.** Map values should reproduce the line cuts they are built from; temperatures measured should be marked (P-4, P-6).

**Strongest reading.** The maps show roughly where in (T, B) an extracted quantity is non-zero, subject to the 30 K discrepancy. Their amplitudes are not usable.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1c,d, 2b-f, 3a,f, 4b
- **Would settle it:** the extracted ρTHE(B) line cuts at every temperature and current, with the numbers behind the maps.
- **Summary:** The mapped amplitudes exceed the total measured Hall resistivity by factors of about 2.5 to 10.

### B-11: confined to a narrow low-field window

**Claim (verbatim).** "The additional Hall contribution appears only in a narrow low-field window" (p.3)

**Internal evidence.** At the lowest current and 5 K the excess in Fig. 2c,d vanishes near 3 T. But Fig. 3b,c,d,g,h show non-zero extracted signal at 3-5 T at higher currents, over much of 30-65 K, with colour-scale values of about 0.2-0.6 Ω cm. The text calls 3b a split into two regimes and does not discuss the high-field regions further.

**Reply considered.** The sentence sits in the p.3 discussion of the 5 K fit (Fig. 2c,d), where it holds, and the argument that uses it stands or falls under B-07. The high-field patches call for a stated noise floor.

**Alternatives.** Background errors: such regions are what a wrong linear fit would leave, which bears on the extraction (B-06).

**Standard practice.** Show the residual noise floor (P-2).

**Strongest reading.** True at 5 K and the lowest current.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c,d, Fig. 3b-d,g,h
- **Would settle it:** line cuts of ρxy and background at 40 K for the higher currents.
- **Summary:** At higher currents the same extraction leaves signal at 3-5 T.

## Group B summary

- Verdicts: 1 Supported, 2 Partially Supported, 3 Unsupported, 3 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: B-09, B-10
- Registry changes made in this phase: B-01 narrowed to the existence of the peak (the "additional contributions" wording is judged under B-09); B-07 set to headline no, because it is a supporting argument that the title and abstract depend on only through B-09.
