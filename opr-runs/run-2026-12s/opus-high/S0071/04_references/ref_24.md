# Reference [24]: Shih & Berkelbach, Theory of acoustic polarons in the two-dimensional SSH model applied to the layered superatomic semiconductor Re6Se8Cl2, JCP 160, 204705 (2024)

**Why it is on the reading list.** Main outside support for the band structure (A-04). The review uses it for the flat-band and dispersion claims (D-07, D-08, both Major) and for the phonon spectrum (E-03, Major).

## 1. Record

Record check: matches (doi:10.1063/5.0205066)
Notices on the source: none found

## 2. Access

Level reached: full text (arXiv preprint 2401.14312v1). Read at: https://arxiv.org/abs/2401.14312

## 3. What the source reports

- System: Re6Se8Cl2
- Method: PBE DFT (Quantum ESPRESSO, PAW) at the experimental lattice parameters; DFT phonons; an SSH model for polarons
- Conditions: ground state
- Main results:
  - an indirect gap of ~1.1 eV (PBE), VBM at Γ and CBM at T2, against ~1.6 eV measured;
  - "a congested band structure with relatively flat bands";
  - in-plane effective masses m*e = 1.26 m0 and m*h = 0.61 m0;
  - phonon bands span 0–10 THz, and "the three lowest frequency optical phonons are cluster twisting modes, which are followed at higher frequency by all of the intracluster normal modes". In their Fig. 2 these lie at ≈ 1.5–2.5 THz at Γ, read from the figure;
  - an ARPES fit suggests coupling to a mode at ω = 2.6 THz, which they attribute to twisting modes.
- Limitations its authors state: PBE underestimates the gap; many nearby bands are neglected in the model

Supporting quotation: "the three lowest frequency optical phonons are cluster twisting modes, which are followed at higher frequency by all of the intracluster normal modes" (Sec. III)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 4: VBM at Γ, CBM at T "24" | band-edge locations | A-04 |
| p. 2: phonon spectra with localized and coherent phonons "24,25" | phonon character | background |

## 5. Alignment

- Same system? Yes.
- Same regime? Ground-state DFT. The paper also uses PBE, but with a different stated cell (A-07).
- Same quantity? Band edges, yes. Effective masses and phonon frequencies are used by the review, not by the paper.
- Experiment or theory? Theory; the paper uses it as theory.
- Opposite or null? No for A-04. For E-03, it places twisting modes below the stated 3.6 THz.

## 6. Citation verdict

Supports: it reports the VBM at Γ and the CBM at T(2), as the paper cites it for.

## 7. Consequence

A-04 Supported. It underpins the narrower readings of D-07 and D-08 (heavier electrons, relatively flat bands, already known from DFT) and the tension in E-03. No verdict changed.

Citation id in the citations table: C-003
