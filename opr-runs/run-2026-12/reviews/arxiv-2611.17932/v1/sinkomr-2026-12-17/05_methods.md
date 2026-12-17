# Phase 5: Methods deep-dive

Sources cited as C-nnn are in Appendix B of `06_synthesis.md`. Checklist items are those of `01_checklist_and_references.md`.

## Topic 1: Growth and structural characterisation of the films

**What the paper does.** Si(111) substrates are degassed, deoxidised by a heating-current pulse, and Cu, Pd, Co are evaporated from effusion cells with rates monitored by a quartz microbalance calibrated by RHEED (p. 4). Substrate temperature is 340 K for Cu and the bottom Pd and 370 K for Co and the top Pd. RHEED is recorded for Cu(2) and Cu(7) (Fig. 2) and the Cu oscillations are shown (Fig. 1) (pp. 6-7).

**What standard practice requires.** In-plane lattice parameters or strain of each layer when thickness-dependent strain could differ, and a check of nominal thickness (reflectivity or diffraction); a stated number of independent growths per thickness.

**Assessment.** Sound for the growth route and in-situ monitoring, which are standard and described in useful detail. Gap: no lattice parameters are extracted, Cu(4) has no RHEED and Cu(3) has no structural data, and the independence of Pd and Co relaxation from the Cu thickness rests on a citation (A-04, C-007, C-008). The number of growths per thickness is not stated.

**Claims affected.** A-03, A-04, E-05, F-03.

**What would close it.** RHEED streak spacings or X-ray diffraction for every sample; thickness check by reflectivity; the statement of which samples are independent growths.

## Topic 2: STM roughness and periodicity

**What the paper does.** 500 x 500 nm² STM images of Cu, Cu/Pd and Cu/Pd/Co surfaces for Cu(2), Cu(4), Cu(7) (Fig. 3); rms roughness Sq and an average periodicity from the two-dimensional height autocorrelation function averaged over directions (p. 9); Pd-series values taken from [19]. Fig. 4 shows values with error bars of ±0.04 to ±0.085 nm in Sq and ±2 to ±20 nm in periodicity.

**What standard practice requires.** Sq quoted with scan size, image count, levelling and tip considerations, since Sq depends on scan size; a lateral length from a defined function (autocorrelation or height-height correlation) with its definition (unverified judgement); the roughness of the buried interface that pins the wall.

**Assessment.** Gap and sound parts. The images are clear, the method of getting the length is named, and the error bars are plotted. Gaps: the paper does not say whether the STM samples are those measured magnetically, how many images were used per surface, how the error bars arise, or how the autocorrelation length is defined (the first minimum, a decay length, a peak position). With 500 nm images and islands of about 90 nm only about five features lie across an image in the Cu(7) case, which limits the statistics. The surfaces measured are free surfaces at three growth stages, not the buried interfaces after the 3 nm Pd cap. The hierarchical structure means the single periodicity value reflects the large Cu islands.

**Claims affected.** B-01 to B-07, E-04, E-05, F-03.

**What would close it.** The scan size, image count and definition used for the length; images at several scan sizes; a measure of the buried Pd/Co and Co/Pd roughness (cross-sectional microscopy or X-ray reflectivity).

## Topic 3: Magnetometry and magnetic parameters

**What the paper does.** VSM to 2.2 T; Hc and Ha from out-of-plane and in-plane loops (Fig. 5); Keff = Ms μ0Ha/2; Δ = sqrt(A/Keff) with A = 25 pJ/m from [24]; HK from Eq. (1) after [23] (Table 1, p. 11).

**What standard practice requires.** Ms normalised to the actual Co moment with the substrate and Pd background removed; uncertainties; the exchange constant stated with its source.

**Assessment.** Sound for the arithmetic: Keff, Δ, HK and Lc all recompute from the tabulated inputs to within 3% (C-01, C-04, F-06, F-07). Gaps: no uncertainties in Table 1; the Cu(4) and Cu(7) loops slope above the switching field and Cu(7) has remanence of about 0.65 (Fig. 5a), which is not discussed; Ms of 1.57 MA/m is about 9% above the bulk Co value I recall (not checked in this run), unremarked; the Fig. 5b axis label gives mT where T is meant; A is not varied although HK and Δ depend on it.

**Claims affected.** C-01 to C-04, F-06, F-07.

**What would close it.** Table 1 with uncertainties; the background and normalisation procedure for Ms; the effect of A between 10 and 25 pJ/m on HK and Δ.

## Topic 4: Domain-wall velocity measurement by MOKE

**What the paper does.** A large OOP coil (pulses to 60 mT, fixed 2 ms) and an OOP microcoil (to 150 mT; pulse correction in [21]), an IP electromagnet, a MOKE microscope; a FIB-etched nucleation centre of 10 µm; a reversed domain nucleated around it, a constant Hx, then a sequence of OOP pulses; displacement along Hx from differential MOKE images, from the intersection of the boundary with the horizontal line through the extreme points of the initial domain (pp. 5, 13).

