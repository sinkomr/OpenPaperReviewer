# Phase 3, Group B: Raman phonon anomalies in CrPS4 and their interpretation

Values "read" or "digitised" are from the panels listed in `00_extraction.md`, with the uncertainties given there. The conversion used throughout is k/hc = 0.695 cm⁻¹ K⁻¹.

### B-01: Nineteen Raman-active modes

**Check.** Table S1 lists 19 modes (B1–B8, A1–A11), consistent with the count. A 12-atom primitive cell gives 36 modes, 33 optical, as the text says. The cited study is a room- and variable-temperature Raman study of CrPS4 with first-principles phonons [C-012]; its mode list was not compared line by line (abstract only).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Table S1 lists the 19 modes and the mode count follows from the 12-atom primitive cell; the comparison source was read as an abstract only.

### B-02: No extra peak, hence no structural transition

**Check.** The stacked spectra of Fig. S4 show the same set of peaks from 300 K to 4 K. The absence of new modes shows no symmetry lowering detectable by Raman at this signal level, which is all the sentence claims ("suggesting"). The diffraction study the paper cites indexes all reflections in C2 from 20 K to 300 K [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The spectra show no new modes between 4 and 300 K, and cited diffraction work keeps space group C2 over the same range.

### B-03: Deviation from the anharmonic curve below about 130 K, and a change at TN

**Claim (verbatim).** "The fit matches well up to 130 K, while a significant deviation from the anharmonic behaviour is observed below ~130 K, along with a sudden change at TN (40 K)." (Sec. 3B, p. 5)

**Internal evidence.** For B1 the frequency rises on cooling to 85.98 cm⁻¹ at 100 K and then falls to 85.59 cm⁻¹ at 4 K; for B3 it peaks at 156.67 cm⁻¹ (100 K) and falls to 156.02 cm⁻¹ (4 K); B2 behaves likewise (Fig. S5). Error bars are about ±0.02 cm⁻¹. A frequency that falls on cooling cannot come from Eq. 1 for any parameters, because that expression is monotonic, so these anomalies do not depend on the baseline. B4, A4, B5 and A10 flatten below about 100 K; A3 changes slope near 100–140 K; A8 and A9 harden by about 0.6 cm⁻¹ below 40 K. Modes a few tens of cm⁻¹ apart behave differently in the same spectra (A2 at 171 cm⁻¹ follows its curve while B3 at 155 cm⁻¹ softens by 0.6 cm⁻¹), which excludes a drift of the frequency scale as the cause (P-25). The feature at TN appears at the nominal 38–40 K, the TN of the magnetometry, so laser heating at the spot is at most a few kelvin. Points are 20 K apart above 100 K, so the onset is located only to within 100–140 K (P-3).

**Literature.** Anomalous temperature shifts of selected CrPS4 Raman modes are reported independently [C-002].

**Alternatives.** Scale drift and heating are excluded as above. Whether the red curves are the right baseline is taken up under B-04; it changes the size and onset of the deviations, not their existence.

**Standard practice.** A reference line with each spectrum and the fit parameters would normally be given (P-5, P-22); neither is, but the mode-to-mode contrast serves as an internal check.

**Strongest reading.** The claim as written, for a subset of modes, with an onset known to about ±20 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a–f); Fig. S5; C-002
- **Summary:** Several modes soften or flatten below about 100–120 K and others change at TN; the softening on cooling cannot be produced by any anharmonic baseline.

### B-04: The baseline is the three-phonon model of Eq. 1 and 2

**Claim (verbatim).** "We adopted the three-phonon decay model of Balkanski et al [45], for fitting the anharmonic behaviour." (Sec. 3B, p. 5)

