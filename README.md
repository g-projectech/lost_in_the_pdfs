# Lost in the PDFs: Context Degradation and Parametric Hallucinations in LLM UIs

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22715138.svg)](https://doi.org/10.5281/zenodo.22715138)

This repository contains the supplementary material, prompt strategies, and anonymized chat logs for the paper **"Lost in the PDFs: Context Degradation and Parametric Hallucinations in LLM UIs"**.

## Abstract Overview
This study investigates the behavior of commercial web-based LLM interfaces (specifically Gemini Pro and Flash) when processing sequential, multi-document academic content. The experiment evaluates context degradation, file truncation, and parametric hallucinations across two distinct scenarios.

> ⚠️ **Copyright Notice:** Due to intellectual property and copyright restrictions, the original university lecture PDFs are not included in this repository. However, full token counts, text statistics, and original chat logs are provided below for transparency and replicability.

---

## Preprint

The full preprint is archived on Zenodo and openly available:

- **Paper (PDF):** [Lost in the PDFs: Context Degradation and Parametric Hallucinations in LLM UIs](https://zenodo.org/records/22715138)
- **DOI:** [10.5281/zenodo.22715138](https://doi.org/10.5281/zenodo.22715138)
- **Author:** Gabriele D'Iorio ([ORCID: 0009-0008-8752-9818](https://orcid.org/0009-0008-8752-9818)), University of Naples Parthenope
- **License:** CC BY-NC-ND 4.0

### Citation

```bibtex
@misc{diorio2026lostinthepdfs,
  author       = {D'Iorio, Gabriele},
  title        = {Lost in the PDFs: Context Degradation and Parametric Hallucinations in LLM UIs},
  year         = {2026},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.22715138},
  url          = {https://doi.org/10.5281/zenodo.22715138}
}
```

---

## Repository Structure

```text
.
├── count_token/
│   ├── output/
│   ├── src/
│   └── requirements.txt 
├── scenario_a/
│   ├── master_prompt/
│   └── teacher_chat/
├── scenario_b/
│   ├── master_prompt/
│   └── teacher_chat/
└── shared_data/
    ├── 20_stress_questions.txt
    └── page_ranges.txt
```
