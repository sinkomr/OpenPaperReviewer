# Group D: Spin waves (Sec. 3.4)

### D-01: Spin-wave emission and propagation demonstrated

**Claim (verbatim).** "We demonstrated the monitoring of … spin-wave emission and propagation" (Abstract s.2; Sec. 3.4, pp. 16–17; Fig. 5)

**Internal evidence.** The evidence is one series: a wire of 245 nm, one frequency (1056.61 MHz, 3 f_RF), one current (5.5×10^10 A/m²), six delays at T/6 (Fig. 5b–d). The difference of two same-polarization images shifted by half a period (Fig. 5c) isolates the periodic part; its amplitude is up to about ±0.03 on a scale of XMCD contrast, and the cross-sections of Fig. 5d (34 nm average) show oscillations of about ±1% (Phase 7, from the vector curves against the 1% scale bar: 1.5–1.9% peak to peak). The spacing of the maxima in Fig. 5d is about 171 nm on average (Phase 7 re-measurement on the vector curves of the 400 dpi page: 35 spacings from the six traces, median 172 nm, standard deviation of a single spacing 27 nm, so a standard error of about 5 nm; single spacings run from about 100 to 240 nm, the irregular ones lying near the DW), in agreement with the quoted 170 nm; with f = 1.0566 GHz the phase velocity is λ f = 171×10^-9 × 1.0566×10^9 = 181 m/s. The purple guide lines are drawn by hand and tilt in the sense of a travelling pattern. That is a real periodic dynamic signal with a travelling appearance, and it is the strongest reading.

What is not shown: (i) a noise floor or a null: the same difference image with the excitation off, off the harmonic, in a region of the wire with no DW, or for a static wire, so that stripes of 1% in Fig. 5c can be assigned (the panel shows texture along the wire, including vertical stripes, with a similar amplitude at the frame edges); (ii) any second frequency, though the text says 352 MHz to 4.93 GHz were applied and "results are shown here for only one value of each", so there is no k(f) relation or dispersion, which is what identifies a spin wave; (iii) that the waves are emitted by the imaged DW: the paper itself says that waves on neighbouring DWs move towards the DW and concludes that it is "instead imaging the SWs arising from the neighboring DWs … outside the field of view, and that no SW is emitted from one of two DWs" (D-03), which, if taken as written, means that the wave seen next to the imaged DW is not emitted by it; (iv) the periodic contrast also contains the DW's own oscillation (DW displacement gives a dipolar contrast in a difference image at the drive frequency), which cannot be separated from a wave in a single frame series. The abstract says emission and propagation were demonstrated; the body says that the origin of the wave is uncertain.

**Literature.** Emission of spin waves by driven vortex cores, with the wave propagation imaged by time-resolved STXM and a wavelength that is tuned by the driving frequency, has been reported in antiferromagnetically coupled layers [C-013, abstract read in Phase 7; the abstract does not cover DWs, whose emission the paper supports with other references that were not opened]. Note that the cited work gives exactly the λ(f) series that Fig. 5 lacks. Imaging of spin waves in curved nano-objects with time-resolved STXM combined with simulation and a dynamic-matrix model has been done [C-004, abstract read], using simulations to identify modes, which is the step missing here.

