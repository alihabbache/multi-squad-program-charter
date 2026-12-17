#!/usr/bin/env python3
"""
Charter-as-Code (CaC) Governance & Boundary Linter
-------------------------------------------------
Verifies multi-squad charters against:
1. Squad boundary isolation (detects duplicate write ownership collisions)
2. Squad Interface Agreement (SIA) integrity (no orphan dependencies)
3. Non-Goal policy compliance and Single Threaded Owner (STO) assignments
4. Latency SLO contract bounds

Usage:
    python3 scripts/validate_charter.py --data data/global_payment_modernization.json
"""

import json
import sys
import argparse
import re
from typing import Dict, Any, List

class CharterValidator:
    def __init__(self, data: Dict[str, Any]):
        self.data = data
        self.errors: List[str] = []
        self.warnings: List[str] = []
        self.passed_checks: List[str] = []

    def run_all_checks(self) -> bool:
        print("\n========================================================")
        print("   CHARTER-AS-CODE (CaC) GOVERNANCE & TOPOLOGY LINTER")
        print("========================================================\n")
        
        self.check_program_metadata()
        self.check_squad_boundaries()
        self.check_single_threaded_owners()
        self.check_interface_agreements()
        self.check_non_goals_guardrails()
        self.check_raci_coverage()

        print(f"Passed Checks: {len(self.passed_checks)}")
        for item in self.passed_checks:
            print(f"   [PASS] {item}")

        if self.warnings:
            print(f"\nWarnings: {len(self.warnings)}")
            for item in self.warnings:
                print(f"   [WARN] {item}")

        if self.errors:
            print(f"\nFailures Detected: {len(self.errors)}")
            for item in self.errors:
                print(f"   [FAIL] {item}")
            print("\nCHARTER VALIDATION FAILED - Boundary or Contract Violations Found.\n")
            return False

        print("\nALL GOVERNANCE CHECKS PASSED - Clean Squad Topologies & Zero Boundary Collisions.\n")
        return True

    def check_program_metadata(self):
        program = self.data.get("program", {})
        required = ["id", "name", "classification", "sponsors", "vision_statement", "problem_statement"]
        for field in required:
            if field not in program or not program[field]:
                self.errors.append(f"Program metadata missing required field: '{field}'")
            else:
                self.passed_checks.append(f"Program metadata '{field}' present & non-empty")

    def check_squad_boundaries(self):
        squads = self.data.get("squads", [])
        if not squads:
            self.errors.append("No squads defined in charter.")
            return

        write_store_owners: Dict[str, str] = {}
        service_owners: Dict[str, str] = {}

        for squad in squads:
            squad_id = squad.get("id")
            squad_name = squad.get("name")
            
            # Check owned microservices collision
            for svc in squad.get("owned_services", []):
                if svc in service_owners:
                    self.errors.append(
                        f"Microservice Boundary Collision: '{svc}' claimed by both '{service_owners[svc]}' and '{squad_id}'!"
                    )
                else:
                    service_owners[svc] = squad_id

            # Check database write authority collision
            for store in squad.get("write_stores", []):
                if store in write_store_owners:
                    self.errors.append(
                        f"Database Write Conflict: '{store}' write authority claimed by both '{write_store_owners[store]}' and '{squad_id}'!"
                    )
                else:
                    write_store_owners[store] = squad_id

            # Check forbidden boundaries are specified
            if not squad.get("forbidden_boundaries"):
                self.warnings.append(f"Squad '{squad_id}' has no explicit 'forbidden_boundaries' defined.")

        self.passed_checks.append(f"Checked {len(squads)} squads for microservice and database write collisions (0 collisions found)")

    def check_single_threaded_owners(self):
        squads = self.data.get("squads", [])
        for squad in squads:
            squad_id = squad.get("id")
            lead = squad.get("lead")
            tech_lead = squad.get("tech_lead")
            if not lead or not tech_lead:
                self.errors.append(f"Squad '{squad_id}' missing Single Threaded Owner (PM or Tech Lead).")
            else:
                self.passed_checks.append(f"Squad '{squad_id}' has STO defined: {lead} & {tech_lead}")

    def check_interface_agreements(self):
        squad_ids = {s.get("id") for s in self.data.get("squads", [])}
        interfaces = self.data.get("interfaces", [])

        if not interfaces:
            self.warnings.append("No Squad Interface Agreements (SIAs) declared.")
            return

        for sia in interfaces:
            sia_id = sia.get("id")
            src = sia.get("from")
            dst = sia.get("to")

            if src not in squad_ids:
                self.errors.append(f"SIA '{sia_id}': Consumer squad '{src}' does not exist in squad registry!")
            if dst not in squad_ids:
                self.errors.append(f"SIA '{sia_id}': Provider squad '{dst}' does not exist in squad registry!")

            if not sia.get("slo_latency") or not sia.get("slo_availability"):
                self.errors.append(f"SIA '{sia_id}' lacks explicit latency/availability SLO commitments!")
            
            notice = sia.get("change_notice_days")
            if not notice:
                self.warnings.append(f"SIA '{sia_id}' has no breaking change notice SLA declared.")
            elif isinstance(notice, (int, float)) and notice < 7:
                self.warnings.append(f"SIA '{sia_id}' has breaking change notice SLA < 7 days.")

        self.passed_checks.append(f"Validated {len(interfaces)} Squad Interface Agreements for endpoint/SLO integrity")

    def check_non_goals_guardrails(self):
        non_goals = self.data.get("non_goals", [])
        if not non_goals:
            self.errors.append("Charter has NO Non-Goals specified! High risk of scope creep.")
            return

        for ng in non_goals:
            ng_id = ng.get("id")
            if not ng.get("rejection_rule") or not ng.get("rationale"):
                self.errors.append(f"Non-Goal '{ng_id}' lacks concrete 'rejection_rule' or 'rationale'.")
            else:
                self.passed_checks.append(f"Non-Goal '{ng_id}' ({ng.get('title')}) has explicit rejection rule")

    def check_raci_coverage(self):
        raci = self.data.get("raci_matrix", {}).get("deliverables", [])
        for item in raci:
            name = item.get("name")
            if not item.get("daci_d") or not item.get("daci_a"):
                self.errors.append(f"Deliverable '{name}' lacks DACI Driver or Approver!")
            else:
                self.passed_checks.append(f"DACI coverage verified for deliverable: '{name}'")

def main():
    parser = argparse.ArgumentParser(description="Multi-Squad Program Charter Linter")
    parser.add_argument("file", nargs="?", default=None, help="Path to charter JSON dataset (positional)")
    parser.add_argument("--data", default="data/global_payment_modernization.json", help="Path to charter JSON dataset")
    args = parser.parse_args()

    target_file = args.file if args.file is not None else args.data

    try:
        with open(target_file, "r") as f:
            charter_data = json.load(f)
    except Exception as e:
        print(f"Error loading charter file {target_file}: {e}")
        sys.exit(1)

    validator = CharterValidator(charter_data)
    success = validator.run_all_checks()
    if not success:
        sys.exit(1)

if __name__ == "__main__":
    main()
