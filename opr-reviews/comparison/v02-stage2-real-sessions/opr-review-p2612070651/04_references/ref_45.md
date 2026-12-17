# Reference [45]: Zhao et al., Interlayer breathing and shear modes in few-trilayer MoS2 and WSe2, Nano Lett. 13, 1007 (2013)

**Why it is on the reading list.** Source of the MoS2 number (~32 cm-1, ~0.96 THz) in the frequency analogy of D-10; medium priority.

## 1. Record

Record check: matches (Crossref: Nano Letters 13, 1007-1015, 2013; arXiv:1305.6990 carries the journal reference "Nano Lett. 13, 1007 (2013)").
Notices on the source: none found (no update-to or updated-by entry in Crossref).

## 2. Access

Level reached: full text (arXiv v1 preprint 1305.6990v1, read with pdftotext and one page image; the published Nano Letters text was not opened). Read at: https://arxiv.org/pdf/1305.6990v1.

## 3. What the source reports

- System, material or population: few-trilayer (NTL) and bulk 2H MoS2 and WSe2 (TL = one S-Mo-S trilayer).
- Method: low-frequency Raman (down to ~5 cm-1, 532 nm), first-principles DFT/DFPT, and a nearest-neighbour linear-chain model with force constants per unit area.
- Conditions or regime: room temperature, flakes on Si/SiO2 substrate (weak substrate coupling noted); trilayers moving as rigid units.
- Main results:
  - "The Raman-active bulk mode E2g2 (labeled as S1) corresponds to an interlayer shear mode ... The S1 peak evolves to lower frequencies from bulk (~32 cm-1) to 2TL (~22 cm-1)." So ~32 cm-1 is the BULK MoS2 shear mode; the 2TL value is ~22 cm-1. (Bulk is labelled E2g with superscript 2; the text-extracted label reads "E22g".)
  - Interlayer modes are "ultra-low frequency (<55 cm-1)" in few-layer MoS2 and WSe2.
  - Linear-chain frequency: omega_alpha = sqrt[(K / (2 pi^2 mu c^2)) (1 - cos((alpha-1) pi / N))] (cm-1), with K = Kx (shear) or Kz (breathing) the force constant per unit area and mu the mass per unit area. Fitted: Kz ~ 8.6e19 N/m^3 for both, Kx = 2.7e19 N/m^3 (MoS2) and 3.1e19 (WSe2), "much larger than that reported in few-layer graphene (1.28e19 N/m^3)" (ref. 23 = Tan et al.).
  - The same force constants hold from two layers to bulk; the layers are described as "weakly coupled" through van der Waals interaction.
- Limitations its authors state: nearest-neighbour only; substrate effects neglected; DFT discrepancies of ~4, ~1.5, ~2 cm-1 for S1, B1, B2.

Supporting quotation (<= 40 words each): "The S1 peak evolves to lower frequencies from bulk (~ 32 cm-1) to 2TL (~ 22 cm-1)." (main text, Raman results).

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 17: "and MoS2 (~32 cm-1, ~0.96 THz) [45]" | MoS2 has an interlayer shear mode at ~32 cm-1 | D-10, D-05 |

## 5. Alignment

- Same system? No: MoS2 is a vdW layered dichalcogenide; the paper says "MoS2" without saying bulk. The source's ~32 cm-1 is the bulk value (few-layer values are lower, ~22 cm-1 for bilayer), so "MoS2 (~32 cm-1)" is correct if read as bulk.
- Same regime? The source stresses weak vdW coupling and rigid trilayers; YbFe2O4's sheets are bonded within an ionic-covalent layer.
- Same quantity? Yes for the number (bulk E2g shear mode, ~32 cm-1). Converted: 32/33.356 = 0.959 THz, matching ~0.96 THz.
- Experiment or theory? Experiment plus DFT and a linear-chain fit; used as a numerical example only.
- Does the source report the opposite or a null? No. It reports a force-constant dependence (omega ~ sqrt(K/mu)) and shows MoS2 and WSe2 shear force constants differ (Kx 2.7e19 vs 3.1e19 N/m^3) giving different frequencies, i.e. the frequency is material-specific. Nothing on non-vdW or ionic systems.

## 6. Citation verdict

Supports in part. The ~32 cm-1 value is correct for bulk MoS2 (E2g shear), but it is a vdW-material example and does not support transferring the number to a non-van-der-Waals oxide.

## 7. Consequence

D-10: the number is accurate; the paper should say "bulk MoS2". D-05: as with refs. 43 and 44, the MoS2 value (0.96 THz) is 31% below the observed 1.4 THz (46.6 cm-1 vs 32 cm-1) and graphite (43.5 cm-1) is 7% below, so the "frequency correspondence" is loose and not diagnostic given the force-constant dependence. Suggest treating the correspondence as weak support for D-05 (Partially Supported or lower for the shear assignment on this evidence alone).

Citation id in the citations table: C-032
