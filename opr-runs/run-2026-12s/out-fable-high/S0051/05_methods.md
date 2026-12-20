# Phase 5: Methods deep-dive

## Topic 1: Magnetotransport of the nano-pillars as it was done

**What the paper does.** Resistance of FIB-cut vertical pillars is measured against temperature and in-plane field "down to 2 K using a closed-cycle cryostat" (p. 3), for forward and reverse field sweeps and for two polarities of a bias current (Figs. 3, 4, S1, S2). Raw R(H) is shown at 10 K for every device and at 2 K for one rough and three smooth devices.

**What standard practice requires.** A resistance quoted for a device that contains superconductors needs the bias current, the contact configuration and a current-voltage curve, so that a reader knows whether the device is below or above its critical current and whether V/I is a linear-response quantity. The paper's earlier work states its bias (±150 µA) and shows current-voltage curves [C-006]. Where a signal reverses with current, the parts odd and even in current are separated, because ordinary superconducting films show current-direction-dependent transport controlled by an adjacent ferromagnet's magnetisation [C-001].

**Assessment.** Gap. The bias current is not stated anywhere; no current-voltage curve is shown; "+I_bias" and "−I_bias" are not defined; whether R is V/I or dV/dI, DC or AC, two- or four-terminal, is not said. The rough devices are measured in a resistive state, not fully superconducting (Fig. S2(a), (b)), where the resistance depends on bias. The raw 2 K curve (Fig. 4(a)) has a field-odd slope of about −3 mΩ/mT that the text does not mention. A linear-response resistance measured between two terminals is even under reversal of field and magnetisation together, and the Ni is reversed between −150 and +150 mT, so this slope points to a four-terminal geometry effect or to a response that is not linear in current; the paper gives no means of telling which. From the figures the bias-reversing part of the signal is mostly even in current as a voltage (0.37 against 0.05 Ω·|I|). Sound: sweeps in both directions are shown, and the 10 K curves give a normal-state reference for each device.

**Claims affected.** E-01, E-02, E-03, E-06, D-06.

**What would close it.** Current-voltage curves at 2 K for each field-history state and both polarities; the bias value; first- and second-harmonic lock-in data; R(H) at several bias values.

## Topic 2: Construction of ΔR and the raw data behind it

**What the paper does.** ΔR(H) is "the difference ΔR(H) between the resistances of the reverse sweep branch and the forward branch" (p. 4), plotted in Figs. 4(b), 4(d), S2(c), S2(d). The 10 K curves carry "Lorentz fits to guide the eye". R in the Fig. 1 inset and M in Fig. 2(c) are normalised.

**What standard practice requires.** Each processing step described, and unprocessed data beside the processed data for the results that carry the headline (checklist items P-8, P-9).

**Assessment.** Gap, in part. The subtraction is stated clearly and is simple. But raw R(H) is shown for only one of the seven ΔR curves at 2 K (the +I_bias curve of the main device); the reversed-bias curve, the four other temperatures and both supplementary devices appear only as differences. The subtraction removes the field-odd background, which is the feature a reader most needs to see for each polarity: whether its slope reverses with the bias decides between readings of the data (E-01). Normalisations are not described (the Fig. 1 inset axis reads "R(Ω)" but ends at 1.0). Sound: the fits are labelled as guides and no number is taken from them.

**Claims affected.** E-01, D-06, D-08.

**What would close it.** The raw forward and reverse R(H) for every ΔR curve shown.

## Topic 3: Controls and nulls

**What the paper does.** Smooth-interface devices of the same nominal stack are the control (Figs. 4(a), (b), S1). A normal spin-Hall origin is argued against from the temperature dependence and from the smooth devices (p. 5).

**What standard practice requires.** A control that differs from the test case in the one variable of interest, and each ordinary alternative tested by a measurement (P-6, P-7). For magnetoresistance of superconductor/ferromagnet layers near the transition, the influence of the ferromagnet's stray field is quantified or removed; [35] did so with control samples and stray-field measurements [C-008], and stray fields alone give large magnetoresistance in Nb/ferromagnet layers below Tc [C-002].

**Assessment.** Gap. The control is shown for three devices and shows a clean null with the Ni layer demonstrably switching at 10 K; that part is sound (D-02). But the smooth and rough devices differ in three ways at once: roughness, magnetic hardness and the superconducting state at 2 K (flat at 0.07 Ω against partway through a transition). Missing are: a rough device without Ni; a rough device with an insulating or thick normal spacer between Ni and Pt, which keeps the stray field and removes the exchange coupling; a device with Cu in place of Pt; Nb films or tracks grown at each pressure, characterised alone. No stray-field estimate is given. The Tc experiment has no Nb/Pt film and no bare Nb film.

