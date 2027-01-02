# Phase 3: Group B, Atomic-resolution composition of the ingot

### B-01: Mn-Sb site mixing

**Claim (verbatim).** "In contrast, in the Mn and Sb planes, and even within the vdW gap, we observe a signal originating from both elements, thereby directly confirming Mn-Sb site mixing" (Sec. 3.1, p.5; Fig. 3b)

**Internal evidence.** Mn peaks at Sb-plane positions stand about 1.5-3.5 at% above the 16-17 at% baseline in Fig. 3b, and one Sb plane shows a clear Mn peak in Fig. S5.1.

**Literature.** Strong Mn-Sb mixing is reported independently [C-001].

**Alternatives.** Delocalised signal from the neighbouring Mn plane could feed the Sb planes, but it would not produce distinct peaks there.

**Standard practice.** P-2.

**Strongest reading.** As written for Mn on Sb planes; the gap statement is judged in B-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b; paper: Fig. S5.1; C-001
- **Summary:** Mn peaks above background at Sb planes in two regions, in line with published mixing levels.

### B-02: Interstitials in the vdW gap

**Claim (verbatim).** "even within the vdW gap, we observe a signal originating from both elements, thereby directly confirming Mn-Sb site mixing and Mn/Sb-interstitials by atomic resolution EDS-STEM." (Sec. 3.1, p.5; Fig. 3b)

**Internal evidence.** In Fig. 3b the shaded gap position reads about Mn 17, Sb 32 and Te 51 at%. Te there is close to its value on Te planes (52.5 at%), and no one claims Te occupies the gap. Mn and Sb show small local maxima at each gap (Mn about 1 at% above its flanks) where Te dips by about 1.5 at%; since the three sum to 100, these need not mean added atoms.

**Literature.** Interstitials in Mn-rich members are the subject of [C-008], not read.

**Alternatives.** Authors' best reply: the small Mn maximum repeats at every gap. Probe tails, beam spreading, channelling delocalisation, drift and the at% normalisation can also repeat at every gap; none is excluded.

**Standard practice.** P-2, P-5: raw counts, background, simulation.

**Strongest reading.** EDS does not exclude interstitials; it does not show them.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Would settle it:** Absolute X-ray counts (not at%) across the gap compared with a multislice simulation of an interstitial-free cell.
- **Summary:** At the gap Te also reads about 51 at%, and the small Mn maximum there mirrors a Te dip; without counts or simulation this does not show atoms in the gap.

### B-03: No intermixing on Te planes

**Claim (verbatim).** "No intermixing is detected on the Te planes." (Sec. 3.1, p.5; Fig. 3b)

**Internal evidence.** At Te peaks: Te 52.5, Sb about 31, Mn about 16.5 at%. There is no excess peak, but by the criterion applied to the gap (signal from both elements) these planes would also qualify.

**Literature.** Liu et al. find little mixing on Te sites [C-001].

**Alternatives.** The floor is delocalised signal.

**Standard practice.** P-2.

**Strongest reading.** No intermixing above an unstated sensitivity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** A stated upper limit from simulation or a reference crystal.
- **Summary:** No excess Mn or Sb peak on Te planes, but they read about 16-17 at% Mn and 31 at% Sb and no detection limit is given.

### B-04: Signal asymmetry between Sb planes

**Claim (verbatim).** "Figure 3b shows the Mn signal is higher at the ”top” of the SL, while the Sb signal follows the opposite trend." (Sec. 3.1, p.5; Fig. 3b)

**Internal evidence.** In Fig. 3b the two Sb planes read about 39.5 and 37 at% Sb, and about 18 and 20 at% Mn, with the same ordering in successive layers. Fig. S5.1 shows it in another region; the summed spectra of Fig. S5.2.2 differ visibly in Mn-Kα and Sb-Lα. With peak heights of order 1000 counts over many channels, that difference is well above counting noise (estimate; integrated counts are not given). Table S5.2.2's quoted errors (Mn 17.83±1.29 vs 16.08±1.18; Sb 28.32±2.79 vs 30.89±2.96) would make it about 1σ and 0.6σ, but they look like quantification errors common to both areas.

**Literature.** No independent report was found or sought beyond the cited work.

**Alternatives.** Whether the difference is from occupancy is judged in B-05.

**Standard practice.** P-6: one lamella.

**Strongest reading.** As written: the recorded signals differ.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; paper: Fig. S5.1; paper: Fig. S5.2.2
- **Summary:** The EDS signals of the two Sb planes differ in the same sense over about six septuple layers and in a second region.

### B-05: Uneven anti-site occupancy

**Claim (verbatim).** "This study reveals, unlike previously believed, that these anti-sites can be unevenly distributed within the crystal." (Abstract, p.1)

**Internal evidence.** B-04 gives a consistent signal difference. No tilt, thickness or scan-direction control is described. Occupancies are not derived (S5.2 says the area values are not direct measurements). Structural positions show no asymmetry (B-10).

**Calculation.** If HAADF column signal scales as Z^1.7, moving a fraction Δx of Sb sites to Mn lowers it by about Δx(1 − (25/51)^1.7) = 0.70 Δx, so Δx = 0.1 would give a 7 % difference between the two Sb planes (ignores background and Debye-Waller factors). The data exist, but Fig. S2.1 plots planes with arbitrary vertical offsets.

