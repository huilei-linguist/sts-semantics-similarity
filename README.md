# Semantic Similarity with Transformers: From Baselines to Robustness

## Overview

This project explores sentence-level semantic similarity using transformer-based models on the STS Benchmark (STS-B).

The goal is not only to achieve strong performance, but also to understand **how models behave**, identify systematic weaknesses, and test whether targeted interventions can improve them.

The project is structured in four stages:
1. Baselines
2. Fine-tuning
3. Cross-encoder modeling
4. Robustness analysis and targeted improvement

---

## Stage 1: Baselines

We begin with a standard **bi-encoder** approach using SentenceTransformers.

- Model: `all-MiniLM-L6-v2`
- Method: encode sentences independently and compute cosine similarity
- Evaluation: Spearman and Pearson correlation with human scores

### Observations

- Strong baseline performance (~0.86–0.88 Spearman)
- Predictions skewed toward higher similarity scores
- Early signs of **overestimation bias**

---

## Stage 2: Fine-tuned Bi-Encoder

We fine-tune the bi-encoder on STS-B:

- Objective: cosine similarity regression
- Labels scaled from 0–5 → 0–1
- Training using SentenceTransformers framework

### Results

- Improved performance (~+0.02–0.03 Spearman)
- Better alignment with human similarity judgments

### Insight

Fine-tuning improves performance, but:
- the model still relies heavily on **surface similarity**
- deeper compositional understanding remains limited

---

## Stage 3: Cross-Encoder

We switch to a **cross-encoder** architecture:

- Input: sentence pair jointly
- Model: RoBERTa-based sequence classification
- Output: direct similarity prediction

### Results

- Further improvement in Spearman (~0.89–0.90)
- Stronger modeling of sentence interactions

### Key Observation

Despite strong ranking performance, the model exhibits:

- **Range compression**: predictions concentrated in ~2.5–5
- **Systematic overestimation**
- Limited sensitivity to semantic structure

👉 The model is a strong **ranker**, but a weak **calibrated scorer**

---

## Stage 4: Robustness Analysis

To better understand model behavior, we construct a diagnostic dataset (120 examples) with three categories:

- **A: Numeric mismatch**  
  e.g. "three people" vs "five people"

- **B: Lexical overlap trap**  
  high word overlap but different meaning (e.g., negation, role reversal)

- **C: Over-estimation cases**  
  low-similarity pairs where the model predicts high similarity

Each category contains 40 examples.

### Baseline Results (Cross-Encoder)

| Category | MAE | Spearman | Mean Delta |
|---------|-----|----------|------------|
| Lexical overlap | 1.85 | 0.53 | 1.85 |
| Numeric mismatch | 2.85 | 0.61 | 2.85 |
| Over-estimation | 4.04 | 0.73 | 4.04 |

### Findings

- The model **consistently overestimates similarity**
- Performance degrades on compositional and structured cases
- Standard metrics (Spearman) hide these weaknesses

---

## Targeted Intervention: Overlap Reweighting

### Hypothesis

The model over-relies on **lexical overlap** as a shortcut.

### Method

We:

- identify high-overlap, low-similarity examples in training data
- assign higher loss weight to these examples
- continue fine-tuning the cross-encoder

This encourages the model to:
> rely less on surface similarity and more on semantic structure

---

## Results After Intervention

| Category | MAE (↓) | Spearman | Mean Delta (↓) |
|---------|---------|----------|----------------|
| Lexical overlap | **0.56** | 0.43 | **0.42** |
| Numeric mismatch | **0.47** | 0.64 | **0.28** |
| Over-estimation | **1.48** | 0.73 | **1.48** |

### Key Results

- Large reduction in absolute error across all categories
- Significant reduction in overestimation bias
- Improvement generalizes beyond the targeted phenomenon
- Small drop in Spearman on lexical-overlap cases

---

## Interpretation

The results suggest:

- The baseline model relies on **shallow lexical heuristics**
- Targeted reweighting improves **semantic sensitivity**
- Improvements transfer to other phenomena (e.g., numeric mismatch)

This reveals a trade-off:

- ✅ Better absolute accuracy and calibration  
- ⚠️ Slightly weaker ranking consistency (in one category)

---

## Takeaways

- Cross-encoders can achieve strong ranking while remaining poorly calibrated
- Robustness evaluation reveals structured weaknesses not captured by standard metrics
- Simple, targeted interventions can significantly improve model behavior
- Linguistically motivated adjustments can lead to **general improvements**

---

## Project Summary

This project demonstrates a full modeling pipeline:

**baseline → fine-tuning → error analysis → targeted intervention → evaluation**

It highlights the importance of:
- going beyond aggregate metrics
- diagnosing model behavior
- designing principled improvements