**Internal evidence.** No fitted parameter or fit range is reported for any mode (P-2). The plotted curves can be tested against Eq. 1 and 2 directly. For B1 (85.9 cm⁻¹), ħω/2k = 85.9/(2 × 0.695) = 61.8 K. With n(T) = 1/(exp(61.8 K/T) − 1), n(129 K) = 1.63 and n(279 K) = 4.03, so Eq. 1 requires 40% of the 279 K shift to be present at 129 K. The red curve of Fig. 2(a) has 0.0045/0.262 = 1.7% (digitised). The curve is reproduced instead by ħω/2k ≈ 980 K, that is ω ≈ 1360 cm⁻¹, sixteen times the mode frequency and more than twice the highest phonon the paper observes (607.6 cm⁻¹). For B3 (155 cm⁻¹) the red curve corresponds to ħω/2k ≈ 570 K (ω ≈ 790 cm⁻¹). The green linewidth curve for the same B1 mode (Fig. 3a) rises by 0.317 cm⁻¹ at 125 K and 0.795 cm⁻¹ at 272 K, a ratio of 0.40, which is what ω ≈ 86 cm⁻¹ gives; but Γ(272 K)/Γ(0) = 1.367/0.572 = 2.4, where Eq. 2 gives 1 + 2n = 8.8, so a constant not present in Eq. 2 was added. Frequency and width of one mode were therefore fitted with different ω, and neither curve is the printed equation with the mode's own frequency (P-22). For A3, A8, A9 and A10 the curves are close to Eq. 1 with the mode frequency.

**Literature.** The cited source measures the temperature dependence of linewidth and frequency of the silicon optical phonon and treats it through anharmonic decay processes [C-007]; only its abstract was read, so the form of Eq. 1 is taken from the paper itself.

**Alternatives.** None needed: this is a check of the curves against the stated equations.

**Standard practice.** The Bose factor in a decay model contains the phonon's own frequency, shared by Eq. 1 and Eq. 2; fit parameters and range are reported (P-22). Here ω acted as a free shape parameter for the low-frequency modes.

**Strongest reading.** Smooth curves of the general form of Eq. 1–2 were fitted to the data above about 120 K and extrapolated; for the low-frequency modes they are empirical baselines, not the stated model. For B1, Eq. 1 with ω = 85.9 cm⁻¹ through the 120 K and 300 K points extrapolates to 86.06 cm⁻¹ at T → 0, which changes the 4 K deviation from −0.31 to −0.47 cm⁻¹.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(a, b); Fig. 3(a); Eq. 1, 2; Table S1
- **Would settle it:** A table of ω(0), A, Γ0, ω and fit range per mode, with ω fixed at the mode frequency, and the deviations recomputed.
- **Summary:** The B1 and B3 baselines require ω of about 1360 and 790 cm⁻¹ in Eq. 1, and the B1 width curve a different ω and an added constant; parameters are unreported.

### B-05: CrS6 modes deviate at T*, PS4 modes at TN

**Claim (verbatim).** "Raman modes related to CrS6 octahedra showed deviation from anharmonic behaviour at T*, whereas modes related to PS4 tetrahedra (A8, A9) showed deviation at TN." (Sec. 3B, p. 5)

**Internal evidence.** For the six modes of Fig. 2 the statement holds: B1, B3, A3 and B4 leave their curves near 100–120 K; A8 and A9 follow theirs to 40 K. The other modes are in Fig. S5 and Table S1. There, three modes assigned to P–S motion leave their curves near 100 K: A4 ("In-plane P-S symmetric motion"), flat at 217.48 against a curve at 217.67 cm⁻¹; B5 (same assignment), 0.2–0.3 cm⁻¹ below its curve; and A10 ("P-S tetrahedra breathing"), flat at 544.25 against 544.42 cm⁻¹ and with no feature at TN. Conversely, modes assigned to Cr–S motion follow their curves through T* to within about 0.15 cm⁻¹: A2, A5 and B6 (Cr–S octahedra breathing), A7, B7. The pattern in Fig. 2 is that of the modes chosen for it (P-20).

**Literature.** The mode assignments are taken from ref. [28]. Its abstract reports that the "anomalous temperature-dependent behavior of the nominally non-magnetic P-S rocking mode reveals its coupling to Cr-S-Cr super-exchange pathways" [C-006]: in that study a P–S mode carries the anomaly.

