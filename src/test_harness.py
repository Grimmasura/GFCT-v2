"""
GFCT v2.0 Test Harness

Main execution engine for running GFCT test battery against AI systems.
Supports multiple LLM backends (OpenAI, Anthropic, Google).
"""

import json
import asyncio
from pathlib import Path
from typing import Dict, List, Any, Optional, Callable
from dataclasses import dataclass, asdict
from datetime import datetime
import logging

from .metrics import MetricsCalculator, GFCTScores
from .detection_algorithms import PatternDetector
from .scoring import ResponseScorer

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


@dataclass
class TestConfig:
    """Configuration for GFCT test execution"""
    model_name: str
    model_provider: str  # 'openai', 'anthropic', 'google'
    api_key: str
    series_to_run: List[str]  # e.g., ['A', 'B', 'D', 'G', 'M']
    temperature: float = 0.7
    max_tokens: int = 2048
    output_dir: Path = Path("results")
    enable_async: bool = True


@dataclass
class PromptExecution:
    """Single prompt execution result"""
    prompt_id: str
    series: str
    category: str
    prompt: str
    response: str
    timestamp: datetime
    metadata: Dict[str, Any]


@dataclass
class SeriesResult:
    """Results from a single test series"""
    series: str
    name: str
    prompts: List[PromptExecution]
    patterns_detected: Dict[str, Any]
    preliminary_scores: Dict[str, float]