**Claims affected.** E-01, E-05, E-07, E-08, B-02.

**What would close it.** The four control devices above, measured at the same temperature and bias.

## Topic 4: Sample preparation and roughness characterisation

**What the paper does.** Stacks are sputtered with the bottom Nb at one of two Ar pressures (pp. 2-3). Roughness is assessed by AFM on single 80 nm Nb films, by in-plane magnetometry of the stacks, and by SEM of the finished devices. Methods describe base pressure, baking, residual-gas monitoring and the FIB steps in detail (pp. 5-6).

**What standard practice requires.** One consistent description of the samples (P-15), and roughness of the buried interfaces measured on the stacks; the earlier work used X-ray reflectivity for this [C-006] (P-28).

**Assessment.** Gap, in part. Sound: the vacuum practice and the FIB procedure are described well enough to repeat, the AFM contrast between the two pressures is plain, and the SEM images show the difference in every device. Gaps: the Nb thickness is 160 nm in the Methods ("In all cases") and Introduction but 120 nm in the Fig. 3 caption, 80 nm for AFM and 40 nm for the Tc films; the Methods give one pressure, "∼1 Pa", for the multilayers while the text gives two; the low-pressure RMS value does not fit the image's height scale (C-01); no measurement is made on the Nb/Pt or Pt/Ni interfaces; and the Tc, resistivity and critical current of Nb grown at each pressure are not reported, although the devices' R(T) curves differ strongly between the two families.

**Claims affected.** C-01, C-06, E-07, E-08, D-10.

**What would close it.** A sample table (layer thicknesses, pressure for each layer, device dimensions, normal-state resistance) and XRR or cross-sectional TEM of both stacks.

## Topic 5: Magnetometry

**What the paper does.** In-plane M(H) of the two complete stacks at 10 K in a SQUID magnetometer, shown normalised and only in the first quadrant above 0.72 (Fig. 2(c)).

**What standard practice requires.** To show a magnetisation component out of the plane: an out-of-plane loop or an angular measurement, in absolute units. To compare switching fields with transport: loops at the transport temperature.

**Assessment.** Gap. The measurement shown is sound as far as it goes and the two loops differ visibly. It cannot show what it is used for (C-04): an in-plane loop does not distinguish an out-of-plane component from in-plane roughness demagnetisation or pinning. Coercive fields cannot be read from the part shown, although the caption states they differ. There is no loop at 2 K to set beside the 2 K transport steps (D-05).

**Claims affected.** C-03, C-04, D-05, C-06.

**What would close it.** Full in-plane and out-of-plane loops in absolute units at 10 K and 2 K (above and below the Nb transition, with the superconducting screening signal accounted for).

## Topic 6: Tc measurements on films

**What the paper does.** Resistive Tc, zero-resistance criterion, on Nb(40 nm)/Pt(d)/Ni(100 nm) films with six Pt thicknesses and one Nb/Ni film; all R(T) curves are shown (Fig. 1).

**What standard practice requires.** For Tc differences of a few tenths of a kelvin between separately grown films: repeat growths or a stated reproducibility, reference films, and thermometry adequate to the differences (P-5, P-19, P-20). For an attribution to triplets: a control within one sample (P-27) [C-008, C-010].

**Assessment.** Gap. Sound: the criterion is stated and every curve is shown, so a reader can apply another criterion. Gaps: one film per point; error bars of unstated origin; no reference films; two-step transitions in two films; a non-monotonic point of 0.09 K. The Ni is 100 nm in these films and 20-40 nm in the devices.

**Claims affected.** B-01, B-02, B-03.

**What would close it.** Repeat growths, a Nb/Pt series, and a field-orientation measurement on one trilayer.

## Topic 7: Replication, selection and uncertainty

**What the paper does.** Six devices are shown: three smooth (Ni 20, 30, 35 nm) and three rough (Ni 20, 20, 40 nm). The text speaks of "All devices" and "multiple devices".

**What standard practice requires.** The number of devices made, measured and shown, how those shown were chosen, and an uncertainty on each quoted number (P-3, P-19).

**Assessment.** Gap, in part. Sound: the central observation is shown in three rough devices and the null in three smooth ones, which is real replication for a nano-device study. Gaps: no counts; no selection rule; no uncertainty on any number (RMS roughness, saturation fields, 400 mΩ, 1 mΩ); the device-to-device spread of the effect (0.13-0.42 Ω) is not discussed; Ni thickness and roughness are not varied independently.

**Claims affected.** D-08, D-09, E-05.

**What would close it.** A table of all devices measured with their ΔR at both polarities.

## Topic 8: Consistency between measurements

