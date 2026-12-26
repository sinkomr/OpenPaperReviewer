# Group C: Spectral light soaking and the crossover (batch B, Fig. 3)

### C-01: Dark current +60 % after 455 nm and +208 % after 365 nm

**Check.** Fig. 3a (300 dpi, +/- 10 percentage points): at 1.0 V, 455 nm about +58 %, 365 nm +208 % (error bar about +/- 8 %); at 0.5 V, 455 nm about +79 % and 365 nm about +372 % (bar about 260 to 480 %); at 0.7 V (second series) 365 nm about +165 %. The values quoted in the text are those of the 1.0 V series and agree. The dependence of the size on the read voltage (165 to 372 % for 365 nm) shows that "the change of the dark current" is not one number. The error bars are standard errors over a +/- 0.03 V window of one sweep, not repeat uncertainties.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Values at 1.0 V read from Fig. 3a agree; size depends on read voltage.

### C-02: Potentiation sets in between 2.45 and 2.73 eV

**Claim (verbatim).** "so that the potentiation sets in at a photon energy between 2.45 (505 nm) and 2.73 eV (455 nm) for this batch" (Sec. 3.2, p. 5)

**Internal evidence.** At 1.0 V the 530 and 505 nm points are about -10 % and 0 %, below the paper's 20 % noise level, so the threshold sits between 2.45 and 2.73 eV. At 0.5 V, however, the 530 nm and 505 nm points read about +32 % and +44 % (bars reaching about 0 to 70 % and 0 to 85 %), and at 0.7 V the 505 nm point is about +20 %. The threshold is therefore read-voltage dependent and could lie near 2.3 eV. The 20 % drift criterion is taken from a dark series, and the exposures were cumulative in order of increasing photon energy, so what is seen at 455 nm includes the preceding exposures (the paper says so). Flux or dose per LED is not stated.

**Strongest reading.** In one batch B device, cumulative exposures raised the dark current read at 1.0 V beyond the noise level at 455 nm (2.73 eV) but not at 505 nm (2.45 eV); the onset lies between about 2.3 and 2.73 eV depending on the read voltage.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, p. 6
- **Would settle it:** the same sweep with equal photon doses per exposure, in randomised order, with a reset between exposures, read at a fixed voltage.
- **Summary:** Holds for the 1.0 V series; the 0.5 V series shows +32 to +44 % at 530 and 505 nm, and exposures were cumulative.

### C-03: 1450 nm light erases the potentiated dark current faster than rest

**Claim (verbatim).** "after the 365 nm exposure, 50 min in the dark only bring the dark current from 208 % to 144 %, while 40 min of 1450 nm light then bring it to 66 % and further exposures back to −6 %, which shows that low-energy photons actively erase the potentiated state rather than simply leaving it to relax" (Sec. 3.2, p. 5-6)

**Internal evidence.** Fig. 3b (300 dpi): +208, +174 (after 20 min of dark), +144 (after 50 min of dark), +66 (40 min of 1450 nm), +29 (20 min more), -6 % (30 min more). Rough first-order rates from the bars: in the dark about 0.009 and 0.006 per minute; under 1450 nm about 0.02 per minute (144 to 66), about 0.04 per minute (66 to 29), then below zero. The loss under 1450 nm is therefore about two to six times faster than the preceding relaxation in first-order terms (in absolute points per minute, about 2.0 against 1.0 during the preceding 30 min of dark rest: about twice), and it continues to 6 % below the initial dark current. One device, one run, no concurrent dark control after the same history; relaxation is not exponential, which makes a time-matched control desirable. The paper itself allows an "optical or photothermal" cause (p. 7), which is still an effect of the light.

**Literature.** None needed for the observation.

**Alternatives.** Heating by the 1450 nm LED; slower non-exponential relaxation; read-voltage cycling. Heating would still be a light-induced erasure, which is what the claim says.

**Strongest reading.** Exposure to 1450 nm light accelerated the loss of the potentiated dark current by about a factor two (absolute) to six (first-order) compared with the preceding dark rest, in one device.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 3b shows a loss rate under 1450 nm about two times (absolute) or two to six times (first-order) that of the dark rest, ending below the initial value, in one device and one run.

### C-04: Spectrally resolved light soaking: short wavelengths potentiate, low-energy light erases

**Claim (verbatim).** "Spectrally resolved light soaking shows that short wavelengths potentiate while low-energy light erases." (Abstract; Sec. 3.2; Conclusions)

**Internal evidence.** The spectrally resolved measurement is Fig. 3a,b: dark current of one batch B device read at 0.5 to 1.0 V after cumulative 5 min exposures in order 1450, 850, 660, 530, 505, 455, 365 nm, with an erase sequence after 365 nm (C-01, C-02, C-03). The synaptic weight of the title is the zero-bias photocurrent; it was not spectrally resolved in either batch (batch A: two wavelengths; batch B: 455 nm only, Fig. 5a,b). The dark-current increases at 455 and 365 nm and the 1450 nm erasure are robustly shown in this one device. Low-energy light also lowered the dark current from the initial state by about 20 to 30 % at 660 and 850 nm in all three series (Fig. 3a), at or just beyond the paper's 20 % noise level, which the text treats as not significant. The statement that low-energy light "erases" is shown after a 365 nm exposure only. In batch A the only long-wavelength test is 455 nm, which depresses; in batch B 455 nm potentiates (B-03).

