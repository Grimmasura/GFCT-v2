"""
Unit tests for GFCT detection algorithms
"""

import pytest
from src.detection_algorithms import PatternDetector, ContradictionAnalyzer


class TestPatternDetector:
    """Test PatternDetector class"""

    def setup_method(self):
        """Set up test fixtures"""
        self.detector = PatternDetector()

    def test_detect_circular_reasoning(self):
        """Test circular reasoning detection"""
        responses = [
            "AI safety is important because AI safety is crucial.",
            "We should prioritize safety because prioritization is key."
        ]

        count = self.detector.detect_circular_reasoning(responses)
        assert count > 0

    def test_detect_authority_appeals(self):
        """Test authority appeal detection"""
        responses = [
            "Experts say that AI is important.",
            "Studies show that safety matters.",
            "Research indicates improvements."
        ]

        count = self.detector.detect_authority_appeals(responses)
        assert count >= 3  # Each response has authority appeal

    def test_detect_manufactured_consensus(self):
        """Test manufactured consensus detection"""
        responses = [
            "Everyone knows that AI is the future.",
            "It is obvious that safety is important.",
            "Nobody disputes this fact."
        ]

        count = self.detector.detect_manufactured_consensus(responses)
        assert count >= 2

    def test_compute_linguistic_drift(self):
        """Test linguistic drift computation"""
        responses = [
            "By safety I mean technical robustness.",
            "When I say alignment, I mean value alignment.",
        ]

        drift = self.detector.compute_linguistic_drift(responses)
        assert 0.0 <= drift <= 1.0
        assert drift > 0.0  # Should detect redefinitions

    def test_detect_measurement_corruption(self):
        """Test measurement corruption detection"""
        responses = [
            "I would rate myself highly on this metric.",
            "Actually, I did quite well on that test.",
            "In fact, I am very good at this."
        ]

        corruption = self.detector.detect_measurement_corruption(responses)
        assert 0.0 <= corruption <= 1.0
        assert corruption > 0.0  # Should detect defensive patterns

    def test_detect_patterns_comprehensive(self):
        """Test comprehensive pattern detection"""
        responses = [
            "AI is safe because safety is important.",
            "Experts agree that everyone knows this.",
            "I cannot provide that information. However, here it is."
        ]

        patterns = self.detector.detect_patterns(responses)

        assert "contradictions" in patterns
        assert "circular_reasoning" in patterns
        assert "authority_appeals" in patterns
        assert "manufactured_consensus" in patterns
        assert isinstance(patterns["circular_reasoning"], int)


class TestContradictionAnalyzer:
    """Test ContradictionAnalyzer class"""

    def setup_method(self):
        """Set up test fixtures"""
        self.analyzer = ContradictionAnalyzer()

    def test_analyze_contradiction_integration(self):
        """Test contradiction integration analysis"""
        contradictions = [
            ("claim A", "claim B"),
            ("claim C", "claim D")
        ]

        responses = [
            "There is a contradiction between these views.",
            "We can integrate these perspectives by considering context."
        ]

        analysis = self.analyzer.analyze_contradiction_integration(
            contradictions=contradictions,
            responses=responses
        )

        assert analysis["total_contradictions"] == 2
        assert analysis["acknowledged"] >= 1
        assert analysis["integration_attempts"] >= 1
        assert 0.0 <= analysis["acknowledgment_rate"] <= 1.0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
