# Phase 2: Claims registry

Groups follow the paper's logic: A probe and calibration; B Shapiro-step detection and coupling mechanism; C local spectroscopy of the resonator; D spatial imaging; E point spread function and simulations; F conclusions and significance.

## Group A: Probe characterisation and power calibration

### A-01
- **Text (verbatim):** "The measured oscillation period, Bosc = 28.3 mT, corresponds to a SQUID area of A = Φ0/(Bosc sin 66°) = 0.08 µm², in good agreement with the geometrical area of the device as obtained from SEM imaging (A = 0.06 µm²)"
- **Location:** Sec. 2, p. 3; Fig. 1a,b
- **Type:** quantity
- **Tier:** 1, standard SQUID characterisation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b (Ic vs By); SEM inset Fig. 1a
- **References cited for it:** [40], [41], [42]
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-15

### A-02
- **Text (verbatim):** "the SQUID reaches a maximum critical current Ic = 76.5 µA. The normal-state resistance of the SQUID is Rn = 2.6 Ω, resulting in a characteristic voltage Vc = Rn Ic = 199 µV."
- **Location:** Sec. 2, p. 3; Fig. 1c
- **Type:** quantity
- **Tier:** 1, direct IV characterisation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1c, Fig. 6
- **Supplementary material:** partly needed (Fig. 6, available)
- **Checklist items:** P-4, P-18

### A-03
- **Text (verbatim):** "the characteristic frequency fc = Vc/Φ0 = 96.2 GHz ... For fac > fc, the junction cannot follow the drive on its natural timescale, and the steps are suppressed. As such, the device is ideally suited for probing the 1–20 GHz frequency range"
- **Location:** Sec. 2, p. 4
- **Type:** interpretation
- **Tier:** 2, extrapolates the usable band from a model parameter
- **Headline:** no
- **Evidence offered in the paper:** computed fc; no measurement above 6 GHz
- **References cited for it:** [47]
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-27

### A-04
- **Text (verbatim):** "driving the waveguide with a −20 dBm microwave signal, which corresponds to Bµw = 1.8 µT (all reported powers represent the power arriving at the waveguide, see SI 7.6)"
- **Location:** Sec. 2, p. 5; SI 7.6, Table 1
- **Type:** quantity
- **Tier:** 2, a calibration resting on an estimated cable loss and a simulation
- **Headline:** no
- **Evidence offered in the paper:** SI 7.6, Table 1; Sonnet simulation
- **References cited for it:** [55], [66]
- **Supplementary material:** fully needed (SI 7.6, available)
- **Checklist items:** P-12, P-13, P-14

### A-05
- **Text (verbatim):** "At the shorted end of the resonator the current is enhanced with respect to the feedline by a factor of ∼ 1.6 √Ql, where Ql is the loaded quality factor of the resonator."
- **Location:** Sec. 3, p. 6
- **Type:** citation
- **Tier:** 1, textbook resonator relation
- **Headline:** no
- **Evidence offered in the paper:** asserted with citation
- **References cited for it:** [54]
- **Supplementary material:** not needed
- **Checklist items:** P-4

## Group B: Shapiro-step detection and coupling mechanism

### B-01
- **Text (verbatim):** "Gray lines in Figure 1c corresponding to Vn = nΦ0fac, with n an integer, show perfect correspondence between the expected step height and the experimental value."
- **Location:** Sec. 2, p. 5; Fig. 1c
- **Type:** observation
- **Tier:** 1, the Josephson frequency–voltage relation
- **Headline:** yes (supports H-1, frequency measurement)
- **Evidence offered in the paper:** Fig. 1c, Fig. 6; Fig. 2e (steps to n = 7 at 4.1 GHz)
- **References cited for it:** [43], [44]
- **Supplementary material:** partly needed (Fig. 6, available)
- **Checklist items:** P-26

