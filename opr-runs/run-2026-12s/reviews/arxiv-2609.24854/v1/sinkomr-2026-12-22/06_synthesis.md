# Review of "Anisotropic Surface State Band Splitting and Low Energy Flat Bands in 3d Correlated Topological Kondo Insulator Candidate FeSb2"

| | |
|---|---|
| Paper | arXiv:2609.24854v1 (also published: Chin. Phys. B 35, 097901; published text not compared) |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports laser ARPES on the (010) surface of FeSb2: two β surface-state branches around Γ with an anisotropic separation, sharper peaks at 1.5 K than at 16 K, and two weakly dispersing features near 127 and 70 meV below the Fermi level. The β branches and their anisotropy are well shown and agree with earlier work, and both low-energy features are visible in unprocessed curves. The temperature claims are weaker: the 1.5 K and 16 K data come from different analysers, cleaves and momentum cuts, so a gain in spectral weight is not established, and it is not shown how much of the sharpening reflects a change in the electronic states. The 70 meV feature is shown in two cuts, not "all".

**In plain language.** The researchers looked at the electrons on the surface of an unusual insulating crystal that still conducts a little when very cold. They clearly see two sets of surface electrons. Their statement that cooling makes these much stronger compares two different instruments, so it is not yet shown. The statement that one of the two "flat" electron energies appears in every direction reaches further than the pictures shown.

## 2. What the paper establishes

- Crystals that show the resistance rise and low-temperature plateau (A-01), and a momentum range under sample bias consistent with the laser energy (A-03).
- Metallic β, α and γ features that are surface-related, with kz evidence taken from earlier work (B-01, B-02).
- A β splitting that is largest along Γ–Z and smallest along Γ–X, seen in several geometries (B-03), consistent with what the earlier study reported (B-05).
- Velocities, masses and 16 K peak widths that are consistent with the figures (B-06, B-07, B-08).
- The two branches persist at 1.5 K (C-01), no gap is resolved (C-04) and no abrupt reconstruction appears near Γ (C-05).
- A weakly dispersing feature near -127 meV along Γ–X (D-01), comparable to earlier reports (D-02), with side intensity that leaves the window on rotation (D-03), so that its flat-band-like appearance is specific to the region around Γ–X (D-04).
- A feature near -70 meV visible in raw curves for two cuts (E-01, E-03), for which no earlier report was found (E-02).
- The literature statements on calculations and surface transport (F-01, F-02).

Showing raw energy curves alongside the derivative images is done well, and it is what allows the two features to be checked.

## 3. Main problems

### 3.1 Critical

#### I-1: The spectral-weight gain on cooling is not shown (C-02)

The 1.5 K data (Fig. 4) were taken with an ARToF analyser on samples cleaved at 1.5 K; the 16 K data (Fig. 3) with a DA30L analyser on samples cleaved at 16 K. Intensities are in arbitrary units, no normalisation or integrated weight is given, and the two energy-curve stacks are at different momenta. Intensity also depends on geometry and momentum through the matrix element [C-006], so arbitrary-unit intensities from two set-ups do not show how spectral weight changes with temperature. The peaks do stand higher above their background at 1.5 K, also at the same momentum (P1), but height over background is not spectral weight: it depends on cleave, analyser and width. A temperature series on one cleave, with a stated normalisation, would settle it.

### 3.2 Major

#### I-2: The sharpening is confounded (C-03)

The quoted 7.1 meV lies within the widths this review reads from the 1.5 K curves (about 5–10 meV). The comparison value, about 10 meV at 16 K, comes from the other instrument and cleave. The Fermi cut-off also matters: in a simple model computed here, a peak of unchanged intrinsic width goes from 9.7 meV at 16 K to 7.3 meV at 1.5 K. What holds: the 1.5 K peaks are narrower on the whole than those in the separate 16 K data. A same-cleave series with lineshape fits would show how much reflects a change in the electronic states.

#### I-3: FB2 is not shown along "all" cuts (E-04)

Only Γ–Z and Γ–X are shown for FB2, in one polarisation. The seven cuts around Γ in Fig. 5d show no feature near -70 meV. Matrix elements may explain that, but the paper does not say so. What holds: FB2 is seen along Γ–Z and Γ–X in the geometry of Fig. 6.

#### I-4: The summary picture includes renormalisation that is not measured (F-03)

No renormalisation factor is derived, and no temperature is stated for the FB1 and FB2 data, so their part in the plateau regime is open. What holds: β surface branches are present in the plateau regime, and two weakly dispersing features exist at higher binding energy.

## 4. Minor and cosmetic points

- The splitting along Γ–X is marginal in the Cut7 panel; a momentum profile with a two-peak fit would show it (B-04).
- The flat look of the 127 meV feature is specific to Γ–X, but its central maximum is present at Γ in every cut and disperses elsewhere like the hole band marked in Fig. 6a. The paper should say whether they are the same band; earlier work described this flatness as anisotropic [C-001] (D-04).
- [25] reports a weakly dispersing band with its maximum near -50 meV [C-002]; the paper should say why FB2 is a different state (E-02).
- "Enhanced coherence" is not tested; [14] is bulk theory for another material and does not support this use (C-06).
- The closing statement about renormalisation and topology goes beyond any test in the data (F-04).
- The stated 1 meV resolution is not demonstrated; the 1.5 K edges extend a few meV above EF (A-02, Cannot Evaluate).
- Velocities, masses, feature positions and widths lack fit descriptions and uncertainties.
- [17] is cited for the absence of surface-state calculations but is a bulk optical study [C-005].
- Temperature and sample bias are not stated for Figs. 5 and 6; no number of cleaves and no data statement are given.

