# Group B: Photon-energy dependence and the tail

### B-01: Strong non-exponential single-photon decay in β-Ta

**Claim (verbatim).** "We measure non-equilibrium quasiparticle recombination in disordered β-Ta by using it as photon absorber of an MKID, and find a strong non-exponential single photon response decay." (Abstract; Figs. 1(b), 3(b), 4(b))

**Internal evidence.** The phase pulses of Fig. 3(b) fall to about 0.13 of their maximum 10 µs after the peak and to about 0.015 at 50–75 µs, a much faster early rate than late; Figs. 1(b) and 4(b) show the same form. The amplitude response lacks the slow part (Fig. B1). 'Recombination' is read from the phase signal and is an interpretation of it (see D-02). Fig. 1(b) is captioned as the substrate device, while Fig. 3 says its membrane data come from the same MKID as Fig. 1(b); one of the two labels is wrong.

**Literature.** Fast, two-component decays in disordered-film MKIDs are reported in TiN [C-003].

**Alternatives.** Read-out feedback is argued against using Fig. B1(d). Substrate heating would depend on the membrane, and Fig. C1 shows a similar form on both.

**Standard practice.** A statement of the number of pulses per trace and an uncertainty band would be usual (P-4); not needed for a two-decade effect.

**Strongest reading.** The claim as written, for the phase response.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1(b), 3(b), 4(b)
- **Summary:** Phase pulses fall by about two decades fast and then slowly, at every wavelength and volume shown.

### B-02: Model with estimated parameters predicts a near-exponential decay

**Check.** Fig. 3(c) solid curves decay far more slowly and with little curvature compared with Fig. 3(b). The solver and code could not be run; the result is taken from the figure. The model already contains the measured tail time as an input.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c)
- **Summary:** The solid model curves are close to single exponentials and unlike the data.

### B-03: Tuned parameters still fail and are unphysical

**Check.** The dashed curves peak near 0.1–0.2 rad against 0.23–0.85 rad measured, and their tails coincide while the data stay ordered by energy. Only one tuned parameter set is shown, so this does not exhaust the parameter space. The text calls the dashed lines part of Fig. 3(b); they are in 3(c).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(b), 3(c)
- **Summary:** The dashed curves have too low a height and overlapping tails, unlike the data.

### B-04: Pulse heights imply ηpb = 0.59 and no major hot-phonon loss

**Claim (verbatim).** "approximately all available photon energy is converted to quasiparticles and not to 2∆0 -phonons." (Sec. IV A, p. 7, Fig. 3(b))

**Internal evidence.** Reading the plotted traces, peak phase divided by photon energy is 0.274, 0.282, 0.283 and 0.285 rad/eV from 402 to 1545 nm, so heights are linear in energy within about 4%. The match to Eq. (3) also needs dθ/dnqp and Vqp, for which no values or uncertainties are given. Appendix D models the intrinsic resolving power with a hot-phonon variance J = 4.0 (substrate) and 2.3 (membrane), far above F = 0.2, while setting the mean loss χa = 0.

**Literature.** Ref. 20 [C-005] attributes the resolving-power limit of Al MKIDs on substrate to hot-phonon loss.

**Alternatives.** An error in responsivity or volume could offset a loss of energy.

**Standard practice.** An absolute efficiency needs an uncertainty budget (P-4).

**Strongest reading.** No large energy-dependent loss; the calculated and measured heights agree on the log scale shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b); Appendix D
- **Would settle it:** Uncertainties on responsivity and volume, and the implied ηpb with its error bar.
- **Summary:** Heights scale with photon energy to about 4%, but the absolute efficiency rests on responsivity and volume given without uncertainty.

### B-05: Pulse shape independent of photon energy

**Claim (verbatim).** "the single photon pulse shape is independent of photon energy." (Sec. V A, p. 10, Fig. 3(b))

**Internal evidence.** No normalised overlay or residual is shown. Reading the plotted curves from the PDF's vector paths and normalising each to its peak: at 5 µs the values are 0.31, 0.29, 0.28, 0.27 (402, 673, 986, 1545 nm); at 20 µs they agree; over 35–50 µs they are 0.020, 0.022, 0.024, 0.025 and over 75–100 µs 0.0071, 0.0079, 0.0084, 0.0090. So the shape changes monotonically with energy by up to about 28% over a factor 3.8 in energy. Above 150 µs noise dominates.

**Literature.** No outside source bears on this device's data.

**Alternatives.** The early difference has the opposite sign to the mid-time one. Finite rise-time alignment, read-out non-linearity at the largest pulse (up to 0.85 rad) or a modest density-dependent term could each produce part of it; the paper tests none.

**Standard practice.** A shape-independence claim is usually shown by dividing by photon energy, with residuals and an uncertainty from repeated averages (P-1, P-11).

**Strongest reading.** The shapes are similar: a change in energy of 3.8 times changes the normalised decay by tens of percent at most, not by the factor a dominant pairwise term would give.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b)
- **Would settle it:** A plot of θ(t)/Eγ for the four wavelengths with uncertainty bands, and the model's prediction of the same quantity.
- **Summary:** Peak-normalised curves differ by up to about 30% and between 20 and 100 µs are ordered by photon energy.

### B-06: The non-exponential decay is not self-recombination

**Claim (verbatim).** "Contrary to common belief, we show that the non-exponential decay is not caused by self-recombination, but by an additional mechanism, which is independent of photon energy." (Abstract)

**Internal evidence.** Support: heights linear in energy (B-04), shapes similar (B-05), and the model at estimated parameters gives a near-exponential decay (B-02). Densities of 100–380 µm⁻³ with R = 50 µm³/s give pairwise times of tens to hundreds of µs, too slow for the first 10 µs unless quasiparticles stay concentrated. The shape test leaves a residual energy dependence (B-05), and 'additional mechanism' is what remains after elimination.