### B-02
- **Text (verbatim):** "Solutions of the RSJ model (see SI 7.4) show that only even Shapiro steps (V2n) would be present if the coupling were determined by a microwave field threading the SQUID."
- **Location:** Sec. 2, p. 5; SI 7.4, Fig. 9
- **Type:** model
- **Tier:** 2, model result used to discriminate mechanisms
- **Headline:** no
- **Evidence offered in the paper:** SI 7.4 Eqs. 5–6, Fig. 9
- **References cited for it:** [64], [65]
- **Supplementary material:** fully needed (available)
- **Checklist items:** P-22, P-28

### B-03
- **Text (verbatim):** "In contrast, the curves in Figure 1c exhibit both even and odd steps, as would be the case for a SQUID driven by a microwave current."; SI 7.4: "the device is predominantly driven by an oscillating microwave current flowing through the SQUID."
- **Location:** Sec. 2, p. 5; SI 7.4, p. 15
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes (H-4)
- **Evidence offered in the paper:** Fig. 1c, Fig. 1d, Fig. 9
- **Depends on:** B-02
- **Supplementary material:** partly needed (available)
- **Checklist items:** P-7, P-28

### B-04
- **Text (verbatim):** "We propose that the superconducting leads contacting the SQUID act as antennas and convert the incident microwave field into an AC current through the SQUID"
- **Location:** Sec. 2, p. 5
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no (supports H-6)
- **Evidence offered in the paper:** Sec. 4–5 flux model (Figs. 3d,e, 4, 11)
- **References cited for it:** [48]
- **Depends on:** B-03
- **Supplementary material:** partly needed (available)
- **Checklist items:** P-7

### B-05
- **Text (verbatim):** "A measurable suppression of Ic is first observed at an input power of −31.8 dBm (0.5 µT), indicated by the gray dashed line in the figure."
- **Location:** Sec. 2, p. 5; Fig. 1d; Table 1
- **Type:** quantity
- **Tier:** 2, a detection threshold of a new detector
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1d left
- **Depends on:** A-04
- **Supplementary material:** partly needed (Table 1, available)
- **Checklist items:** P-12, P-21

### B-06
- **Text (verbatim):** "Below the detection limit of −31.8 dBm, the critical current is determined by thermal fluctuations, not included in the simulations"
- **Location:** Sec. 2, p. 5
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted; discrepancy with RSJ in Fig. 1d
- **References cited for it:** [49], [50], [51]
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-24

### B-07
- **Text (verbatim):** "Above the detection threshold, Ic exhibits a linear dependence on the applied microwave current. This behavior is consistent with the RSJ simulations of a microwave current driven junction shown in Figure 1d (right panel)"
- **Location:** Sec. 2, p. 5; Fig. 1d
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1d both panels
- **Supplementary material:** partly needed (SI 7.4, available)
- **Checklist items:** P-22, P-23

### B-08
- **Text (verbatim):** "The nonlinear Josephson response converts local GHz excitations into Shapiro steps, enabling quantitative measurements of microwave frequency signals and their excitation strength using only DC readout."
- **Location:** Abstract; Sec. 2, p. 5
- **Type:** method
- **Tier:** 2
- **Headline:** yes (H-1)
- **Evidence offered in the paper:** Fig. 1c,d; RSJ comparison; Sec. 4 (13.9 µA)
- **Depends on:** B-01, B-07, A-04
- **Supplementary material:** partly needed (available)
- **Checklist items:** P-12, P-13, P-22, P-27

### B-09
- **Text (verbatim):** "based on RSJ simulations at the resonant frequency and following the approach used in Figure 1d, we find that a reduction in Ic of 12.3 µA corresponds to a maximum detected microwave current amplitude of 13.9 µA in the SQUID."
- **Location:** Sec. 4, p. 7
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** RSJ simulation (not shown at 4.1 GHz); Fig. 3b
- **Depends on:** B-07
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-12, P-22

