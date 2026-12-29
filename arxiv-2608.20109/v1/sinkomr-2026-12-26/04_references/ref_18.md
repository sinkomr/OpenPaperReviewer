# Reference [18]: B. Müller et al., Phys. Rev. Applied 11, 044082 (2019)

**Why it is on the reading list.** High priority in Phase 1; main outside benchmark.

## 1. Record

Record check: matches (DOI lookup with verify_citations.py in this run)
Notices on the source: none found

## 2. Access

Level reached: full_text. Read at: https://arxiv.org/abs/1901.08039v3.
Version read: arXiv:1901.08039v3, published version not opened
Open copies searched for (when the published full text was not opened): open_copies.py find listed it (OpenAlex); published version not opened

## 3. What the source reports

- System: He-FIB junctions in YBCO microbridges on STO, MgO and LSAT.
- Method: transport at 4.2 K, RCSJ analysis with noise-free values.
- Main results: jc exp(-D/D0) with D0 = 38 (LSAT-1) and 130 ions/nm (other chips); resistance-area product exp(D/2D0); Vc exp(-D/2D0).
- Limitations stated: scatter between devices; variable-temperature study not done in detail.

Supporting quotation (within the rubric's limit): "with jc,0 = 3×107 A/cm2 and with D0 = 38 ions/nm for LSAT-1 and D0 = 130 ions/nm for the other chips."

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| Sec. III B | Ic falls exponentially with dose | B-06, B-12 |
| Sec. III B | D0 values 38 and 130 | B-08 |
| Sec. III B | 90 ions/nm IcRn decay dose agrees | B-11 |

## 5. Alignment

- Same system: yes, He-FIB YBCO; this paper's films are on MgO.
- Regime: 4.2 K, lower-to-overlapping doses.
- Same quantity: jc and rho_n yes; IcRn decay dose in the source is 2 D0 (76 or 260 ions/nm).
- Experiment.
- Null or opposite: the MgO IcRn value (260) is far from 90.

## 6. Citation verdict

Supports in part: exponential trends and D0 values are reported; "reasonable agreement" for 90 ions/nm holds only against LSAT.

## 7. Consequence

B-11 is Partially Supported; B-08 and B-12 stand.

Citation id in the citations table: C-001
