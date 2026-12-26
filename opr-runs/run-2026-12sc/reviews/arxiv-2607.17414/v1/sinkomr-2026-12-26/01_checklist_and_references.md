# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: London-theory current simulation and reciprocity (coupling factor); Landweber deconvolution; scanning SQUID imaging of a skyrmion compared with micromagnetics. Ad hoc items are written for all three.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code obtainable? | C-AVAILABILITY | p. 9 |
| P-2 | Do derived widths, fluxes and diameters carry uncertainties and a calibration? | C-UNCERTAINTY | Figs. 2-8 |
| P-3 | Is there a test of the deconvolution against a known answer, and a control for the measurement? | C-CONTROLS | §II C, Fig. 7 |
| P-4 | Are deconvolution and measured-map processing fully stated? | C-PROCESSING | §II C, §IV |
| P-5 | Is each claim supported in proportion to its strength? | C-EVIDENCE | abstract, conclusion |
| P-6 | Do values, parameters and units agree between text, captions and figures? | C-CONSISTENCY | whole paper |
| P-7 | How many skyrmions, cuts and devices support the experimental comparison? | C-STATISTICS | §IV |
| P-8 | Does the extracted PSF agree with the circulating-current stream function, which by reciprocity is the exact response function of a thin-film SQUID (benchmark: Clem and Brandt, Phys. Rev. B 72, 174511, Eq. 16; Kirtley et al. 2016)? | ad hoc (London/reciprocity) | Figs. 2, 4, 7 |
| P-9 | Is the absolute flux per µ_B consistent with analytic filament-loop estimates (benchmark: Linek et al., Eq. 9)? | ad hoc (London/reciprocity) | Figs. 2-4 |
| P-10 | Is the Landweber iteration written correctly, with stopping rule and iteration-dependence shown (benchmark: standard Landweber update x ← x − ω H*(Hx − y); Combettes and Pesquet, Eq. 27; opened in Phase 7)? | ad hoc (deconvolution) | Eq. 4 |
| P-11 | Does Φ_PSF = PSF * B_z reproduce the direct forward simulation? | ad hoc (deconvolution) | Fig. 7 |
| P-12 | Are micromagnetic parameters consistent with the known helix period of Cu2OSeO3, 62 nm (benchmark: Marchiori et al. 2024)? | ad hoc (imaging) | p. 7 |
| P-13 | Can the measured feature discriminate probe widths, given source size and height uncertainty? | ad hoc (imaging) | Fig. 7 |

No core card was dropped.

## Part B: Reference triage

Record checks ran `verify_citations.py` on 48 references with identifiers (identifiers supplied by the reviewer, since the reference list prints none). 42 match. [3], [32], [41] show a year or name-spelling difference that is an artefact of the input string. [31], [33], [34]: the identifier supplied by the reviewer has no registry record, so these are not checked. [23] carries a published correction (doi:10.1038/s41586-023-06196-0); it is background here. [45] is a footnote and [48] has no identifier: not checked.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [30] Weber et al., Phys. Rev. Applied 24, 054041 | device, measured d_eff, skyrmion experiment, prior resolution claim | pp. 2, 6, 7 | matches | none | high |
| [39] Linek et al. 2024 | confirms Amperian-loop model; London vs GL | pp. 2, 3 | matches | none | high |
| [11] Marchiori et al. 2024 | skyrmion phase of Cu2OSeO3 | p. 6 | matches | none | high |
| [40] Kirtley et al. 2016 (pickup loops) | need for material-aware simulation | p. 2 | matches | none | medium |
| [37], [38] | origin of the method | p. 2 | matches | none | medium |
| [43], [44] 3D-MLSI | basis of method | p. 3 | matches | none | medium |
| [46] Combettes and Pesquet | Landweber algorithm | p. 4 | matches | none | medium |
| [47], [48] | Rayleigh 15.2 % | p. 4 | [47] matches, [48] not checked | none | medium |
| [49], [50] MuMax3 | micromagnetics | p. 7 | matches | none | low |

Background, low priority: [1]-[10], [12]-[29], [31]-[36], [41], [42], [45].

Incomplete citations: [32] is cited by arXiv number only, with no year.

Relevant work not cited:
- Clem and Brandt, Phys. Rev. B 72, 174511 (2005), arXiv:cond-mat/0507524: Eq. 16 gives the flux from a point vortex source as Φ0 times the stream function of the circulating current. A reader would expect it because it gives the PSF without deconvolution. Kirtley et al. 2016, which is cited as [40], uses the same Brandt stream function.