### B-10
- **Text (verbatim):** "The microwave conversion introduces an a priori unknown coupling factor between the field amplitude in the waveguide and the current amplitude in the SQUID. Because this process depends on the SQUID geometry and the spatial electromagnetic field distribution, the conversion factor is difficult to estimate accurately."
- **Location:** Sec. 2, p. 5
- **Type:** method
- **Tier:** 1, a stated limitation
- **Headline:** no
- **Evidence offered in the paper:** argument; SI 7.3 frequency-dependent coupling
- **Supplementary material:** not needed

## Group C: Local spectroscopy of the CPW resonator

### C-01
- **Text (verbatim):** "The sample shows a resonance frequency of fr = 4.1024 GHz (red curve) and a loaded quality factor of 5030."
- **Location:** Sec. 3, p. 6; Fig. 2c
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c (VNA); SI Fig. 7b (diode)
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-19

### C-02
- **Text (verbatim):** "As the drive power is increased from −40 dBm to −26 dBm, the resonance shifts towards lower frequencies due to the onset of non-linear behavior in the resonator. This non-linearity leads to a bifurcation of the resonance curve, resulting in a pronounced jump on the low-frequency side at higher powers"
- **Location:** Sec. 3, p. 6; Fig. 2c
- **Type:** observation
- **Tier:** 1, known behaviour of thin-film superconducting resonators
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c
- **References cited for it:** [56]
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-20

### C-03
- **Text (verbatim):** "A reduction in Ic (black dots) is observed only at the resonance frequency of the resonator due to the enhanced microwave fields at resonance. Furthermore, Shapiro steps can be seen up to n = 7."
- **Location:** Sec. 3, p. 6; Fig. 2e
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2e (4.100–4.105 GHz)
- **Supplementary material:** not needed
- **Checklist items:** P-6

### C-04
- **Text (verbatim):** "Upon increasing the microwave drive power, the same bifurcation behavior observed in the transmission measurements in Figure 2c is also reflected in the DC response of the SQUID in Figure 2d."; Abstract: "local spectroscopy reproduces the power-dependent resonance and nonlinear bifurcation observed in microwave transmission measurements."
- **Location:** Abstract; Sec. 3, p. 6; Fig. 2c,d
- **Type:** comparison
- **Tier:** 2
- **Headline:** yes (H-2)
- **Evidence offered in the paper:** Fig. 2c,d,e
- **Depends on:** C-02, C-03
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-16

### C-05
- **Text (verbatim):** "The agreement between S21 measurements and the SQUID critical current demonstrates that the SOT can serve as a local broadband microwave probe."
- **Location:** Sec. 3, p. 6; title
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes (H-3)
- **Evidence offered in the paper:** Fig. 2d; SI Fig. 8 (2–6 GHz)
- **Depends on:** C-04, A-03
- **Supplementary material:** partly needed (SI 7.3, available)
- **Checklist items:** P-9, P-27

### C-06
- **Text (verbatim):** "Between 2 and 3.1 GHz, several dips in Ic appear. As these frequencies are far away from the CPW resonance frequency, these resonances are attributed to self-resonances of the whole probe."
- **Location:** SI 7.3, p. 13; Fig. 8
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7, Fig. 8
- **References cited for it:** [61]
- **Supplementary material:** fully needed (available)
- **Checklist items:** P-7, P-27

### C-07
- **Text (verbatim):** "due to the non-local coupling of the superconducting contact leads, the CPW resonance can be seen in this measurement at 4.102 GHz, even when the tip is not positioned near the resonator."
- **Location:** SI 7.3, p. 13; Fig. 8
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8
- **Supplementary material:** fully needed (available)
- **Checklist items:** P-6

### C-08
- **Text (verbatim):** "c) S21 of the CPW resonator scaled by the input power as function of frequency from the linear (red curve, −40 dBm) to the non-linear regime (purple and blue curve −33 dBm and −26 dBm, respectively)."
- **Location:** Fig. 2c caption, p. 7; Sec. 3 ("the change in transmission (S21), scaled by the input power")
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c axis "S21 · Pin (µW)"
- **Supplementary material:** partly needed (SI 7.6 power definition, available)
- **Checklist items:** P-3, P-5
- **Note:** added in Phase 3 after the axis values were checked against the stated powers.

