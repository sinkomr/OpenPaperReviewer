# Phase 1: Checklist and reference triage

## A. Checklist

Techniques: GHz pulse-echo ultrasound (velocity and attenuation); Landau-Khalatnikov (LK) model fitting; scattering times from transport. Ad hoc items are written for the first two and for the transport estimates.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data, code and SI available? | card C-AVAILABILITY | p. 2–6 |
| P-2 | Do headline quantities carry uncertainties, and are they propagated? | card C-UNCERTAINTY | p. 4–5 |
| P-3 | Is there a control in which the effect should be absent, and are alternatives tested by measurement? | card C-CONTROLS | Fig. 3b, shear data |
| P-4 | Is every step from echo to fitted τN described, and do results survive other choices? | card C-PROCESSING | p. 2–4 |
| P-5 | Is the evidence in proportion to the symmetry conclusion, with independent lines? | card C-EVIDENCE | abstract, p. 5 |
| P-6 | Do text, figures and captions agree, and do quoted numbers recompute? | card C-CONSISTENCY | all |
| P-7 | How many samples, and how were shown data chosen? | card C-STATISTICS | p. 2–3 |
| P-8 | Does the attenuation amplitude follow from the measured modulus jump and sound velocity? | ad hoc; benchmark Miyake & Varma (C-003) and Kamat et al. appendix (C-002) | Eq. 1, Figs. 2–4 |
| P-9 | Is the temperature exponent of τΔ fixed by the data against the alternative? | ad hoc; benchmark C-002 (which uses 1/(Tc − T)) | Eqs. 3–4 |
| P-10 | Is the relaxation consistent between velocity step and attenuation? | ad hoc; unverified judgement (Kramers-Kronig relation of one relaxation process) | Fig. 2, SI Fig. 8 |
| P-11 | Are Tc broadening and the background (gap) model stated and tested? | ad hoc; benchmark C-002 (gap term added to LK term) | Eq. 2, Fig. 4 |
| P-12 | Are the elastic and inelastic times derived from stated inputs, by the channel relevant to order-parameter relaxation? | ad hoc; benchmark Menil et al. (C-001) | p. 5 |

Core cards: none dropped. Blinding and randomization (within C-CONTROLS) do not apply to this measurement.

## B. Reference triage

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| [51] Menil et al. | source of τin | p. 5 | matches (arXiv) | high |
| [42] Kamat et al. | precedent; regime comparison | p. 3, 5 | matches | high |
| [43] Miyake & Varma | theoretical basis | p. 3–4 | matches | high |
| [40] Batlogg et al. | peak in UBe13 | p. 3 | matches | high |
| [41] Bishop et al. | peak in UPt3 | p. 3 | matches | medium |
| [53]–[55] | "LK peaks never observed" | p. 5 | match | high |
| [34]–[36] | pressure dependence of Tc | p. 2 | match | medium |
| [12] Roppongi et al. | prior s-wave evidence | p. 1 | matches | medium |
| [56] Holbæk et al. | alternative unconventional scenario | p. 5 | author name printed "Holaek" (may be a rendering of "Holbæk"); a publisher correction (2024) is registered on the record | medium |
| [46] Schmid; [45] Tinkham | theory of relaxation time | p. 4 | not checked (no identifier given) | medium, not opened |
| [7] H. Li | TRSB debate | p. 1 | mismatch: year printed 2026, record 2022 | low |
| [26] Abrikosov & Gor'kov | "elastic impurity scattering quickly suppresses Tc" for sign-changing gaps | p. 1 | not checked | low; its title concerns paramagnetic impurities (not opened) |

Background, low priority (record matches or not checked, no notices seen): [1]–[6], [8]–[11], [13]–[25], [27]–[33], [37]–[39], [44], [47]–[50], [52]. [18] has a garbled title ("YBa2Cua07- <>").

Incomplete citations: none in the text beyond the above. No uncited work is named as missing.
