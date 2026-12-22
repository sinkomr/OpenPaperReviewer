# Group B: Raman and interface chemistry

### B-01: second-order Ge features

**Check.** Fig. 1d-f show bands near 351 and 378 cm-1 in all three spectra, including pristine Ge.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1d-f
- **Summary:** Two bands near 351 and 378 cm-1 are visible in all three panels.

### B-02: Raman distinguishes the interfaces

**Claim (verbatim).** "the directly bonded sample exhibits a distinct broad feature around ~400 cm-1 (Fig. 1(e)) that is absent in the other samples" (p. 5, Fig. 1e; abstract)

**Internal evidence.** The raw trace in Fig. 1e keeps intensity up to about 420 cm-1 where the traces in 1d and 1f have fallen to background; Fig. 1c shows the same. The fitted component depends on a background that differs from 1d and 1f, but the difference is visible without the fit. One sample of each kind (see C-11).

**Literature.** No outside source is needed for the observation.

**Alternatives.** Broad luminescence or disorder background could raise the region; this affects the assignment (B-03) more than the observed difference.

**Standard practice.** Repeat spots and samples would show reproducibility (P-9).

**Strongest reading.** The measured bonded-sample spectrum differs from the other two near 400 cm-1.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c, 1e
- **Summary:** Extra intensity near 400-420 cm-1 is visible in the raw bonded-sample trace.

### B-03: 400 cm-1 mode confirms Si-Ge bonding

**Claim (verbatim).** "The unique peak around 400 cm-1 (Fig. 1(e)) is attributed to the vibrational signature of Si-Ge bonds,25 thereby confirming the formation of direct bonding" (p. 5; restated p. 13)

**Internal evidence.** The component exists only in the fit of Fig. 1e, drawn over a straight background while 1d and 1f use a curved one; no parameters are given. No estimate shows that about one bonded monolayer under 205 nm of Si gives a detectable mode. Here "headline" is no: the abstract says only that Raman distinguishes the configurations, which B-02 covers.

**Literature.** Alonso and Winer [C-007] place the Si-Ge optic mode near 400 cm-1 in Si1-xGex alloys of 0.28 ≤ x ≤ 0.77, i.e. a volume with many Si-Ge bonds. Ref. 25 [C-012] could not be read.

**Alternatives.** (a) An intermixed SiGe layer of finite thickness after 400 °C (would change what the bonded interface is); (b) background shape and fit freedom; (c) disorder-activated or second-order scattering. None is tested.

**Standard practice.** A vibrational assignment needs a consistent background and a signal-size argument (P-12).

**Strongest reading.** The bonded sample shows extra Raman intensity where a Si-Ge alloy mode would appear.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e; C-007
- **Would settle it:** Raman with identical background treatment on several spots, plus thickness or wavelength dependence, or STEM-EELS showing the Si-Ge intermixed depth.
- **Summary:** A mode near 400 cm-1 is a Si-Ge mode in alloys; interface monolayers as its source are not shown.

### B-04: absence of mode shows separation

**Claim (verbatim).** "The absence of the broad feature around ~400 cm-1 for the Si/Al2O3/Ge sample (Fig. 1(d)) indicates that the top Si layer and the bottom Ge are physically separated" (p. 5)

**Internal evidence.** The inference rests on the assignment in B-03 and on non-detection with no stated detection limit.

**Literature.** Ref. 17 [C-010] is a Si/MgCdTe study; its abstract does not address this Si/Ge interface.

**Alternatives.** Si-Ge bonds through pinholes would be too few to detect.

**Standard practice.** Structural imaging is the direct test.

**Strongest reading.** The process places Al2O3 between the layers by design; the Raman result is consistent with that.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-03
- **Basis:** paper: Fig. 1d
- **Would settle it:** Cross-section TEM of this grafted sample.
- **Summary:** A missing weak mode does not show physical separation.

### B-05: minimal carbon at grafted interface

**Claim (verbatim).** "The C 1s spectrum exhibits a weak signal, indicating minimal carbon contamination at the interface." (SI p. 6, Fig. S7a)

**Internal evidence.** Fig. S7a has a clear peak near 284.3 eV with signal-to-noise comparable to O 1s, unlike the pure noise of Fig. S8a. The axis is arbitrary, so the amount cannot be read.

**Literature.** None needed.