**Alternatives.** Not applicable to an observation; the question is which modes were shown.

**Standard practice.** A statement about classes of modes is normally supported by all members of each class, or the selection rule is stated (P-20).

**Strongest reading.** Among the six modes selected for Fig. 2, the four Cr-related ones deviate near T* and the two P–S breathing modes only at TN.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2; Fig. S5 (A4, B5, A10, A2, A5, B6, A7, B7); Table S1; C-006
- **Would settle it:** One table listing, for all 19 modes, the assignment, the deviation at 40 K and the temperature at which it exceeds the scatter.
- **Summary:** True for the six modes shown in Fig. 2, but Fig. S5 shows three P–S modes deviating near 100 K and several Cr–S modes not deviating.

### B-06: Only CrS6 modes change at T*

**Claim (verbatim).** "Importantly, only phonon modes involving CrS6 octahedral vibration showed strong changes at T*, which directly indicates strong spin-lattice coupling." (Sec. 5, p. 14)

**Internal evidence.** Fig. S5 and Table S1 are inconsistent with "only". The P–S modes A4, B5 and A10 depart from their curves near 100 K by 0.17–0.3 cm⁻¹, the same size as the departures of B4 (0.2–0.3 cm⁻¹), B1 (0.3 cm⁻¹) and B2 (0.2 cm⁻¹) that the paper counts as changes at T*. Table 1 itself gives the P–S mode A4 a larger coupling value (0.11) than B1 (0.105), B2 (0.064) or B4 (0.06), from fits that reach zero near 100 K. And the Cr–S breathing modes A5 and B6, and A2, A7 and B7, show at most 0.15 cm⁻¹. In the statement's favour, the largest departures are in Cr-related modes: A3 (3.8 cm⁻¹), A6 (0.75 cm⁻¹) and B3 (0.6 cm⁻¹) in Fig. S6, with |λ| = 1.375, 0.49 and 0.25 in Table 1. The second largest, A11 (about 2.2 cm⁻¹, λ = 0.75), has no assignment in Table S1.

**Literature.** As under B-05 [C-006].

**Alternatives.** If "strong" is read as more than 0.5 cm⁻¹, the statement holds for three assigned modes. But A5 and B6, which Table S1 gives the same character as A6, show nothing, so the assignment does not predict the anomaly, and the selectivity argument rests on three modes.

**Standard practice.** As under B-05 (P-6, P-20). The P–S modes were offered as the internal control; three of the five P–S modes plotted do not behave as a control.

**Strongest reading.** The largest anomalies near T* are in the Cr-related modes A3, A6 and B3 and in the unassigned A11. Smaller ones, of the size shown for B1 and B4, occur in modes of both assignments, and five Cr–S modes show none.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S5 (A4, B5, A10 panels); Fig. S6; Table S1; Table 1
- **Would settle it:** The all-mode table described under B-05, with eigenvector weights on Cr, S and P from a lattice-dynamics calculation in place of verbal assignments.
- **Summary:** The largest departures near T* are in Cr-related modes A3, A6 and B3, but P–S modes A4, B5 and A10 depart as much as Cr-related B1, B2 and B4, and five Cr–S modes not at all.

### B-07: Linewidths of CrS6 modes deviate at T*

**Claim (verbatim).** "The linewidth of Raman modes related to CrS6 octahedral vibrations also showed deviations from anharmonic behaviour (Figure 3) at T*." (Sec. 3B, p. 6)

**Internal evidence.** In Fig. 3 the B1 and B3 widths lie 0.1–0.2 cm⁻¹ above the green curves between 40 and 100 K; B4 lies up to 0.3 cm⁻¹ below its curve under 120 K; the A3 width falls from 7–10 cm⁻¹ to about 1 cm⁻¹, mostly below 60 K. Three points limit this. First, the B1, B3 and B4 widths (0.56–1.2 cm⁻¹ below 120 K) are at or below the stated "~1 cm-1" resolution, so the plotted widths are either deconvolved by a procedure not described or dominated by the instrument; changes of 0.1–0.2 cm⁻¹ in that regime are not changes of phonon lifetime without the instrument function (P-13, P-25). Second, the baselines are not the stated equation (B-04); the B4 "deviation" is the green curve saturating at 0.97 cm⁻¹ while the data continue linearly to 0.66 cm⁻¹. Third, the A3 width departs from its curve below about 60 K, not at 120 K, and steps through repeated values (5.4, 2.6 cm⁻¹).

