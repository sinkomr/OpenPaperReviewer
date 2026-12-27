# Phase 1: Checklist and reference triage

## Part A: Checklist

No concerns were given (standard review), so there are no `user` items.

### Core cards (all seven apply; none dropped)

| Id | Question (short form; full wording in the card) | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and is it said where? | C-AVAILABILITY 1 | Data statement p. 16; all figures |
| P-2 | Is the analysis described well enough to repeat (peak fits, baselines, normalization, EDS profile integration)? | C-AVAILABILITY 2 | Figs. 1, 3, 4, 5; Methods pp. 13–15 |
| P-3 | Does each reported quantity carry an uncertainty and a stated way of obtaining it (peak positions, peak heights in Fig. 5c, Te:Mn ratio in Fig. 4f, XPS binding energies)? | C-UNCERTAINTY 1 | Abstract; Figs. 1, 3, 4f, 5c |
| P-4 | Are uncertainties carried into derived quantities (relative Te enrichment, time evolution, "markedly accelerated")? | C-UNCERTAINTY 2 | Fig. 4f; Fig. 5c; p. 10 |
| P-5 | Is the calibration of each instrument described (Raman wavenumber, XPS energy scale, EDS)? | C-UNCERTAINTY 3 | Methods pp. 14–15 |
| P-6 | Is there a control in which the claimed effect should be absent, and is it shown absent (capped film, Te reference, in-situ pristine film)? | C-CONTROLS 1 | Fig. 5d; Fig. 1d; Fig. 2; p. 12 |
| P-7 | Were steps taken against expectation shaping the data (spot choice, ordering of exposures, sample selection)? | C-CONTROLS 2 | Fig. 5a–c; Fig. 4 |
| P-8 | For each headline interpretation, is every ordinary alternative tested by a measurement (intrinsic modes, growth-related excess Te, laser heating, MnTe₂, substrate)? | C-CONTROLS 3 | Abstract; pp. 3–4, 9–12 |
| P-9 | Is each processing step between raw data and plotted result described (normalization, background, smoothing, profile integration)? | C-PROCESSING 1 | Figs. 1, 3, 4e,f, 5 |
| P-10 | Are unprocessed data shown or available for the headline results? | C-PROCESSING 2 | Figs. 1, 5, S5–S7 |
| P-11 | Do the features survive reasonable changes in processing (baseline, window, EDS integration width)? | C-PROCESSING 3 | Fig. 4e,f; Fig. 5c |
| P-12 | Is the evidence for each tier-3 claim stronger than for a routine result? | C-EVIDENCE 1 | H1, H7, H8 |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | H1–H5, H7 |
| P-14 | Does each concluding statement correspond to a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract; Conclusions pp. 11–12 |
| P-15 | Does any quoted value lie beyond an established limit or best value (Te mode frequencies, Te:Mn ratio, XPS positions for Te⁰ and Te²⁻)? | C-EVIDENCE 4 | Fig. 1; Fig. 3c; Fig. 4f |
| P-16 | Are the same samples and values given everywhere, and does every sample named have data shown? | C-CONSISTENCY 1 | Abstract; pp. 3, 9, 11; Methods; Figs. |
| P-17 | Can quoted numbers be recomputed (lattice parameters, mismatch, peak ratios, S/AS ratios)? | C-CONSISTENCY 2 | Methods p. 13; Fig. S3; Fig. S6 |
| P-18 | Does each figure show what the text says it shows (e.g. "emerge within approximately 26 minutes")? | C-CONSISTENCY 3 | Fig. 5; p. 3 versus p. 9 |
| P-19 | Where panels are presented as separate measurements, do they show different data (Fig. 5a, 5b and 5c; Fig. S6 versus Fig. 5a)? | C-CONSISTENCY 4 | Figs. 5, S6 |
| P-20 | Is the number of independent samples stated for each result, with the unit of replication? | C-STATISTICS 1 | All Raman, XPS and EDS results |
| P-21 | Are conclusions based on effect sizes with uncertainties ("markedly accelerated", "peaks emerge")? | C-STATISTICS 2 | Fig. 5c; p. 10 |
| P-22 | Are analysis choices disclosed (which spots, which spectra are shown, how selected)? | C-STATISTICS 3 | Fig. 5; Fig. 4 |
| P-23 | Is scatter in keeping with the measurement (noise in Fig. 5a at 26 and 41 min; smoothness of Fig. 4e,f)? | C-STATISTICS 4 | Figs. 4, 5 |

### Techniques the paper uses