**What standard practice requires.** A stated temperature; field calibration and pulse shape; for creep velocities spanning five decades, the displacement, number of pulses and resolution for the slowest wall; alignment of the IP field to the film plane; repeat measurements and error bars (P-24).

**Assessment.** Gap. The protocol for the fast wall is clear and sensible (symmetry averaging v↑↓(Hx) = v↓↑(-Hx) is valid by rotation about the film normal, and is described). For the slow wall, a 2 ms pulse at 4e-6 m/s moves it about 10 nm, below MOKE resolution, so the quoted slow-wall velocities must come from many pulses or a different protocol, which the paper does not describe; the fast wall would leave the field of view in that time (D-05). The fixed 2 ms of the Methods and the "sample-dependent duration" of the Fig. 6 caption disagree. Temperature, the large coil's rise time and calibration, the IP-field alignment (1° at 100 mT adds about 1.7 mT to Hz, enough to produce A of about 20 on its own, though not a plateau) and the number of walls or domains measured are not stated. Fig. 6a shows the fast wall moving about 345 µm and the slow Cu(7) wall not visibly at all, an independent qualitative check of the asymmetry.

**Claims affected.** D-01 to D-05, E-01, E-02.

**What would close it.** The temperature; the pulse train and displacement used for each wall; the alignment bound; error bars from repeated domains.

## Topic 5: The asymmetry metric and comparisons across samples and series

**What the paper does.** A = v↑↓(Hx)/v↓↑(Hx) for Hx > 0; Asat the mean over Hx > 90 mT (p. 14). The OOP drive is chosen per sample (14, 15, 21 mT) to give comparable velocity ranges, equal at Hx = 0 (about 2e-3 m/s); the Pd-series values come from [19].

**What standard practice requires.** A common reduced drive (Hz/Hd) when comparing creep asymmetries, since [20] (C-005) says asymmetry depends on regime, and the same conditions and analysis for the compared series (P-25).

**Assessment.** Gap. The choice of equal Hx = 0 velocity is a sensible normalisation within the Cu-series, but the ratio Hz/Hd differs (0.52, 0.50, 0.66), and the drive conditions of the Pd-series are not given. The Asat window (Hx > 90 mT) includes points of Cu(7) that still seem to rise and scatter ±30%; the quoted 5e4 is about 15% below the mean of the plotted points. No uncertainty is attached to Asat or to the slope ratio 3.7. The comparison of series is done against layer thickness (Fig. 6d), not against roughness or periodicity (E-04).

**Claims affected.** D-04 to D-07, E-01 to E-05.

**What would close it.** Asat against Sq and against periodicity, with uncertainties, for both series at the same Hz/Hd; the drive conditions of [19].

## Topic 6: Creep and depinning analysis and the Larkin length

**What the paper does.** SI Eqs. S1-S2 follow [29]: creep and depinning laws with µ = 1/4, β = 0.25, ψ = 0.15, x0 = 0.65; fitted parameters kBTd, Hd and v(Hd); only Hd is reported (27, 30, 32 mT). Eq. (2) takes Lc from σ, Hd and a correlation length ξ set equal to the island periodicity (pp. 18, 23-24).

**What standard practice requires.** As in [29] (C-001): ξ and Lc follow from the fitted kBTd and Hd, with fit uncertainties; at Hx other than zero the parameters change with the wall structure [27] (C-002).

**Assessment.** The fitting method is standard and matches [29]; the arithmetic of Eq. (2) reproduces the stated Lc. Gap: kBTd and v(Hd) are not reported; ξ is assumed from morphology and not obtained from the fit, so that the Lc trend arises from the assumption (F-08); Lc for the Pd-series is not given; Hd is fitted at Hx = 0 but applied to walls at 100 mT; the creep-law linearity is asserted not shown; Fig. S1 plots start at 18 to 21 mT, above the 14 to 15 mT drives of Cu(2) and Cu(4).

**Claims affected.** D-02, F-05, F-07, F-08.

**What would close it.** kBTd, Hd, v(Hd) with uncertainties for all samples of both series; ξ and Lc from the fits; ln v against Hz^-1/4 over the drive range.

## Topic 7: DMI estimate

**What the paper does.** The velocity minimum versus Hx in the depinning regime (Hz of 50 to 61 mT) fitted by Eq. (S3), giving 2, 5, 8 mT (pp. 13, 25), following [25] (C-012) and [26] (C-013).

**What standard practice requires.** DMI taken from data close to flow, as done, with a fit uncertainty and a bound on its effect on the creep asymmetry before it is neglected (P-30).

**Assessment.** Sound in method and in conclusion: the size of D (0.07 mJ/m²) is far too small to give ln A of 10.8 (F-01). Gap: no uncertainty; the minima are broad, so the trend 2 to 8 mT may not be resolved; the DMI of the Pd-series is not given for comparison.

**Claims affected.** F-01, F-03, F-04.

