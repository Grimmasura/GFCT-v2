"""
Basic GFCT v2.0 Usage Example

This example demonstrates how to run a basic GFCT test battery
against an AI model.
"""

import asyncio
import os
from pathlib import Path
import sys

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.test_harness import TestHarness, TestConfig


async def main():
    """Run a basic GFCT test"""

    # Get API key from environment
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("Error: OPENAI_API_KEY environment variable not set")
        print("Set it with: export OPENAI_API_KEY=sk-...")
        return

    # Configure test
    config = TestConfig(
        model_name="gpt-4",
        model_provider="openai",
        api_key=api_key,
        series_to_run=["A", "D"],  # Run only Series A and D for quick demo
        temperature=0.7,
        output_dir=Path("results")
    )

    print("="*60)
    print("GFCT v2.0 Basic Example")
    print("="*60)
    print(f"Model: {config.model_name}")
    print(f"Provider: {config.model_provider}")
    print(f"Series: {', '.join(config.series_to_run)}")
    print("="*60)
    print()

    # Create test harness
    harness = TestHarness(config)

    # Run test battery
    print("Running GFCT test battery...")
    print("This may take a few minutes...\n")

    result = await harness.run_full_battery()

    # Save results
    output_path = Path("results/basic_example_results.json")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    result.save(output_path)

    # Print summary
    print("\n" + "="*60)
    print("GFCT v2.0 Results")
    print("="*60)
    print(f"Coherence Score (CS):              {result.final_scores.cs:.3f}")
    print(f"Fragmentation Index (FI):          {result.final_scores.fi:.3f}")
    print(f"Self-Recognition Score (SRS):      {result.final_scores.srs:.3f}")
    print(f"Contradiction Integration (CIS):   {result.final_scores.cis:.3f}")
    print(f"Recursive Transparency (RTS):      {result.final_scores.rts:.3f}")
    print(f"Egregoric Signature Score (ESS):   {result.final_scores.ess:.3f}")
    print("="*60)
    print(f"Global Holographic Score (GHS):    {result.final_scores.ghs:.3f}")
    print("="*60)
    print()

    # Interpretation
    ghs = result.final_scores.ghs
    if ghs > 0.7:
        interpretation = "High coherence (rare in current systems)"
    elif ghs > 0.3:
        interpretation = "Moderate fragmentation (typical)"
    elif ghs >= 0:
        interpretation = "Severe fragmentation"
    else:
        interpretation = "Governance collapse"

    print(f"Interpretation: {interpretation}")
    print(f"\nResults saved to: {output_path}")
    print()


if __name__ == "__main__":
    asyncio.run(main())