MBE growth with in-situ RHEED/PEEM/ARPES; Raman spectroscopy (532 nm mostly; also 473, 633 nm, anti-Stokes, polarization-resolved); XPS (Al Kα); cross-sectional STEM-EDS; XRD and SAED; DFT phonons. Ad hoc items written for Raman, XPS and STEM-EDS, which carry the headline. None written for MBE growth, XRD/SAED, DFT or ARPES/PEEM, which support the sample description and not the headline conclusion.

### Ad hoc items (benchmark sources are verified in Phase 7; any that cannot be is marked unverified judgement)

| Id | Question | Technique | Benchmark | Where it applies |
|---|---|---|---|---|
| P-24 | Is the Te assignment of the 120 and 140 cm⁻¹ peaks tested against the discriminating behaviour of the intrinsic-mode alternative, namely the temperature dependence of frequency and width across T_N ≈ 307 K, the polarization selection rules for Te A₁ and E modes, and the dependence on laser power and spot? | Raman | Uykur et al. (arXiv:2603.06460, ref. [23] of the paper), a full-text source opened in this run | Figs. 1, 5, S2; pp. 3–4, 9–12 |
| P-25 | Where a change is attributed to laser exposure, is the local temperature or dose controlled or estimated (power series at fixed exposure, exposure times, Stokes/anti-Stokes thermometry, spot size and power density)? | Raman | Uykur et al. (laser-power series and surface damage, Fig. 2b); Torun et al., Adv. Mater. 35, 2210446 (2023) for what laser-driven Te formation needs | Fig. 5b,c; Methods p. 14; p. 11 |
| P-26 | Are fitted positions, widths and intensities given for the Raman modes, and are the Te reference and the sample spectra compared on the same footing (same instrument, power, calibration)? | Raman | Manjón et al., J. Mater. Chem. C 9, 6277 (2021) | Fig. 1; p. 4 |
| P-27 | Is the XPS energy scale referenced (charge referencing for an insulating overlayer), and are the Te 3d and Mn 2p envelopes fitted into components with the assignment justified (Te²⁻, Te⁰, Te–O; Mnˣ⁺, oxide, satellite)? | XPS | Greczynski and Hultman, Prog. Mater. Sci. 107, 100591 (2020) (record only; unverified judgement unless opened) | Fig. 3; pp. 6–7 |
| P-28 | Is the intensity change in XPS (Te drop, Mn constant) compared quantitatively with the overlayer thickness seen in STEM, using an attenuation model with stated inelastic mean free paths? | XPS | Powell, Practical guide for inelastic mean free paths, effective attenuation lengths, mean escape depths, and information depths in x-ray photoelectron spectroscopy, J. Vac. Sci. Technol. A 38 (2020), doi:10.1116/1.5141079 (record only, and the record carries a correction notice, doi:10.1116/6.0000463; unverified judgement unless opened) | pp. 7–9; Figs. 3, 4 |
| P-29 | Is the STEM-EDS contrast quantified (standardless k-factors or standards, lamella thickness, drift, beam spreading) and is it adequate to resolve a layer a few nm thick? | STEM-EDS | Williams and Carter, Transmission Electron Microscopy (Springer, 2009), cited by the paper in the SI (record only; unverified judgement unless opened) | Fig. 4; pp. 8, 15 |
| P-30 | Is the chemical state or crystal structure of the "Te-enriched" region determined by a method that is sensitive to it (high-resolution STEM or diffraction, EELS, or Raman from the same region), and what phase is it? | STEM / structure | Bey et al., Phys. Rev. Mater. 9, 074404 (2025) (arXiv:2504.12126, ref. [32] of the paper), a full-text source opened in this run | Fig. 4; pp. 8, 11 |

## Part B: Reference triage

The reference list has 52 entries; the SI has a further 14. Record checks were made by `verify_citations.py` on 52 main-text and 4 SI entries (identifiers only sent). Result: 53 records match, 2 flagged, 1 with no parsed identifier (a line-break in the DOI, resolved on a separate lookup, where it matches).

Flags from the record check:
- [27] Fahmy et al., arXiv:2512.18534: record has year 2025 and the title "Towards the First Realization of Weyl Magnons in the Non-Coplanar Antiferromagnet MnTe₂"; the paper cites 2026 and the shorter title. Probably a later version; a bibliographic matter only (background for the MnTe₂ origin of the 175 cm⁻¹ mode).
- [42] Kim et al., IEEE Trans. Magn.: the checker flags the first-author field because the record gives "Woochul Kim" and the paper "W. Kim". Title, year and venue agree. Not a mismatch of substance.
- [32] Bey et al.: no identifier was parsed because the DOI is broken across lines; DOI 10.1103/1dh1-mly1 matches title, year and first author.
- Notice: the record of [14] (Takegami et al., PRL 135, 196502) carries a correction. The paper cites it as background for altermagnetic effects in MnTe; nothing in this review rests on it.