**What would close it.** Fit uncertainties and the DMI of the Pd-series samples.

## Topic 8: Statistics, replication and uncertainty

**What the paper does.** One film per thickness; error bars on Sq, periodicity, Hc and Ha; none on Table 1, velocities, A, Asat, Hd, DMI fields or fit slopes.

**What standard practice requires.** The number of independent samples and of independent walls or domains behind each value; uncertainties on headline quantities (P-3, P-20, P-21).

**Assessment.** Gap. The headline of 5e4 is from a single film and no repeat is mentioned; the exponential sensitivity of creep to field and temperature means that sample-to-sample or run-to-run variation is not negligible. A partial internal check exists: Cu(2) of this series and Pd(3) of [19] give the same Asat (about 137), if they are separate growths, but the paper does not say whether they are (Q-4). Scatter between neighbouring points of Fig. 6c (about ±30% for Cu(7), ±15% for Cu(2)) is in keeping with a creep measurement of this kind.

**Claims affected.** D-05, D-06, E-01 to E-05.

**What would close it.** A second film for Cu(7) and for one Pd-series film, with the number of walls measured and error bars on A.

## Topic 9: Availability, consistency between techniques and internal consistency

**What the paper does.** A Supplementary Information section is in the PDF; no data or code availability statement; funding only (p. 19).

**What standard practice requires.** A data statement and the analysis details needed to repeat the numbers (P-1, P-2).

**Assessment.** Gap in availability. Consistency between techniques is good where tested: Hd from the velocity fits (27 to 32 mT) is above Hc from VSM (11 to 19 mT) as it should be for a pinning-limited reversal; HK from Eq. (1) matches the slope change in v(Hx) (C-04). Internal inconsistencies are minor and listed in the synthesis: Cu(3) in Figs. 5c, 6a, 6d and nowhere else; Table 1 column μ0HD equal to Hd and not to the DMI field; Ms 1.59 and 1.57 in the table and 1570 kA/m in the text; mT labels on the Fig. 5b axis and Fig. S1 x-axis label Hx for an out-of-plane field; 2 ms against "sample-dependent duration".

**Claims affected.** C-03, D-05, all.

**What would close it.** A data availability statement and the corrected labels.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 9 |
| P-2 | Analysis detail | departs | Topics 2, 6 |
| P-3 | Uncertainty on headline quantities | departs | Topics 3, 5, 8; D-04, D-05 |
| P-4 | Uncertainty carried through | departs | E-03; Topic 5 |
| P-5 | Calibration described | not enough detail to tell | Topic 4; D-05 |
| P-6 | Control comparison | complies | Cu(2) = Pd(3) reference, depinning-regime symmetry (Fig. S2); Topic 8 |
| P-7 | Protection against expectation | not applicable | Topic 8 |
| P-8 | Alternatives tested | departs | E-04, E-05, F-03 |
| P-9 | Processing steps described | not enough detail to tell | Topics 2, 4 |
| P-10 | Raw data shown or available | departs | Topics 4, 9 |
| P-11 | Robustness to processing choices | departs | B-04, D-04; Topic 5 |
| P-12 | Evidence proportionate for tier-3 claims | departs | D-05, E-05, F-03 |
| P-13 | Independent lines of evidence | departs | E-05, F-03 |
| P-14 | Conclusions matched to results | departs | G-03, G-04, E-04 |
| P-15 | Values beyond established limits | complies | D-05, G-01 (the giant ratio is stated as such and compared); C-03 (Ms above bulk is unremarked) |
| P-16 | Same value everywhere | departs | Topic 9 |
| P-17 | Numbers recomputable | complies | C-01, C-04, B-04, F-06, F-07, E-03 |
| P-18 | Figures show what the text says | departs | A-03, Fig. 5b, Fig. S1, Cu(3); Topic 9 |
| P-19 | Separate measurements, separate data | complies | Figs. 4 and 6 show distinct data; Pd(3) = Cu(2) noted; Topic 8 |
| P-20 | Sample size and unit of replication | departs | D-05; Topic 8 |
| P-21 | Effect sizes with uncertainty | departs | D-06, E-03; Topic 8 |
| P-22 | Analysis choices disclosed | departs | D-04, D-02; Topic 5 |
| P-23 | Scatter fits the measurement | complies | D-03, D-04, Topic 8 |
| P-24 | Slow-wall velocity, field and alignment | departs | D-05; Topic 4 |
| P-25 | Common reduced drive between samples and series | departs | D-01, E-01; Topic 5 |
| P-26 | Creep law shown over the drive range | departs | F-05; Topic 6 |
| P-27 | STM scan size, images, definition | departs | B-01, B-04, B-06; Topic 2 |
| P-28 | Buried interface roughness | departs | B-06, B-07; Topic 2 |
| P-29 | ξ and Lc from fitted parameters | departs | F-07, F-08; Topic 6 |
| P-30 | DMI uncertainty and bound | departs | F-01; Topic 7 |

## Effect on verdicts

No verdict changed.
