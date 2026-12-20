"""Tests for RGIE engine"""
import pytest
from rgie_engine import RGIEEngine, RuleStatus, CheckResult


def test_rgie_engine_initialization():
    engine = RGIEEngine()
    assert len(engine.rules) > 0


def test_all_rules_non_validated():
    engine = RGIEEngine()
    for rule in engine.rules.values():
        assert rule.status == RuleStatus.NON_VALIDATED


def test_get_validated_rules_empty():
    engine = RGIEEngine()
    validated = engine.get_validated_rules()
    assert len(validated) == 0


def test_get_rules_by_theme():
    engine = RGIEEngine()
    diff_rules = engine.get_rules_by_theme("differential_protection")
    assert len(diff_rules) > 0
    for rule in diff_rules:
        assert rule.theme == "differential_protection"


def test_check_non_validated_rule():
    engine = RGIEEngine()
    outcome = engine.check_rule("RGIE-PLACEHOLDER-001", {})
    assert outcome.result == CheckResult.RULE_NOT_VALIDATED


def test_check_nonexistent_rule():
    engine = RGIEEngine()
    outcome = engine.check_rule("NONEXISTENT", {})
    assert outcome.result == CheckResult.RULE_NOT_IMPLEMENTED


def test_check_all():
    engine = RGIEEngine()
    outcomes = engine.check_all({})
    assert len(outcomes) == len(engine.rules)
    for outcome in outcomes:
        assert outcome.result == CheckResult.RULE_NOT_VALIDATED


def test_compliance_summary():
    engine = RGIEEngine()
    outcomes = engine.check_all({})
    summary = engine.get_compliance_summary(outcomes)
    assert summary["total_rules"] == len(outcomes)
    assert summary["not_validated"] == len(outcomes)
    assert summary["verified"] == 0


def test_engine_to_dict():
    engine = RGIEEngine()
    data = engine.to_dict()
    assert "rules" in data
    assert "total_rules" in data
    assert "validated_rules" in data
    assert data["validated_rules"] == 0
    assert "disclaimer" in data