**Literature.** The paper cites refs. 23 and 34 for the self-recombination reading. Ref. 23, opened here, fits decays with a recombination model [C-004]; ref. 34 was not opened. Hu et al. [C-002] fit whole TiN pulses with self-recombination and a diffusion coefficient about two to three orders below Eq. (5). TiN quadrature-dependent decays were earlier attributed to trapping states [C-003].

**Alternatives.** Recombination within clusters or along the track whose local density does not grow with photon energy (their number grows instead) would give heights linear in energy and a fixed non-exponential shape. The mean-field model with a single Gaussian of fixed width does not test this, and nothing in the paper excludes it. A change of responsivity as quasiparticles cool is another route to an energy-independent shape.

**Standard practice.** A claim against an accepted mechanism needs the alternative forms of that mechanism tested (P-12).

**Strongest reading.** A uniform-density or single-hot-spot self-recombination model with the estimated parameters is not the main cause of the decay in the large-volume β-Ta devices.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(b), 3(c), 4; C-002
- **Would settle it:** Photon-energy dependence in the smallest-volume device, and a model with clustered initial conditions.
- **Summary:** Self-recombination as modelled cannot be the main cause; the data do not exclude every form of it, and the other mechanism is inferred by elimination.

### B-07: Any type of self-recombination is excluded

**Claim (verbatim).** "The observed pulse shape is independent of photon energy, which excludes any type of self-recombination, including enhanced self-recombination by slow quasiparticle diffusion due to disorder." (Sec. VI, p. 13)

**Internal evidence.** The argument assumes that more photon energy means higher local density. That holds for the mean-field model of Eqs. (4) with a fixed initial width. The measured shapes are also only approximately the same (B-05).

**Literature.** Hu et al. [C-002] is the slow-diffusion case the sentence targets; their film is TiN, and the present data are β-Ta. Their arXiv version fits single-wavelength pulses.

**Alternatives.** If the initial cloud grows with photon energy, or the energy is deposited as many separate dense regions, local density and hence shape need not depend on energy.

**Standard practice.** The exclusion should state the assumption about the initial spatial distribution and test it (P-12).

**Strongest reading.** Self-recombination in a model where local density is proportional to photon energy is strongly disfavoured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(b), 3(c)
- **Would settle it:** A statement of the assumption and simulations with energy-dependent initial widths or clustered deposition.
- **Summary:** Energy-independence excludes forms whose local density scales with photon energy, not all forms.

### B-08: Membrane and substrate give the same response

**Claim (verbatim).** "we conclude that the single photon pulse response is not dependent on phononic environment of the β-Ta absorber." (Appendix C, p. 15, Fig. C1)

**Internal evidence.** Only 673 nm at 20 mK is shown, although the text refers to different wavelengths, temperatures and powers. The two phase curves, normalised to peak, are about 0.023 and 0.017 at 50 µs, a difference of about 30%. The legend marks the solid line as substrate, the caption as membrane. The caption calls the reused membrane data the orange curve of Fig. 3(b); 673 nm is green there.

**Literature.** For Al the membrane lengthens the lifetime by a factor 16 [C-005].

**Alternatives.** A weak trapping effect of tens of percent is compatible with the figure.

**Standard practice.** Show each condition the text relies on (P-7).

**Strongest reading.** Nothing like the order-of-magnitude effect seen in Al occurs in β-Ta at this condition.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. C1
- **Would settle it:** The other conditions, with consistent labels.
- **Summary:** The one condition shown gives similar but not identical curves; the other wavelengths, temperatures and powers are not shown.

### B-09: Tail time and fluctuation time are equivalent

**Claim (verbatim).** "In Appendix A, we show that the recombination time for fluctuations and τtail from the single photon pulse are equivalent." (Sec. V B, p. 11, Fig. A1)

**Internal evidence.** Appendix A says the two align 'for high temperatures (> 130 mK)' and that below 130 mK the tail time 'is significantly longer than the relaxation time extracted from quasiparticle fluctuations. The reason for this is not clear.' Read from Fig. A1 at 120 mK: tail about 75 µs (−98 dBm) and 110 µs (−94 dBm) against about 20 µs from fluctuations. No fluctuation data exist below about 110 mK. The pulse measurements that the discussion explains were taken at 20 mK and 120 mK.

**Literature.** Ref. 18 reports fluctuation data from about 110 mK up, with relaxation set by phonon scattering [C-001].

**Alternatives.** Read-out power, pulse-induced heating or a different process for the slow component could lengthen it.

**Standard practice.** An equivalence should be stated with its temperature range (P-8).

**Strongest reading.** The two times approach each other above about 140 mK (−94 dBm) and about 160 mK (−98 dBm).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. A1; Appendix A
- **Would settle it:** Fluctuation or small-signal measurements at the temperatures of the pulse data, or restriction of the statement to T > 130 mK.
- **Summary:** Fig. A1 and Appendix A show agreement only above about 130 mK; at 120 mK the tail time is three to five times longer.

### B-10: Tail time saturates at about 100 µs for all read-out powers

**Check.** Read from Fig. A1 (log axis, reading uncertainty about 10%): panel (a) 20–100 mK lies between about 95 and 150 µs; panel (b) between about 150 and 190 µs. The two powers differ by about 1.5 times. This value sets Teff = 100 mK, which rests on where saturation begins rather than on its height.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. A1
- **Would settle it:** A table of the fitted tail times with uncertainties.
- **Summary:** The plotted points below 100 mK are about 95–150 µs at −98 dBm and 150–190 µs at −94 dBm.

## Group B summary

- Verdicts: 3 Supported, 5 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-06, B-09
- Registry changes made in this phase: none
