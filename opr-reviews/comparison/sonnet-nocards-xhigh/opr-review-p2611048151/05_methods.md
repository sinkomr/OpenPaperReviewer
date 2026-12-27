# Phase 5: Methods deep-dive

The paper has one experimental technique (Josephson STM with a Pb tip on a cleaved cuprate, using conductance maps and spectra) and one calculation. The topics below treat them as a whole. The paper has six pages, no supplementary material and no methods section beyond one paragraph, so most gaps are gaps of disclosure.

## Topic 1: Identification of the zero-bias peak as a Josephson response, and the junction regime

**What the paper does.** Fig. 1(c,d) shows the zero-bias peak at one position for set-point currents of 10 to 150 nA at 30 mV (R_J from 3.00 to 0.20 MΩ) and a fit of g0 against 1/R_J² through the origin. The text invokes the Ivanchenko-Zil'berman model [31, 43] and states that E_J can be smaller than k_BT. No current-voltage curve, temperature dependence, tip-gap dependence or microwave test is shown, and the regime is not quantified.

**What standard practice requires.** The first STM measurement of this kind identified the peak from the current-voltage line shape, the dependence on junction resistance and the response to 15 GHz microwaves, and extracted the environment impedance and noise temperature from fits [C-002]. The authors' own related paper adds an I-V double-kink as a Josephson signature [C-004]. A regime estimate from E_J = (πħΔ/4e²R_N) tanh(Δ/2k_BT) is standard [C-002].

**Assessment.** Sound for what is claimed, with gaps. The scaling is clean: my reading of Fig. 1(d) gives g0 ∝ (1/R_J)^2.06 over a factor 225, and the Ambegaokar-Baratoff estimate for the tip gap gives E_J/k_BT = 0.16 at 0.2 MΩ and 0.01 at 3 MΩ, so the phase-diffusive regime is correct for all set-points. The scaling alone does not separate coherent pair transfer from other second-order processes, and it was done at a single, unspecified position.

**Claims affected.** B-01 to B-06 (all Supported; B-06 limited to the strong O-type site).

**What would close it.** An I-V curve at the same position showing the line shape of [C-002], or a temperature or field dependence; the scaling at a Cu and at a diagonal site; a stated E_J/k_BT.

## Topic 2: Construction of the conductance maps (mode, set-point, modulation, registry)

**What the paper does.** "The junction was stabilized at the specified set point before disabling the feedback, and the zero-bias differential conductance, g0(r), was recorded" (p. 2). Set-point 30 mV and 85 nA for Figs. 2 and 3. Cu and O positions "assigned" and overlaid (Fig. 2a,b). The lock-in modulation is stated only for Fig. 1(c,d) (200 µV). Pixel size, number of pixels, smoothing and the rule for the registry are not given.

**What standard practice requires.** Set-point effects must be handled in conductance maps: [45] discusses the dependence of conductance maps on set-point and the difference between constant-height and constant-current data [C-006]. A map of this kind subtracts a background and states the lattice registry: [46] subtracts the average conductance at ±140 µV and states that the visible Bi atoms lie directly above the Cu atoms [C-003].

**Assessment.** Gap. If the feedback stayed off for the whole map, g0 carries the square of the local junction conductance. The topography puts the Bi atoms (above Cu) closest to the tip, which would raise g0 above Cu, the opposite of the observed pattern; so this gap, if anything, understates the contrast. If feedback was restored at each pixel, the effect does not arise. The topography of Fig. 2(a) places its maxima at the Cu overlay positions, matching the convention in [C-003]; the paper gives no rule or uncertainty.

**Claims affected.** C-01 to C-08; the headline C-01 is judged Supported with Medium confidence for this reason.

**What would close it.** State the mode, the modulation, the pixel size and any smoothing for Figs. 2 and 3; state the registry rule; show the map normalized by the junction conductance or recorded at constant junction resistance.

## Topic 3: Controls and alternative explanations

**What the paper does.** No control is shown: no spectra or map on an s-wave surface with the same tip, no repeat with another tip, no test of the residual conductance at Cu and diagonal sites. The residual is "attributed to quasiparticle background" (p. 4). The Pb films used to make the tips are mentioned only as the place where the tip gap was verified.

**What standard practice requires.** The authors' related paper runs the identical measurement on the s-wave superconductor NbSe2 and states that it "rules out a generic modulation imposed by the superconducting tip, atomic corrugation or the vacuum tunnelling geometry" [C-004]. [46] shows uniform or nearly uniform maps on Pb/Si(111) and bulk Fe(Te,Se) [C-003]. [34] reports that multiple tips were made and used [C-010].

