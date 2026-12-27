# Reference [44]: Tan et al., The shear mode of multilayer graphene, Nat. Mater. 11, 294 (2012)

**Why it is on the reading list.** Source of the graphite number (~43 cm-1, ~1.29 THz) in the frequency analogy of D-10; medium priority.

## 1. Record

Record check: matches (Crossref: "The shear mode of multilayer graphene", Nature Materials 11, 294-300, 2012; the arXiv copy 1106.1146 carries the journal reference "Nature Materials 11, 294-300 (2012)").
Notices on the source: none found (no update-to or updated-by entry in Crossref).

## 2. Access

Level reached: full text (the arXiv v1 preprint, arXiv:1106.1146v1, read with pdftotext; the publisher page was behind a login redirect and the published text was not opened, so numbers are those of the preprint). Read at: https://arxiv.org/pdf/1106.1146.

## 3. What the source reports

- System, material or population: multilayer graphene from bilayer (BLG) to 11 layers and bulk graphite (Bernal stacked), Raman spectroscopy.
- Method: low-frequency Raman of the E2g rigid-layer shear mode (named the C peak), plus a linear-chain model with an interlayer force constant per unit area alpha, and DFT/DFPT calculations; also a Breit-Wigner-Fano lineshape analysis.
- Conditions or regime: room-temperature Raman on supported or suspended graphene layers; layers held by weak interlayer coupling; nearest-layer interaction only.
- Main results:
  - Abstract: "This peak scales from ~43 cm-1 in bulk graphite to ~31 cm-1 in BLG." Text: "We get Pos(C) ~31 cm-1 for BLG; ~42.7 cm-1 for 11LG and ~43.5 cm-1 in bulk graphite."
  - The text recalls that this mode "was first measured in 1975 by Nemanich et al. in bulk graphite at ~42 cm-1."
  - It is the doubly degenerate low-energy "E2g" rigid-layer shear mode (the paper's label for the second Raman-active E2g mode of graphite, which other works call E2g2).
  - Model (Eq. 1): omega_i^2 = (2 alpha / mu)[1 - cos((i-1) pi / N)], with mu = 7.6e-27 kg/A^2 the single-layer mass per unit area; Pos(C)_N = (sqrt 2 sqrt(alpha/mu) sqrt(1 + cos(pi/N))) / (2 pi c) (Eq. 3). Fit: alpha ~ 12.8e18 N/m^3. So the shear frequency scales as sqrt(interlayer force constant / layer mass).
  - Abstract: "Similar shear modes are expected in all layered materials, providing a direct probe of interlayer interactions."
- Limitations its authors state: only nearest-layer coupling modelled; interlayer coupling is the one unknown fitted parameter; no statement about non-layered materials.

Supporting quotation (<= 40 words each): "This peak scales from ~43 cm-1 in bulk graphite to ~31 cm-1 in BLG." (abstract). "We get Pos(C) ~31 cm-1 for BLG; ~42.7 cm-1 for 11LG and ~43.5 cm-1 in bulk graphite." (Raman results section).

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 17: "Examples include bulk graphite (~43 cm-1, ~1.29 THz) [44]" | Bulk graphite has an interlayer shear mode at ~43 cm-1 | D-10, D-05 |

## 5. Alignment

- Same system, material or population? Source number is for graphite (a van der Waals stack of rigid graphene sheets). Not the same as YbFe2O4, as the paper's own wording ("van der Waals materials") concedes.
- Same regime? The graphite shear mode arises from weak vdW interlayer coupling (alpha ~ 1.3e19 N/m^3); YbFe2O4 sheets in one W layer are ionic-covalently bonded, so the restoring force constant need not be comparable.
- Same quantity? Yes for the number itself: ~43 cm-1 (preprint abstract; 43.5 cm-1 in the body) is the bulk-graphite rigid-layer shear Raman frequency. Converted: 43/33.356 = 1.289 THz, matching the paper's ~1.29 THz.
- Experiment or theory, and does the paper treat it as the right one? Experiment plus model; used only as a numerical example.
- Does the source report the opposite, or a null result? No. It does give the scaling omega ~ sqrt(alpha/mu), which says the frequency depends on the force constant, so graphite gives no frequency prediction for a differently bonded system. It says shear modes are expected in all layered materials; it does not address non-layered or ionic ones.

## 6. Citation verdict

Supports in part. The number (~43 cm-1 for bulk graphite) is correct as quoted, but the source supports it only as a vdW-graphite example; it gives no basis for transferring it to a non-van-der-Waals oxide.

## 7. Consequence

D-10: the numerical example is accurate; no change to the number. For D-05 and D-10 the graphite value cannot serve as a diagnostic for YbFe2O4 (same point as ref. 43): the sqrt(alpha/mu) law means a different force constant and mass give a different frequency, so agreement with 1.4 THz (46.6 cm-1) is a numerical coincidence unless the shear force constant and mass of the Fe sheets are estimated. Suggest supporting the downgrade of the frequency analogy in D-05.

Citation id in the citations table: C-031
