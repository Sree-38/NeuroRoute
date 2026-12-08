# 🧠 NeuroRoute: Self-Optimizing AI Inference Architecture

**An Adaptive Local LLM Routing System**

NeuroRoute is an intelligent local AI inference system that dynamically selects a language model based on the complexity of a user's question. Instead of sending every query to the same model, NeuroRoute analyses the input and routes it to an appropriate model to balance response quality and computational efficiency.

## 🚀 Problem Statement

Traditional AI applications often use a fixed model architecture:

`Input → Model → Output`

However, different questions require different levels of computational effort. Simple questions may not require a large model, while complex questions may benefit from a more capable model.

NeuroRoute addresses this challenge through complexity-aware model routing, fallback handling, response validation, and performance monitoring.

## 💡 Solution Overview

NeuroRoute evaluates each question using a rule-based complexity detection mechanism and assigns it to one of three levels:

- **Low complexity:** Simple questions.
- **Medium complexity:** Questions requiring explanation or moderate reasoning.
- **High complexity:** Questions involving comparison, analysis, evaluation, or multiple tasks.

Based on the complexity level, the system selects a local language model.

## ⚙️ Key Features

- **Adaptive Model Routing:** Selects a language model according to input complexity.
- **Local LLM Inference:** Runs models locally through Ollama.
- **Complexity Detection:** Uses word count, keywords, and task-related terms to calculate a complexity score.
- **Fallback Mechanism:** Switches to an alternative model if the primary model fails or produces an invalid response.
- **Response Validation:** Checks whether the generated response is a non-empty text string.
- **Performance Logging:** Records complexity, selected model, actual model, fallback status, verification status, and response time.
- **Performance Dashboard:** Displays model usage, complexity distribution, response times, and fallback activations.
- **Model Benchmarking:** Compares model generation time, token speed, and manually evaluated answer quality.

## 🏗️ System Architecture

```text
             User Input
                  |
                  v
        Complexity Detection
                  |
                  v
         Complexity Scoring
                  |
          +-------+-------+
          |               |
          v               v
       LOW             MEDIUM / HIGH
          |               |
          v               v
      Gemma 3 1B       Qwen3 1.7B
          |               |
          +-------+-------+
                  |
                  v
          Response Generation
                  |
                  v
           Response Validation
                  |
          +-------+-------+
          |               |
        Valid           Invalid
          |               |
          v               v
       Return       Fallback Model
       Answer             |
                          v
                  Response Validation
                          |
                          v
                    Return Result
                          |
                          v
                  Performance Logging
                          |
                          v
                  Streamlit Dashboard
```

## 🧰 Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| User Interface | Streamlit |
| Data Processing | Pandas |
| Local Model Runtime | Ollama |
| Language Model 1 | Gemma 3 1B |
| Language Model 2 | Qwen3 1.7B |
| Performance Storage | CSV |
| Benchmarking | Python, Ollama, Pandas |

## 🔀 Model Routing Strategy

| Complexity | Selected Model | Fallback Model |
|---|---|---|
| Low | Gemma 3 1B | Qwen3 1.7B |
| Medium | Qwen3 1.7B | Gemma 3 1B |
| High | Qwen3 1.7B | Gemma 3 1B |

The complexity score is calculated using:
1. Number of words in the question.
2. Presence of predefined complexity-related keywords.
3. Presence of multiple-task indicators.

The resulting score determines whether the question is classified as low, medium, or high complexity.

## 📊 Benchmark Results

Both models were evaluated using three questions representing low, medium, and high complexity.

### Model Performance

| Model | Complexity | Total Time (seconds) |
|---|---|---:|
| Gemma 3 1B | Low | 58.78 |
| Gemma 3 1B | Medium | 71.50 |
| Gemma 3 1B | High | 111.30 |
| Qwen3 1.7B | Low | 82.98 |
| Qwen3 1.7B | Medium | 90.62 |
| Qwen3 1.7B | High | 170.45 |

### Quality Evaluation

Answer quality was manually evaluated using four criteria:

- Relevance
- Factual correctness
- Completeness
- Clarity

The recorded average overall scores were:

| Model | Average Overall Score |
|---|---:|
| Gemma 3 1B | 4.67 / 5 |
| Qwen3 1.7B | 5.00 / 5 |

**Observation:** Gemma 3 1B demonstrated lower response times in the benchmark, while Qwen3 1.7B received a higher average manual quality score.

*Note: The quality evaluation is a small, manually scored sample and should not be interpreted as a statistically conclusive comparison.*

## 📁 Project Structure

```text
NeuroRoute/
│
├── data/
│   └── quality_evaluation.csv
│
├── logs/
│   └── neuro_route_logs.csv
│
├── modules/
│   ├── __init__.py
│   ├── complexity.py
│   ├── router.py
│   ├── model_handler.py
│   ├── verification.py
│   ├── logger.py
│   └── tools.py
│
├── app.py
├── benchmark.py
├── benchmark_answers.txt
├── benchmark_results.csv
├── requirements.txt
└── README.md
```

## 💻 Installation and Setup

### Prerequisites

- Python 3.10 or later
- Git
- Ollama
- Sufficient system memory to run the selected local models

### Step 1: Clone the repository

```bash
git clone https://github.com/Sree-38/NeuroRoute.git
cd NeuroRoute
```

### Step 2: Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Download the local models

```bash
ollama pull gemma3:1b
ollama pull qwen3:1.7b
```

Ensure Ollama is running before starting the application.

### Step 5: Launch NeuroRoute

```bash
python -m streamlit run app.py
```

The application will open in your browser, usually at:

`http://localhost:8501`

## 📈 Dashboard and Monitoring

The Streamlit dashboard provides:

- Complexity classification and score.
- Selected and actual model information.
- Generated AI responses.
- Response time and fallback status.
- Performance history.
- Model usage analytics.
- Complexity distribution.
- Average response time comparisons.
- Benchmark performance and quality evaluation charts.

## 🔬 Benchmarking

To execute the model benchmark:

```bash
python benchmark.py
```

The benchmark tests both models against low-, medium-, and high-complexity questions.

It records:
- Generated token count.
- Generation time.
- Tokens per second.
- Total model-call time.

Results are saved in `benchmark_results.csv`, while generated answers are stored in `benchmark_answers.txt`.

## 🔮 Future Enhancements

The current prototype focuses on complexity-based local LLM routing. Potential future enhancements include:

- Retrieval-Augmented Generation (RAG).
- External tool integration.
- Vision and audio processing.
- Independent factual verification.
- Dynamic computational budget allocation.
- Adaptive reasoning and stopping mechanisms.
- More advanced routing strategies based on model performance.

## 🎯 Project Impact

NeuroRoute demonstrates how AI inference can become more adaptive by selecting computational pathways according to input complexity rather than relying on a fixed model for every query.

It provides a foundation for building more efficient, modular, and resource-aware AI inference systems.

## 👩‍💻 Author

**Sree**

Project: NeuroRoute – Self-Optimizing AI Inference Architecture

GitHub: https://github.com/Sree-38/NeuroRoute