**Assessment.** Gap in this paper, mitigated outside it. The generic-artefact question has an answer in [32] and [46], but the paper does not cite it for that purpose, and the tip here (Pb on PtIr) differs from [32]'s Nb tip. The residual-conductance question has no answer anywhere: a clean BCS tip would give at most 0.9 nS at 85 nA (my estimate), against 1 to 4.7 nS observed, so the floor needs another source (tip subgap states, a non-symmetric tip, a small s-wave component), each of which could be told apart by the set-point dependence.

**Claims affected.** C-05 (Unsupported), D-07 and D-08 (Partially Supported), B-06.

**What would close it.** The same tip on an s-wave surface (for instance the Pb films) with the same maps; g0 against set-point current at a Cu and a diagonal site.

## Topic 4: Calibration, units and consistency between figures

**What the paper does.** Axis scales are given on all figures, with the following inconsistencies. (1) The y axis of Fig. 1(d) is labelled µS, with values up to about 38; it must be nS: in µS the value would be about 7.6 times the junction conductance 1/R_J at 0.2 MΩ (5 µS), the inset of Fig. 1(c) and the maps are in nS, and the line at 85 nA (1/R_J² = 8.03 µS²) reads 12.5 nS, equal to the Fig. 2(b) colour-bar maximum of 12.51 nS. (2) The Cu-Cu spacing is 3.83 Å in the Fig. 4 caption, while the distance axis of Fig. 2(c) gives about 3.6 Å and the 2 Å scale bar of Fig. 2(a,b) gives about 3.3 Å (my readings, ±0.2 Å). Differences of 7 to 15 percent point to an uncalibrated or inconsistent lateral scale. (3) Fig. 3(c-e) and Fig. 2(c) show the same values along path A; whether they are two measurements or one spectral grid is not stated.

**What standard practice requires.** Calibrated axes with stated units, a lateral calibration against the known lattice, and a statement of which panels are independent data.

**Assessment.** Gap, with minor effect. The unit error does not change any conclusion; the lattice scale does not either, since only the order of sites matters. Both indicate that the figures were not checked against each other. The coincidence of Fig. 3(c-e) with Fig. 2(c) weakens "Together, Figs. 2 and 3 establish" if the two are the same dataset.

**Claims affected.** B-02, C-07; none changes verdict.

**What would close it.** Correct the unit, give the lateral calibration, state the data source of each panel.

## Topic 5: Processing, background and selection of examples

**What the paper does.** Successive spectra in Fig. 3(c,e,f) are offset for clarity. The maps and profiles appear to be direct readings (no smoothing is mentioned, and the paper does not say that none was applied). The Josephson response is taken as the raw zero-bias conductance, with no background subtracted. Sites in Fig. 3(a,b) are "selected", and paths A to D are chosen by the authors.

**What standard practice requires.** A stated background treatment (as in [C-003]) and either all sites of a type or a stated rule for the chosen ones.

**Assessment.** Gap. Taking g0 raw is reasonable here (the thermal quasiparticle contribution of a clean tip is small), and the paper is open about the offsets. The reading of "the Josephson response" at Cu sites and on the diagonals then includes whatever background exists, which is why C-05 matters. The selection of two strong and two weak O spectra (Fig. 3a) is not explained (C-06). My sampling of the map at the overlay sites (Cu 16, Ox 12, Oy 12, plaquette centres 9) gives a fuller picture than the chosen paths: Ox 8.0, Oy 4.3, Cu 2.5, plaquette 3.1 nS.

**Claims affected.** C-01, C-04, C-05, C-06.

**What would close it.** Mean spectra by site type with their spread; the map with and without a background term.

## Topic 6: Statistics, replication and uncertainty

**What the paper does.** No uncertainty is attached to any quantity (g0, the gap, the fit in Fig. 1d, the peak positions). No number of crystals, cleaves, tips, areas or maps is given. One field of about 1.2 nm is shown for the maps. No significance claims are made.

**What standard practice requires.** The number of independent units behind each result, an uncertainty on the main quantities, and a replication statement. [34] describes the use of several tips [C-010]; [32] notes that the relative intensities between maxima vary between measurements and calls this tip-dependence or symmetry breaking [C-004]; [46] gives the measurement conditions with a modulation of 50 µV and a base temperature of 50 mK [C-003].

**Assessment.** Gap, affecting the generality of the results and not their accuracy as an observation. The site-to-site spread in the single map (Ox 4.8 to 11.8 nS, a standard deviation of 30 percent) shows what the missing uncertainties would be.

**Claims affected.** C-03, C-08 (Partially Supported).

**What would close it.** Repeat maps with a second tip and another area, and a table of g0 by site type with spread.

## Topic 7: The calculation (reproducibility and comparison with data)