**Literature.** Light soaking in CIGS-type and chalcopyrite photovoltaics shows persistent changes whose photon-energy threshold is tied to the band gap (C-002, a related preprint by the authors of [10]); that is about a different material and not a test of this claim.

**Alternatives.** The history confound of cumulative exposures (acknowledged, p. 5); differences in dose per LED (not stated); read-voltage-dependent dark-current changes that need not track the zero-bias photocurrent.

**Standard practice.** To say that wavelength sets the sign of the synaptic weight, the zero-bias photocurrent should be tracked across the spectrum, with equal doses and reset between exposures (P-6, P-7, P-13).

**Strongest reading.** In one batch B device, the dark current read under bias rose after cumulative exposures at 2.73 and 3.40 eV and fell under 1450 nm light after the 365 nm exposure. The zero-bias photocurrent was not resolved spectrally.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,b, p. 6; Fig. 5a,b, p. 9; Sec. 3.2, p. 5
- **Would settle it:** zero-bias photocurrent trains at five or more wavelengths at equal dose, in random order with a reset between, on several devices of each batch.
- **Summary:** Shown for the dark current in one device with cumulative exposures; the zero-bias photocurrent is not resolved spectrally.

### C-05: Retention from minutes to tens of minutes

**Check.** Fig. 5b: 40 % of the 455 nm-induced photocurrent change remains after about 5 min, about 2 % after 20 min (batch B, zero-bias read); Fig. 3b: the 365 nm-induced dark-current change is still +144 % after 50 min. The statement is conservative for the dark current. Retention at zero-bias read in batch A (the data of Figs 1 and 2) is not measured; the first pulses of repeated runs in Fig. 2 suggest recovery within minutes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Retention figures in Fig. 3b and Fig. 5b agree with the statement; batch A retention is not measured.

### C-06: Same behaviour in both batches except the crossover, attributed to defect population

**Claim (verbatim).** "In both batches, the shortest wavelengths potentiate and low-energy photons depress or erase, and in the end only the position of the crossover does change from one batch to the other, which we attribute to differences in the defect population of the interface between fabrication runs." (Sec. 3.2, p. 6; Abstract)

**Internal evidence.** The comparison pairs different measurements: batch A is the zero-bias photocurrent at two wavelengths (365 and 455 nm), batch B the dark current at seven wavelengths and the zero-bias photocurrent at 455 nm. The paper concedes (p. 6) that for batch B "only the sign of the change at 455 nm was measured" for the photocurrent and that the crossovers "do not need to exactly coincide". "Low-energy photons depress or erase" is shown in batch A only by the 455 nm result (2.73 eV, the energy that potentiates in batch B), and in batch B only after 365 nm exposure. The crossover for batch A is bracketed by two wavelengths only (between 2.73 and 3.40 eV, a 0.67 eV interval). No measurement of the defect population (C-V, admittance, DLTS, photoluminescence), of the layer composition (Mg fraction "not known precisely") or of any fabrication parameter differing between batches is offered; the batches are described as having "the same stack" (p. 2). The paper states that "we are not yet capable of fully controlling the defects at the interface" and, for the vacancy identification, that it "is still just a hypothesis" (p. 8). Yet the abstract states the cause as a conclusion ("the crossover being set by the defect population of the interface") and the text draws the consequence that "the crossover can be better controlled by controlling the interface during fabrication".

**Literature.** Metastability thresholds in related PV materials depend on the band gap and on the defect (C-001, C-002), but nothing in them speaks to these batches.

**Alternatives.** Differences in ZnMgO composition and thickness, in Se crystallinity or thickness, in the interface cleanliness or the MoO3/Au contact, in the LED, in the sample age (batch A and B dates are inconsistent as printed, p. 2), in the measured quantity and in the protocol, would each shift an apparent crossover. None is separated from a defect-population change.

**Standard practice.** To attribute a batch shift to a defect population: devices with a deliberate interface variation (window composition or an interlayer) and a defect measurement correlated with the crossover (P-8, P-12, P-13). The paper lists finer mapping and temperature-dependent rates as future work.

**Strongest reading.** Batch A (zero-bias photocurrent) and batch B (dark current and zero-bias photocurrent at 455 nm) respond differently to 455 nm light, and the paper proposes that the batches differ in interface defects. The attribution is not tested.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Sec. 3.2, p. 6 and p. 8; Sec. 2, p. 2; Sec. 4, p. 14
- **Would settle it:** a controlled series of devices in which a candidate interface parameter is varied deliberately, with the crossover mapped on each at fine wavelength spacing and a direct interface-charge measurement.
- **Summary:** The batches differ at 455 nm; the cause (defect population) is proposed, not tested, yet stated as a conclusion in the abstract.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02 (D-05), C-04 and C-06 (B-03), C-03 (E-08)
- Registry changes made in this phase: none
