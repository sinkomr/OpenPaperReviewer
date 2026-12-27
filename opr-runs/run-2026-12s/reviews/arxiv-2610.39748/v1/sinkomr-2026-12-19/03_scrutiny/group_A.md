# Group A: Measurement foundations and DOS conversion

### A-01: Photoemission and insulators

**Check.** Charging of insulators in UPS is a standard difficulty, and the source the paper cites states it ("eliminating the charging effects at the surfaces is essential but is very difficult", Ref. 10 abstract, C-001). The statement is background, and the paper itself goes on to use photoemission, so "unsuitable" is a generalisation, not something the work relies on.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard background, consistent with the cited source.

### A-02: Low-energy photons suppress charging

**Claim (verbatim).** "Low-energy photons suppress sample charging and photoinduced damage by substantially reducing primary and secondary electron emission compared with conventional UPS." (p. 2)

**Internal evidence.** Asserted. The only support is Ref. 15, an unrefereed preprint by the same group. No measurement in this paper shows charging against photon energy or flux.

**Literature.** Ref. 15 was read at abstract level only (C-013, Crossref record with the DOI as the paper gives it); the abstract concerns in-gap states in polyethylene films and a charging simulation and says nothing about photon energy and charging; the body was not read. Ref. 14 (Sato et al., C-008) describes the HS-UPS method and its sensitivity range (about 10²² to 10¹⁵ cm⁻³ eV⁻¹) but its abstract says nothing about charging.

**Alternatives.** Lower photon energy lowers the electron yield, but the charge that builds up on an insulator also depends on the yield from the substrate and on conduction; the paper does not say which dominates.

**Standard practice.** A test of charging in the spectra themselves: spectral shift or intensity against time and flux (P-24).

**Strongest reading.** In general, lower photon energy gives less photoemitted charge. That it suffices to avoid charging of a 100-nm film is not shown by the paper or by a source that was opened.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 2, no measurement; C-013 abstract does not address it
- **Would settle it:** Ref. 15's own charging test, or spectra of the film taken at two photon fluxes showing no shift.
- **Summary:** Rests on a same-group preprint whose abstract does not address it; body not read.

### A-03: HS-UPS on the 100-nm film

**Claim (verbatim).** "HS-UPS suppressed sample charging even for the 100-nm-thick film and clearly detected weak in-gap states in SiO₂." (p. 3)

**Internal evidence.** Fig. 2 shows one HS-UPS spectrum at 7.7 eV: a single peak at 7.1 ± 0.1 eV binding energy and a tail to about 4–5 eV, on a linear axis with arbitrary scale. That a spectrum with a finite, structured shape was obtained is shown. That charging was absent is not tested: no repeat, time dependence, flux dependence, or comparison with the Kelvin-probe value (SM p. 1 gives none) is shown. "Weak" is not shown either: on the linear scale the peak is as tall as the valence-band peaks of Ref. 18, and its relative scale is set by an undescribed normalisation.

**Literature.** Ohta et al. (Ref. 9, C-002) used UPS on SiO₂/Si with variable photon energy and the paper says they attributed the signal of the 32.8-nm film mainly to filled surface defect states; this agrees in kind with finding in-gap occupied states. The abstract I read does not state that.

**Alternatives.** (i) The peak at 7.1 eV binding energy with hν = 7.7 eV has a kinetic energy of 7.7 − 7.1 = 0.6 eV, the same as the fixed final-state energy used for CFS-YS (0.54 eV, SM p. 1). A feature at low kinetic energy can be the secondary-electron peak, not a DOS feature (Q-12). (ii) Photoemission from the Si substrate through 100 nm of oxide (Q-3). Nothing in the paper excludes either.

**Standard practice.** Two photon energies, so that a DOS feature stays at one binding energy and a secondary-electron feature stays at one kinetic energy (P-24, P-18).

**Strongest reading.** HS-UPS of the film gives a measurable low-kinetic-energy emission feature between about 4 and 7.7 eV below the vacuum level, consistent with, but not alone proof of, occupied in-gap states.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, p. 3
- **Would settle it:** HS-UPS at a second photon energy (e.g. 6.5 eV) and a charging test (spectrum against time and flux).
- **Summary:** A spectrum was obtained; absence of charging and the "weak in-gap state" reading are not tested.

### A-04: CFS-YS signal-to-noise

