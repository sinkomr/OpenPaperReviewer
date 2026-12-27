# 01 Checklist and reference triage

## Part A: Checklist

No user concerns (standard review, automated run), so there are no `user` items.

Techniques the paper uses: DC magnetron sputtering on polyimide; bending strain on molds and on pre-bent substrates; AFM and SEM; EDXS composition; SQUID-VSM magnetometry (absolute Ms); longitudinal MOKE loops and domain imaging; extraction of Ku and λ from loops; DFT+U (VASP, PBE) with strained ordered cells; phonons and formation energy (SM only); two-sublattice Landau phenomenology. I wrote ad hoc items for SQUID thin-film magnetometry, bending strain and λ extraction, and DFT+U of competing magnetic states, because the headline claims rest on them. I wrote none for MOKE, AFM/SEM, EDXS, phonons or the Landau model: the core cards and the claim-by-claim checks cover them.

All seven core cards apply. The blinding item (C-CONTROLS 2) is kept but is expected to be a note only: blinding is not standard practice for this kind of measurement.

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind Figs. 2–5 and Table I available, and is it said where? | C-AVAILABILITY 1 | Whole paper (no availability statement) |
| P-2 | Are the DFT inputs (cells, magnetic starting configurations, k-mesh, strain protocol) and the Ku/λ analysis described well enough to repeat? | C-AVAILABILITY 2 | pp. 2–3, SM S3, S8 |
| P-3 | Do Ms, Ku, λ, Mr/Ms, the Al content and the strain values carry uncertainties, and is it said how they were obtained? | C-UNCERTAINTY 1 | Figs. 3–4, p. 2 |
| P-4 | Is the uncertainty of λ propagated from the strain, the modulus and the Ku extraction? | C-UNCERTAINTY 2 | Fig. 4c, p. 3 |
| P-5 | Is the magnetometer calibration and the volume normalisation of Ms described, and how is the strain calibrated (radii, formula)? | C-UNCERTAINTY 3 | p. 2, Fig. 4a |
| P-6 | Is there a control in which the Ms effect should be absent (a reference film, e.g. stoichiometric or lower-Al CFA, measured the same way; or an unstrained remeasurement after unbending)? | C-CONTROLS 1 | Fig. 4a |
| P-7 | Were measurement order or analysis fixed in advance, or blinded? | C-CONTROLS 2 | Whole paper (note only) |
| P-8 | Are the ordinary alternatives for the Ms change tested by measurement: sample-to-sample variation, mounting/geometry artefacts of a bent sample in the magnetometer, substrate background, cracking or oxidation? | C-CONTROLS 3 | Fig. 4a, p. 2 |
| P-9 | Are loop normalisation (MOKE), substrate subtraction (SQUID), Mr/Ms and the hard-axis saturation field used for Ku described? | C-PROCESSING 1 | Figs. 2–4 |
| P-10 | Are the unprocessed SQUID loops (moment vs field, in emu or A m²) behind Fig. 4a shown or available? | C-PROCESSING 2 | Fig. 4a, SM S8 |
| P-11 | Does Ku, and hence λ, survive reasonable choices of how the saturation field is read? | C-PROCESSING 3 | Fig. 4b–c |
| P-12 | Is the evidence for the tier-3 claims (Ms inversion; inverse-Heusler local order; mechanism) strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | Abstract, Fig. 4a, title, pp. 4–6 |
| P-13 | Does more than one independent kind of measurement support each headline claim (e.g. Ms change seen also by XMCD or a second magnetometer; local order seen by a structural probe)? | C-EVIDENCE 2 | Figs. 2–5 |
| P-14 | Does each statement in the abstract and summary correspond to a result in the body, no more strongly stated? | C-EVIDENCE 3 | Abstract, p. 6 |
| P-15 | Does any value lie beyond an established limit or far from comparable values (Ms of a 52 at.% Al alloy; Ku magnitudes vs measured saturation fields; |d ln Ms/dε| ≈ 50–90)? | C-EVIDENCE 4 | Figs. 2, 4 |
| P-16 | Are samples, quantities and strain types the same everywhere (Table I vs Fig. 5b; "epitaxial" vs "uniaxial" strain; composition)? | C-CONSISTENCY 1 | pp. 2–5 |
| P-17 | Can λ, Ms (from DFT moments) and total moments be recomputed from the values given? | C-CONSISTENCY 2 | Fig. 4c, Table I, Fig. 5b |
| P-18 | Does each figure show what the text says, with axes and units (stress unit in Fig. 4c; strain-axis angle in Fig. 3b; panel references)? | C-CONSISTENCY 3 | Figs. 2–4 |
| P-19 | Where panels are presented as separate measurements, do they show different data (the 0% loops in Fig. 2a–d)? | C-CONSISTENCY 4 | Fig. 2 |
| P-20 | How many independent films and how many measurements stand behind each data point? | C-STATISTICS 1 | Figs. 2–4 |
| P-21 | Are the effects stated as sizes with uncertainties? | C-STATISTICS 2 | Figs. 3–4 |
| P-22 | How were the loops shown chosen as representative, and were any data excluded? | C-STATISTICS 3 | Fig. 2, SM S6 |
| P-23 | Is the scatter in Fig. 4 compatible with the measurement noise (no error bars shown)? | C-STATISTICS 4 | Fig. 4 |
| P-24 | For absolute Ms of a thin film on a substrate in a SQUID magnetometer: are sample-size, shape and centring corrections (several per cent for mm-size samples) and the substrate diamagnetic background handled, and is the same piece measured at every strain? Benchmark: Sawicki, Stefanowicz and Ney, Semicond. Sci. Technol. 26, 064006 (2011), arXiv:1101.4764. | ad hoc | Fig. 4a, p. 2 |
| P-25 | Is the bending strain computed from the stated radius and substrate thickness (ε ≈ t/2R) and the stress from a stated Young's modulus of the film? Benchmark: Gueye et al., Appl. Phys. Lett. 105, 062409 (2014) (ref. [47]), Eq. (2), E = 243 GPa for CFA. | ad hoc | p. 2, Fig. 4c |
| P-26 | Is λ extracted from the slope of a strain-induced anisotropy (field or energy) against stress, with the axis to which Ku refers and its sign defined, and is the zero-strain (residual) anisotropy separated out? Benchmark: Gueye et al. (2014), ref. [47]. | ad hoc | Fig. 4b–c, p. 3 |
| P-27 | Are the Hubbard U values for Co and Fe in a metallic Heusler-type compound justified, and is the sensitivity of the magnetic state to U shown? Benchmark: Şaşıoğlu et al., Phys. Rev. B 88, 134402 (2013) (ref. [40]), arXiv:1309.6657: cRPA U_LDA+U for Co2FeAl 3.00 eV (Co), 3.43 eV (Fe). | ad hoc | p. 2 |
| P-28 | For a strain-driven change of magnetic configuration in DFT, are competing collinear configurations (parallel and antiparallel Co–Fe) compared by total energy at each strain, rather than following one self-consistent solution? Benchmark: Galanakis, Dederichs and Papanikolaou, Phys. Rev. B 66, 174429 (2002), arXiv:cond-mat/0205129 (total moments of full Heuslers follow Mt = Zt − 24 for the ground state; a departure needs the configuration to be established); standard practice, so treated as unverified judgement beyond what that source states. | ad hoc | Table I, Fig. 5b |