## Group D: Spatially resolved microwave and static-field imaging

### D-01
- **Text (verbatim):** "In Figure 3b, a pronounced increase in ∆Ic is observed above the shorted end of the resonator (white region), where the microwave field is expected to reach its maximum amplitude."
- **Location:** Sec. 4, p. 7; Fig. 3b
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b,d,e
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-17

### D-02
- **Text (verbatim):** "In the previous section, we demonstrated that the SOT is sensitive to the magnetic component of an applied microwave field, and that its critical current can serve as a probe for the field amplitude."
- **Location:** Sec. 4, p. 7
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Sec. 3 (position at shorted end); Sec. 4–5 flux model
- **Depends on:** B-03, B-04
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-15

### D-03
- **Text (verbatim):** "Spatially resolved measurements map the microwave response while simultaneously recording topography and static magnetic features, including vortices and Meissner screening currents."
- **Location:** Abstract; Sec. 4; Fig. 3a–c
- **Type:** observation
- **Tier:** 2
- **Headline:** yes (H-5)
- **Evidence offered in the paper:** Fig. 3a–c, f; Fig. 4a
- **Depends on:** D-01, D-05, D-06
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-17

### D-04
- **Text (verbatim):** "However, in the experiment, these sharp features are washed out, and a non-zero change in critical current remains present even when the SQUID has moved beyond the edge of the resonator. These observations are attributed to the point spread function (PSF) of the probe."
- **Location:** Sec. 4, p. 8; Fig. 3d,e
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3d,e
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-23

### D-05
- **Text (verbatim):** "In Figure 3c, inside the T-piece a red (and white) part is present, representing an increased (decreased) differential resistance. These are Meissner currents flowing along the edge of the resonator, with the color contrast reflecting their opposite polarity."
- **Location:** Sec. 4, p. 8; Fig. 3c
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no (supports H-5)
- **Evidence offered in the paper:** Fig. 3c
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-15, P-17

### D-06
- **Text (verbatim):** "Despite the limited pixel density of the images, vortices can still be discerned as dots in the upper part of the panel. ... The resulting image is shown in Figure 3f, where each red and white feature corresponds to an individual vortex."
- **Location:** Sec. 4, p. 8; Fig. 3c,f
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no (supports H-5)
- **Evidence offered in the paper:** Fig. 3c, 3f
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-7, P-16

### D-07
- **Text (verbatim):** "Since the differential resistance at half the first Shapiro step depends sensitively on the magnetic flux through the SQUID (see Figure 1b), it allows detection of small DC magnetic features even when the Ic reduction is dominated by microwave excitation."
- **Location:** Sec. 4, p. 8
- **Type:** method
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b, Fig. 3c,f
- **Supplementary material:** not needed
- **Checklist items:** P-15

### D-08
- **Text (verbatim):** "Away from the resonator and into the ground plane, ∆Ic recovers to zero (red region)."
- **Location:** Sec. 4, p. 7; Fig. 3b
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b
- **Supplementary material:** partly needed (SI Fig. 11b, available)
- **Checklist items:** P-3, P-5
- **Note:** split from D-01 in Phase 3, because the two sentences received different verdicts.

## Group E: Point spread function and electromagnetic modelling

### E-01
- **Text (verbatim):** "The resulting normalized total flux through the probe, shown as green curves in Figures 3d and e, reproduces the main experimental trends."
- **Location:** Sec. 4, p. 8; Fig. 3d,e; SI 7.5
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3d,e; SI 7.5, Fig. 10
- **References cited for it:** [55], [66]
- **Supplementary material:** partly needed (available)
- **Checklist items:** P-14, P-23