**Check.** The statement is cited to Refs. 13 and 15. The abstract of Ref. 13 (C-003) says the same group proposes CFS-YS as more reliable than derivative PYS for in-gap states of organic semiconductors; it does not state a signal-to-noise comparison with HS-UPS, and the abstract of Ref. 15 (C-013, polyethylene films) does not address it either. This paper does not compare the two techniques on one sample (Fig. 2 is linear and in arbitrary units, Fig. 3 logarithmic).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: pp. 2–4, no comparison on one sample; C-003 abstract only; C-013 abstract does not address it
- **Would settle it:** The text of Refs. 13 and 15, or HS-UPS and CFS-YS on the same film with noise floors compared.
- **Summary:** Cited to sources not opened in full; not tested here.

### A-05: Energies relative to the vacuum level

**Claim (verbatim).** "CFS-YS determines the absolute energies of these states relative to the vacuum level" (p. 3)

**Internal evidence.** In CFS-YS the final kinetic energy (0.54 eV) is fixed and hν is scanned, so a binding energy of hν − 0.54 eV relative to the vacuum level follows if the kinetic-energy reference is the sample's own vacuum level. The SM (p. 1) gives the sample bias (−50 V) but not how the vacuum level of a 100-nm insulating film is established, nor its uncertainty. The three spectra of the annealed sample and after 100 V and 200 V irradiation share a sharp common edge at 2.1 ± 0.1 eV (Fig. 3, read at 300 dpi), so no relative shift larger than about 0.1 eV between them is resolved; this is evidence against a rigid shift from surface charging (Q-5). The shift of the substrate Fermi-level arrows by about 0.4 eV after annealing is not explained.

**Literature.** Ref. 10 (C-001, abstract) reports that charging of an irradiated insulator gives a parallel shift of a whole UPS spectrum, which is the failure mode to exclude. The paper cites Refs. 16 and 17 for the technique.

**Alternatives.** A shift of the whole axis by surface potential, common to all spectra, would not show in the comparison above.

**Standard practice.** An independent vacuum-level or work-function check on the film, with its uncertainty (P-5, P-24).

**Strongest reading.** Relative energies between the annealed and irradiated spectra are consistent to about 0.1 eV; the absolute energy scale of an insulating film has no stated uncertainty.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, SM p. 1, Fig. 3; C-001
- **Would settle it:** The Kelvin-probe surface potential after irradiation, and the vacuum level determined from the low-energy cutoff.
- **Summary:** Principle sound; absolute energy reference on the film has no stated uncertainty.

### A-06: Direct observation of occupied in-gap states

**Claim (verbatim).** "directly ... determined the in-gap DOS of amorphous SiO₂ using constant-final-state photoelectron yield spectroscopy (CFS-YS)" (Abstract)

**Internal evidence.** Two spectroscopies of the same film show emission from below the vacuum level at energies within the gap: HS-UPS (Fig. 2) and CFS-YS (Fig. 3), with the CFS-YS pristine DOS falling from 10¹⁹ at 7.8 eV to 10¹² cm⁻³ eV⁻¹ at 3.8 eV (reading ±0.15 decade). The p. 5 conclusion states "occupied in-gap states", and the Introduction says that CFS-YS "probes only occupied states", so the occupied-only limit is stated. The text of the abstract sentence omits "occupied", but the next sentence restores it.

