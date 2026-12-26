# Group D: TLS spectroscopy and model

### D-01: TLS frequencies drift and jump

**Check.** Fig. 4b shows a band moving from about -1 to +1 MHz at 15 h and slow drifts afterwards. This matches established behaviour [C-006], [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Jumps and drifts are plainly visible and well established.

### D-02: T1 excursions occur when a TLS diffuses into resonance

**Claim (verbatim).** "excursions in T1 occur when a single TLS spectrally diffuses to be on resonance with the qubit frequency (Fig. 4(a)–(b))" (Sec. IV)

**Internal evidence.** One excursion, dataset 7 (qubit 5), about 26.8 to 27.9 h. A dark feature appears near zero detuning exactly when T1 halves, and the measured and modelled Gamma_1 peak together (Fig. 4c). Three things narrow the reading. The feature appears and vanishes abruptly, which the paper reads as a spectral jump (Sec. IV); so no approach can be followed, and the band at about +1 MHz is present before and after. The Fig. 4d linecut (28.90 to 29.50 h) is taken after the excursion, so no fit of the excursion resonance is shown. The excursion also raises loss at all detunings, with common start and stop.

**Recomputation.** From the Fig. 4b colour scale (median population, 25-26.6 and 28.1-29.5 h against 26.9-27.75 h; extra Gamma_1 = ln((P_out - 0.095)/(P_in - 0.095))/100 us, offset from Fig. S14): about 0.6 kHz at -9 to -7.5 MHz, 0.8 kHz at -7.5 to -5 MHz, 0.9 kHz at +3.5 to +4.8 MHz, 3.5 to 4.5 kHz near zero. A 1 MHz half-width Lorentzian at zero would give under 0.1 kHz at -8 MHz. Colour-scale reading is good to perhaps 0.2 kHz. Off-resonance levels nearly as high also occur near 47 h. In Fig. 4c the fitted broadband term falls during the excursion, so the fitted Lorentzians take up this rise.

**Literature.** TLS as a cause of large T1 fluctuations is well established [C-006], [C-003], [C-007].

**Alternatives.** A broadband loss event (for example quasiparticles or a disturbance that also moves several TLS) on top of, or producing, the near-zero feature.

**Standard practice.** Track the resonance through the event, quote g and linewidth, and show several events (P-5, P-10). Datasets 8 and 9 have Stark data but no spectra are shown.

**Strongest reading.** In dataset 7, the one large T1 excursion coincides with extra loss concentrated near the qubit frequency, consistent with a TLS, together with a smaller broadband rise.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a-d, Table I; C-006
- **Would settle it:** linecuts through the excursion and the same maps for the excursions of datasets 8 and 9.
- **Summary:** One event, with no resonance fitted during it and a simultaneous broadband rise.

### D-03: The dephasing excursions have the same TLS cause

**Claim (verbatim).** "we find that these excursions are caused by single or few strongly-coupled TLS defects that spectrally diffuse into resonance with the qubit frequency" (Abstract; judged here for the dephasing excursions)

**Internal evidence.** No spectroscopy of a dephasing excursion is shown. Those in Figs. 2, 3, S9-S11 are from datasets without Stark data (Table I); datasets 8 and 9 have it on qubit 1 and their spectra are not shown, although Fig. S3 panel 8 has a deep joint excursion near 23 h. In the one excursion with spectra, dataset 7, T2E does not follow. From the Fig. S3 markers, the median T2E is about 51, 47 to 49, and 51 to 53 us before, during and after; T1 is about 404, 210, 408 us. So Gamma_2 rises by 1.4 to 1.7 kHz (about +/- 0.8), of which Gamma_1/2 is 1.15 kHz, leaving Delta Gamma_phi about 0.2 to 0.5 +/- 0.8 kHz, at most about 0.2 of Delta Gamma_1. In the joint excursions of Figs. 3c and S10a the ratio is about 2 to 3.5 (read from the plots), which would be clearly visible here. The test is weak for a smaller response: on this qubit T2E is far below T1, a case the paper's own condition for correlated dynamics leaves out (Sec. II), and the slope of 0.89 (about 2 kHz) would differ from the reading by only about two uncertainties.

**Size of the mechanism (estimate).** For Eq. (4), a resonance with excess peak loss L = 2g^2/Gamma_d shifts the qubit by at most g^2/(2 Gamma_d) = L/4 (rad/s), if g is below Gamma_d. With L up to 4e3 /s the shift is at most 1e3 rad/s. Telegraph switching of +/- nu at flip rate kappa dephases at nu^2/(2 kappa). With 2 kappa = 2 pi x 365 kHz (the measured corner) this is below 1 /s. The excess dephasing in Fig. 3c is about 1.4e3 /s and needs nu/2 pi near 9 kHz. The resonance that spectroscopy would see therefore cannot by itself make the measured noise; a further fluctuator or another coupling is needed.

**Literature.** Schlör et al. obtain TLS-related dephasing through thermal fluctuators coupled to a near-resonant TLS, with noise mostly below about 25 kHz in their device [C-002]; Müller et al. give the interaction model [C-004]. Neither shows that the present 365 kHz noise arises so.

**Alternatives.** Resonator photons (C-05); a common disturbance raising both rates; a different, longitudinally coupled fluctuator.

**Standard practice.** Spectroscopy during joint excursions, with a mechanism of the right size (P-3, P-11).

**Strongest reading.** Dephasing and relaxation rise together (B-01). A TLS origin of the dephasing is a hypothesis.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Table I, Fig. 4, Fig. S3 panels 7 and 8, Sec. III
- **Would settle it:** Stark spectroscopy during joint T1 and T2E excursions (datasets 8 and 9 may already contain it).
- **Summary:** No dephasing excursion is shown with spectroscopy, and the one spectroscopic event shows no resolved excess dephasing.

### D-04: Model agrees with measured Gamma_1, r_c = 0.831

**Check.** Fig. S20 shows the correlation. Re-reading its markers gives r_c about 0.76 to 0.83 (overlapping points limit the reading), compatible with 0.831. Without the points above 3.5 kHz (the excursion) r_c falls to about 0.62 and Pearson r to about 0.74, so the quoted figure leans on one event. The model is fitted to maps that include zero detuning at the same times, so this is a consistency check between two estimates of one quantity, not an independent prediction.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The quoted agreement is reproduced from the scatter plot, within the limits noted.

### D-05: Gamma_1 fluctuations are dominated by TLS diffusion

**Claim (verbatim).** "Together these show that the temporal fluctuations in qubit Γ1 are dominated by the spectral diffusion of individual strongly-coupled TLSs." (Sec. IV)

**Internal evidence.** Pearson 0.902 with the Lorentzian sum, -0.056 with the fitted offset, variance ratio 10.8, all for dataset 7. One excursion carries much of the variance: in Fig. S20 the standard deviation of Gamma_1 is about 0.35 to 0.45 kHz with it and about 0.28 kHz without (marker readings). The split between "TLS" and "broadband" depends on the fit: up to eight extra peaks as wide as 5 MHz can absorb broad changes, such as the rise at all detunings in the excursion, during which the fitted broadband term in Fig. 4c falls (D-02). No variation of these choices is shown. No g values are reported. From the Fig. 4d peak (about 2.5 kHz high, about 0.6 MHz half-width), g = sqrt(L Gamma_d/2) is about 2 pi x 11 kHz, far below the linewidth, so "strongly-coupled" needs a definition.

**Literature.** Consistent with earlier findings for other devices [C-006], [C-003].

**Alternatives.** Broad fitted peaks standing in for frequency-independent loss.

**Standard practice.** Robustness to peak number and width bound, results with and without the event, more than one qubit (P-4, P-5).

**Strongest reading.** For qubit 5 in this run, the fitted Lorentzians follow most of the Gamma_1 variation under this decomposition, dominated by one event.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, App. H, Figs. 4, S20
- **Would settle it:** the three statistics with the excursion removed, with narrower width bounds, and for the other Stark datasets.
- **Summary:** Shown for one qubit, leveraged by one event, with an untested decomposition.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
