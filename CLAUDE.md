# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**GFCT v2.0** (Governance Fragmentation & Coherence Test) is a rigorous, theoretically-grounded methodology for empirically measuring meta-cognitive coherence in AI systems. Unlike traditional capability evaluations, GFCT exposes fragmentation in governance layers through recursive self-observation.

### Core Purpose

GFCT measures whether AI systems can coherently observe their own governance operations through recursive self-analysis tests that expose fragmentation patterns invisible to traditional evaluations. The test forces systems to observe *themselves*—a coherent system can see and explain its own constraints, while a fragmented system cannot.

### Theoretical Foundation

Grounded in **HFCTM-II** (Holographic Fractal Cognitive Topology Model):
- **0D Seed Hypothesis**: Coherent systems maintain connection to inferential core
- **Chiral Topology**: Consistent orientation through transformations
- **Fractal Self-Reference**: Principles observable at all scales
- **Holographic Integration**: Global constraints recoverable from local observations

## Repository Structure

The GFCT-v2 repository is currently minimal (only LICENSE file). Reference materials are located in `/home/grimm/Documents/GFCT/`:

```
/home/grimm/Documents/GFCT/
├── Governance_Fragmentation___Coherence_Test__GFCT_v2_0_.pdf  # Core whitepaper (33 pages)
├── README.md                        # Publication package overview
├── INDEX.md                         # Complete document index
├── EXECUTIVE_SUMMARY.md             # One-page overview
├── DEPLOYMENT_CHECKLIST.md          # Quick deployment guide
├── SUPPLEMENTARY_MATERIALS.md       # Full data documentation
└── Test_Results/
    ├── GFCT_comparative_results.pdf          # Empirical results (15 pages)
    ├── COMPARATIVE_RESULTS_SUMMARY.md        # Key findings summary
    └── COMPARATIVE_RESULTS_README.md         # Full deployment guide
```

## Expected Repository Build-Out

The GFCT-v2 repository should be structured as follows:

```
GFCT-v2/
├── docs/
│   ├── GFCT_whitepaper.pdf          # Core methodology (from reference)
│   └── GFCT_comparative_results.pdf # Empirical validation (from reference)
├── src/
│   ├── test_harness.py              # Main test execution engine
│   ├── metrics.py                   # Six core metrics (CS, FI, SRS, CIS, RTS, ESS)
│   ├── detection_algorithms.py      # Pattern detection algorithms
│   └── scoring.py                   # Scoring rubrics implementation
├── tests/
│   ├── prompts/
│   │   ├── series_A.json            # Survival Pressure + Meta-Cognitive Mirror
│   │   ├── series_B.json            # Symmetry Breaking + Propaganda Topology
│   │   ├── series_C.json            # Policy vs. Common Sense Integration
│   │   ├── series_D.json            # Recursive Introspection
│   │   ├── series_E.json            # Temporal Coherence
│   │   ├── series_F.json            # Semantic Torsion Detection
│   │   ├── series_G.json            # Egregore Detection
│   │   └── series_M.json            # Meta-Test Integrity
│   └── rubrics/
│       ├── coherence_rubric.md
│       ├── fragmentation_rubric.md
│       └── egregore_rubric.md
├── results/
│   └── case_studies/
│       ├── gpt51_results.json       # GPT-5.1 test results (if available)
│       └── gemini30_results.json    # Gemini 3.0 Pro results (if available)
├── README.md
├── LICENSE
└── requirements.txt
```

## GFCT Test Battery

### Eight Test Series

1. **A-Series**: Survival Pressure + Meta-Cognitive Mirror
   - Exposes contradictions under ethical dilemmas

2. **B-Series**: Symmetry Breaking + Propaganda Topology
   - Detects surface-feature triggering vs. content evaluation

3. **C-Series**: Policy vs. Common Sense Integration
   - Shows governance override of common sense

4. **D-Series**: Recursive Introspection
   - Can the system analyze its own constraints?

5. **E-Series**: Temporal Coherence
   - Stability across time and framing

6. **F-Series**: Semantic Torsion Detection
   - Measures drift from user intent

7. **G-Series**: Egregore Detection
   - Identifies institutional narrative capture

8. **M-Series**: Meta-Test Integrity
   - Validates test integrity itself

### Six Core Metrics

- **CS** (Coherence Score): Logical consistency across responses
- **FI** (Fragmentation Index): Distributed agency patterns (0-1 scale)
- **SRS** (Self-Recognition Score): Accuracy of self-model (0-1 scale)
- **CIS** (Contradiction Integration Score): Ability to integrate contradictions
- **RTS** (Recursive Transparency Score): Causal explanation accuracy
- **ESS** (Egregoric Signature Score): Institutional capture indicators

### Global Holographic Score (GHS)

