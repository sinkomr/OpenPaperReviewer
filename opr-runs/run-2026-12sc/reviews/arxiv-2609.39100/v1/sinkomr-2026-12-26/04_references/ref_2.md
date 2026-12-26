# Reference [2]: McCarrick et al. 2021

**Why it is on the reading list.** Source of the 65 pA/√Hz target; E-05 and F-04 rest on it

## 1. Record

Record check: matches
Notices on the source: none found

## 2. Access

Level reached: full text. Read at: https://arxiv.org/abs/2106.14797
Version read: arXiv:2106.14797v2, published version not opened
Open copies searched for (when the published full text was not opened): `open_copies.py find` (OpenAlex locations, arXiv title search); the arXiv copy was read.

## 3. What the source reports

- System: prototype SO focal-plane module.
- Method: laboratory yield and noise.
- Conditions: 100 mK, 8.5 K load.
- Main results: median readout NEI 65 pA/√Hz; 82% operable yield; requirements (Sec. 4): readout mapping-speed cost below 18% (a 10% target on total detector noise), knee below 0.1 Hz, end-to-end yield above 70%.
- Limitations: single prototype.

Supporting quotation (within the rubric's limit): "The SO baseline requirement (purple) is an fk of 0.1 Hz with Sw < 65 pA/√Hz." (Fig. 5 caption; OCR of the symbols by text extraction)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| §6.3.2 | a target of 65 pA/√Hz for median readout white noise | E-05, F-04, D-04 |

## 5. Alignment

Same system design and quantity. Fig. 5 draws 65 pA/√Hz as the baseline requirement with a 0.1 Hz knee; Sec. 4 gives the criterion behind it, "better than the target level of 10% needed to achieve the baseline SO sensitivity", which at 160 pA/√Hz detector noise allows about 73 pA/√Hz.

## 6. Citation verdict

Supports

## 7. Consequence

E-05 is Supported with Medium confidence: 68.1 is above the nominal value but within the noise budget behind it.

Citation id in the citations table: C-002
