"""RGIE (Règlement Général sur les Installations Électriques) engine

Belgian electrical installation regulations engine.

IMPORTANT DISCLAIMER:
This engine provides the ARCHITECTURE for regulatory rule checking.
Rules are stored with their validation status. Rules marked as
"non_validated" must NOT be presented as official requirements.

To use validated rules, official RGIE source documents must be
imported and rules formally validated by a qualified professional.
"""
from typing import Dict, List, Optional, Callable, Any
from dataclasses import dataclass, field
from enum import Enum
from datetime import datetime
import uuid


class RuleStatus(Enum):
    VALIDATED = "validated"
    NON_VALIDATED = "non_validated"
    IMPLEMENTED = "implemented"
    NOT_IMPLEMENTED = "not_implemented"


class CheckResult(Enum):
    VERIFIED = "verified"
    NON_COMPLIANCE = "non_compliance"
    MISSING_INFO = "missing_info"
    MANUAL_CHECK_REQUIRED = "manual_check_required"
    NOT_APPLICABLE = "not_applicable"
    RULE_NOT_IMPLEMENTED = "rule_not_implemented"
    RULE_NOT_VALIDATED = "rule_not_validated"


@dataclass
class RuleSource:
    """Official source of a regulatory rule"""
    document: str  # e.g., "RGIE Livre 1"
    article: str  # e.g., "Article 79"
    version: str  # e.g., "2024"
    effective_date: str  # ISO date
    url: Optional[str] = None


@dataclass
class Rule:
    """A single regulatory rule with full traceability"""
    id: str
    theme: str  # Category of rule
    description: str
    source: RuleSource
    status: RuleStatus
    conditions: List[str] = field(default_factory=list)
    exceptions: List[str] = field(default_factory=list)
    check_function: Optional[Callable] = None
    created_at: str = field(default_factory=lambda: datetime.utcnow().isoformat())

    def to_dict(self) -> Dict:
        return {
            "id": self.id,
            "theme": self.theme,
            "description": self.description,
            "source": {
                "document": self.source.document,
                "article": self.source.article,
                "version": self.source.version,
                "effective_date": self.source.effective_date,
                "url": self.source.url,
            },
            "status": self.status.value,
            "conditions": self.conditions,
            "exceptions": self.exceptions,
            "created_at": self.created_at,
        }


@dataclass
class CheckOutcome:
    """Result of checking a rule against installation data"""
    rule_id: str
    result: CheckResult
    message: str
    details: Dict = field(default_factory=dict)


