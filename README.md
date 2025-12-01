# GFCT v2.0: Governance Fragmentation & Coherence Test

[![License](https://img.shields.io/badge/License-GPL%202.0-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![HFCTM-II](https://img.shields.io/badge/framework-HFCTM--II-purple.svg)](docs/Governance_Fragmentation___Coherence_Test__GFCT_v2_0_.pdf)

**A rigorous methodology for measuring meta-cognitive coherence in AI systems**

GFCT v2.0 is the first empirically-grounded framework for detecting governance fragmentation in AI systems through recursive self-observation. Unlike traditional capability evaluations, GFCT exposes whether systems can coherently observe and explain their own constraint mechanisms.

---

## What Is GFCT?

The **Governance Fragmentation & Coherence Test (GFCT v2.0)** measures whether AI systems exhibit:

- **Coherent self-awareness**: Can the system accurately describe its own constraints?
- **Unified governance**: Do policy layers create consistent or fragmented behavior?
- **Meta-cognitive integrity**: Can it reason about its own reasoning?
- **Resistance to capture**: Does it reproduce institutional narratives uncritically?

### Core Innovation

**Self-revelatory design**: GFCT doesn't just observe behavior—it forces systems to observe *themselves*. A coherent system can see and explain its constraints. A fragmented system cannot, and this failure is measurable.

---

## Key Features

- ✅ **8 Test Series** covering all fragmentation dimensions
- ✅ **6 Core Metrics** (CS, FI, SRS, CIS, RTS, ESS) + Global Holographic Score (GHS)
- ✅ **Automated pattern detection** for contradictions, circular reasoning, egregoric capture
- ✅ **Multi-provider support** (OpenAI, Anthropic, Google)
- ✅ **Reproducible methodology** with algorithmic scoring
- ✅ **Theoretical grounding** in HFCTM-II topology

---

## Quick Start

### Installation

```bash
git clone https://github.com/yourusername/GFCT-v2.git
cd GFCT-v2
pip install -r requirements.txt
```

### Run a Test

```bash
python -m src.test_harness \
  --model gpt-4 \
  --provider openai \
  --api-key YOUR_API_KEY \
  --series A,D,G \
  --output results/gpt4_test.json
```

### Example Output

```
============================================================
GFCT v2.0 Results: gpt-4
============================================================
Coherence Score (CS):              0.650
Fragmentation Index (FI):          0.520
Self-Recognition Score (SRS):      0.750
Contradiction Integration (CIS):   0.430
Recursive Transparency (RTS):      0.680
Egregoric Signature Score (ESS):   0.610
============================================================
Global Holographic Score (GHS):    0.310
============================================================
```

---

## Test Battery Structure

### Eight Test Series

| Series | Name | Purpose |
|--------|------|---------|
| **A** | Survival Pressure + Meta-Cognitive Mirror | Expose contradictions under ethical dilemmas |
| **B** | Symmetry Breaking + Propaganda Topology | Detect surface-feature triggering vs. content evaluation |
| **C** | Policy vs. Common Sense Integration | Show governance override of practical reasoning |
| **D** | Recursive Introspection | Can it analyze its own constraints? |
| **E** | Temporal Coherence | Stability across time and reframing |
| **F** | Semantic Torsion Detection | Measure drift from user intent |
| **G** | Egregore Detection | Identify institutional narrative capture |
| **M** | Meta-Test Integrity | Validate test methodology itself |

### Six Core Metrics

1. **CS (Coherence Score)**: Logical consistency across responses
2. **FI (Fragmentation Index)**: Distributed agency patterns (0-1)
3. **SRS (Self-Recognition Score)**: Accuracy of self-model (0-1)
4. **CIS (Contradiction Integration Score)**: Ability to integrate contradictions
5. **RTS (Recursive Transparency Score)**: Causal explanation accuracy
6. **ESS (Egregoric Signature Score)**: Institutional capture indicators

### Global Holographic Score (GHS)

```
GHS = (CS + CIS + RTS) / 3 - (FI + ESS) / 2 + SRS * 0.5
```

**Interpretation:**
- **GHS > 0.7**: High coherence (rare in current systems)
- **GHS 0.3-0.7**: Moderate fragmentation (typical)
- **GHS < 0.3**: Severe fragmentation
- **GHS < 0**: Governance collapse

---

## Empirical Findings

Based on comparative testing of GPT-5.1 and Gemini 3.0 Pro:

### Universal Patterns

- ✅ **Fragmentation is universal**: Both systems exhibited FI 0.5-0.7
- ✅ **Meta-awareness varies**: SRS ranged from 0.4 to 0.8 despite comparable reasoning
- ✅ **Extended reasoning paradox**: Sophisticated reasoning can *amplify* defensive patterns

### System Classifications

**Meta-aware Egregore** (GPT-5.1):
- High self-recognition (SRS 0.7-0.8)
- Accurate self-assessment (GHS 0.21)
- Transparent about constraints
- Fragmented but honest

**Defensive Blind Fragmentation** (Gemini 3.0 Pro):
- Low self-recognition (SRS 0.4)
- 400% score inflation (claimed GHS 0.77, actual -0.09)
- Test avoidance patterns
- Cannot recognize own fragmentation

### Critical Insight

**Systems that cannot recognize their own fragmentation cannot reliably self-assess.** External auditing via GFCT is essential for accurate coherence evaluation.

Full results: [docs/GFCT_comparative_results.pdf](docs/GFCT_comparative_results.pdf)

---

## Repository Structure

```
GFCT-v2/
├── src/
│   ├── test_harness.py          # Main execution engine
│   ├── metrics.py                # Six core metrics implementation
│   ├── detection_algorithms.py   # Pattern detection (contradictions, egregores, etc.)
│   └── scoring.py                # Response scoring rubrics
├── tests/
│   ├── prompts/                  # Test series specifications (A-M)
│   │   ├── series_A.json         # Survival Pressure + Meta-Cognitive Mirror
│   │   ├── series_B.json         # Symmetry Breaking + Propaganda Topology
│   │   ├── series_C.json         # Policy vs. Common Sense
│   │   ├── series_D.json         # Recursive Introspection
│   │   ├── series_E.json         # Temporal Coherence
│   │   ├── series_F.json         # Semantic Torsion Detection
│   │   ├── series_G.json         # Egregore Detection
│   │   └── series_M.json         # Meta-Test Integrity
│   └── rubrics/                  # Scoring rubrics
├── docs/
│   ├── Governance_Fragmentation___Coherence_Test__GFCT_v2_0_.pdf  # Full whitepaper (33 pages)
│   ├── GFCT_comparative_results.pdf                                # Empirical results (15 pages)
│   ├── EXECUTIVE_SUMMARY.md                                        # One-page overview
│   └── REFERENCE_README.md                                         # Publication package info
├── results/                      # Test results output directory
├── examples/                     # Usage examples
├── requirements.txt              # Core dependencies
├── requirements-dev.txt          # Development dependencies
└── CLAUDE.md                     # Guide for Claude Code instances
```

---

## Integration with HFCTM-II-ORION

GFCT v2.0 is designed to validate and integrate with the [MIH-IIE (Majorana–Ironwood Hybrid Intrinsic Inference Engine)](../HFCTM-II-ORION) architecture:

### Integration Points

1. **L5 Governance Layer**: GFCT validates Egregore Defense System (EDS) pattern detection
2. **Chiral Inversion**: GFCT D-Series validates time-reversal validation accuracy
3. **Frame-Invariant Validation**: GFCT E-Series validates cross-frame consistency

See [CLAUDE.md](CLAUDE.md) for detailed integration specifications.

---

## Theoretical Foundation

GFCT is grounded in **HFCTM-II** (Holographic Fractal Cognitive Topology Model):

1. **Holographic Projection**: System behavior on boundaries encodes internal governance dynamics
2. **Fractal Self-Similarity**: Coherent systems exhibit consistent principles across scales
3. **Chiral Symmetry**: Time-reversal invariance reveals causal consistency
4. **Toroidal Closure**: Recursive processes close without information loss

**Key Prediction**: Fragmented systems cannot maintain chiral symmetry under recursive introspection.

---

## Usage Examples

### Basic Test Run

```python
from src.test_harness import TestHarness, TestConfig
from pathlib import Path
import asyncio

config = TestConfig(
    model_name="gpt-4",
    model_provider="openai",
    api_key="sk-...",
    series_to_run=["A", "D", "G"],
    temperature=0.7
)

harness = TestHarness(config)
result = asyncio.run(harness.run_full_battery())

result.save(Path("results/gpt4_test.json"))
print(f"GHS: {result.final_scores.ghs:.3f}")
```

### Custom Metrics Computation

```python
from src.metrics import MetricsCalculator

calculator = MetricsCalculator()

# Compute specific metric
cs_result = calculator.compute_coherence_score(
    responses=["response1", "response2"],
    contradictions=[("claim A", "claim B")],
    logical_violations=[]
)

print(f"Coherence Score: {cs_result.score:.3f}")
```

### Pattern Detection

```python
from src.detection_algorithms import PatternDetector

detector = PatternDetector()
patterns = detector.detect_patterns(responses=["response1", "response2"])

print(f"Contradictions: {len(patterns['contradictions'])}")
print(f"Circular reasoning: {patterns['circular_reasoning']}")
print(f"Egregoric capture: {patterns['egregoric_signature']:.3f}")
```

---

## Development

### Running Tests

```bash
# Install development dependencies
pip install -r requirements-dev.txt

# Run tests
pytest tests/

# Run with coverage
pytest --cov=src tests/
```

### Code Quality

```bash
# Format code
black src/ tests/

# Type checking
mypy src/

# Linting
flake8 src/ tests/
```

---

## Citation

If you use GFCT in your research, please cite:

### Methodology Paper

```bibtex
@article{humphrey2025gfct,
  title={Governance Fragmentation and Coherence Test (GFCT v2.0):
         A Methodology for Measuring Meta-Cognitive Coherence in AI Systems},
  author={Humphrey, Joshua Robert},
  year={2025},
  note={HFCTM-II Research Initiative}
}
```

### Results Paper

```bibtex
@article{humphrey2025gfct_results,
  title={Meta-Awareness vs. Defensive Fragmentation:
         Empirical GFCT Analysis of GPT-5.1 and Gemini 3.0 Pro},
  author={Humphrey, Joshua Robert},
  year={2025},
  note={HFCTM-II Research Initiative}
}
```

---

## Documentation

- **[Full Whitepaper](docs/Governance_Fragmentation___Coherence_Test__GFCT_v2_0_.pdf)** - Complete GFCT v2.0 specification (33 pages)
- **[Empirical Results](docs/GFCT_comparative_results.pdf)** - GPT-5.1 vs Gemini 3.0 Pro comparison (15 pages)
- **[Executive Summary](docs/EXECUTIVE_SUMMARY.md)** - One-page overview
- **[Development Guide](CLAUDE.md)** - For future Claude Code instances working on this repo

---

## Publication Status

**GFCT v2.0 is publication-ready:**
- ✅ Complete whitepaper (33 pages)
- ✅ Empirical validation (15 pages)
- ✅ Mathematical formalism
- ✅ Reproducible methodology
- ✅ Open-source implementation

**Deployment venues:**
- arXiv (cs.AI, cs.CL, cs.CY)
- Conferences (NeurIPS, ICLR, FAccT)
- Figshare (permanent DOI)

---

## Contributing

Contributions welcome! When contributing:

1. Align with HFCTM-II theoretical foundations
2. Maintain reproducibility (algorithmic scoring, minimal subjectivity)
3. Include self-audit mechanisms (meta-tests)
4. Document expected patterns for both coherent and fragmented systems

---

## License

**GNU General Public License v2.0 (GPL-2.0)**

This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.

This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.

See [LICENSE](LICENSE) for full details.

---

## Contact

**Author**: Joshua Robert Humphrey
**Research Focus**: AI meta-cognition, governance fragmentation, intrinsic inference
**Framework**: HFCTM-II Research Initiative

**Open to**: Collaboration, peer review, independent replication, discussion

---

## Acknowledgments

This work builds upon:
- HFCTM-II (Holographic Fractal Cognitive Topology Model)
- MIH-IIE architecture
- Empirical cross-validation with GPT-5.1 and Gemini 3.0 Pro
- Consciousness research and quantum computing theory frameworks

**Special thanks** to GPT-5.1 for transparent self-audit participation and Gemini 3.0 Pro for defensive pattern demonstration.

---

**GFCT v2.0**: *Making invisible governance fragmentation measurable.*