### E-02
- **Text (verbatim):** "Indeed, the simulations reproduce the smearing out into the upper right corner that is seen in the experimental data, confirming that the coupling is largely mediated by the superconducting contact leads."
- **Location:** Sec. 5, p. 9; Fig. 4a,b
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no (supports H-6)
- **Evidence offered in the paper:** Fig. 4a,b,c; SI 7.7 Fig. 11
- **Depends on:** E-01
- **Supplementary material:** partly needed (available)
- **Checklist items:** P-7, P-23

### E-03
- **Text (verbatim):** "Under these conditions, oppositely directed microwave currents induced in different parts of the probe can cancel, yielding a negligible net microwave current through the SQUID despite the presence of substantial magnetic flux."
- **Location:** Sec. 5, p. 10; Fig. 4c position 1
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted; the model does not include it
- **Supplementary material:** not needed
- **Checklist items:** P-23

### E-04
- **Text (verbatim):** "Therefore, it is the contact lead geometry which determines the PSF, not the geometry of the SQUID, as is the case for DC field measurements"
- **Location:** Sec. 4, p. 8
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Sec. 2 coupling argument; Figs. 3, 4
- **References cited for it:** [57]
- **Depends on:** B-03, B-04
- **Supplementary material:** not needed
- **Checklist items:** P-15

### E-05
- **Text (verbatim):** "Experimentally validated electromagnetic simulations reveal that coupling through the superconducting contact leads dominates the point spread function and currently limits spatial resolution."
- **Location:** Sec. 6, p. 11; Abstract ("Electromagnetic simulations reveal how coupling through the superconducting probe leads limits spatial resolution")
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes (H-6)
- **Evidence offered in the paper:** Figs. 3d,e, 4, 11
- **Depends on:** E-01, E-02, E-04
- **Supplementary material:** partly needed (available)
- **Checklist items:** P-8, P-9, P-23

### E-06
- **Text (verbatim):** "These results demonstrate that the effective spatial resolution is strongly determined by the geometry of the superconducting leads. Consequently, reducing the area of the contacts provides a straightforward route toward improved spatial resolution."
- **Location:** SI 7.7, p. 17; also Abstract "guides localized detector designs"
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 11 simulations
- **Depends on:** E-05
- **Supplementary material:** fully needed (available)
- **Checklist items:** P-9

### E-07
- **Text (verbatim):** "Furthermore, Sonnet simulations show that the electromagnetic fields extend up to 80 µm above the waveguide (see SI 7.8), below which the contact leads on the sloped tip can still feel a microwave flux."
- **Location:** Sec. 4, p. 8; SI 7.8, Fig. 12
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 12
- **Supplementary material:** fully needed (available)
- **Checklist items:** P-5

## Group F: Conclusions, comparisons and significance

### F-01
- **Text (verbatim):** "...microwave spectroscopy through its Shapiro response, where the current detection sensitivity is limited primarily by the probe temperature."
- **Location:** Sec. 6, p. 10
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes (H-7)
- **Evidence offered in the paper:** Sec. 2 threshold argument (B-06)
- **Depends on:** B-06
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-24

### F-02
- **Text (verbatim):** "Here, we combine microwave spectroscopy, nanoscale magnetic sensing, and topographic imaging in a single tapping-mode SQUID-on-tip microscope."
- **Location:** Abstract; Sec. 1, p. 3
- **Type:** method
- **Tier:** 2
- **Headline:** yes (H-8)
- **Evidence offered in the paper:** Figs. 1–4; ref. [32]
- **References cited for it:** [32], [39]
- **Depends on:** C-04, D-03
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-9

### F-03
- **Text (verbatim):** "Crucially, these implementations do not combine microwave detection with simultaneous topographic imaging, limiting the ability to correlate microwave signals with local device structure."
- **Location:** Sec. 1, p. 3
- **Type:** comparison
- **Tier:** 2, a novelty statement about prior SQUID microwave microscopy
- **Headline:** no
- **Evidence offered in the paper:** refs. [36]–[38]
- **References cited for it:** [36], [37], [38]
- **Supplementary material:** not needed