**Literature.** Earlier UPS and PYS work saw filled in-gap defect states in thermal oxide (Refs. 9 and 11, as the paper describes them; Ref. 11's record only, C-010). The result agrees in kind.

**Alternatives.** Substrate emission through the oxide and an energy-reference error are not excluded (A-03, A-05). For states below about 5 eV the substrate valence band, whose top lies near the Fermi-level arrows at 4.3–4.7 eV, is not a candidate except at its edge; the plateau at 5.5–7.8 eV could include it. This is speculation: the thickness dependence would show it.

**Standard practice.** Photoemission of occupied states is a direct probe of those states; two techniques that fail differently agree here (P-13).

**Strongest reading.** Occupied in-gap states of the film, with a steep decrease of the signal below about 5.5 eV, were observed directly by photoemission.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3
- **Summary:** Occupied in-gap emission seen by two techniques; substrate contribution at 5.5–7.8 eV not excluded.

### A-07: Quantitative absolute DOS

**Claim (verbatim).** "quantitatively determined the in-gap DOS of amorphous SiO₂" (Abstract)

**Internal evidence.** The DOS axis in cm⁻³ eV⁻¹ (Figs. 3, 4, S1, S3) comes from the procedure on SM p. 2. (i) The MAES spectrum of a 0.6-nm SiOₓ layer on Si(111) (Ref. 18) is scaled so that its integral from the VBM to VBM + 4.2 eV equals that of a calculated α-quartz DOS (Ref. S6). This sets the absolute scale from a crystalline calculation applied to an ultrathin, surface-sensitive, non-stoichiometric layer. (ii) A PYS curve of a 40-nm thermal oxide from another laboratory (Ref. 11) is digitised, spline-smoothed and differentiated. (iii) CFS-YS is scaled onto that DPYS curve over about 7.5–4.3 eV, and the DPYS onto the MAES curve near 10 eV. Fig. S1 shows that CFS-YS and DPYS differ in shape in the overlap: the CFS-YS shoulder near 6.5 eV is absent from the smooth DPYS, and the slopes diverge below about 5 eV (the paper says the same in p. 4, B-07). From Fig. S1 (150 dpi) the offset between the two curves in the overlap is about ±0.3 decade, so the scale factor is ambiguous by a factor of about 2–3 from that alone. No uncertainty is stated for the absolute scale. The paper itself writes that DOS estimated by differentiating PYS "is qualitative" (p. 2) and attributes part of the 7× disagreement in Fig. 5 to "uncertainty in the absolute DOS" (p. 5). How a yield becomes a volume density, with what probing depth, is not stated.

**Literature.** The abstract of Ref. 13 (C-003, same group, organic semiconductors) says that derivative PYS can misestimate the DOS of in-gap states because of a biphotonic signal; it is a different material and the abstract only, so it is a caution and not a finding about SiO₂. Ref. 18 and Ref. 11 were reached as records only (C-011, C-010), so what they show was not checked, only how the paper uses them.

**Alternatives.** The absolute scale could be off by more than the visible mismatch through the surface-versus-bulk sensitivity of MAES against CFS-YS, the difference between α-quartz and amorphous films, and the difference between the 40-nm oxide of Ref. 11 and the 100-nm film.

**Standard practice.** An uncertainty on the absolute scale with its components (P-3, P-4); the stitching result shown for a range of scaling windows and smoothing choices (P-11); an independent absolute calibration (P-5).

**Strongest reading.** The spectra give the shape of the occupied in-gap DOS over about seven decades, and the ratios between spectra (annealed against pristine, irradiated against annealed) are independent of the scale. The absolute values in cm⁻³ are approximate, with an uncertainty that the paper does not give and that the visible mismatch alone puts at a factor of 2–3 at least.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SM p. 2, Fig. S1, p. 2, p. 4, p. 5
- **Would settle it:** A propagated uncertainty of the stitching (vary scaling windows, spline smoothing, alignment), and one independent absolute calibration of the CFS-YS scale, for instance on a sample with a known defect density.
- **Summary:** Absolute scale rests on a stitched, digitised curve from another laboratory with no stated uncertainty.

### A-08: Detection limit against DPYS

**Claim (verbatim).** "The CFS-YS detection limit was approximately two and four orders of magnitude lower than that of DPYS in Figures S2(a) and S2(b), respectively, demonstrating the higher sensitivity of CFS-YS." (p. 4)

**Internal evidence.** Fig. S2 plots both on arbitrary axes and the comparison depends on the alignment: aligned at the onset the gap is about 10², aligned at VBM = 10.3 eV it is about 10⁴ (arrows in the figure). The factor therefore is not a measured property, since it changes by two decades with a choice. The direction is clear in both panels: the CFS-YS curve extends to lower relative intensity. The DPYS is from another film and another instrument, differentiated from a digitised curve.

**Literature.** Ref. 11 record only (C-010).

**Alternatives.** Differentiation adds noise to DPYS, so part of the difference could belong to the differentiation of the published PYS.

**Strongest reading.** CFS-YS reaches lower relative intensity than the published DPYS, by 2 to 4 orders depending on the energy alignment.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2
- **Would settle it:** Both techniques on the same film with the same normalisation.
- **Summary:** Direction clear; the 10²–10⁴ factor depends on an arbitrary alignment.

## Group A summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: A-03, A-06, A-07
- Registry changes made in this phase: none