**Literature.** None needed.

**Alternatives.** Instrument-limited widths; baseline choice. Neither is excluded.

**Standard practice.** Widths near the resolution are reported after deconvolution with a measured instrument function (P-5).

**Strongest reading.** The A3 line narrows strongly on cooling; the sub-wavenumber departures in B1, B3 and B4 exist relative to the drawn curves but are within what resolution and baseline can account for.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a–d); Methods p. 3
- **Would settle it:** The instrument function (a plasma or neon line through the same optics) and deconvolved widths with the baseline of B-04 corrected.
- **Summary:** Width departures of 0.1–0.3 cm⁻¹ are shown against the drawn curves, but the widths are at or below the stated 1 cm⁻¹ resolution and the A3 change sets in near 60 K.

### B-08: An isostructural distortion of the CrS6 octahedra around T*

**Claim (verbatim).** "This suggests an isostructural distortion in CrS6 octahedra around T*." (Sec. 3B, p. 5; abstract: "concomitant with local lattice distortion")

**Internal evidence.** Three things are offered. (i) Mode selectivity: this fails as a general statement (B-05, B-06). (ii) Cr L-edge XAS at two temperatures: differences comparable to the ripple in the traces, with the low temperature not measured (D-09). (iii) The b-axis anomaly of ref. [29]. The paper reports no structural measurement against temperature of its own, although a synchrotron diffraction set-up is described in the Methods.

**Literature.** Ref. [29] reports that "the lattice parameter b shows an anomalous decrease with the rise of the temperature ... reaching a minimum at 140 K", from powder diffraction between 20 and 300 K [C-002]. That is an anomaly of the average lattice, established independently. The same source ascribes it "to an interplay of magnetostriction, lattice dynamics and/or crystal electric field effects"; it does not report a distortion of the octahedra or any local (as opposed to average) structure. Local-structure work finds anomalies of the Cr–Cr chain distances "at TN" [C-001], not at 120–140 K.

**Alternatives.** A change in the thermal expansion of b near 140 K, with no change of octahedral shape, would shift phonon frequencies through the ordinary volume (Grüneisen) term and produce the same Raman signatures. Nothing in the paper separates the two (P-23).

**Standard practice.** A local distortion is shown by a local structural probe against temperature: bond lengths and angles from single-crystal refinement, pair-distribution analysis or EXAFS (P-11).

**Strongest reading.** Phonon anomalies set in near the temperature (100–140 K) where an independently measured b-axis anomaly occurs. That a lattice anomaly accompanies them is established by the literature; that it is a local distortion of the CrS6 octahedra is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S5; Fig. S8; Sec. 5 p. 14; C-002; C-001
- **Would settle it:** Temperature-dependent single-crystal diffraction or X-ray pair-distribution analysis on these crystals between 40 and 200 K, giving Cr–S bond lengths and S–Cr–S angles.
- **Summary:** A lattice anomaly near 140 K is established by the cited diffraction work, but no measurement here or there shows a local distortion of the CrS6 octahedra.

### B-09: Spin–phonon coupling constants of Table 1

**Claim (verbatim).** "We calculated the spin-phonon coupling constant and listed it in Table 1 for each Raman mode; the fitting by equation 3 is shown in supplementary Figure S6." (Sec. 3B, p. 6)

