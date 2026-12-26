# Phase 5: Methods deep-dive

## Topic 1: Sample preparation and anisotropy characterisation

**What the paper does.** Sputter deposition with a rotatable stage; OID Pt template, normal-incidence Fe, rotated OID Fe top layer (Fig. 3, p. 4–5; Methods p. 11). Anisotropy is characterised on 5 nm reference Fe films by longitudinal MOKE (Figs. 1, 2, S2), with Ku from Eq. (1) using Ms = 1.7 × 10^6 A/m, and by AFM of Pt and 8 nm OID Fe films (Fig. S1).

**What standard practice requires.** The anisotropy of the layers that carry the effect is measured on those layers, Ms is taken from the same film, and the morphology is imaged where a mechanism is claimed [C-008 metadata only; unverified judgement for the transfer from thin to thick films].

**Assessment.** Gap, with sound parts. The reference-film MOKE and AFM show convincingly that OID produces and tunes an in-plane axis in thin Fe (A-01–A-03, A-06). The anisotropies of the 92 nm bottom and 8 nm top layers of the actual stack are not measured, the top Ku has no data, the Ms used (1.7 × 10^6 A/m) differs from the 1.3 μB/Fe of the same films by a factor of ≈ 0.6, and sputtering parameters are not given.

**Claims affected.** A-04, A-05, A-07, D-04, D-05.

**What would close it.** MOKE or vector magnetometry of the finished stack along both axes with Ms from the same SQUID data, AFM of the top surface, and the sputtering conditions.

## Topic 2: Polarized neutron reflectometry as used

**What the paper does.** D17 (ILL), ToF, four channels measured, GenX fits; 10 uniformly magnetised sublayers for the high-field state; for the remanent state a uniform-pitch spiral with constant |m| (p. 6, p. 11), fitting only R+−, R++ and R−− (Methods) while the text says four channels.

**What standard practice requires.** Fit all channels with a stated model, χ², resolution and parameter uncertainties, and test alternative magnetisation models, including a reduced or laterally averaged moment [C-006, C-009 metadata only].

**Assessment.** Gap. The data in all four channels are shown and the finite spin-flip signal is clear. The fit gives no uncertainties or goodness of fit, constrains the twist to be uniform, and is not compared with alternatives. The remanent SLD is ≈ 0.6 of the high-field value (Fig. 4d against 4i) and the SQUID remanence of the same sample is ≈ 0.6 of its 110 mT value (Fig. S3a); this shows a moment reduction that the model neither explains nor tests. The quoted 68° is within ≈ 1σ of my reading ≈ 62 ± 6° (Fig. 4i).

**Claims affected.** B-04, B-05, B-06, D-01, D-03.

**What would close it.** All channels fitted with a free-angle and a domain-average model, parameter uncertainties and χ², and a lateral probe (off-specular PNR or Kerr microscopy).

## Topic 3: Nuclear forward scattering as used

**What the paper does.** P01, PETRA III; ⁵⁷Fe 10 nm probe layer in a diagonal wedge; NEXUS fits with nine natFe layers in a common spiral model fixed from the centre-Pt extremes, starting from PNR; out-of-plane angle fixed at 1.8°; 7 (or 5) positions per region at 2–3 Hz delayed counts (Methods p. 12, Table 1).

**What standard practice requires.** A probe-layer experiment states the enrichment, beam size and depth calibration, fits all angles that matter or shows insensitivity to fixed ones, and gives uncertainties that include model choices [C-004 record only].

**Assessment.** Sound in design (isotope-selective, depth-resolved, three bottom-anisotropy conditions in one deposition run, which removes run-to-run variation between the regions); gap in the analysis. The 15% natFe contribution agrees with the stack (C-01 check). Fits are shown with the data (Fig. 6) and Table 1 lists every angle with its fit error. The background spiral and the fixed θ are not varied, the XRR calibration is not shown, the thin-Pt region has a different step size (3.4 mm, five points) from Methods (2.5 mm), and only one wedge was made.

**Claims affected.** C-02, C-04, C-05, C-06, C-07, D-03, D-09, D-10.

**What would close it.** Fits with free θ and alternative background spirals, XRR and beam data, and a repeat wedge.

## Topic 4: Consistency between PNR and NFS samples

**What the paper does.** The PNR sample (Cr cap; axes 100° apart; saturation at 35° from the TEA; SQUID 1.55 μB at 1 T, loop open to ≈ 55 mT) and the NFS wedge (Pt cap; axes 90° apart; saturation at 5° from the TEA; SQUID 2.2 μB, square loop) are "related but not magnetically identical specimens" (p. 10).

**What standard practice requires.** Cross-checking two techniques on the same specimen or on specimens shown to be equivalent.

**Assessment.** Gap, acknowledged in the text. The SQUID data themselves (Fig. S3) show different saturation moments (1.55 against 2.2 μB) and loop shapes, so the two specimens differ materially; the totals (55–68° against 41–58°) cannot be compared quantitatively. The claim of "consistent evidence" holds at the qualitative level only (D-06).

**Claims affected.** D-03, D-06, D-07.

**What would close it.** PNR and NFS on one wedge sample, or equivalence shown by the same SQUID, MOKE and AFM data.

