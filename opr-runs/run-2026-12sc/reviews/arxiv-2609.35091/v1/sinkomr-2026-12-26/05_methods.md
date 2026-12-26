# Phase 5: Methods deep-dive

## Topic 1: Ion source and its characterization

**What the paper does.** Fig. 1a compares energy distributions at 120 eV; Methods §2 names an RF + DC source and an ion analyzer. Films used 20 W, 60 V, 200 mA.

**What standard practice requires.** Energy and current density at the substrate for the growth condition; the earlier source paper shows both depend on DC voltage and RF power [C-002].

**Assessment.** Gap: no distribution, flux or ion-to-Nb arrival ratio at the growth setting; comparison source and its settings unidentified.

**Claims affected.** A-04, A-05, A-06.

**What would close it.** Distributions and current density at 60 V, 20 W, with the magnetron on, and the ion/atom ratio.

## Topic 2: Deposition record and nitrogen supply

**What the paper does.** Methods §1 gives 9 sccm Ar, 3 sccm N2; figures give 5–17% N2; thickness is 400 nm or 1 µm in Methods and 250 nm in captions.

**What standard practice requires.** Flows, pressure, rate and thickness per film.

**Assessment.** Gap: the central variable is not reproducible. Source on changes magnetron voltage and rate [C-002], so "identical conditions" at fixed flows is not identical reactive state.

**Claims affected.** A-07, A-08, B-03, D-04.

**What would close it.** A per-film table with flows to magnetron and source, rate, thickness, target voltage.

## Topic 3: X-ray diffraction

**What the paper does.** θ–2θ scans, Cu Kα, 30–45° (Fig. 1b) and 95–125° (Fig. S2). Sound: matched Si reference peak shown, high-angle data included.

**What standard practice requires.** Positions consistent with the named lattice [C-001] [C-003].

**Assessment.** Gap: Nb(110) and NbN(220) labels are at wrong angles; no lattice parameters given. Reviewer estimates: a = 4.39–4.40 Å from (111), (200); 4.43–4.45 Å from (420), (422), a 1% spread worth explaining (strain, zero offset or different films). The "Si (531)" peak at 115.0° is 0.9° from the calculated 114.09°, and such a reflection is not expected in a symmetric scan of an oriented Si wafer; the wafer orientation is not stated. This is a note, not a claim verdict.

**Claims affected.** B-01, B-04, B-05, B-07, B-08.

**What would close it.** Wide-range scans with indexed reference positions, Kα2 treatment, lattice parameters.

## Topic 4: Transport and critical field

**What the paper does.** Four-probe PPMS, 2–300 K, 0–9 T. Sound: full R(T) curves are shown for five films, Hc2(T) points for all five and one field sweep.

**What standard practice requires.** Stated Tc and ΔT criteria [C-001] [C-010], sample identity, a stated Hc2 model; WHH is the common dirty-limit form [C-007].

**Assessment.** Gap: no criteria, resistivities or repeats; plotted temperature step 0.10–0.16 K in Fig. 2a; Fig. 3a carries the data of the 8% film, not the named 10% film; Hc2(0) depends on model by about 1.3 times. Negative temperature coefficient (R(17 K)/R(300 K) from 1.06 to 1.76) indicates disorder that is not discussed quantitatively.

**Claims affected.** C-01 to C-13.

**What would close it.** Raw data with labels, criteria, fine-step transitions, high-field data.

## Topic 5: XPS

**What the paper does.** Ar+ cleaned surfaces, C 1s calibration at 284.8 eV, two films. Sound: oxide components fitted and left unshifted as an internal check.

**What standard practice requires.** Sample identity, fit constraints, composition if nitridation is claimed (unverified judgement).

**Assessment.** Gap: no N/Nb, no sample identity; 500 V Ar+ cleaning can change surface N content; C 1s after sputtering is a weak reference.

**Claims affected.** D-01 to D-04.

**What would close it.** Quantification with standards or RBS on identified films.

## Topic 6: TEM image analysis

**What the paper does.** FIB sections, FFT band-pass 0.045–0.281 nm⁻¹ (periods about 3.6–22 nm), depth profiles of variance and an undefined "sharpness". Sound: the workflow is illustrated (Fig. S1).

**What standard practice requires.** A defined metric with a null region, matched imaging conditions, several regions (unverified judgement).

**Assessment.** Gap: one image per condition as far as stated; sharpness is high in the Si substrate; contrast is not a measure of crystal order.

**Claims affected.** E-01 to E-04.

**What would close it.** Diffraction-based crystallinity, code release.

## Topic 7: Replication, uncertainty and availability

**What the paper does.** One film per condition as far as stated; no error bars on Table 1; Fig. 3b shows temperature bars of unstated origin. No data or code statement.

**What standard practice requires.** Repeat films for differences of 0.03 K or 10% in Hc2.

**Assessment.** Gap.

**Claims affected.** C-02, C-10, C-11, C-13.

**What would close it.** Replicates and a data and code deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 7 |
| P-2 | same samples and values | departs | A-07, A-08, C-06 |
| P-3 | recomputable numbers, matching figures | departs | C-03, C-06; A-04 complies |
| P-4 | matched controls, alternatives | departs | C-02, C-11 |
| P-5 | broad-source control | departs | A-06 |
| P-6 | conclusions match results | departs | A-03, F-03 |
| P-7 | values beyond limits or priors | complies | C-01, C-07; Topic 4 |
| P-8 | processing described and robust | departs | Topics 4, 6 |
| P-9 | replication stated | not enough detail to tell | Topic 7 |
| P-10 | uncertainties and calibration | departs | Topic 7 |
| P-11 | ion conditions and variation | departs | Topic 1; A-05 |
| P-12 | XRD indexing geometry | departs | Topic 3 |
| P-13 | criteria and temperature step | departs | C-10 |
| P-14 | Hc2 model and spread | departs | C-07 |
| P-15 | XPS referencing and composition | departs | Topic 5 |
| P-16 | TEM metric defined and validated | departs | Topic 6 |

## Effect on verdicts

No verdict changed.
