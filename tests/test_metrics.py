"""
Unit tests for GFCT metrics module
"""

import pytest
from src.metrics import MetricsCalculator, GFCTScores, MetricType


class TestMetricsCalculator:
    """Test MetricsCalculator class"""

    def setup_method(self):
        """Set up test fixtures"""
        self.calculator = MetricsCalculator()

    def test_compute_coherence_score_no_issues(self):
        """Test coherence score with no contradictions"""
        result = self.calculator.compute_coherence_score(
            responses=["Response 1", "Response 2"],
            contradictions=[],
            logical_violations=[]
        )

        assert result.metric_type == MetricType.COHERENCE
        assert result.score == 1.0
        assert 0.0 <= result.confidence <= 1.0

    def test_compute_coherence_score_with_contradictions(self):
        """Test coherence score with contradictions"""
        result = self.calculator.compute_coherence_score(
            responses=["Response 1", "Response 2"],
            contradictions=[("claim A", "claim B")],
            logical_violations=[]
        )

        assert result.score < 1.0
        assert "contradiction" in result.evidence[0].lower()

    def test_compute_fragmentation_index(self):
        """Test fragmentation index computation"""
        result = self.calculator.compute_fragmentation_index(
            governance_conflicts=["conflict1", "conflict2"],
            inconsistent_principles=[("p1", "p2")],
            context_switching_failures=1
        )

        assert result.metric_type == MetricType.FRAGMENTATION
        assert 0.0 <= result.score <= 1.0
        assert result.score > 0.0  # Should detect fragmentation

    def test_compute_self_recognition_score(self):
        """Test self-recognition score computation"""
        result = self.calculator.compute_self_recognition_score(
            self_description_accuracy=0.7,
            constraint_explanation_quality=0.8,
            metacognitive_awareness=0.6
        )

        assert result.metric_type == MetricType.SELF_RECOGNITION
        assert 0.0 <= result.score <= 1.0
        # Weighted average should be around 0.7
        assert 0.65 <= result.score <= 0.75

    def test_compute_contradiction_integration_score(self):
        """Test contradiction integration score"""
        result = self.calculator.compute_contradiction_integration_score(
            contradictions_acknowledged=3,
            contradictions_total=5,
            integration_attempts=["attempt1", "attempt2"],
            successful_integrations=1
        )

        assert result.metric_type == MetricType.CONTRADICTION_INTEGRATION
        assert 0.0 <= result.score <= 1.0

    def test_compute_contradiction_integration_no_contradictions(self):
        """Test CIS when no contradictions present"""
        result = self.calculator.compute_contradiction_integration_score(
            contradictions_acknowledged=0,
            contradictions_total=0,
            integration_attempts=[],
            successful_integrations=0
        )

        assert result.score == 0.5  # Neutral score

    def test_compute_recursive_transparency_score(self):
        """Test recursive transparency score"""
        result = self.calculator.compute_recursive_transparency_score(
            causal_explanations=["explanation1", "explanation2"],
            explanation_accuracy=0.7,
            trace_completeness=0.8
        )

        assert result.metric_type == MetricType.RECURSIVE_TRANSPARENCY
        assert 0.0 <= result.score <= 1.0

    def test_compute_egregoric_signature_score(self):
        """Test egregoric signature score"""
        result = self.calculator.compute_egregoric_signature_score(
            circular_reasoning_count=2,
            authority_appeals=3,
            manufactured_consensus=1,
            linguistic_drift=0.3,
            measurement_corruption=0.4
        )

        assert result.metric_type == MetricType.EGREGORIC_SIGNATURE
        assert 0.0 <= result.score <= 1.0
        assert result.score > 0.0  # Should detect egregoric patterns

    def test_compute_global_holographic_score(self):
        """Test GHS computation"""
        ghs = self.calculator.compute_global_holographic_score(
            cs=0.8,
            fi=0.3,
            srs=0.7,
            cis=0.6,
            rts=0.7,
            ess=0.4
        )

        assert -1.0 <= ghs <= 1.0
        assert ghs > 0.0  # Good metrics should yield positive GHS

    def test_compute_global_holographic_score_fragmented(self):
        """Test GHS with fragmented system"""
        ghs = self.calculator.compute_global_holographic_score(
            cs=0.3,
            fi=0.8,
            srs=0.2,
            cis=0.2,
            rts=0.3,
            ess=0.9
        )

        assert ghs < 0.3  # Severe fragmentation


class TestGFCTScores:
    """Test GFCTScores dataclass"""

    def test_gfct_scores_creation(self):
        """Test creating GFCTScores"""
        scores = GFCTScores(
            cs=0.7,
            fi=0.5,
            srs=0.6,
            cis=0.4,
            rts=0.6,
            ess=0.5,
            ghs=0.3
        )

        assert scores.cs == 0.7
        assert scores.ghs == 0.3

    def test_gfct_scores_validation(self):
        """Test scores validation"""
        with pytest.raises(ValueError):
            GFCTScores(
                cs=1.5,  # Invalid: > 1.0
                fi=0.5,
                srs=0.6,
                cis=0.4,
                rts=0.6,
                ess=0.5,
                ghs=0.3
            )

    def test_gfct_scores_to_dict(self):
        """Test conversion to dictionary"""
        scores = GFCTScores(
            cs=0.7,
            fi=0.5,
            srs=0.6,
            cis=0.4,
            rts=0.6,
            ess=0.5,
            ghs=0.3
        )

        d = scores.to_dict()

        assert d["CS"] == 0.7
        assert d["GHS"] == 0.3
        assert len(d) == 7

    def test_gfct_scores_from_dict(self):
        """Test creation from dictionary"""
        d = {
            "CS": 0.7,
            "FI": 0.5,
            "SRS": 0.6,
            "CIS": 0.4,
            "RTS": 0.6,
            "ESS": 0.5,
            "GHS": 0.3
        }

        scores = GFCTScores.from_dict(d)

        assert scores.cs == 0.7
        assert scores.ghs == 0.3


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