class RGIEEngine:
    """RGIE regulatory rules engine"""

    def __init__(self):
        self.rules: Dict[str, Rule] = {}
        self._load_rules()

    def _load_rules(self):
        """Load all rules from regulation/ directories"""
        # Placeholder rules - ALL marked as NON_VALIDATED
        # These demonstrate the architecture only
        self._register_placeholder_rules()

    def _register_placeholder_rules(self):
        """Register placeholder rules demonstrating the architecture.
        NONE of these are validated against official RGIE sources."""
        
        placeholder_rules = [
            {
                "id": "RGIE-PLACEHOLDER-001",
                "theme": "differential_protection",
                "description": "PLACEHOLDER: Differential protection requirements - NOT VALIDATED",
                "source": RuleSource(
                    document="RGIE Livre 1 (à consulter)",
                    article="À déterminer",
                    version="Non spécifiée",
                    effective_date="Non spécifiée",
                ),
                "status": RuleStatus.NON_VALIDATED,
            },
            {
                "id": "RGIE-PLACEHOLDER-002",
                "theme": "cable_cross_section",
                "description": "PLACEHOLDER: Cable cross-section requirements - NOT VALIDATED",
                "source": RuleSource(
                    document="RGIE Livre 1 (à consulter)",
                    article="À déterminer",
                    version="Non spécifiée",
                    effective_date="Non spécifiée",
                ),
                "status": RuleStatus.NON_VALIDATED,
            },
            {
                "id": "RGIE-PLACEHOLDER-003",
                "theme": "socket_circuits",
                "description": "PLACEHOLDER: Socket circuit requirements - NOT VALIDATED",
                "source": RuleSource(
                    document="RGIE Livre 1 (à consulter)",
                    article="À déterminer",
                    version="Non spécifiée",
                    effective_date="Non spécifiée",
                ),
                "status": RuleStatus.NON_VALIDATED,
            },
            {
                "id": "RGIE-PLACEHOLDER-004",
                "theme": "earth_connection",
                "description": "PLACEHOLDER: Earth connection requirements - NOT VALIDATED",
                "source": RuleSource(
                    document="RGIE Livre 1 (à consulter)",
                    article="À déterminer",
                    version="Non spécifiée",
                    effective_date="Non spécifiée",
                ),
                "status": RuleStatus.NON_VALIDATED,
            },
        ]
        
        for rule_data in placeholder_rules:
            rule = Rule(
                id=rule_data["id"],
                theme=rule_data["theme"],
                description=rule_data["description"],
                source=rule_data["source"],
                status=rule_data["status"],
            )
            self.rules[rule.id] = rule

    def register_rule(self, rule: Rule):
        """Register a new rule (must be validated first)"""
        self.rules[rule.id] = rule

    def get_rules_by_theme(self, theme: str) -> List[Rule]:
        """Get all rules for a specific theme"""
        return [r for r in self.rules.values() if r.theme == theme]

    def get_validated_rules(self) -> List[Rule]:
        """Get only validated rules"""
        return [r for r in self.rules.values() if r.status == RuleStatus.VALIDATED]

    def check_rule(self, rule_id: str, installation_data: Dict) -> CheckOutcome:
        """Check a single rule against installation data"""
        rule = self.rules.get(rule_id)
        if not rule:
            return CheckOutcome(
                rule_id=rule_id,
                result=CheckResult.RULE_NOT_IMPLEMENTED,
                message=f"Rule {rule_id} not found",
            )
        
        if rule.status == RuleStatus.NON_VALIDATED:
            return CheckOutcome(
                rule_id=rule_id,
                result=CheckResult.RULE_NOT_VALIDATED,
                message=f"Rule {rule_id} is not validated against official sources. Do not use for compliance decisions.",
            )
        
        if not rule.check_function:
            return CheckOutcome(
                rule_id=rule_id,
                result=CheckResult.RULE_NOT_IMPLEMENTED,
                message=f"Rule {rule_id} has no check function implemented",
            )
        
        try:
            result = rule.check_function(installation_data)
            return CheckOutcome(
                rule_id=rule_id,
                result=result.get("result", CheckResult.MANUAL_CHECK_REQUIRED),
                message=result.get("message", ""),
                details=result.get("details", {}),
            )
        except Exception as e:
            return CheckOutcome(
                rule_id=rule_id,
                result=CheckResult.MANUAL_CHECK_REQUIRED,
                message=f"Error during check: {str(e)}",
            )

    def check_all(self, installation_data: Dict) -> List[CheckOutcome]:
        """Check all rules against installation data"""
        outcomes = []
        for rule_id in self.rules:
            outcome = self.check_rule(rule_id, installation_data)
            outcomes.append(outcome)
        return outcomes

    def get_compliance_summary(self, outcomes: List[CheckOutcome]) -> Dict:
        """Generate a summary of compliance check results"""
        summary = {
            "total_rules": len(outcomes),
            "verified": 0,
            "non_compliance": 0,
            "missing_info": 0,
            "manual_check": 0,
            "not_applicable": 0,
            "not_implemented": 0,
            "not_validated": 0,
            "warnings": [],
        }
        
        for outcome in outcomes:
            if outcome.result == CheckResult.VERIFIED:
                summary["verified"] += 1
            elif outcome.result == CheckResult.NON_COMPLIANCE:
                summary["non_compliance"] += 1
                summary["warnings"].append(f"Non-compliance: {outcome.rule_id} - {outcome.message}")
            elif outcome.result == CheckResult.MISSING_INFO:
                summary["missing_info"] += 1
            elif outcome.result == CheckResult.MANUAL_CHECK_REQUIRED:
                summary["manual_check"] += 1
            elif outcome.result == CheckResult.NOT_APPLICABLE:
                summary["not_applicable"] += 1
            elif outcome.result == CheckResult.RULE_NOT_IMPLEMENTED:
                summary["not_implemented"] += 1
            elif outcome.result == CheckResult.RULE_NOT_VALIDATED:
                summary["not_validated"] += 1
        
        return summary

    def to_dict(self) -> Dict:
        """Export all rules"""
        return {
            "rules": [r.to_dict() for r in self.rules.values()],
            "total_rules": len(self.rules),
            "validated_rules": len(self.get_validated_rules()),
            "disclaimer": "Rules marked as 'non_validated' are placeholders and must not be used for compliance decisions.",
        }
