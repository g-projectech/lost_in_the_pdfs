# Lost in the PDFs: Context Degradation and Parametric Hallucinations in LLM UIs

This repository contains the supplementary material, prompt strategies, and anonymized chat logs for the paper **"Lost in the PDFs: Context Degradation and Parametric Hallucinations in LLM UIs"**.

## Abstract Overview
This study investigates the behavior of commercial web-based LLM interfaces (specifically Gemini Pro and Flash) when processing sequential, multi-document academic content. The experiment evaluates context degradation, file truncation, and parametric hallucinations across two distinct scenarios.

> ⚠️ **Copyright Notice:** Due to intellectual property and copyright restrictions, the original university lecture PDFs are not included in this repository. However, full token counts, text statistics, and original chat logs are provided below for transparency and replicability.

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