**Internal evidence.** Table 1 gives twelve values with no units and no uncertainties (P-3). They can be recomputed from Fig. S6 as λ = −Δω(T → 0)/S² with S² = 2.25: B1 0.31/2.25 = 0.14 (table 0.105); B3 0.61/2.25 = 0.27 (0.25); A3 −3.8/2.25 = −1.7 (−1.375); A8 −0.65/2.25 = −0.29 (−0.26); A9 −0.67/2.25 = −0.30 (−0.32); A11 2.0/2.25 = 0.89 (0.75). Agreement is within about 30%, so the unit is cm⁻¹ and the table follows from the figure (P-15). Two things are not as stated. Eq. 3 uses φ(T) = (1 − T/TN)^γ, which is zero at and above TN, yet the fitted curves in Fig. S6 reach zero near 100 K for B1, B3, A3, B4, A6 and A11 and near 50 K for A8 and A9; a temperature other than TN = 38–40 K was used and is not reported, nor is γ. And the Δω values inherit the baselines of B-04; for B1 the T → 0 deviation changes by a factor 1.5 with the baseline (P-4).

**Literature.** Eq. 3 is attributed to refs. [49], [50]; neither was read beyond its abstract, so no statement is made here about how those works define φ(T).

**Alternatives.** Not applicable.

**Standard practice.** Fit parameters, the characteristic temperature used and uncertainties are reported with derived coupling constants (P-2, P-3).

**Strongest reading.** Table 1 gives, to within about 30–50%, the low-temperature departure of each mode from an empirical baseline divided by S²; the values rank the modes but are not coupling constants obtained from Eq. 3 as printed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1; Fig. S6; Eq. 3
- **Would settle it:** The fit function actually used, with its characteristic temperature, exponent and uncertainties, per mode.
- **Summary:** The table values follow from Fig. S6 within about 30%, but the fits use a temperature near 100 K in place of TN, and units, exponents and uncertainties are missing.

### B-10: A3 has the largest coupling constant

**Check.** In Table 1 |λ| is largest for A3 (1.375), next A11 (0.75). The underlying departure of A3 from its baseline (3.8 cm⁻¹ at 4 K) is about 1.7 times that of A11 (about 2.2 cm⁻¹, Fig. S6) and at least five times that of every other mode in Figs. 2, S5 and S6, so the ranking survives the 30–50% uncertainties noted under B-09. Table 1 covers 12 of the 19 modes; the remaining seven are plotted in Fig. S5 and deviate by less than 0.3 cm⁻¹. One caveat: above 100 K the A3 feature is weak and 7–10 cm⁻¹ wide (Fig. S4b, Fig. 3c), so its baseline is the least well determined of all.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The A3 departure of 3.8 cm⁻¹ exceeds that of A11 (about 2.2 cm⁻¹) and is at least five times that of every other mode plotted, so the ranking holds despite the unreported uncertainties.

### B-11: Onset of spin–phonon coupling at T* ~ 120 K

**Claim (verbatim).** "In the present study, we observe the onset of spin–phonon coupling in CrPS₄ at T* ~120 K, well above TN." (Sec. 5, p. 14; abstract: "spin-phonon coupling persisting up to T* (~120 K)")

**Internal evidence.** What is observed is a set of phonon anomalies beginning near 100–120 K (B-03). That they are spin–phonon coupling is an inference. In its favour, from the paper's own Fig. S6: the departures grow smoothly on cooling and already reach 54–71% of their 4 K value at 40 K (B1 0.19/0.31, B3 0.33/0.61, A3 2.7/3.8). Against it as a demonstration: the paper applies no magnetic field, measures no lattice parameter, and its magnetic evidence for T* is a gradual Curie–Weiss departure (A-06).

**Literature.** Independent neutron pair-distribution work gives the nearest-neighbour intrachain correlation ⟨S0·S1⟩ ≈ 0.68 just above TN, 0.53 at 50 K and 0.07 at 100 K (read from its Fig. 2d; "ξexp ≈ 0.07" at 100 K in its text) [C-001]. Normalised Raman departures at 50 K are 0.42 (B1), 0.38 (B3) and 0.49 (A3) and vanish near 100 K. The two temperature dependences are of the same form, which is what Δω ∝ ⟨Si·Sj⟩ predicts. This is real outside support, and the paper does not use it quantitatively. Against that, ref. [29] concludes that "the observed temperature-induced shifts of the presented Raman modes above the TN are primarily of structural origin", from calculations fed with measured lattice parameters [C-002].