**Alternatives.** Driven DW oscillation contrast; non-propagating standing modes of the wire segment at the drive frequency (a segment of the 245 nm wire has discrete modes); noise and drift with periodic pickup (the 1056.61 MHz drive is a harmonic of the ring frequency, and any residual periodic modulation of the beam or of the camera would also lock to it); neighbouring-DW sources (the paper's own proposal).

**Standard practice.** A propagating-wave identification normally shows a frequency series (k against f), a noise or null control, and a simulation of the modes at the frequency used (P-13, P-6, P-28).

**Strongest reading.** A periodic dynamic contrast with a spatial period of about 170 nm and a phase pattern that progresses along the wire was imaged at 1.057 GHz next to a DW; its identification as emitted, propagating spin waves is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; Sec. 3.4 p. 16; C-004
- **Would settle it:** the same difference analysis at several harmonics (λ against f), with the excitation off as a null, on a wire with a single DW and a segment far from any DW.
- **Summary:** A periodic travelling contrast is shown; emission by the imaged DW is not, and the paper itself doubts it.

### D-02: Wave moves away from the DW by one wavelength per period

**Claim (verbatim).** "Longitudinal cross-sections of the latter (Figure 5d) clearly show that the wave moves away from the DW by one wavelength 170 nm over one period, as expected for the emission of spin waves." (Sec. 3.4, p. 16; Fig. 5d)

**Internal evidence.** "One wavelength 170 nm over one period" holds for any travelling wave: λ f = v is the definition of the phase velocity, so it is not a test of emission. What Fig. 5d can show is the direction of phase motion on each side of the DW, which the figure draws with hand-drawn lines; the lines are not independent of the reader's choice of which maximum to follow, and the six traces share the same noise-like background. The wavelength reading (mean 171 nm, standard error about 5 nm) agrees with 170 nm. The paper's next paragraph says that for the neighbouring DWs the waves "seem to move towards the DW", so "moves away from the DW" is not the general finding.

**Literature.** Not applicable. **Alternatives.** As D-01 (i), (iv).

**Standard practice.** A fit of the phase against position and time with an uncertainty instead of guide lines (P-11, P-23).

**Strongest reading.** A periodic pattern of period about 170 nm shifts along the wire by about one period per RF period; its direction relative to the DW is not firmly shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5d; Sec. 3.4 p. 16
- **Would settle it:** a space–time phase fit for each side of the DW with its uncertainty.
- **Summary:** The period is consistent; "away from the DW" and "emission" do not follow from λ = v/f.

### D-03: Waves seen come from neighbouring DWs; none is emitted by one of two DWs

**Claim (verbatim).** "We believe that we are instead imaging the SWs arising from the neighboring DWs (say, labeled n − 2, n and n + 2), outside the field of view, and that no SW is emitted from one of two DWs." (Sec. 3.4, p. 16)

**Internal evidence.** Nothing is shown for the neighbouring DWs or their sources: they are outside the field of view and no wider image is given. The statement that waves "seem to move towards the DW" at the neighbouring DWs ("we have checked") has no figure. The conclusion ties together three statements that are not independent: waves on both sides of DW n (D-01), the neighbours' phase motion, and a one-sided band gap (D-05, not shown). Taken at face value it also conflicts with the abstract's "spin-wave emission" and with D-02's "away from the DW". **Defence considered in Phase 7.** The authors can reply that the sentence is hedged ("We believe"), that a simulation "confirmed" the one-way band gap, that the details are deferred to Curci et al. 2027, and that waves emitted by walls n − 2, n and n + 2 are still emission by DWs, so the abstract stands. The review's answer: the reply rests on two things the paper does not show (the simulation and the neighbouring walls), and the same section first says Fig. 5b is "illustrating the emission of spin waves from an oscillating DW" and then that "no SW is emitted from one of two DWs" (Sec. 3.4, p. 16), so for the wall actually imaged the paper itself gives two incompatible readings. The rating stays Major because the headline word "emission" then has no data behind it for any wall in the field of view; the narrowing to propagation next to a wall is carried by D-01.

**Literature.** Non-reciprocal spin-wave dispersion in curved systems is predicted and has been observed in nanotubes [C-004, abstract; Otálora 2016, record only]. These are tubes, and the paper itself notes that the wire case differs.

**Alternatives.** Emission by the imaged DW with a reversed phase relation (D-04); standing-wave patterns; waves from the contacts. Nothing in the paper excludes these.

**Standard practice.** A source assignment needs a larger field of view or a simulation of the wave field with the DWs in place (P-8, P-28).

**Strongest reading.** A hypothesis of the authors.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.4 p. 16; Fig. 5 field of view
- **Would settle it:** images of two adjacent DWs and their neighbours in one field of view, or the simulated wave field at 1.057 GHz for the actual DW sequence.
- **Summary:** An explanation for the observed direction with no data on the sources it names.

### D-04: "Backward propagation is not possible" because phase velocity is positive

**Claim (verbatim).** "However, backward propagation is not possible as what is observed with an ac excitation is the phase velocity, which is always positive." (Sec. 3.4, p. 16)

**Internal evidence.** An argument only. With excitation at ω > 0, a wave exp[i(kx − ωt)] has a phase velocity ω/k whose sign is the sign of k: waves travelling to the left have negative phase velocity and the paper itself reports waves on both sides of the DW (D-01, "SWs are seen on either sides of the DW", k switched to its opposite), so a phase velocity of one sign only is not what the paper describes. Separately, a stroboscopic image gives the phase motion, not the direction of energy flow, which is the sign of the group velocity dω/dk; the two have the same sign for forward waves and opposite signs for backward waves. **Defence (added in Phase 7).** The authors can reply that the system is in the Damon–Eshbach geometry that the paper describes on p. 15 (magnetization azimuthal, k along the axis, perpendicular), where dipole-exchange waves are forward waves, and that "always positive" is meant in a frame fixed on the emitter (the phase moves away from it). For forward waves that reply is sound: phase fronts moving towards a wall then cannot have left that wall. I do not dispute it for forward waves, and the paper's wording is loose rather than wrong. What the paper does not give is the dispersion of this wire (the band gap of D-05 is not shown), so it is not shown that the waves are forward, nor which sign of dω/dk applies on each side of a wall with a one-way gap. The paper cites a spin-wave textbook for the Damon–Eshbach discussion [C-015, record only]; the statements here about forward and backward waves are my own reasoning from the wave equation, not from an opened source, and are marked as such.

**Literature.** None opened. **Alternatives.** A one-way dispersion in the wire (the paper's own band-gap proposal) would make the observed phase direction depend on the sign of k.

**Standard practice.** The direction of energy flow is inferred from the dispersion (the sign of dω/dk), from the decay of the amplitude away from the source, or from a source-free control (P-28).

**Strongest reading.** If the waves are forward waves, as is usual in the Damon–Eshbach geometry, phase motion towards a wall argues against emission by that wall; that the waves are forward is not shown for this wire. Severity lowered from Major to Minor in Phase 7: the paper offers this step as part of an explanation introduced with "We believe" (D-03, Sec. 3.4 p. 16), the argument holds for the usual forward waves, and any narrowing of the headline claim that follows from the explanation is carried by D-01 and D-03.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.4 p. 16
- **Would settle it:** the simulated dispersion ω(k) (with its sign of dω/dk) for the wire in the circulation sequence used, compared with the observed λ at the drive frequency.
- **Summary:** Sound for forward waves; the forward character of the waves in this wire is not shown, and "always positive" is loosely worded.

### D-05: Simulated band gap for one propagation direction

**Claim (verbatim).** "We have confirmed with micromagnetic simulations using the TetraX software … that a band gap is indeed open for one direction of propagation" (Sec. 3.4, p. 16)

**Internal evidence.** No simulation is shown: no parameters (material constants, geometry, mesh), no dispersion plot and no wave field. The paper defers: "A more detailed analysis will be provided elsewhere (Curci et al., 2027)", an entry with no venue. The claim carries the argument of D-03.

**Literature.** TetraX (Körber et al. 2021a, cited by the paper, not looked up) is a dynamic-matrix code for exactly this kind of calculation; the claim cannot be assessed.

**Alternatives.** Not applicable.

**Standard practice.** A simulation used as confirmation is shown (P-10, P-2).

**Strongest reading.** Not determinable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.4 p. 16
- **Would settle it:** the TetraX dispersion for the stated wire, with parameters.
- **Summary:** The simulation is not shown and is deferred to an unavailable paper.

## Group D summary

- Verdicts: 0 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