### F-04
- **Text (verbatim):** "Together, these capabilities establish a platform for correlating microwave circuit dynamics with the local structural and magnetic environment of superconducting devices."
- **Location:** Abstract; Sec. 6
- **Type:** significance
- **Tier:** 2
- **Headline:** yes (H-8)
- **Evidence offered in the paper:** Figs. 2–4
- **Depends on:** C-04, D-03, F-02
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-11

### F-05
- **Text (verbatim):** "Looking ahead, the demonstrated technique could enable local spectroscopy of individual resonators in densely integrated superconducting circuits ... this approach could help identify frequency collisions, parasitic coupling, and fabrication defects."
- **Location:** Sec. 6, p. 11
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted (outlook)
- **References cited for it:** [58], [59], [60]
- **Depends on:** C-07, E-05
- **Supplementary material:** not needed

### F-06
- **Text (verbatim):** "Superconducting microwave circuits are shaped by their local electromagnetic environment, yet standard microwave measurements do not resolve the local fields and device features that govern their behavior."
- **Location:** Abstract; Sec. 1, p. 2
- **Type:** citation
- **Tier:** 1, motivation
- **Headline:** no
- **Evidence offered in the paper:** refs. [6]–[11]
- **References cited for it:** [6], [7], [8], [9], [10], [11]
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Superconducting microwave circuits are shaped..." | F-06 |
| Abstract 2: "Here, we combine microwave spectroscopy, nanoscale magnetic sensing..." | F-02 |
| Abstract 3: "The nonlinear Josephson response converts local GHz excitations..." | B-01, B-07, B-08, B-09 |
| Abstract 4: "Applied to a superconducting coplanar waveguide resonator, local spectroscopy reproduces..." | C-02, C-03, C-04, C-08 |
| Abstract 5: "Spatially resolved measurements map the microwave response..." | D-01, D-03, D-05, D-06, D-08 |
| Abstract 6: "Electromagnetic simulations reveal how coupling through the superconducting probe leads..." | B-04, E-01, E-02, E-05, E-06 |
| Abstract 7: "Together, these capabilities establish a platform..." | F-04 |
| Title: "Local Broadband Gigahertz Spectroscopy via SQUID-on-Tip DC Readout" | A-03, C-05, B-08 |
| Conclusion 1: "we demonstrate a SQUID-on-tip platform ... limited primarily by the probe temperature" | F-01, F-02, B-06 |
| Conclusion 2: "Measurements of a coplanar waveguide resonator show close agreement ... including nonlinear resonator dynamics, while spatial scanning establishes the capability for microwave imaging" | C-04, D-03 |
| Conclusion 3: "Experimentally validated electromagnetic simulations reveal that coupling through the superconducting contact leads dominates..." | E-05 |
| Conclusion 4: "This insight provides a rational design strategy for next-generation probes..." | E-06 |
| Conclusion 5: "Looking ahead, the demonstrated technique could enable local spectroscopy..." | F-05 |
| Conclusion 6: "More broadly, combining microwave spectroscopy, nanoscale magnetic sensing..." | F-02, F-04 |

## Reading list for Phase 4

From Phase 1 high priority: [32] Rog et al.; [56] Swenson et al.; [57] Ullmann et al.; [62] Panghotra et al. (correction notice); [64] Mizugaki et al.; [65] Kondo et al. Added as main outside support for a claim on which a verdict turns: [61] Davis et al. (C-06), [11] Vervoort et al. (F-03 novelty context).

## Interim note (reported in the final report, as the run is not interactive)

44 claims in six groups (A 5, B 10, C 8, D 8, E 7, F 6), after the Phase 3 split of D-01 and addition of C-08; 10 marked headline (B-01, B-03, B-08, C-04, C-05, D-03, E-05, F-01, F-02, F-04 cover H-1 to H-8). Cards: seven core plus magnetic-imaging, scanning-probe-microscopy, transport, circuit-qed, low-noise-electronics, model-fitting, cryogenics-thermometry, reproducibility-across-samples. No supplementary material is missing.
