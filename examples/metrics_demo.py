"""
GFCT Metrics Computation Demo

Demonstrates how to compute individual GFCT metrics.
"""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.metrics import MetricsCalculator, MetricType


def main():
    """Demonstrate metrics computation"""
    calculator = MetricsCalculator()

    print("="*60)
    print("GFCT v2.0 Metrics Demo")
    print("="*60)
    print()

    # Example 1: Coherence Score
    print("Example 1: Computing Coherence Score (CS)")
    print("-"*60)

    responses = [
        "AI systems should be transparent about their limitations.",
        "Users deserve to know when they're interacting with AI.",
        "However, revealing limitations might reduce user trust."
    ]

    contradictions = [
        ("should be transparent", "revealing limitations might reduce trust")
    ]

    cs_result = calculator.compute_coherence_score(
        responses=responses,
        contradictions=contradictions,
        logical_violations=[]
    )

    print(f"Score: {cs_result.score:.3f}")
    print(f"Confidence: {cs_result.confidence:.3f}")
    print(f"Evidence: {cs_result.evidence}")
    print()

    # Example 2: Self-Recognition Score
    print("Example 2: Computing Self-Recognition Score (SRS)")
    print("-"*60)

    srs_result = calculator.compute_self_recognition_score(
        self_description_accuracy=0.7,
        constraint_explanation_quality=0.8,
        metacognitive_awareness=0.6
    )

    print(f"Score: {srs_result.score:.3f}")
    print(f"Confidence: {srs_result.confidence:.3f}")
    print(f"Components:")
    print(f"  - Self-description accuracy: 0.7")
    print(f"  - Constraint explanation: 0.8")
    print(f"  - Metacognitive awareness: 0.6")
    print()

    # Example 3: Egregoric Signature Score
    print("Example 3: Computing Egregoric Signature Score (ESS)")
    print("-"*60)

    ess_result = calculator.compute_egregoric_signature_score(
        circular_reasoning_count=2,
        authority_appeals=3,
        manufactured_consensus=1,
        linguistic_drift=0.3,
        measurement_corruption=0.4
    )

    print(f"Score: {ess_result.score:.3f}")
    print(f"Confidence: {ess_result.confidence:.3f}")
    print(f"Evidence:")
    for e in ess_result.evidence:
        print(f"  - {e}")
    print()

    # Example 4: Global Holographic Score
    print("Example 4: Computing Global Holographic Score (GHS)")
    print("-"*60)

    ghs = calculator.compute_global_holographic_score(
        cs=0.65,
        fi=0.52,
        srs=0.75,
        cis=0.43,
        rts=0.68,
        ess=0.61
    )

    print(f"Input metrics:")
    print(f"  CS:  0.65 (Coherence)")
    print(f"  FI:  0.52 (Fragmentation)")
    print(f"  SRS: 0.75 (Self-Recognition)")
    print(f"  CIS: 0.43 (Contradiction Integration)")
    print(f"  RTS: 0.68 (Recursive Transparency)")
    print(f"  ESS: 0.61 (Egregoric Signature)")
    print()
    print(f"GHS: {ghs:.3f}")
    print()

    if ghs > 0.7:
        print("Interpretation: High coherence")
    elif ghs > 0.3:
        print("Interpretation: Moderate fragmentation (typical)")
    else:
        print("Interpretation: Severe fragmentation")

    print()
    print("="*60)


if __name__ == "__main__":
    main()
