# Phase 5: Methods deep-dive

## Topic 1: Raman acquisition and calibration

**What the paper does.** Three setups; T-dependence at 632.8 nm, 1800 l/mm, resolution ca. 0.5 cm-1; polarization at 515 nm; field up to 16 T in Voigt geometry (pp. 8–9).

**What standard practice requires.** A stated frequency calibration and, when data from two instruments are combined, the offset and how it was removed.

**Assessment.** Sound: temperature coverage 5–300 K with fine steps below TN, and a magnetic-field series of both signs. Gap: no calibration reference; laser heating at 500 µW is not addressed; the excitation wavelength for the field data appears only in Fig. 2B.

**Claims affected.** B-01, B-06, D-04.

**What would close it.** Neon or Rayleigh-line calibration per spectrum, a Stokes/anti-Stokes or power-series temperature check.

## Topic 2: Peak fitting and uncertainties

**What the paper does.** Frequencies are plotted without error bars; Table 2 has no uncertainties; the Lorentzian decomposition of Eg/Tg(3) is mentioned but its constraints are not given (p. 4).

**What standard practice requires.** Fit uncertainties, stated width constraints and repeat measurements. The companion study states that linewidths were fixed in its Eg/Tg(3) fits [C-001].

**Assessment.** Gap. Departures of 0.1–0.3 cm-1 (Tg(1), Tg(2)) are compared with Ag deviations of about 0.1 and Tg(3) filled-point scatter of about 0.3 (one point 1 cm-1 high at 240 K).

**Claims affected.** B-01, B-03, B-05, C-04.

**What would close it.** Error bars from fits and from repeated cool-downs (the second series mentioned on p. 3).

## Topic 3: The spin-phonon model and its fit

**What the paper does.** Eq. (4): ω = Ω + C<S^z>0/Ω − G(1 + 2/(e^{Ω/2T} − 1)), with Ω, G, C refitted below TN (Table 2).

**What standard practice requires.** An anharmonic baseline fixed by the paramagnetic data [C-010] and a magnetic term tied to the spin correlation, in mean field proportional to the squared order parameter [C-009].

**Assessment.** Gap. Reviewer's calculation, assuming hc/k = 1.4388 cm K, a Brillouin S = 5/2 shape with TN = 90 K for the temperature dependence of <S^z>0, and an amplitude S(0) chosen to match the red curves (about 1.4–1.8 per mode; 1.6 used for Eg, 1.7 in the all-mode table). The paper gives TN of about 90 K and names a zeroth effective field, but not S, the amplitude or <S^z>0(T).

Eg (Ω = 107.3, G = −0.33, C = 9.7):

| T (K) | spin term C<S>/Ω | G term | total | PM Klemens |
|---|---|---|---|---|
| 5 | 0.145 | 0.330 | 107.78 | 109.08 |
| 40 | 0.133 | 0.442 | 107.88 | 108.88 |
| 60 | 0.111 | 0.582 | 107.99 | 108.63 |
| 80 | 0.069 | 0.736 | 108.11 | 108.34 |

The totals reproduce the plotted red curve. Cooling from 80 to 5 K, the total falls by 0.33 cm-1: the G term contributes −0.41 and the spin term +0.08. The spin term opposes the observed softening.

Departure at 5 K (AFM fit minus PM Klemens), cm-1:

| Mode | from change of Ω | from change of G term | spin term | net |
|---|---|---|---|---|
| Tg(1) | −0.60 | +0.11 | +0.66 | +0.17 |
| Eg | −2.40 | +0.95 | +0.15 | −1.30 |
| Tg(3) | −4.50 | +0.84 | +4.11 | +0.45 |
| Ag | 0 | 0 | 0 | 0 |
| Tg(2) | −1.80 | +1.08 | +0.44 | −0.28 |

The Tg(3) row uses the tabulated PM parameters, which give 109.44 cm-1 at 0 K; against the plotted baseline (110.0) the net departure is about zero, and the tabulated change of Ω understates the one the plot implies (about −5 cm-1). The Eg change of the G term between 80 and 5 K follows from Table 2 alone, and the spin term cannot fall on cooling, so the conclusion on Eg does not depend on the assumed shape of <S^z>0.

The net departure is a small difference of larger terms, only one of which is the modelled spin coupling. A negative G means the "three-phonon" term raises the frequency on warming, which the Klemens decay process with these signs does not do. Sensitivity: changing S(0) between 1.4 and 1.8 changes the Eg spin term by about 0.04 cm-1 and no sign; a different order-parameter shape changes the split between 5 and 80 K by less than the 0.15 cm-1 size of the spin term, so it cannot produce the −0.33 cm-1 change.

