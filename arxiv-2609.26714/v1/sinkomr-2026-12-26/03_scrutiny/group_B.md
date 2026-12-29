# Group B: Microwave observations

The numbers marked "refit" come from data points and fit curves extracted from the vector graphics of Fig. 3 (methods, Topic 3).

### B-01: compressive films show more T-dependent loss and shift

**Claim (verbatim).** "Highly compressive films exhibit both enhanced loss and larger resonator frequency shifts with temperature, while less compressively stressed films show comparatively weak temperature dependence in both quantities." (Sec. IV.A)

**Internal evidence.** Fig. 2: at 900 mK Δf/f is about -11.5 ppm (-737 MPa) and -6.5 ppm (-542 MPa) against +0.5 to +0.8 ppm for the other three; 1/Qi of -542 rises about four-fold from 400 mK to 1 K. The -737 film's loss is about 1e-5 and nearly flat, so its "enhanced loss" is mainly temperature independent. Fig. 3 shows the same per resonator.

**Literature.** Not needed.

**Alternatives.** Al wire bonds are on all chips, and three chips show no large effect, so bonds alone do not produce it.

**Standard practice.** P-19: one chip per film, 3-4 resonators plotted of 8.

**Strongest reading.** For the five chips measured, the two most compressive show much larger T-dependent shifts, one of them (-542) a clear loss upturn, the other (-737) a much higher loss throughout.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2, 3
- **Summary:** The two most compressive chips behave very differently from the other three.

### B-02: stress is strongly correlated with microwave response

**Claim (verbatim).** "The primary result of this work is that film stress is strongly correlated with the microwave response of sputtered Nb films, whereas the transport properties vary little across the same stress range." (Sec. V)

**Internal evidence.** Five films, one recipe and apparently one chip each. The response is not a smooth function of stress: the three films from -371 to +100 MPa are alike (the -371 film has the lowest loss), and the two at -542 and -737 MPa differ. Stress was changed through Ar pressure and throw distance (Table S1), and the +100 MPa film also through sputter system and gas flow. So stress is not separated from whatever else those settings change (gas incorporation, grain structure, density, interface damage) or from chip-to-chip variation.

**Literature.** Loss differs between nominally identical resonators on different chips [C-001].

**For the authors.** The two anomalous films come from different recipes (2 mTorr, 70 mm; 6 mTorr, 30 mm), and neither pressure nor throw distance alone orders the films as stress does (Table S1). This favours stress, but rests on one chip per recipe.

**Alternatives.** A deposition-condition effect that co-varies with stress (for example at low pressure); chip or package variation. Nothing in the paper excludes them.

**Standard practice.** P-25: replicate chips, or two recipes giving the same stress, are missing. The three thicknesses at 6 mTorr in Table S1 were not used for resonators.

**Strongest reading.** Across five recipes, the two most compressive films have strongly anomalous microwave response and the other three do not, while transport does not change.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table S1, Figs. 2, 3; C-001
- **Would settle it:** Resonators from films of equal stress made by different recipes, and repeat chips at -371 and -542 MPa.
- **Summary:** A two-versus-three split across five confounded, unreplicated recipes, not yet a demonstrated stress dependence.

### B-03: most compressive film degraded at base temperature

**Check.** Fig. 3: -737 MPa Qi is 0.07-0.14e6 at 100 mK against 1.6e6 or more for every other film; Fig. 2a gives 1/Qi near 1e-5.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Loss at 100 mK is over ten times higher than in the other films.

### B-04: all devices lose Q and redshift at higher temperature

**Claim (verbatim).** "At higher temperatures, all devices exhibit a decrease in Qi and a redshift of the resonance frequency, consistent with an increase in the thermal quasiparticle population." (Sec. IV.C)

**Internal evidence.** Clear for -737 and -542. For -56 and +100 the measured shifts fall from their maximum by 0.03-0.22 ppm, at most about two plotted error bars (0.1 ppm, an assigned floor), and -371 is flat within 0.02 ppm to 0.9 K; Qi changes by less than two error bars. The clear downturn is in the fit curves above the data.

**Literature.** Not needed.

**Alternatives.** For the weak films, the small frequency turnover could reflect an imperfect TLS model.

**Standard practice.** P-22: a turnover of one or two error bars per resonator needs points above 1 K or a joint test.

**Strongest reading.** Two films show it clearly; the other three show at most a marginal turnover (refit: removing the quasiparticle term raises the frequency chi-square by 10, 19 and 54, while the loss chi-square rises by only 2-4).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Would settle it:** Data above 1 K on the unstitched -371 MPa chip.
- **Summary:** Clear for two films; small or absent in the measured points of the other three.

### B-05: measurements were in the TLS-saturated regime

**Claim (verbatim).** "the temperature-dependent measurements presented in the main text were performed within the TLS-saturated regime." (App. F)

**Internal evidence.** Fig. S6a: saturation factor about 0.02-0.07 for four films but about 0.34 for -542 MPa, nearly constant with temperature. The text's "approximately 5–35%" does not cover the lowest values (about 2%). Saturation is partial for -542, but the fit keeps a TLS term, and a temperature-independent factor is absorbed in its amplitude.

**Literature.** The TLS power law used is the standard one [C-001].

**Alternatives.** None that changes the fits much.

**Standard practice.** P-24: done.

**Strongest reading.** Powers were above the fitted n_c, and the saturation factor hardly changed with temperature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. S4-S6
- **Summary:** Drive exceeded the fitted saturation scale and the factor is flat in temperature.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02
- Registry changes made in this phase: none
