# Reference [3]: Sinclair et al. 2022, Gen1 readout

**Why it is on the reading list.** Medium priority; baseline and channelizer design.

## 1. Record

Record check: matches (title and authors; found by search)
Notices on the source: none found

## 2. Access

Level reached: full text. Read at: https://arxiv.org/abs/2208.07465
Version read: arXiv:2208.07465v1, published version not opened

## 3. What the source reports

- System, material or population: Gen1 RFSoC readout design
- Method: DDR4 waveform, PFB and FFT channelizer, loopback
- Conditions or regime: 4 x 512 MHz, about 1000 tones
- Main results: Baseline loopback phase noise; plain FFT has bin-edge loss and high side lobes
- Limitations its authors state: PFB resource cost; FFT comparison left to future work

Supporting quotation: "While the WOLA PFB recovers the bin edge attenuation and provides superior side lobe performance, its typical implementation requires significantly more resources than simple window functions." (Sec. 3.3.3)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| Table 1, Sec. 1 | Gen1 specifications | A-01, A-02 |
| Sec. 5.1 | Gen1 PFB baseline | D-04, B-05 |

## 5. Alignment

Gen1 paper is a design paper; the later gateware used here as baseline may differ.

## 6. Citation verdict

Supports: Gen1 specifications.

## 7. Consequence

Informs B-05; no verdict change.

Citation id in the citations table: C-003