**Alternatives.** (a) Quasi-harmonic shifts from the anomalous b-axis expansion below 140 K [C-002]; not excluded (P-23). (b) Scale drift, heating: excluded (B-03). Alternative (a) and spin–phonon coupling are not exclusive, since the lattice anomaly may itself be magnetoelastic, but the paper's λ values assume the whole departure is exchange-driven.

**Standard practice.** Spin–phonon coupling above TN is normally separated from lattice effects by a field dependence of the phonon, or by subtracting the Grüneisen contribution computed from measured lattice parameters (P-23, P-24).

**Strongest reading.** Phonon anomalies set in near 100–120 K and scale with independently measured short-range intrachain correlations; they are consistent with spin–phonon coupling above TN. The attribution is not tested against the lattice contribution, and "onset at 120 K" is a crossover located to ±20 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; Fig. S6; C-001; C-002
- **Would settle it:** Raman spectra of B1, B3 and A3 at 50–150 K in a magnetic field of several tesla, together with lattice parameters measured on the same crystals to subtract the quasi-harmonic shift.
- **Summary:** Phonon anomalies begin near 100–120 K and track neutron-measured intrachain correlations, but no field dependence or lattice subtraction separates spin–phonon coupling from the known b-axis anomaly.

### B-12: Short-range magnetic correlations persist well above TN

**Claim (verbatim).** "These observations unequivocally suggest that short-range magnetic correlations persist well above TN in CrPS4" (Sec. 5, p. 15). The sentence continues with a second assertion, registered separately as B-16.

**Internal evidence.** Within this paper the statement rests on the Raman anomalies (B-03, B-11) and the Curie–Weiss departure (A-06, A-07). Neither measures spin correlations, so on these observations alone "unequivocally" would be too strong.

**Literature.** The statement itself is established by the neutron work the paper cites in the next sentence, which was opened: "The persistence of positive n = 1, 2 correlations to 100 K demonstrates that the paramagnetic state remains locally chain-like" [C-001]. The Raman departures follow the temperature dependence of those measured correlations (B-11).

**Alternatives.** None that would remove the correlations: they are measured directly in [C-001].

**Standard practice.** A direct probe of the correlations is the normal evidence (P-24); here it is supplied by the cited literature, not by the paper.

**Strongest reading.** The claim as written, read with ref. [59]: short-range correlations persist well above TN, and the paper's observations are in keeping with them.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 5 p. 15; Fig. S6; C-001
- **Summary:** Persistence of short-range intrachain correlations to about 100 K is established by the cited neutron work, and the Raman departures follow the same temperature dependence.

### B-13: Ref. [59] shows ferromagnetic intrachain correlations far above TN

**Check.** The source was read in full. Its abstract states that pair-distribution analysis "shows that ferromagnetic intrachain correlations persist far above TN", and its text that the chain neighbours "remain ferromagnetically correlated to 100 K" [C-001]. The paper's use is accurate. See `04_references/ref_59.md`.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cited preprint, read in full, reports ferromagnetic intrachain correlations persisting to 100 K, as the paper says.

### B-14: Ref. [29] and a local structural rearrangement

**Claim (verbatim).** "In particular, an anomalous evolution of the b-lattice parameter in this temperature range suggests a local structural rearrangement [29]." (Sec. 1, p. 2)

**Internal evidence.** A statement about another work.

**Literature.** Ref. [29] reports the b anomaly with a minimum at 140 K and ascribes the anisotropic expansion "to an interplay of magnetostriction, lattice dynamics and/or crystal electric field effects" [C-002]. It does not say that the anomaly suggests a local structural rearrangement; that reading is the present paper's. The Discussion gives the minimum as "~130 K" where the source says 140 K.