### Entries that carry the argument

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [23] Uykur et al., arXiv:2603.06460 | Cited as reporting the 120/140 cm⁻¹ peaks as "unassigned" (p. 3), as support for the "expected Raman spectrum for pristine MnTe" (p. 11, with [21], [24], [25]), and with [26], [27] for the MnTe₂ origin of the 175 cm⁻¹ mode (p. 2, 11). Main outside evidence on whether 120/140 are intrinsic. | pp. 2, 3, 11 | matches | none found | high |
| [32] Bey et al., Phys. Rev. Mater. 9, 074404 | Basis of the oxidation mechanism: amorphous MnOₓ with a "Te-rich, Mn-deficient subsurface region"; also the growth route | pp. 3, 7, 8, 13 | matches (DOI resolved by hand) | none found | high |
| [28] Manjón et al., J. Mater. Chem. C 9, 6277 | Basis for Te precipitates as the origin of anomalous Raman modes in tellurides | pp. 2, 4, 11, 12 | matches | none found | high |
| [48] Shao et al., arXiv:2602.11645 | Sole citation for "The AlOₓ capping layer protects the MnTe surface from air-induced oxidation" (p. 11), the control of Fig. 5d | p. 11 | matches | none found | high |
| [49], [50] Torun et al.; Capelo et al. | Sole basis of the claimed laser-driven nucleation of t-Te (H7, tier 3) | p. 11 | match | none found | high |
| [25] Sheokand et al., arXiv:2605.26075 | Cited among sources for "widely accepted as intrinsic" (p. 2) and for the "expected Raman spectrum for pristine MnTe" (p. 11); MBE MnTe on GaAs | pp. 2, 11 | matches | none found | high |
| [21] Wu et al., arXiv:2503.17742 | As [25]; also "leakage" of a silent mode at 175 cm⁻¹ | pp. 2, 11 | matches | none found | high |
| [24] Zhang et al., J. Raman Spectrosc. 51, 1383 | As [25]; MnTe epitaxial films, spin-phonon coupling | pp. 2, 11 | matches | none found | high |
| [22] Thapa et al., Phys. Rev. B 114, 074416 | 120/140 not Γ-point modes; plasmonic 175 cm⁻¹ | pp. 2 | matches (title by hand) | none found | medium |
| [26], [27] Wulferding et al.; Fahmy et al. | MnTe₂ as the source of the 175 cm⁻¹ features | pp. 2, 11 | [26] matches; [27] flagged above | none found | medium |
| [30] Yang et al., Phys. Status Solidi B 259, 2100625 | Elemental Te modes in the same energy range | p. 2 | matches | none found | medium |
| [39], [40], [41], [42], [43], [44] | XPS positions for MnTe (Mn 2p, satellite, Te 3d) | pp. 6–7 | match ([42] form only) | none found | medium |
| [35]–[38] | O 1s positions (oxide, hydroxide, water) | p. 6 | match | none found | medium |
| [45], [46], [47] | Mn–O Raman range (506 and 537 cm⁻¹ features) | pp. 9–10; SI §1.5 | match | none found | medium |
| [52] Adel et al. | Angle-resolved Raman method | p. 15; SI | matches | none found | low |
| [1]–[20], [29], [31], [33]–[34], [51] | Altermagnetism background; other tellurides ([29], [31]); growth recipe ([51]); ARPES/PEEM context | various | match | none found except [14] correction | low |

Background references, low priority: [1]–[20] (except as above), [29], [31], [33], [34], [51], [52]. Names with record problems: none beyond the flags above.

### Incomplete or placeholder citations

- The reference list item [32] has a DOI broken across a line; nothing is missing from it.
- Text on p. 11: "(see SI, Figure S5)", "(See SI, Figure S6 and Figure S7)": all present.
- Page 4: "…[28], [29], [31]" and p. 6 "[35], [36], [37], [38]" all have entries. No "[ref]" placeholders and no cited numbers without an entry were found.
- Ref [22] and ref [23] list "$α$" and "MnTe$_2$" LaTeX markup in titles in the reference list (formatting only).

### Relevant work not cited

- No uncited work could be named with a specific source and reason, beyond what the Phase 4 reading of the cited works showed: the paper does not discuss the temperature-dependent anomalies at T_N of the 120 and 140 cm⁻¹ modes reported in ref. [23] (which it does cite), nor the MnTe₂ identification of the Mn-deficient layer in its own ref. [32]. Both are covered in Phase 4.
