# The Impact of Audio vs. Text Modality on AI Understanding of Saudi Dialectal Content

## Project Overview

This graduation project investigates the impact of input
modality (text versus audio) on the ability of multimodal
language models to understand Saudi dialectal vocabulary.

The study evaluates model performance using equivalent
multiple-choice questions across both modalities and
examines performance differences across Saudi geographical
regions and local dialects.

## Research Objectives

- Evaluate model understanding of Saudi dialectal vocabulary
  using text-based inputs.
- Evaluate model understanding using audio-based inputs.
- Compare model performance across text and audio modalities.
- Investigate performance differences across Saudi regions
  and sub-dialects.
- Identify model limitations and potential directions
  for future development.

## Dataset

The evaluation dataset consists of:

| Dataset Characteristic | Value |
|---|---:|
| Total Samples | 526 |
| Main Geographical Regions | 5 |
| Local Sub-Dialects | 51 |
| Unique Dialectal Word Forms | 523 |
| Unique Lexicon Entries | 401 |
| Cropped Audio Recordings | 526 |
| Audio Sample Rate | 16,000 Hz |
| Audio Channels | Mono |
| MCQ Options | 4 |

The dataset covers the following Saudi regions:

- Central Region
- Northern Region
- Southern Region
- Eastern Region
- Western Region

## Evaluated Models

- GPT
- Gemini
- Qwen

## Evaluation Methodology

Each vocabulary sample is evaluated under two input
modalities:

### Text-Based Evaluation

The model receives the written dialectal word and
four multiple-choice answer options.

### Audio-Based Evaluation

The model receives the corresponding cropped audio
recording and four multiple-choice answer options.

The evaluation uses the same vocabulary samples and
answer options across both modalities to support
paired comparisons.

## Project Workflow

1. Data preparation and preprocessing
2. Audio segmentation and manual review
3. Text-based model evaluation
4. Audio-based model evaluation
5. Results organization and validation
6. Dataset analysis
7. Model performance analysis
8. Statistical and error analysis
9. Identification of future development directions

## Repository Structure

| Directory | Description |
|---|---|
| 01_Data_Preparation | Dataset and audio preprocessing |
| 02_Model_Evaluation | Text and audio model evaluation |
| 03_Results_and_Analysis | Results processing and analysis |

### Results and Analysis

| Directory | Description |
|---|---|
| 01_Results_Organization | Integration and validation of model results |
| 02_Dataset_Analysis | Dataset characteristics and limitations |
| 03_Model_Performance_Analysis | Individual model performance |
| 04_Modality_Gap_Analysis | Text versus audio performance differences |
| 05_Statistical_Analysis | Statistical evaluation |
| 06_Error_Analysis | Model error patterns |
| 07_Cross_Model_Analysis | Comparison across models |
| 08_Development_Direction | Future improvement directions |

## Technologies and Tools

- Python
- Google Colab
- WhisperX
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SoundFile

## Project Status

**Graduation Project I (GP1) — In Progress**

The current phase focuses on model evaluation,
comparative analysis, and identifying limitations.

Future development directions will be informed by
the evaluation findings during Graduation Project II (GP2).

## Research Team

Rahaf Almalki 2311198
Amal Albibi 2310022
Mayar Alhindi 2312211
Ghadi Abdullah 2212953
Jumanah Malibari 2310100

## Supervisor

Dr. Dalal Mohammed Bakheet

## Research Data Availability

This repository documents the project methodology
and implementation. Research data and audio recordings
are subject to applicable data-sharing permissions.
