# Phase 3: Group A, ion source and deposition

### A-01: room-temperature synthesis

**Check.** Methods state deposition at room temperature without intentional heating (substrate temperature not measured); Fig. 2 shows superconducting films. Ref. 13 reports the same class of process [C-001], and ref. 14 reports about 30 °C ion-beam heating with this source model [C-002].

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Methods §1, Fig. 2; C-001
- **Summary:** Superconducting films deposited without intentional heating are shown.

### A-02: independent control of energy and flux

**Check.** This paper varies neither energy nor flux. The earlier characterization of the same source model (SPR-100) shows ion energy set by DC voltage and current by RF power [C-002], which supports the capability.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002; paper: Fig. 1a
- **Summary:** The capability is shown in the earlier source paper, not here.

### A-03: novelty of the source

**Claim (verbatim).** "Here, we introduce an energy-selective broad-beam ion source integrated with magnetron sputtering" (Introduction, p. 2)

**Internal evidence.** Methods §2 names a commercial source (SPR-100, Scion Plasma).

**Literature.** Ref. 14 [C-002] already describes this source model on the same magnetron model, with independent energy and flux control, a 5.8 eV FWHM and room-temperature growth (of AlN).

**Alternatives.** "Introduce" could mean introduce to NbN growth; that reading holds.

**Standard practice.** A priority statement should name the earlier description of the instrument (P-6).

**Strongest reading.** The paper applies a previously described energy-selective source to NbN.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-002; paper: Methods §2
- **Would settle it:** A statement of what differs from the source in ref. 14.
- **Summary:** The source was described before; its use for NbN is what is new here.

### A-04: ion energy width

**Claim (verbatim).** "The energy-selective source exhibits a significantly narrower energy distribution, with a full width at half maximum (FWHM) approximately 4% of that of the conventional source" (Results, p. 3, Fig. 1a)

**Internal evidence.** 5.8 eV / 135.4 eV = 0.043, as stated. Text and caption give 120 eV nominal energy; the selective peak sits near 129 eV.

**Literature.** Ref. 14 [C-002] reports the same 5.8 eV width at 120 V DC and 60 W RF. NbN films here were grown at 60 V and 20 W (Table 1).

**Alternatives.** The 5.8 eV value may be the earlier measurement reused; nothing in the paper says when or at what setting it was taken.

**Standard practice.** The distribution at the deposition setting is what matters for the films (P-11); it is not shown. The conventional source and its settings are not identified.

**Strongest reading.** At about 120 eV the source is far narrower than the comparison source. The width at the 60 V growth setting is not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a; C-002
- **Summary:** The ratio is right for the 120 eV setting shown, which is not the growth setting.

### A-05: energy and flux control shifts phase boundaries

**Claim (verbatim).** "Precise control of ion energy and flux shifts the phase boundaries, promotes FCC δ-NbN formation, and improves nitridation, crystallinity, and bonding." (Conclusion, p. 6)

**Internal evidence.** Every ion-assisted film used 20 W RF, 60 V, 200 mA (Table 1). Neither ion energy nor flux was varied. The comparison is source off against source on.

**Literature.** Ref. 14 [C-002] reports that switching on this source changes the magnetron discharge and raises deposition rate; ref. 13 [C-001] reports ion-assisted NbN with a different, broad source.

**Alternatives.** Source on also adds Ar/N2 plasma, activated nitrogen, changed target voltage and rate, and some heating; no measurement separates these from ion energy.

**Standard practice.** A claim about energy or flux control needs at least a series in one of them (P-11).

**Strongest reading.** Adding the ion source at one setting changes the phases and properties obtained at a given N2 setting.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1; C-002
- **Would settle it:** Films grown at several ion energies and fluxes at fixed N2, with deposition rate measured.
- **Summary:** Only source off versus on at one setting was tested.

### A-06: advantage over broad-energy ion methods

**Claim (verbatim).** "Compared to previous ion-assisted methods that rely on broad energy distributions, the narrow energy control in this work enables more efficient energy transfer and selective phase stabilization" (Results, p. 3)

**Internal evidence.** Fig. 1a compares energy distributions only. No NbN film was grown with the conventional source, and energy-transfer efficiency is not measured.

**Literature.** Ref. 13 [C-001] used a broad End-Hall source at room temperature on Si and reports δ-NbN with Tc up to 14.5 K at 240 nm, Tc above 14 K over 13–22% N2, and Hc2(0) about 32 T. The 14.8 K here is not clearly separated from that, given different chambers, criteria and no uncertainties.

**Alternatives.** Any gain over ref. 13 could come from chamber base pressure, N2 delivery, thickness or Tc criterion.

**Standard practice.** Needs a same-chamber comparison of broad and narrow sources at matched energy, flux and N2 (P-5).

**Strongest reading.** No narrower form of the comparative claim is established by the paper.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Results p. 3, Fig. 1; C-001
- **Would settle it:** NbN grown with both sources in one chamber at matched ion energy, current and N2.
- **Summary:** No broad-source film was made, and prior broad-beam work reaches a similar Tc.

### A-07: gas flows in Methods

**Claim (verbatim).** "During deposition, Ar (9 sccm) and N₂ (3 sccm) were introduced, resulting in a working pressure of 0.25 Pa." (Methods §1, p. 6)

**Internal evidence.** 3/(9+3) = 25% N2 (N2/Ar = 33%). Figures and Table 1 report 5, 8, 10 and 17% N2; no film at 25% is shown. The percentage is never defined and no other flows are given.

**Literature.** Not needed.

**Alternatives.** The line may give a base recipe that was then varied, or the percentages may include ion-source gas; the paper says neither. In the authors' favour, Figs. 1b, 2 and Table 1 label the films consistently and p. 3 states that pairs were grown under otherwise identical conditions, so a corrected per-film table would leave the comparisons standing.

**Standard practice.** Flows for each film are the central process variable (P-2).

**Strongest reading.** Cannot be taken as the flows used for the films shown.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods §1 against Fig. 1b, Table 1
- **Would settle it:** A table of Ar and N2 flows (magnetron and ion source) for every film.
- **Summary:** The stated flows give 25% N2, which matches no reported film.

### A-08: film thickness

**Check.** Captions of Figs. 1 and 2 state 250 nm films, and the Fig. 5 cross-sections with a 50 nm bar measure about 250 nm. No result shown is attributed to a 400 nm or 1 µm film.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: captions of Figs. 1, 2
- **Would settle it:** Thickness of each film.
- **Summary:** Methods thicknesses disagree with the 250 nm of the figures.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05, A-06
- Registry changes made in this phase: none
