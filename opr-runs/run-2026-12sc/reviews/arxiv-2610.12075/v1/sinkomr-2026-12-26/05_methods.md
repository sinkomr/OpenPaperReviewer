# Methods deep-dive

## Topic 1: Point-contact preparation and regime

**What the paper does.** Soft contacts from Ag grains, immersed in liquid 3He; contacts selected after screening (p. 6). G0(T) is compared with ρ(T) (Fig. 1b).

**What standard practice requires.** A contact-size estimate against the mean free path, and a statement of how contacts were selected [C-005].

**Assessment.** Sound in part: the spectra have the form expected of Andreev reflection, vanish by 5 K and show no heating dips. Gap: no contact resistance or size, no number of contacts, no selection criterion. The two contacts differ by a factor of about 30 in conductance (0.031 and 0.00106 Ω^-1).

**Claims affected.** A-05, B-04.

**What would close it.** A table of contacts with resistance, Tc, and fit parameters.

## Topic 2: BTK fitting and normalization

**What the paper does.** Eqs. (1) and (2); common Z and Γ; inset residuals (pp. 3, 5).

**What standard practice requires.** The model, normalization and any amplitude or baseline factor stated so that the parameters regenerate the curve [C-005].

**Assessment.** Sound: a two-gap model is compared with a one-gap model on the same data, and my recomputation confirms that the plotted curves are angle-averaged BTK curves with the stated parameters. Gap: the angle average, a baseline shift of about −0.016 at 330 mK and an amplitude factor of about 0.49 at 90 mK are not stated. No covariance is given, and the error bars have no stated origin.

**How it was checked.** s-wave BTK averaged over injection angle (barrier Z/cos θ, weight cos θ [C-005]), E → E + iΓ, convolved with the derivative of the Fermi function at 0.33 or 0.09 K, combined by Eq. (2), then c + S·(G − 1) fitted by least squares (Nelder–Mead). Curves and data were read by colour from the embedded figure images. A fit to the two-gap curve of Fig. 3a (S = 1) returns the stated parameters with rms 0.0001. The one-dimensional formula used in an earlier pass fits the same curve only with Z near 0.63; Phase 7 corrected this.

**Claims affected.** B-05, B-06, B-07, D-01, D-02.

**What would close it.** Release of the spectra and fit script.

## Topic 3: Field-dependent spectroscopy

**What the paper does.** Spectra at 0–10 kG on one contact, gaps fitted with Z, Γ, w fixed, then Eq. (4) (pp. 4–5).

**What standard practice requires.** Allowance for normal vortex cores or field broadening [C-013, C-005]; field direction, since Hc2 of PdTe is reported to depend on it.

**Assessment.** Sound: measuring a second contact, and fixing parameters and saying so. Gap: no normal-fraction term, no Γ(H), curves below the data in the wings, Fig. 4b differing from Fig. 4a by a factor 4–8, no field direction, one contact.

**Claims affected.** D-02, D-03, D-06, D-07, E-01.

**What would close it.** Fits with a normal fraction and Γ(H), G(0,H) taken from the same spectra, and repeat contacts.

## Topic 4: Transport and bulk comparison

**What the paper does.** Zero-field ρ(T) only (Fig. 1b); field comparison by citation (p. 5).

**What standard practice requires.** Critical field of the measured crystal when a spectroscopic field scale is tied to zero resistance [C-001].

**Assessment.** Gap. Published zero-resistance critical fields are 1.5–2.3 kG [C-007, C-001].

**Claims affected.** D-04, D-05.

**What would close it.** ρ(T, H) on the same crystal and direction, and calibration of the field at the sample.

## Topic 5: Temperature dependence and uncertainties

**What the paper does.** Fits at five temperatures to 3.5 K plus zero points at 4.5 K (Fig. 3).

**What standard practice requires.** Residuals and uncertainties per temperature, with spectra near Tc.

**Assessment.** Sound: the 5 K spectrum is a useful normal-state control. Gap: a visible misfit at 1.7 K, large uncertainties above 1.7 K, no spectrum between 3.5 and 5 K.

**Claims affected.** C-01, C-03.

**What would close it.** Spectra at 3.8–4.4 K.

## Topic 6: Data and code availability

**What the paper does.** No statement.

**What standard practice requires.** Data and analysis available or described fully (P-1).

**Assessment.** Gap.

**Claims affected.** B-07, D-02.

**What would close it.** Deposit of raw G(V, T, H) and the fit script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties on headline values | departs | claims C-03, D-03, D-07 |
| P-3 | Controls and tested alternatives | departs | claims D-02, D-06, E-01; C-02 complies |
| P-4 | Processing described and robust | departs | Topic 2 |
| P-5 | Evidence matches claim size | departs | claims D-04, D-07 |
| P-6 | Consistency and recomputation | departs | claims B-07, D-03, E-03 |
| P-7 | Numbers of crystals and contacts | departs | Topic 1 |
| P-8 | Separate measurements, separate data | complies | the 0.33 K spectrum is reused openly; the two contacts differ |
| P-9 | Spectroscopic regime shown | not enough detail to tell | Topic 1; claim A-05 |
| P-10 | Parameters regenerate the curves | departs | Topic 2; claim B-07 |
| P-11 | Second gap needed under freedom | complies | claim B-05 (my refits) |
| P-12 | Covariance and uncertainties | departs | Topic 2 |
| P-13 | Anisotropy and orientation | departs | claim B-03; E-06 states the limit |
| P-14 | Vortex cores or field broadening | departs | Topic 3; claim D-02 |
| P-15 | Bulk and zero-resistance Hc2 compared | departs | Topic 4; claims D-04, D-05, A-02 |

## Effect on verdicts

No verdict changed in this phase. Phase 7 later changed B-06 and B-07 (see the verification log).
