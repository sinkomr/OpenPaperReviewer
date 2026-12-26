# Phase 5: Methods deep-dive

## Topic 1: Sample preparation and identification

**What the paper does.** Au films of 25-30 ML on Nb(110) with an Ag surfactant; two precursors 3:1, annealed at 200 °C and 340 °C; chains identified by bond-resolved current images (S1; Figs. 2, S3-S14).

**What standard practice requires.** Bond-resolved identification of each measured chain, as used for these chains on Au(111) [C-001].

**Assessment.** Sound: every length has an image beside its spectra. Fig. 2a states 300 °C, at variance with S1.

**Claims affected.** A-01, A-03.

**What would close it.** One annealing recipe.

## Topic 2: Sub-gap spectroscopy and energy extraction

**What the paper does.** Nb tips, 1.2 K; δE = difference of dGSJ and YSR peak voltages, two-Lorentzian fits where they overlap; one Arnold-DOS deconvolution for N=11 (S2).

**What standard practice requires.** Account of the tip density of states, and a stated fit with uncertainties for overlapping peaks.

**Assessment.** Sound in part: substrate references sit beside the chain spectra and the deconvolution is described with its functional form. Gap: the overlapping fits are not shown and carry no uncertainty; the one tested case is the easiest; its stated numbers do not reproduce, although the peaks in Fig. S2b are close to the fit (B-07). No lock-in amplitude is given per spectrum ("50 µV or a few mV's").

**Claims affected.** B-01, B-06, B-07, D-03.

**What would close it.** Fits with residuals and errors for N=5, 12 and 14.

## Topic 3: Controls and nulls

**What the paper does.** Substrate reference spectra; before/after dehydrogenation on the same chain (Figs. S15, S16); tip-approach series on one end (S15c).

**What standard practice requires.** A comparison where the effect is absent.

**Assessment.** Sound: the same-chain removal of an edge spin is a direct control for the role of inter-edge coupling and is the strongest evidence in the paper. No magnetic field or temperature dependence; no odd chain is passivated.

**Claims affected.** B-03, C-01, C-03, D-04, D-06.

**What would close it.** Field dependence on one odd and one even chain.

## Topic 4: Sample size and uncertainty

**What the paper does.** One chain per length (two at N=11, a second N=8 for bulk modes); Fig. 3d has two or three points per odd N and one per even N.

**What standard practice requires.** A stated number of independent objects and uncertainties.

**Assessment.** Gap: the number of chains behind JK = 0.6 ± 0.2 meV is not given; no δE or J carries an error bar.

**Claims affected.** B-08, C-02, D-03, D-06.

**What would close it.** A table of all chains and ends with energies and errors.

## Topic 5: Consistency between data, plots and model

**What the paper does.** Fig. 3e compares extracted and calculated |J|; Fig. 3d compares δE with model bands.

**What standard practice requires.** Plotted values equal to the quoted ones and model inputs stated.

**Assessment.** Gap. Fig. 3e experimental values read higher than the caption values at several N (read ± 0.1-0.15 meV; captions have "~" for the smallest):

| N | Fig. 3e (meV) | Supplement caption (meV) | Difference |
|---|---|---|---|
| 3 | 11.7 | none shown | - |
| 8 | 2.05 | 1.9 | 0.15 |
| 9 | 1.8 | 1.6 | 0.2 |
| 10 | 1.2 | 1.0 | 0.2 |
| 11 | 1.1 | ~0.8 | 0.3 |
| 12 | 0.65 | ~0.5 | 0.15 |
| 13 | 0.65 | ~0.5 | 0.15 |

No TS feature for N=3 appears in Fig. 3a or S3, though Fig. 3e plots 11.7 meV (a value close to the 11 mV of [C-001]). The Fig. 3d bands follow calculated J (D-03). Theory and experiment in Fig. 3e still agree to about 1 meV, so the length trend is unaffected. This is claim B-09.

**Claims affected.** B-04, D-03.

**What would close it.** Source data for Fig. 3e, including the N=3 spectrum.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Spectra and model code deposited or a stated reason.

**Assessment.** Gap.

**Claims affected.** none.

**What would close it.** A repository with spectra, fit scripts and diagonalisation code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 6 |
| P-2 | calibration and energy uncertainty | departs | Topics 2, 4 |
| P-3 | chain identification by imaging | complies | Topic 1; A-03 |
| P-4 | same-object test of YSR | complies | Topic 3; C-01, C-03 |
| P-5 | decomposition of overlapping peaks | departs | Topic 2; B-07 |
| P-6 | number of independent chains | departs | Topic 4 |
| P-7 | spin-excitation assignments tested | not enough detail to tell | D-04; B-05 |
| P-8 | plotted, quoted and model values | departs | Topic 5; B-07, D-03, D-05 |
| P-9 | detection limit for absences | departs | B-03, B-06 |
| P-10 | decoupling measured | departs | E-02 |
| P-11 | processing steps described | not enough detail to tell | Fig. 3b alignment and Δ scaling value not given |

## Effect on verdicts

No verdict changed. The Fig. 3e discrepancy found here is added to the registry as claim B-09.