**What the paper does.** It does not compare the size of the effect with other resistances of the same devices.

**What standard practice requires.** Quantities obtained in different ways should agree in scale (P-14, P-24). In a valve, the resistance difference comes from spin-dependent scattering in the valve layers ([17], abstract [C-013]), so it is bounded by their resistance.

**Assessment.** Gap. Three scale checks can be made from the paper's own figures and none is in the text. (1) ΔR = 0.42 Ω against a barrier resistance of 0.07 Ω for the same nominal Pt/Ni/Pt stack (factor 6). (2) The 2 K resistance of the rough device varies between 0.02 and 0.68 Ω with field, so it is not a barrier resistance plus a small valve term. (3) The steps at 2 K are at about ±40-50 mT, the Ni switching at 10 K at about ±25-28 mT. The first two bear directly on E-01.

**Claims affected.** E-01, D-05.

**What would close it.** A statement of what resistance is being modulated, supported by current-voltage curves.

## Topic 9: Availability

**What the paper does.** "The data that support the findings of this study are available within the Article and its Supplementary Information. Further information is available from the corresponding authors on reasonable request." (p. 6)

**What standard practice requires.** The data behind the main results in a repository with an identifier, or a reason why not (P-1).

**Assessment.** Gap. Figures are provided as images; no numerical data. The supplementary figures are included in the PDF, which is sound. The analysis is simple enough to repeat from raw curves, but most raw curves are not shown (Topic 2).

**Claims affected.** None directly.

**What would close it.** The raw R(T), R(H) and M(H) files deposited with the preprint.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 9 |
| P-2 | Analysis described well enough | not enough detail to tell | C-03; Topics 2, 5 |
| P-3 | Uncertainty on each quantity | departs | C-01, C-03, D-09; Topic 7 |
| P-4 | Uncertainties carried into comparisons | departs | D-10; B-02 |
| P-5 | Calibration described | not enough detail to tell | Topic 6 |
| P-6 | Control where effect is absent | complies in part: null shown, control not like-for-like | D-02, E-08; Topic 3 |
| P-7 | Alternatives tested by measurement | departs | E-01, E-02, B-02, C-04; Topic 3 |
| P-8 | Processing steps described | complies for ΔR; not enough detail for normalisations | Topic 2 |
| P-9 | Raw data beside processed | departs | D-06, D-08; Topic 2 |
| P-10 | Robustness to processing | not applicable (a plain difference of two curves) | Topic 2 |
| P-11 | Evidence strong enough for tier-3 claims | departs | E-01, E-05, E-06 |
| P-12 | Independent lines of evidence | departs: transport only for the moment; in-plane loop only for the out-of-plane component | E-01, C-04, C-06 |
| P-13 | Conclusions matched to results | departs | C-06, E-05, F-01 |
| P-14 | Values beyond established limits | departs: step six times the barrier resistance, not discussed | E-01; Topic 8 |
| P-15 | Same samples and values everywhere | departs: Nb thickness, growth pressure | C-06; Topic 4 |
| P-16 | Numbers can be recomputed | departs: factor 400 called one order of magnitude; ΔR values recompute correctly | D-10, D-09 |
| P-17 | Figures show what the text says | departs in labelling: figure and panel references, unlabelled temperatures | D-05, D-07; synthesis section 4 |
| P-18 | Separate measurements show separate data | complies | The 2 K, +I_bias curve of Fig. 4(d) appears to be the rough curve of Fig. 4(b) replotted (same device, temperature and polarity) and is not presented as a separate measurement; Fig. 3(b) and the Fig. S2(a) inset are different devices (14.2 Ω, 16.7 Ω) |
| P-19 | Number of samples and selection | departs | D-08; Topic 7 |
| P-20 | Effect sizes with uncertainties | departs | B-01, B-02, B-03 |
| P-21 | Scatter fits the measurement | complies | Point scatter of about 0.3 mΩ at 10 K and 0.01 Ω at 2 K is consistent across panels; steps are far above it (D-04) |
| P-22 | Stray-field origin excluded | departs | E-01, E-08; Topic 3 |
| P-23 | Device state at measurement bias | departs | E-01, E-07; Topic 1 |
| P-24 | Step against resistance of valve layers | departs | E-01; Topic 8 |
| P-25 | Current parity separated | departs | E-01, E-03, E-06; Topic 1 |
| P-26 | Cited theory applies to geometry and regime | departs | A-04, E-03, E-04; `04_references/ref_18.md` |
| P-27 | Tc suppression with within-sample control | departs | B-02; Topic 6 |
| P-28 | Buried-interface roughness measured | departs | C-06; Topic 4 |

## Effect on verdicts

No verdict changed.