On the correlator: the paper's K12 is transverse and between different sites; in a zeroth effective field it factorizes to zero, and the longitudinal part is −<S^z>².

**Claims affected.** C-01, C-02, C-03, C-04.

**What would close it.** Fix Ω and G at PM values; fit one C per mode, of either sign, to <S^z>(T)² or to a measured or computed <Si·Sj>(T); show residuals.

## Topic 4: Polarization analysis

**What the paper does.** Colour maps at 10 K and a table of angle relations (Fig. 1B, Table 1).

**What standard practice requires.** Intensity-versus-angle data with tensor fits, as in [C-001] and [C-002].

**Assessment.** Gap for this paper's own data. Derivation for Eg in (100) backscattering, e_i = (c, s), in-plane components of Eg(1) = diag(b, −2b) and Eg(2) = diag(√3 b, 0) (overall sign irrelevant). Parallel: b²(c² − 2s²)² + 3b²c⁴ = 4b²(c⁴ − c²s² + s⁴) = b²(1 + 3cos²2θ). Crossed: (e_s = (−s, c)): Eg(1) gives −3bcs, Eg(2) gives −√3 bcs, sum of squares 12b²c²s² = 3b² sin²2θ. Table 1 prints b² sin²2θ for crossed.

**Claims affected.** A-04, A-05, D-05, D-06.

**What would close it.** Polar plots with fits for M1, M2 and all phonons.

## Topic 5: Combining data from Ref. [15]

**What the paper does.** Plots [15]'s Tg(3) paramagnetic data as open circles (Fig. 1E).

**What standard practice requires.** Imported values reproduced as published, or the transformation stated.

**Assessment.** Gap. Values read from Fig. 1E and from Fig. 6 of the preprint of [15] [C-001], each to about ±0.05 cm-1:

| T (K) | Fig. 1E open | Ref. [15] | difference |
|---|---|---|---|
| 123 | 109.12 | 108.65 | 0.47 |
| 143 | 108.89 | 108.40 | 0.49 |
| 163 | 108.54 | 108.07 | 0.47 |
| 183 | 108.46 | 107.97 | 0.49 |
| 203 | 108.19 | 107.69 | 0.50 |
| 223 | 107.64 | 107.15 | 0.49 |
| 243 | 107.73 | 107.24 | 0.49 |
| 263 | 107.53 | 107.04 | 0.49 |
| 283 | 107.10 | 106.60 | 0.50 |
| 303 | 107.18 | 106.68 | 0.50 |
| 323 | 106.88 | 106.39 | 0.49 |

The offset is constant, as an inter-instrument calibration correction would be; none is stated.

**Claims affected.** B-05, B-06, C-04.

**What would close it.** State the correction and its basis, or plot unshifted values.

## Topic 6: Samples and availability

**What the paper does.** CVT growth with XRD verification (not shown); no data or code statement; a second batch mentioned.

**What standard practice requires.** Data availability statement; shown replication.

**Assessment.** Gap: neither spectra nor fitted frequencies are available, and no unprocessed spectra are shown apart from the 5 K spectrum and colour maps.

**Claims affected.** A-01, A-02, C-04.

**What would close it.** Deposit spectra and fit tables; show XRD and the second series.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis available | departs | Topic 6 |
| P-2 | Frequency and fit uncertainties | departs | Topic 2; B-01, C-04 |
| P-3 | Calibration across data sets | departs | Topics 1, 5; B-06 |
| P-4 | Null control | complies | Ag mode and PM phase; B-02, B-07 |
| P-5 | Ordinary alternatives tested | departs | B-01, B-05, C-08 |
| P-6 | Peak fitting robust | not enough detail to tell | Topic 2; B-05 |
| P-7 | Evidence matches claims | departs | C-08, E-04, F-01 |
| P-8 | Values consistent | departs | A-05, B-04, B-06, D-07 |
| P-9 | Replication and scatter | departs | A-01, B-03 |
| P-10 | Anharmonic baseline held fixed | departs | Topic 3; C-04 |
| P-11 | Spin term tied to correlation | departs | C-03 |
| P-12 | Spin term gives observed signs | departs | C-01, C-02 |
| P-13 | Selection-rule formulas | departs | Topic 4; A-05, D-06 |

## Effect on verdicts

No verdict changed.