**Alternatives.** Carbon from the PDMS transfer, ALD precursor or air exposure would sit exactly at this interface and could shift potentials.

**Standard practice.** "Minimal" needs a number (P-8).

**Strongest reading.** The amount of carbon is unquantified; it is detected in the grafted sample and not in the bonded one.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S7a
- **Would settle it:** Carbon atomic fraction from sensitivity-factor-corrected areas at the grafted interface.
- **Summary:** Fig. S7a shows a strong, well-resolved C 1s peak and no quantification.

### B-06: Al2O3 dominates interface chemistry

**Claim (verbatim).** "the Al 2p peak further verifies the presence of the Al2O3 layer at the bonded interface. These results confirm that the intended Al2O3 layer dominates the interfacial chemistry." (SI p. 6, Fig. S7)

**Internal evidence.** Fig. S7c rises broadly from about 74 to 83 eV with no resolved peak; Al2O3 Al 2p is usually near 74-76 eV (recollection, not relied on). O 1s near 532 eV does not separate AlOx from SiOx, and Fig. 3a shows a large SiOx component.

**Literature.** None relied on.

**Alternatives.** Signal from Si or other background features, or charging.

**Standard practice.** A fitted peak with area is expected (P-5).

**Strongest reading.** Oxygen and possibly some Al are present at the grafted interface, as 5 ALD cycles would give.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S7c, Fig. 3a
- **Would settle it:** Longer-acquisition Al 2p with a fit, or EELS/TEM.
- **Summary:** Al 2p is a noisy broad hump with no resolved Al2O3 peak; SiOx is evident.

### B-07: dangling bonds passivated by Si-O

**Claim (verbatim).** "the dangling bonds of the Si surface and the Ge surface are passivated through the formation of Si-O (See Fig. 3 (a))." (p. 11)

**Internal evidence.** Fig. 3a shows a broad SiOx component. Fig. 3b shows no Ge oxide. No electrical or state-density measurement is in this paper.

**Literature.** Ref. 13 [C-001] attributes passivation to both Si-O and Ge-O bonds and estimates the interface-state density from diodes; it is a different fabrication run.

**Alternatives.** The SiOx may come from air exposure of the membrane or from ion mixing during sputtering.

**Standard practice.** Passivation is an electrical property and needs an electrical test (P-6).

**Strongest reading.** Si-O bonding exists at the grafted interface; earlier diode work is consistent with passivation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, 3b; C-001
- **Would settle it:** Interface-state density (C-V or conductance) on this interface.
- **Summary:** Si oxide is seen; passivation, especially of the Ge side, is not measured here.

### B-08: traps greatly reduced

**Claim (verbatim).** "the traps induced by the imperfect Si-Ge bonding at the interface of the Si/Ge heterostructure have been greatly reduced" (p. 11)

**Internal evidence.** Nothing in the paper measures traps.

**Literature.** Ref. 13 [C-001] reports lower diode-derived D_it with 3-10 cycles than with direct bonding, for differently made samples; the sentence does not cite it.

**Alternatives.** Sputter-induced defects could dominate both.

**Standard practice.** A comparison needs both quantities.

**Strongest reading.** Earlier diode data suggest lower state density with an ALD interlayer.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 11
- **Would settle it:** C-V or conductance D_it on both interfaces.
- **Summary:** No trap measurement is made on either sample.

### B-09: no Ge-O because O prefers Si

**Claim (verbatim).** "The Ge-O bonds were not seen in Fig. 3(b) because oxygen tends to bond with Si rather than Ge.11" (p. 11)

**Internal evidence.** Fig. 3b is fitted with the d5/2-d3/2 doublet only, so non-detection stands. It sits uneasily with "double-side" passivation.

**Literature.** The abstract of ref. 11 [C-013] reports ribbon bonding with an amorphous passivating interlayer and does not mention oxygen preferring Si; the full text was not read. Ref. 13 [C-001] invokes Si-O and Ge-O bonds.

**Alternatives.** Preferential sputter reduction of GeOx by Ar+ would also remove Ge-O; not excluded.

**Standard practice.** A sputtered interface is a poor test for GeOx (P-13).

**Strongest reading.** No Ge oxide is detected after profiling.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 3b; C-001
- **Would settle it:** Ge 2p or angle-resolved spectra, which are more sensitive to GeOx.
- **Summary:** No GeOx component is visible; the cause is assumed.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03
- Registry changes made in this phase: none