**Alternatives.** Not applicable.

**Standard practice.** An inference should be attributed to whoever makes it.

**Strongest reading.** Ref. [29] reports an anomalous b-axis evolution with a minimum at 140 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** Rewording so that the anomaly is attributed to [29] and the inference of a local rearrangement to the present authors.
- **Summary:** The cited work reports the b-axis anomaly (minimum at 140 K) but attributes it to magnetostriction and related effects, not to a local structural rearrangement.

### B-15: The anomalies near 120–140 K remain unaddressed

**Claim (verbatim).** "temperature-dependent structural and optical measurements revealed pronounced anomalies in CrPS₄ far above TN, around 120–140 K [29,30] which remain unaddressed." (Sec. 1, p. 2)

**Internal evidence.** A statement about the literature.

**Literature.** The structural anomaly is in ref. [29] [C-002]. That work also addresses it: it offers an explanation through magnetic configurations and magnetostriction, with calculations, and interprets the Raman shifts above TN. The change of the PL near 100–150 K is explained in ref. [31] as thermally activated crossover from phosphorescence to fluorescence [C-003], which the paper itself cites two sentences later. Ref. [30] was reached only as an abstract, which does not mention a change of slope of the absorption edge [C-005]; that part cannot be checked.

**Alternatives.** Not applicable.

**Standard practice.** A statement of a gap should reflect what the cited works already explain (P-12).

**Strongest reading.** Anomalies near 120–140 K are reported in the literature; a unified account of them across lattice, phonons and optics had not been given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-003; C-005
- **Would settle it:** The full text of ref. [30], and a rewording that says what refs. [29] and [31] already explain.
- **Summary:** The anomalies are in the cited literature, but two of the cited works already offer explanations for the structural and photoluminescence changes.

### B-16: The octahedral distortion is strongly coupled to the correlations

**Claim (verbatim).** "the distortion in CrS6 octahedra is strongly coupled to these correlations." (Sec. 5, p. 15; second half of the sentence quoted in B-12)

**Internal evidence.** The claim needs two things: a distortion of the octahedra, and a demonstrated link between it and the spin correlations. The first is not shown by any structural probe (B-08). For the second, no measurement in the paper varies the correlations (by field, pressure or strain) and observes the lattice, or the reverse. What is shown is that phonon anomalies and a Curie–Weiss departure occur in overlapping temperature ranges.

**Literature.** Ref. [29] reports a b-axis anomaly with a minimum at 140 K and attributes the anisotropic expansion in part to magnetostriction [C-002]; that is compatible with a magnetoelastic link but concerns the average lattice. The neutron work finds anomalies of the Cr–Cr chain distances at TN and interprets them as spin–lattice coupling there [C-001]; it reports nothing structural at 100–140 K.

**Alternatives.** The lattice anomaly and the growth of correlations could share a temperature range without one driving the other, or the lattice change could drive the exchange rather than the reverse. Nothing here tests the existence or the direction of the link (P-7).

**Standard practice.** A coupling is shown by changing one quantity and observing the other (P-11).

**Strongest reading.** A coupling between the lattice near 100–140 K and the short-range correlations is a reasonable hypothesis, compatible with the literature; it is not demonstrated, and no distortion of the octahedra has been measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-08
- **Basis:** paper: Sec. 5 pp. 14–15; C-001; C-002
- **Would settle it:** A structural or phonon measurement above TN as a function of magnetic field, showing the lattice response when the correlations are changed.
- **Summary:** No structural probe shows the distortion and no measurement varies the correlations to observe the lattice, so the coupling rests on a shared temperature range.

## Group B summary

- Verdicts: 6 Supported, 9 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-08 (C-04, C-07, D-07, F-02), B-11 (F-01, F-02), B-12 (F-01), B-16 (F-02)
- Registry changes made in this phase: B-12 split into B-12 (short-range correlations persist above TN) and B-16 (the octahedral distortion is coupled to them), because the first half holds and the second does not; the registry, its coverage table and the Depends-on line of F-02 were updated.