## Part B: Reference triage

Records were looked up on Crossref (bibliographic search, then `verify_citations.py` on the DOIs found: 46 match, 1 mismatch). No correction, expression of concern or retraction was reported for any record.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [24] Ahmad, Srivastava, Das, J. Phys.: Condens. Matter 32, 415606 (2020), doi:10.1088/1361-648x/ab9f4f | One of three supports for "opposite to the behavior commonly reported in Heusler alloys" and for the conventional picture | p. 1 (twice) | matches | none | high |
| [25] Martinez Outomuro et al., Adv. Electron. Mater. 12, e70423 (2026), doi:10.1002/aelm.70423 | Same | p. 1 | matches | none | high |
| [26] Oh, Kim, Ha, npj Spintronics 4, 3 (2026), doi:10.1038/s44306-025-00122-y | Same | p. 1 | matches | none | high |
| [47] Gueye et al., Appl. Phys. Lett. 105, 062409 (2014), doi:10.1063/1.4893157 | Comparison for λ; method benchmark for bending strain | p. 3 | matches | none | high |
| [48] Mahfouzi, Carman, Kioussis, Phys. Rev. B 102, 094401 (2020), doi:10.1103/physrevb.102.094401 | Comparison for λ | p. 3 | matches | none | high |
| [40] Şaşıoğlu et al., Phys. Rev. B 88, 134402 (2013), doi:10.1103/physrevb.88.134402 | Source of the U range (method choice) | p. 2 | matches | none | medium (promoted to the reading list: the Co sign flip may depend on U) |
| [38] Nawa, Miura, RSC Adv. 9, 30462 (2019), doi:10.1039/c9ra05212g | Source of the U range | p. 2 | matches | none | medium |
| [39] Capdevila-Cortada, Lodziana, López, ACS Catal. 6, 8370 (2016), doi:10.1021/acscatal.6b01907 | Source of the U range | p. 2 | matches (record is about DFT+U for catalytic materials, mostly oxides) | none | medium |
| [37] Dudarev et al., Phys. Rev. B 57, 1505 (1998) | Basis of the DFT+U scheme | p. 2 | matches | none | low (standard method) |
| [35] Perdew, Burke, Ernzerhof (PBE), PRL 77, 3865 (1996); [36] Perdew et al. (PBEsol), PRL 100, 136406 (2008) | Basis of the functional | p. 2 | both match; note that [36] is PBEsol, while the text says PBE | none | low |
| [30] Tang et al., Appl. Phys. Lett. 105, 103504 (2014), doi:10.1063/1.4895628; [41] Cullity and Graham, Introduction to Magnetic Materials | Basis of the magnetoelastic energy E_ME | p. 3 | [30] matches; [41] mismatch: year (record 2008 for doi:10.1002/9780470386323, cited 2011), and the entry has no title | none | medium |
| [28]–[31] (bending-strain approaches) | Basis of the strain method | p. 2 | match | none | medium ([29], [31]), low otherwise |
| [42]–[46] | Background: strain alters hybridisation and exchange | p. 3 | match except [43]: mismatch, venue: cited as Adv. Electron. Mater. 31, 2007211; record is Adv. Funct. Mater. 31, 2007211 | none | low |
| [27] "Supplemental material," | Placeholder for the SM | throughout | not checkable: placeholder, no SM attached | — | — |

Background, low priority: [1]–[23], [32]–[34]. All match their records. [14]'s author string is garbled ("L. R.-W. Liu Yi-Wei, Zhan Qing-Feng"; record: Liu Yi-Wei, Zhan Qing-Feng, Li Run-Wei). [4] matches its record, but the record is "Suppression of de-wetting of copper coatings on carbon substrates by metal (Cr, Mo, Ti) doped boron interlayers", which does not concern the strain dependence of magnetism it is cited for in [4–14]. [19] AIP Adv. 8, 047206 is dated 2017 in the record, as cited.

### Incomplete or placeholder citations

- [27] is a placeholder ("Supplemental material,") and no SM is attached to the preprint.
- [41] has no title (only authors, year and DOI).
- The SM is cited for many items, including "the updated SM SI9", which suggests a revised SM that is not public.

### Relevant work not cited

- Galanakis, Dederichs and Papanikolaou, Phys. Rev. B 66, 174429 (2002), arXiv:cond-mat/0205129: the paper invokes "Slater-Pauling expectations" (p. 4) for Co2FeAl and contrasts Al2CoFe with "rigid Slater–Pauling behavior" without citing a source for the rule Mt = Zt − 24.

### Reading list for Phase 4

[24], [25], [26], [47], [48], [40].