## Topic 5: Controls and alternatives

**What the paper does.** No control stack. Reference single-boundary films (Figs. 1, 2) are used for anisotropy, not for the spiral.

**What standard practice requires.** A stack in which the effect should be absent (parallel axes, or one boundary only), and tests of lateral domain structure and out-of-plane components [C-CONTROLS card, logic].

**Assessment.** Gap that matters. The wedge series is a variation in one parameter, not a null.

**Claims affected.** D-01, D-02, D-05, E-01.

**What would close it.** The control stacks and domain probe named in D-01.

## Topic 6: Uncertainty, replication and statistics

**What the paper does.** Fit errors in Table 1 (0.7–2.4°); none in PNR; no replicate samples; one wedge, one PNR sample.

**What standard practice requires.** Uncertainties with their components, propagated into derived angles; independent samples for tuning claims [JCGM 100:2008, cited in the cards, not opened].

**Assessment.** Gap. The totals recompute from Table 1 (C-05), but the 7° centre-versus-thin ordering is 2σ fit-only on one sample; the PNR sample differs from the nominally equal centre region by ≈ 10°.

**Claims affected.** C-05, D-02, D-04, D-07, D-09.

**What would close it.** Replicate wedges and an error budget that includes the fixed parameters.

## Topic 7: Micromagnetic simulation

**What the paper does.** MicroMagnum, 1 nm cells, Fe with surface layers of 3.5 nm (Table 2), energies for 50° and 160°/20° states (SI p. 18).

**What standard practice requires.** Measured inputs, a defined reference state, and comparison with the measured profiles [C-007 metadata only].

**Assessment.** Gap. The inputs differ from the measured anisotropies (A-05) and, for the 160° case, are 8–76 times larger (E-03); no profile is compared. The order of magnitude of E = 1.3 kJ/m³ is right (E-02 check).

**Claims affected.** D-08, E-02, E-03, E-04.

**What would close it.** A simulation with measured inputs reproducing Fig. 7.

## Topic 8: Availability of data and code

**What the paper does.** No data or code statement; ref. 36 is a DOI for the ILL proposal data (titled FeCo; I could not resolve it by the Crossref lookup); ANSTO PNR time is acknowledged without data.

**What standard practice requires.** A repository for raw data and fit files, or a stated reason [C-AVAILABILITY card; Wilkinson et al. 2016 and Munafò et al. 2017 not opened in this run].

**Assessment.** Gap. Table 1 and Fig. 6 give the NFS fits; raw PNR and NFS data and the GenX and NEXUS models are not supplied.

**Claims affected.** B-05, C-05, D-03 (checkability).

**What would close it.** Deposit raw data, fit models and the analysis scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Raw PNR and NFS data available | departs | Topic 8 |
| P-2 | Analysis repeatable | departs | B-04; Topics 2, 3 |
| P-3 | Uncertainty on headline quantities | departs | B-05; C-05; Topic 6 |
| P-4 | Uncertainty propagated | departs | A-05; C-05; Topic 6 |
| P-5 | Calibration described | departs | C-07; Topic 3 |
| P-6 | Control where the twist is absent | departs | D-01; Topic 5 |
| P-7 | Alternatives tested by measurement | departs | B-05; D-01; Topic 5 |
| P-8 | Processing steps and raw data | complies in part (Fig. 6 shows data and fits) | B-01; B-05 |
| P-9 | Robustness to model choices | departs | C-05; C-06; Topics 2, 3 |
| P-10 | Evidence in proportion to claims | departs | D-02; D-04; D-05 |
| P-11 | More than one independent method | complies in part (PNR and NFS, on different samples) | D-01; D-06 |
| P-12 | Conclusions traced to results | departs | D-02; D-04; E-04 |
| P-13 | Values beyond established limits | complies in part (1.3 μB/Fe low and 100× Ku inputs are noted here, not by the paper) | A-05; B-02; E-03 |
| P-14 | Same samples and numbers throughout | departs | B-04; Q-4, Q-5 in `00_extraction.md`; Topic 4 |
| P-15 | Numbers recomputable | complies | C-05; E-02 |
| P-16 | Figures show what the text says | departs in part | C-04; D-12 |
| P-17 | Separate measurements show separate data | complies | C-04 (spectra differ between panels) |
| P-18 | Number of independent samples | departs | C-05; D-07; Topic 6 |
| P-19 | Effect sizes with uncertainties | departs | C-05; D-09 |
| P-20 | Analysis choices disclosed | departs | C-06; Topic 3 |
| P-21 | Scatter fits the measurement | not enough detail to tell | C-04 |
| P-22 | PNR model, channels, χ², alternatives | departs | B-04; B-05 |
| P-23 | Remanent moment magnitude | departs | B-05 |
| P-24 | NFS fit parameters and systematics | departs in part | C-02; C-04; D-03 |
| P-25 | NFS depth calibration and resolution | departs | C-07 |
| P-26 | Ku on the actual layers, Ms from the same film | departs | A-05; A-07 |
| P-27 | Micromagnetic inputs measured and compared | departs | D-08; E-02; E-03 |

## Effect on verdicts

No verdict changed.