**Literature.** Liu et al. find a random distribution in flux-grown crystals [C-001]. Residual tilts below 1° are hard to see and can make column-pair contrast asymmetric in HAADF [C-005, a different material and signal].

**Alternatives.** (1) Mistilt: same sense in every layer, as observed, and not tested. (2) Scan or drift direction: S5.1 is drawn with planes vertical, but the paper does not say the scan was rotated relative to the crystal. (3) Real polar occupancy. The authors can reply that the Te planes show no asymmetry (Fig. 3 caption), which an artefact might also produce. This favours them, but the Te peaks are compared only in at%, with no uncertainty, and it is not a tilt or rotation control.

**Standard practice.** P-4, P-6, P-9.

**Strongest reading.** In one grain, the EDS signals of the two Sb planes differ consistently, compatible with unequal Mn occupancy.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; paper: Fig. S2.1; paper: Table S5.2.2; C-005
- **Would settle it:** Map the same lamella after rotating it 180° about the beam, and after a deliberate tilt series; the asymmetry must turn with the crystal and survive. Compare HAADF intensities of the two Sb planes.
- **Summary:** The EDS asymmetry is reproducible in one lamella, but tilt and channelling are not excluded, no occupancy is quantified and the HAADF cross-check is not reported.

### B-06: Extent of the asymmetry

**Claim (verbatim).** "This asymmetry occurs in all SL and is seen across much of the grain" (Sec. 3.1, p.5; Fig. S5.1)

**Internal evidence.** Two scans (5581 and 1092 frames); positions and separation not stated. The grain is tens of µm; the lamella about 15 µm.

**Literature.** Not needed.

**Alternatives.** Local or preparation-related effect.

**Standard practice.** P-6.

**Strongest reading.** Present in all layers of two mapped regions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S5.1
- **Would settle it:** Maps at several separated positions and from a second grain.
- **Summary:** Two regions of one lamella are shown; 'much of the grain' is not demonstrated.

### B-07: In-plane homogeneity

**Claim (verbatim).** "our specimen has fully homogenized atomic planes, thus showing no compositional nor contrast variation perpendicular to the [0001] direction" (Sec. 3.1, p.5; Fig. S2.1)

**Internal evidence.** S2.1 covers contrast, not composition, and one projection direction.

**Literature.** Not needed.

**Alternatives.** Projection averaging hides short-range variation.

**Standard practice.** P-2.

**Strongest reading.** No in-plane contrast modulation visible over about 19 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S2.1
- **Would settle it:** In-plane EDS profiles with counting uncertainty.
- **Summary:** Only HAADF contrast is analysed in-plane; no in-plane composition profile is shown.

### B-08: Equilibrium origin

**Claim (verbatim).** "MST can actually develop an inversion-symmetrybreaking anti-site distribution at thermodynamic equilibrium." (Sec. 3.1, p.5; Conclusion, p.7)

**Headline.** Not marked headline: the abstract states the asymmetry (B-05), and this adds its thermodynamic origin, found in the text and conclusion.

**Internal evidence.** The only support is the anneal length. The ampoule was then cooled at up to 2 °C/min, so ordering on cooling is possible.

**Literature.** None cited for equilibrium.

**Alternatives.** Growth-history or cooling ordering; artefact (B-05). A centrosymmetric parent phase that orders into a polar one would normally form both polarities; a single sense over whole regions then needs a large domain, which is not discussed.

**Standard practice.** P-4.

**Strongest reading.** The asymmetry signal is present after a long anneal.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-05
- **Basis:** paper: Sec. 3.1; paper: Experimental Section
- **Would settle it:** Samples quenched from 600 °C after different anneal times, each mapped, plus a total-energy calculation of the polar against the random cell.
- **Summary:** A long anneal with one sample does not show equilibrium: the asymmetry could form during cooling, and no anneal-time or quench series exists.

### B-09: Why neutrons missed it

**Claim (verbatim).** "The asymmetry is only observed within single septuple layers (<1nm), therefore explaining its absence in neutron scattering experiments." (Introduction, p.3)

**Internal evidence.** The paper also says the asymmetry is consistent in all septuple layers (B-06).

**Literature.** Liu et al. note the high Mn/Sb neutron contrast and refine the average structure in R-3m; their 1 nm limit concerns diffuse scattering [C-001]. Their crystals were grown differently.

**Alternatives.** Their samples may not have the asymmetry, or domains of both polarity average it out.

**Standard practice.** P-4.

**Strongest reading.** Published diffuse-scattering data do not test this sample.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1; C-001
- **Would settle it:** Refine single-crystal or powder neutron data of this sample in R3m with independent Mn fractions on the two Sb sites.
- **Summary:** An asymmetry of the same sense in every layer is long-range order that would enter Bragg intensities; a sub-nanometre length scale does not explain its absence.

### B-10: No structural asymmetry

**Check.** Reported as a non-detection, which the Atomap profile is consistent with. Evidence: Fig. S2.2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S2.2
- **Summary:** Reported as a non-detection, which the Atomap profile is consistent with.

## Group B summary

- Verdicts: 3 Supported, 4 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-05, B-08
- Registry changes made in this phase: none
