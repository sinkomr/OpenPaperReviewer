# Group B: Static photoemission of the valence band

### B-01: Hole-like bands reach E_F

**Check.** Fig. 1c,d show hole-like dispersions reaching E_F in the as-grown FM sample. The word "strong" is not quantified; the crossing itself is visible.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Hole-like bands reach E_F.

### B-02: Polarization dependence is visible, although the two panels use different energy ranges

**Check.** Panels c and d span different energy windows (to −1.5 eV and −0.45 eV) and grey scales, so "only" is judged by eye; the arrowed branches are clearly stronger in s polarization.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Polarization dependence is visible, although the two panels use different energy ranges.

### B-03: The difference curve shows the redistribution for one pair of cleaves, with unstated normalization and no control

**Claim (verbatim).** "With the intake of H+, we observe a transfer of spectral weight from EB=8.5 eV towards the bands next to the Fermi level and at the proximity of the Mn 3d band" (§III, p. 2; Fig. 1g)

Internal: Fig. 1g shows a positive difference from 0 to about −3 eV, a small positive one near −5 eV and a negative one around −9 eV. Fig. 4a shows more intensity between 0 and −2.8 eV for the hydrogenated FM sample, consistent in sign.

Alternatives: a different cleave, surface quality or k_z/alignment; a change of surface composition from the acid; choice of normalization. Nothing shown excludes them (P-2). The two 95 eV images differ visibly in noise (e grainy, f smooth), so acquisition was not matched.

Standard practice: replicate cleaves (P-6), stated normalization (P-5), an acid-free or water-immersed control (P-2).

Strongest reading: the EDC of one HCl-treated FM crystal differs from that of one as-grown crystal in the way shown. That the difference is caused by H intake is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1g
- **Would settle it:** Repeated cleaves of as-grown and treated crystals with a stated normalization, showing the difference exceeds cleave-to-cleave scatter.
- **Summary:** The difference curve shows the redistribution for one pair of cleaves, with unstated normalization and no control.

### B-04: The zero-sum argument shows nothing about charge density; only the core levels support a narrower statement of local change

**Claim (verbatim).** "The total sum of the areas below the integrated profiles equals zero (A1 + A2 + A3 = 0), indicating the conservation of the total spectral weight in the specific region of the Brillouin zone. This suggests that hydrogenation modifies locally the charge density around specific lattice sites" (§III, p. 2; title; abstract)

Internal: Fig. 1g is in arbitrary units from two different crystals. To subtract them one must choose a scale. If the scale sets equal integrals, A1+A2+A3 = 0 by construction; if it does not, the sum has no meaning. The paper does not say which. Either way, a zero sum does not test conservation, and a k-integrated EDC does not say where in the unit cell charge moved.

Best reply from the paper: the core levels are element-specific. The Mn 2p main lines move to lower binding energy while the Te and Sb main lines do not (Fig. 5a–d; §III p. 5; F-02). This supports a narrower statement: the local electronic environment of Mn at the probed surface of the treated FM crystal differs from that of the as-grown one. It does not show that H causes the difference (C-03, F-01), give its size as a charge, or cover the AFM composition.

Narrower statement established: after the acid treatment, the local environment of Mn differs at the probed surface of one FM crystal.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1g; Fig. 5a; §III p. 2 and p. 5
- **Would settle it:** A site-sensitive probe or a calculation of the H-containing cell whose predicted spectral change matches Fig. 1g, with intensities normalized to an independent reference such as photon flux or a core level.
- **Summary:** The zero-sum argument shows no charge redistribution; core levels support only a changed Mn environment after treatment, not shown to be caused by hydrogen.

### B-05: Leading edges agree within a few tens of meV; no fit or uncertainty is given

**Claim (verbatim).** "upon H+ intake, the valance band remains intact with respect to the Fermi level EF , with no evident shift in the band positions" (§III, p. 2)

Read from Fig. 4a,b at 600 dpi: the half-height of the edge (relative to the value at −0.4 eV) differs by about +30 meV (FM) and −40 meV (AFM), with opposite signs and depending on normalization. So shifts larger than roughly 50 meV are not seen. For scale (assumed parabolic hole band, m* = m_e, p from 2e20 to 1e20 cm^-3), E_F would move by (hbar^2/2m*)(3 pi^2 p)^(2/3): 125 − 79 = 46 meV; with m* = 0.5 m_e, about 90 meV. A shift of the size bulk doping could give is not excluded at the low end.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b
- **Would settle it:** Fermi-edge and band-position fits with a same-day Au reference and stated uncertainty.
- **Summary:** Leading edges agree within a few tens of meV; no fit or uncertainty is given.