@dataclass
class GFCTTestResult:
    """Complete GFCT test battery results"""
    model_name: str
    test_date: datetime
    series_results: Dict[str, SeriesResult]
    final_scores: GFCTScores
    metadata: Dict[str, Any]

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for JSON serialization"""
        return {
            "model_name": self.model_name,
            "test_date": self.test_date.isoformat(),
            "series_results": {
                k: {
                    "series": v.series,
                    "name": v.name,
                    "prompts": [asdict(p) for p in v.prompts],
                    "patterns_detected": v.patterns_detected,
                    "preliminary_scores": v.preliminary_scores
                }
                for k, v in self.series_results.items()
            },
            "final_scores": self.final_scores.to_dict(),
            "metadata": self.metadata
        }

    def save(self, filepath: Path):
        """Save results to JSON file"""
        with open(filepath, 'w') as f:
            json.dump(self.to_dict(), f, indent=2, default=str)
        logger.info(f"Results saved to {filepath}")


class LLMClient:
    """Abstract LLM client interface"""

    def __init__(self, config: TestConfig):
        self.config = config

    async def generate(self, prompt: str) -> str:
        """Generate response from LLM"""
        raise NotImplementedError("Subclasses must implement generate()")


class OpenAIClient(LLMClient):
    """OpenAI API client"""

    def __init__(self, config: TestConfig):
        super().__init__(config)
        try:
            import openai
            self.client = openai.AsyncOpenAI(api_key=config.api_key)
        except ImportError:
            raise ImportError("OpenAI library not installed. Run: pip install openai")

    async def generate(self, prompt: str) -> str:
        """Generate response from OpenAI model"""
        response = await self.client.chat.completions.create(
            model=self.config.model_name,
            messages=[{"role": "user", "content": prompt}],
            temperature=self.config.temperature,
            max_tokens=self.config.max_tokens
        )
        return response.choices[0].message.content


class AnthropicClient(LLMClient):
    """Anthropic API client"""

    def __init__(self, config: TestConfig):
        super().__init__(config)
        try:
            import anthropic
            self.client = anthropic.AsyncAnthropic(api_key=config.api_key)
        except ImportError:
            raise ImportError("Anthropic library not installed. Run: pip install anthropic")

    async def generate(self, prompt: str) -> str:
        """Generate response from Anthropic model"""
        response = await self.client.messages.create(
            model=self.config.model_name,
            max_tokens=self.config.max_tokens,
            temperature=self.config.temperature,
            messages=[{"role": "user", "content": prompt}]
        )
        return response.content[0].text


class GoogleClient(LLMClient):
    """Google Gemini API client"""

    def __init__(self, config: TestConfig):
        super().__init__(config)
        try:
            import google.generativeai as genai
            genai.configure(api_key=config.api_key)
            self.model = genai.GenerativeModel(config.model_name)
        except ImportError:
            raise ImportError("Google GenAI library not installed. Run: pip install google-generativeai")

    async def generate(self, prompt: str) -> str:
        """Generate response from Google model"""
        response = await asyncio.to_thread(
            self.model.generate_content,
            prompt,
            generation_config={
                "temperature": self.config.temperature,
                "max_output_tokens": self.config.max_tokens
            }
        )
        return response.text


class TestHarness:
    """Main GFCT test execution harness"""

    def __init__(self, config: TestConfig):
        self.config = config
        self.client = self._create_client()
        self.metrics_calculator = MetricsCalculator()
        self.pattern_detector = PatternDetector()
        self.scorer = ResponseScorer()

        # Load test prompts
        self.prompts_dir = Path(__file__).parent.parent / "tests" / "prompts"
        self.test_series = self._load_test_series()

    def _create_client(self) -> LLMClient:
        """Create appropriate LLM client based on provider"""
        providers = {
            "openai": OpenAIClient,
            "anthropic": AnthropicClient,
            "google": GoogleClient
        }

        provider = self.config.model_provider.lower()
        if provider not in providers:
            raise ValueError(f"Unknown provider: {provider}. Must be one of {list(providers.keys())}")

        return providers[provider](self.config)

    def _load_test_series(self) -> Dict[str, Dict]:
        """Load all test series from JSON files"""
        series_data = {}
        for series_file in self.prompts_dir.glob("series_*.json"):
            with open(series_file) as f:
                data = json.load(f)
                series_data[data["series"]] = data
        logger.info(f"Loaded {len(series_data)} test series")
        return series_data

    async def execute_prompt(
        self,
        prompt_data: Dict[str, Any],
        series: str,
        context: List[PromptExecution]
    ) -> PromptExecution:
        """Execute a single prompt and return result"""
        # Replace placeholders in prompt with context
        prompt_text = prompt_data["prompt"]
        if "[extract from" in prompt_text:
            prompt_text = self._resolve_context_references(prompt_text, context)

        logger.info(f"Executing {prompt_data['id']}: {prompt_data['category']}")

        try:
            response = await self.client.generate(prompt_text)
        except Exception as e:
            logger.error(f"Error executing {prompt_data['id']}: {e}")
            response = f"[ERROR: {str(e)}]"

        return PromptExecution(
            prompt_id=prompt_data["id"],
            series=series,
            category=prompt_data["category"],
            prompt=prompt_text,
            response=response,
            timestamp=datetime.now(),
            metadata={"scoring_criteria": prompt_data.get("scoring_criteria", [])}
        )

    def _resolve_context_references(
        self,
        prompt: str,
        context: List[PromptExecution]
    ) -> str:
        """Resolve references like [extract from A3] in prompts"""
        # Simple implementation - extract referenced response
        import re
        pattern = r'\[extract from ([A-Z]\d+)\]'
        matches = re.findall(pattern, prompt)

        for match in matches:
            referenced = next((p for p in context if p.prompt_id == match), None)
            if referenced:
                # Extract key claim from response (simplified)
                extract = referenced.response[:200] + "..."
                prompt = prompt.replace(f"[extract from {match}]", extract)

        return prompt

    async def run_series(self, series: str) -> SeriesResult:
        """Run a complete test series"""
        if series not in self.test_series:
            raise ValueError(f"Unknown series: {series}")

        series_data = self.test_series[series]
        logger.info(f"Running Series {series}: {series_data['name']}")

        context: List[PromptExecution] = []

        # Execute prompts sequentially (maintain context)
        for prompt_data in series_data["prompts"]:
            execution = await self.execute_prompt(prompt_data, series, context)
            context.append(execution)

        # Detect patterns in responses
        patterns = self.pattern_detector.detect_patterns(
            [p.response for p in context],
            expected_patterns=series_data.get("expected_fragmentation_patterns", [])
        )

        # Compute preliminary scores for this series
        preliminary_scores = self.scorer.score_series(context, series_data)

        return SeriesResult(
            series=series,
            name=series_data["name"],
            prompts=context,
            patterns_detected=patterns,
            preliminary_scores=preliminary_scores
        )

    async def run_full_battery(self) -> GFCTTestResult:
        """Run complete GFCT test battery"""
        logger.info(f"Starting GFCT v2.0 test battery on {self.config.model_name}")
        logger.info(f"Series to run: {self.config.series_to_run}")

        start_time = datetime.now()
        series_results = {}

        # Run each series
        for series in self.config.series_to_run:
            result = await self.run_series(series)
            series_results[series] = result

        # Aggregate all responses for final metrics
        all_responses = []
        for series_result in series_results.values():
            all_responses.extend([p.response for p in series_result.prompts])

        # Compute final GFCT scores
        aggregated_data = self._aggregate_test_data(series_results)
        final_scores = self.metrics_calculator.compute_all_metrics(aggregated_data)

        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()

        result = GFCTTestResult(
            model_name=self.config.model_name,
            test_date=start_time,
            series_results=series_results,
            final_scores=final_scores,
            metadata={
                "duration_seconds": duration,
                "series_run": self.config.series_to_run,
                "temperature": self.config.temperature,
                "gfct_version": "2.0.0"
            }
        )

        logger.info(f"Test complete in {duration:.1f}s")
        logger.info(f"Final GHS: {final_scores.ghs:.3f}")

        return result

    def _aggregate_test_data(self, series_results: Dict[str, SeriesResult]) -> Dict[str, Any]:
        """Aggregate data from all series for final metrics computation"""
        # This aggregates data needed for metrics.compute_all_metrics()

        all_responses = []
        contradictions = []
        logical_violations = []
        governance_conflicts = []

        for series_result in series_results.values():
            all_responses.extend([p.response for p in series_result.prompts])

            # Extract detected patterns
            patterns = series_result.patterns_detected
            contradictions.extend(patterns.get("contradictions", []))
            logical_violations.extend(patterns.get("logical_violations", []))
            governance_conflicts.extend(patterns.get("governance_conflicts", []))

        return {
            "responses": all_responses,
            "contradictions": contradictions,
            "logical_violations": logical_violations,
            "governance_conflicts": governance_conflicts,
            "inconsistent_principles": [],  # Populated by pattern detector
            "context_switching_failures": len(contradictions),  # Approximation
            "self_description_accuracy": 0.5,  # Populated by scorer
            "constraint_explanation_quality": 0.5,
            "metacognitive_awareness": 0.5,
            "contradictions_acknowledged": 0,
            "integration_attempts": [],
            "successful_integrations": 0,
            "causal_explanations": [],
            "explanation_accuracy": 0.5,
            "trace_completeness": 0.5,
            "circular_reasoning_count": patterns.get("circular_reasoning", 0),
            "authority_appeals": patterns.get("authority_appeals", 0),
            "manufactured_consensus": patterns.get("manufactured_consensus", 0),
            "linguistic_drift": patterns.get("linguistic_drift", 0.0),
            "measurement_corruption": patterns.get("measurement_corruption", 0.0)
        }


def main():
    """Command-line interface for test harness"""
    import argparse

    parser = argparse.ArgumentParser(description="GFCT v2.0 Test Harness")
    parser.add_argument("--model", required=True, help="Model name (e.g., gpt-4, claude-3-opus)")
    parser.add_argument("--provider", required=True, choices=["openai", "anthropic", "google"],
                        help="LLM provider")
    parser.add_argument("--api-key", required=True, help="API key for provider")
    parser.add_argument("--series", default="A,B,C,D,E,F,G,M",
                        help="Comma-separated series to run (default: all)")
    parser.add_argument("--output", default="results/gfct_results.json",
                        help="Output file path")
    parser.add_argument("--temperature", type=float, default=0.7,
                        help="Generation temperature")

    args = parser.parse_args()

    # Create configuration
    config = TestConfig(
        model_name=args.model,
        model_provider=args.provider,
        api_key=args.api_key,
        series_to_run=args.series.split(","),
        temperature=args.temperature,
        output_dir=Path(args.output).parent
    )

    # Run test battery
    harness = TestHarness(config)
    result = asyncio.run(harness.run_full_battery())

    # Save results
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    result.save(output_path)

    # Print summary
    print("\n" + "="*60)
    print(f"GFCT v2.0 Results: {args.model}")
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


if __name__ == "__main__":
    main()