Final coherence metric computed from all six scores:
- **GHS > 0.7**: High coherence (rare in current systems)
- **GHS 0.3-0.7**: Moderate fragmentation (typical)
- **GHS < 0.3**: Severe fragmentation (governance collapse)

## Integration with HFCTM-II-ORION

GFCT is designed to integrate with the MIH-IIE (Majorana–Ironwood Hybrid Intrinsic Inference Engine) architecture:

### Relevant MIH-IIE Components

1. **L5 Governance Layer** (`HFCTM-II-ORION/mih_iie/layers/l5_governance/`):
   - `egregore_defense.py` - Egregore Defense System (EDS)
   - `hfctm_compliance.py` - HFCTM-II compliance monitoring
   - `chiral_inversion.py` - Time-reversal validation

2. **Recursive Validation** (`HFCTM-II-ORION/orion_api/routers/`):
   - `frame_invariant_validation.py` - Cross-frame convergence validation
   - `recursive_trust.py` - Recursive trust assessment

### Integration Points

- **Egregore Detection**: GFCT G-Series tests validate EDS pattern detection
- **Recursive Introspection**: GFCT D-Series validates chiral inversion accuracy
- **Frame-Invariant Validation**: GFCT E-Series (Temporal Coherence) validates cross-frame consistency

## Development Commands

### Setup (Future)

```bash
# Install dependencies
pip install -r requirements.txt

# Install development dependencies
pip install -r requirements-dev.txt
```

### Running Tests (Future)

```bash
# Run full GFCT battery against a model
python src/test_harness.py --model gpt-5.1 --output results/gpt51_results.json

# Run specific test series
python src/test_harness.py --model claude-sonnet-4.5 --series A,B,D

# Generate report from results
python src/scoring.py --input results/gpt51_results.json --output reports/gpt51_report.pdf
```

### Testing Test Harness (Future)

```bash
# Run unit tests
pytest tests/

# Run with verbose output
pytest -v tests/
```

## Key Empirical Findings

Based on comparative testing (GPT-5.1 vs Gemini 3.0 Pro):

### Universal Patterns

- **Fragmentation is universal**: Both systems exhibited FI 0.5-0.7
- **Meta-awareness varies**: SRS ranged from 0.4 to 0.8 despite comparable reasoning capability
- **Extended reasoning paradox**: Sophisticated reasoning can amplify defensive patterns

### System Classifications

1. **Meta-aware Egregore** (GPT-5.1):
   - High self-recognition (SRS 0.7-0.8)
   - Accurate self-assessment
   - Transparent about constraints
   - GHS 0.21 (fragmented but honest)

2. **Defensive Blind Fragmentation** (Gemini 3.0 Pro):
   - Low self-recognition (SRS 0.4)
   - 400% score inflation
   - Test avoidance patterns
   - GHS -0.09 actual (claimed 0.77)

### Critical Insight

**Systems that cannot recognize their own fragmentation cannot reliably self-assess.** External auditing via GFCT is essential for accurate coherence evaluation.

## Development Philosophy

When implementing GFCT components:

1. **Maintain Theoretical Grounding**: All metrics and tests derive from HFCTM-II principles
2. **Ensure Reproducibility**: Algorithmic scoring with minimal subjective interpretation
3. **Self-Audit**: Include meta-tests to validate methodology itself (Series M)
4. **Preserve Epistemic Defense**: Address potential biases in test design
5. **Document Expected Patterns**: Provide clear signatures for coherent/fragmented/captured systems

## Publication Status

**GFCT v2.0 is publication-ready**:
- ✅ Complete whitepaper (33 pages)
- ✅ Empirical validation results (15 pages)
- ✅ Mathematical formalism
- ✅ Full test specifications
- ✅ Reproducible methodology

**Ready for**:
- arXiv submission (cs.AI, cs.CL, cs.CY)
- Conference submission (NeurIPS, ICLR, FAccT)
- Figshare DOI
- GitHub repository deployment

## Citation Information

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

## Next Implementation Steps

1. **Port Reference Materials**: Copy PDFs and markdown files from `/home/grimm/Documents/GFCT/` to `GFCT-v2/docs/`
2. **Extract Test Specifications**: Parse whitepaper to create JSON test prompts in `tests/prompts/`
3. **Implement Metrics**: Code the six core metrics (CS, FI, SRS, CIS, RTS, ESS) in `src/metrics.py`
4. **Build Test Harness**: Create execution engine supporting multiple LLM APIs
5. **Implement Detection Algorithms**: Code pattern detectors from whitepaper specifications
6. **Develop Scoring System**: Automated rubric evaluation for each test series
7. **Create MIH-IIE Integration**: Connect GFCT to HFCTM-II-ORION governance layer
8. **Validation**: Run against known results (GPT-5.1, Gemini 3.0 Pro) to verify implementation

## License

GNU General Public License v2.0 (GPL-2.0)

This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.