**What the paper does.** A bilayer tight-binding model "with parameters reported for Bi2212 [44]", the gap Δ(k) = Δ0[cos kx a - cos ky a]/2 with Δ0 = 19 meV, a tip gap of 1.4 meV, T = 1.6 K, the Cu dx2-y2 Wannier functions of [45], a tip 5 Å above the BiO surface, and Eq. (1). Fig. 4 shows the zero-energy LDOS and |Ic|, each normalized to its maximum.

**What standard practice requires.** [38] states doping, the interaction and gap, the tip gap, the tip height and the energy scales [C-001]. [44] gives parameters for several dopings [C-008]; [45] is a single-plane framework [C-006]. A comparison with data is made on the measured quantity (here g0 ∝ Ic²) and on the same scale.

**Assessment.** Gap in disclosure and in comparison. The method follows [38] correctly, and the symmetry argument (D-05) is sound. The doping and parameter set, the momentum mesh, the Wannier details and the treatment of the second layer are not given, so Fig. 4 cannot be reproduced. |Ic| is shown where g0 ∝ Ic² is measured. The model treats both O sites alike, while the data do not. The abstract's "realistic" and "bilayer" describe ingredients that [38] says are not what decides the pattern.

**Claims affected.** D-02, D-07 (Partially Supported, Major), D-08.

**What would close it.** Give the parameters and doping; overlay |Ic|² on the measured profiles; compute a same-sign pairing and a single-layer case for contrast.

## Topic 8: Availability of data, code and supplementary material

**What the paper does.** No statement on data or code. There is no supplementary material, and the paper refers to none.

**What standard practice requires.** A statement of where the data and calculation code can be obtained, or why not. The related papers [32] and [46] both carry methods and supplementary sections [C-004, C-003].

**Assessment.** Gap. The paper is short, but an availability statement costs nothing, and the calculation in particular cannot be repeated from the text.

**Claims affected.** none (it limits the verification of D-07).

**What would close it.** A data and code statement and the missing methods in a supplement.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability stated | departs | Topic 8 |
| P-2 | Analysis repeatable from description | departs | Topics 2, 7; D-02, D-07 |
| P-3 | Uncertainty on each quantity | departs | Topic 6; B-02 |
| P-4 | Uncertainty carried to derived values | departs | Topic 6; B-02, C-01 |
| P-5 | Calibration described | departs | Topics 2, 4 |
| P-6 | Control where pattern should vanish | departs | Topic 3; D-08 |
| P-7 | Alternatives tested, not argued | departs | Topic 3; B-06, C-05, D-08 |
| P-8 | Raw-to-plot steps described | departs | Topics 2, 5 |
| P-9 | Raw data shown beside processed | departs in part | Topic 5; C-01, C-06 |
| P-10 | Robustness to processing choices | not enough detail to tell | Topic 5; C-01 |
| P-11 | More than one kind of evidence | departs in part | B-06, C-01 |
| P-12 | Conclusions match the results | departs in part | D-08; E-09, E-11 |
| P-13 | Values within established limits | complies | Topic 4; B-03 |
| P-14 | Same value and units throughout | departs | Topic 4; B-02 |
| P-15 | Numbers can be recomputed | complies | 07_verification.md; A-05, D-06 |
| P-16 | Figures show what text says | departs in part | Topic 4; B-02, C-06 |
| P-17 | Separate panels show different data | not enough detail to tell | Topic 4; C-07 |
| P-18 | Number of independent units | departs | Topic 6; A-01, A-03 |
| P-19 | Selection choices disclosed | departs | Topic 5; C-06 |
| P-20 | Scatter as expected; calculated curves marked | complies | B-02; D-07 |
| P-21 | Josephson origin beyond scaling | departs | Topic 1; B-03, B-06 |
| P-22 | Junction regime estimated | departs (my estimate supports) | Topic 1; B-03, B-04 |
| P-23 | Set-point and background handled | departs | Topics 2, 5; C-01, C-05 |
| P-24 | Tip quality and reproducibility | departs | Topics 3, 6; C-03, C-08 |
| P-25 | Topography-to-lattice registry stated | departs | Topic 2; C-01 |
| P-26 | Calculation reproducible; contrast pairing | departs | Topic 7; D-02, D-07 |
| P-27 | Sample characterization | departs | A-01, A-02, A-06 |

Items marked "departs" are gaps of disclosure or control. The review treated each as a note unless the claim itself needed the missing item; the claims that did are D-07, D-08 (Major) and C-03, C-05, C-06, C-08 (Minor).

## Effect on verdicts

No verdict changed. Topic 2 was weighed against the headline C-01 and left it Supported, because the unspecified mapping mode would reduce, not create, the observed contrast; the gaps in Topics 3 and 7 are already reflected in D-07 and D-08.
