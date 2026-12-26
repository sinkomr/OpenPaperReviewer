# Phase 5: Methods deep-dive

## Topic 1: IXS resolution and linewidth extraction

**What the paper does.** Damped-harmonic-oscillator fits (Sec. II); 1 sigma fit errors; unreliable fits dropped (Fig. 2).

**What standard practice requires.** Convolve a measured resolution function; report limits for unresolved widths; state exclusions [C-002].

**Assessment.** gap: resolution never stated; widths down to about 0.003 meV against 1.3-1.7 meV at APS 30-ID (beamline assumed). A fit to a width of 0.003 meV inside a 1.5 meV response changes the line shape by parts in a thousand.

**Claims affected.** A-02, B-04, B-06, C-01

**What would close it.** Resolution functions, spectra, fit results with limits, rejection counts.

## Topic 2: Isolating the electron-phonon width

**What the paper does.** Gamma_EPC = Gamma - Gamma_ph(DFT).

**What standard practice requires.** Remove isotope, defect and background widths and keep negative differences visible [C-006].

**Assessment.** gap: none removed; no uncertainty on Gamma_ph. At 297 K the two terms are comparable, so the difference carries both errors.

**Claims affected.** B-05, B-06, C-01

**What would close it.** Per-mode table of Gamma, Gamma_ph, difference and errors.

## Topic 3: Susceptibility calculation

**What the paper does.** Eqs. (3)-(4); mu from [19]; interband terms; Fig. 5.

**What standard practice requires.** State frequency, prefactors, k mesh, smearing; test mu; check Fermi surface against ARPES [C-001].

**Assessment.** gap: Eq. (4) vanishes at the omega = 0 that labels Fig. 5; normalization unclear; mu untested; model keeps hole pockets the cited work says vanish. Sound: occupied and empty bands and temperature broadening are included.

**Claims affected.** A-03 to A-07, C-02, C-03, D-02

**What would close it.** Definition and code; sensitivity of |g|^2 to mu and smearing.

## Topic 4: Controls and attribution

**What the paper does.** Two temperatures; one material.

**What standard practice requires.** Several temperatures across a claimed transition; a case where the effect should be absent.

**Assessment.** gap: two points cannot locate or attribute a change at 160 K.

**Claims affected.** D-02, D-05, D-07

**What would close it.** Linewidths at three or more temperatures on each side.

## Topic 5: Thermal conductivity comparison

**What the paper does.** Phonon-phonon BTE (ShengBTE) against literature TDTR (Fig. 6).

**What standard practice requires.** Include isotope scattering; compare with same-crystal or several data sets; add the proposed mechanism to the calculation [C-003] [C-004].

**Assessment.** gap: one external sample, no EPC in the calculation. Sound: the room-temperature agreement is shown.

A bulk crystal in ref. [35] lies above the [100] calculation at 100-150 K, so the gap is sample-dependent.

**Claims affected.** E-01 to E-05

**What would close it.** kappa with measured or computed EPC rates, same crystals.

## Topic 6: Uncertainty, consistency and availability

**What the paper does.** No error bars on |g|^2 (Figs. 3-6 except TDTR); no data statement; SI absent.

**What standard practice requires.** Propagate uncertainties; release spectra and code; text matching figures.

**Assessment.** gap: several text statements disagree with Fig. 3-4 values; duplicate references; wrong citation numbers for earlier kappa calculations.

**Claims affected.** C-04, C-06, C-07, C-08, E-01

**What would close it.** Error bars, data deposit, corrected text.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and SI available | departs | Topic 6 |
| P-2 | procedure or code | departs | Topics 1, 3 |
| P-3 | uncertainty stated | departs | Topic 6 |
| P-4 | uncertainty propagated | departs | Topics 1-3 |
| P-5 | resolution used | not enough detail to tell | Topic 1; A-02 |
| P-6 | null case | departs | Topic 4 |
| P-7 | alternatives tested | departs | B-06, E-04 |
| P-8 | processing described | departs | Topics 1, 2 |
| P-9 | raw spectra shown | departs | one spectrum, Fig. 1b |
| P-10 | robust to choices | departs | Topic 3 |
| P-11 | conclusions match results | departs | D-06, D-07, E-05 |
| P-12 | independent evidence | departs | D-02 |
| P-13 | values within limits | departs | Topic 1; B-06 |
| P-14 | text matches figures | departs | C-04, C-06, C-07, C-08 |
| P-15 | derived numbers recomputable | departs | A-04 |
| P-16 | sample and point counts | departs | Topic 6; A-01 |
| P-17 | exclusions disclosed | departs | A-02 |
| P-18 | widths resolvable | departs | Topic 1 |
| P-19 | background width removed | departs | Topic 2 |
| P-20 | Fermi surface checked | departs | A-05, A-06 |

## Effect on verdicts

No verdict changed.