### B-06: Bulk donation moves the chemical potential; absence of a surface field removes band bending, not the shift

**Claim (verbatim).** "H+ is distributed into the bulk and thus, no macroscopic field is built up at the surface, keeping the chemical potential pinned" (§III, p. 2)

A surface alkali layer shifts bands by band bending. Donors spread through the bulk instead change the bulk carrier density, and with it the Fermi level. Zhao et al. [C-003] tune E_F by bulk compensation and see it in ARPES; Deng et al. [C-002], cited for the protocol, report that H donates electrons and moves E_F from the valence to the conduction band in topological insulators. The paper itself cites [18] for a reduced p-type density, which implies a moved chemical potential.

Ordinary explanations for no observed shift: the change in carrier density is small (the process is self-limiting in MST per [C-001]) or H is not present in the probed region. Neither is tested.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-002, C-003
- **Would settle it:** Measure carrier density (Hall) on the same treated crystals and compare the implied E_F shift with the ARPES bound.
- **Summary:** Bulk donation moves the chemical potential; absence of a surface field removes band bending, not the shift.

### B-07: Resonant enhancement at Mn L3 shows the reported features in the as-grown FM sample

**Check.** Fig. 2a shows a strong resonance near −3 eV at the Mn L3 maximum and weaker structure elsewhere. Resonant spectra can include Auger-like channels, so "partial DOS" is approximate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Resonant enhancement at Mn L3 shows the reported features in the as-grown FM sample.

### B-08: Resonant data exist only for the as-grown sample, so the orbital character of what changed was not measured

**Claim (verbatim).** "it is now clear that the bands affected by hydrogen are the ones related to the Mn 3d states. Interestingly, the localized states forming the flat band at -3.2 eV binding energy are not affected by hydrogen." (§III, p. 3)

Fig. 2 has no hydrogenated spectrum. That the as-grown Mn weight overlaps in energy with a region that changed does not identify the changed states as Mn-derived; Te 5p dominates near the valence-band top [C-006]. The same page says the Mn 3d band "appears to be slightly broader" after hydrogenation, and Fig. 1g has its largest negative change near −9 eV.

Strongest reading: the −3.2 eV peak position does not move.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; Fig. 1g; §III p. 2
- **Would settle it:** Resonant photoemission at the Mn L3 edge on the hydrogenated sample under the same conditions.
- **Summary:** Resonant data exist only for the as-grown sample, so the orbital character of what changed was not measured.

### B-09: More intensity is seen at V1 and V2 for both pairs, but it depends on an unstated normalization

**Claim (verbatim).** "For both FM and AFM samples it is evident that hydrogenation results in the increase of spectral weight in the low energy band structure below EF , particularly at the V1 and V2 regions" (§III, p. 4; Fig. 4a,b)

FM: the treated curve is higher everywhere from −2.8 to 0 eV, with the curves matched near −3.2 eV. AFM: higher at V1 and V2 but much lower between −3 and −2 eV and about equal near −1 eV. Photon energy and normalization are not given. The statement holds for the plotted scaling.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b
- **Would settle it:** State the normalization and show the result under an independent one.
- **Summary:** More intensity is seen at V1 and V2 for both pairs, but it depends on an unstated normalization.

### B-10: Intensity changes do not show added states or the defects responsible

**Claim (verbatim).** "during the diffusion process, H+ interacts with negatively charged defects, resulting in the the addition of states in the low-energy valence band, irrespectively of the magnetic ground state of the sample." (§III, p. 4)

Photoemission intensity depends on matrix elements, surface condition and normalization as well as state count. No measurement identifies a defect or H, and the magnetic ground state of the treated crystals was not measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-09, C-01
- **Basis:** paper: Fig. 4a,b
- **Would settle it:** Defect-resolved characterization (STM) and H quantification before and after treatment, with replicate spectra.
- **Summary:** Intensity changes do not show added states or the defects responsible.

## Group B summary

- Verdicts: 3 Supported, 4 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-05
- Registry changes made in this phase: none