## 6. References

[18] supports its uses and already reports the β anisotropy [C-001]. [25] supports a renormalised band, measured near -50 meV and not at 127 meV [C-002]. [24] supports the transport statement, not the coherence reading [C-003]. [14] does not support the coherence use [C-004]. [17] does not address surface states [C-005]. A preprint from August 2026 with slab calculations for a (101) surface is not cited [C-008]. A preprint posted after this one reports the same anisotropy and a temperature dependence of the splitting [C-009]; it is context, not a criticism of this paper.

## 7. Methods

Sample characterisation and the display of raw curves are sound, and surface character is adequately supported through earlier work. The gaps are: temperature compared across instruments; no resolution reference or smoothing description; no fits or uncertainties; limited cuts and geometries for the flat features; no replication count or data statement.

## 8. What would settle the open questions

1. A temperature series (1.5 K to above 16 K) on one cleave and one analyser, fitted with the Fermi function and resolution. This resolves the Critical issue.
2. A -70 meV constant-energy map and the full set of cuts in the Fig. 6 geometry.
3. A fit of the -127 meV maximum in all directions.
4. FB1 and FB2 below 6 K, and a renormalisation comparison with calculations.
5. Momentum profiles along Γ–X with a two-peak fit; a gold edge at the measurement settings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: features are surface-related | established |
| B-03: anisotropic β splitting | established |
| C-02: spectral weight gain at 1.5 K | not established |
| C-03: peaks much narrower at 1.5 K | established in part |
| C-05: no abrupt reconstruction | established |
| D-01: FB1 along Γ–X | established |
| D-04: FB1 only along one direction | established (as a flat-band-like appearance) |
| E-01: feature near 70 meV | established |
| E-04: FB2 along all cuts | established in part |
| F-03: multicomponent picture with renormalisation | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | resistance plateau | 1 | Supported | none | High |
| A-02 | stated resolution | 1 | Cannot Evaluate | Minor | Medium |
| A-03 | momentum coverage | 1 | Supported | none | High |
| B-01 | Fermi-surface topology | 1 | Supported | none | Medium |
| B-02 | surface-related states | 1 | Supported | none | Medium |
| B-03 | anisotropic splitting | 2 | Supported | none | High |
| B-04 | splitting along Γ–X | 2 | Partially Supported | Minor | Medium |
| B-05 | earlier study | 1 | Supported | none | High |
| B-06 | Fermi velocities | 2 | Supported | none | Medium |
| B-07 | effective masses | 2 | Supported | none | Medium |
| B-08 | 16 K peaks | 1 | Supported | none | Medium |
| C-01 | split structure at 1.5 K | 1 | Supported | none | High |
| C-02 | spectral weight gain | 2 | Unsupported | Critical | High |
| C-03 | narrowing at 1.5 K | 2 | Partially Supported | Major | Medium |
| C-04 | no gap resolved | 1 | Supported | none | Medium |
| C-05 | no reconstruction | 2 | Supported | none | Medium |
| C-06 | coherence interpretation | 2 | Partially Supported | Minor | Medium |
| D-01 | FB1 along Γ–X | 1 | Supported | none | Medium |
| D-02 | resemblance to earlier work | 1 | Supported | none | Medium |
| D-03 | side features vanish | 1 | Supported | none | Medium |
| D-04 | FB1 one direction only | 2 | Supported | none | Medium |
| E-01 | feature near 70 meV | 2 | Supported | none | Medium |
| E-02 | first observation | 2 | Supported | none | Low |
| E-03 | FB2 dispersion | 1 | Supported | none | Medium |
| E-04 | FB2 along all cuts | 2 | Partially Supported | Major | High |
| F-01 | no full calculation | 1 | Supported | none | Medium |
| F-02 | transport surface conduction | 1 | Supported | none | High |
| F-03 | multicomponent picture | 2 | Partially Supported | Major | Medium |
| F-04 | new information | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | K.-J. Xu et al. (2020) | full_text | confirmed |
| C-002 | A. Chikina et al. (2020) | full_text | confirmed |
| C-003 | A. G. Eaton et al. (2024) | full_text | confirmed |
| C-004 | M. Pickem (2021) | full_text | confirmed |
| C-005 | C. C. Homes et al. (2018) | full_text | confirmed |
| C-006 | A. Damascelli (2003) | full_text | corrected |
| C-007 | P. Zhang et al. (2011) | abstract | confirmed |
| C-008 | T. Iwagaki et al. (2026) | full_text | confirmed |
| C-009 | K.-J. Xu et al. (2026) | full_text | confirmed |

## Appendix C: Limits of this review

- The published journal text was not compared with arXiv v1.
- No raw data are available; values read from figures and colour scales are approximate.
- [18] and [25] were read as their arXiv versions. Citation verification covers the sources this review relies on (Appendix B). The paper's other references ([23], [26] and the background ones) were not read; [2, 4, 7, 9, 12, 13, 16, 19, 21, 22, 28–32] were not even checked against records.
- [C-007] was read as an abstract only.
- The novelty of FB2 rests on a limited search.
