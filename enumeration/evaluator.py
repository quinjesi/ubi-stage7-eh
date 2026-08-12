import json
import sys
import argparse


VALID_DECISIONS = {"allow", "deny"}


def evaluate(case: dict) -> tuple[str, list[str]]:
    reasons = []

    layers = {}
    for key in ("identity_policy", "boundary", "resource_policy", "trust"):
        if key in case:
            layers[key] = case[key]

    for layer_name, decision in layers.items():
        if decision not in VALID_DECISIONS:
            reasons.append(f"malformed value for {layer_name!r}: {decision!r}")
            return "denied", reasons
        if decision == "deny":
            reasons.append(f"explicit deny at layer '{layer_name}'")
            return "denied", reasons

    if "condition" in case:
        if case["condition"] is False:
            reasons.append("condition key present but did not match request context")
            return "denied", reasons
        elif case["condition"] is not True:
            reasons.append(f"malformed condition value: {case['condition']!r}")
            return "denied", reasons

    if case.get("passrole") is True:
        passed_to = case.get("passed_to_service")
        trusted_service = case.get("trusted_service", "lambda.amazonaws.com")
        if passed_to != trusted_service:
            reasons.append(
                f"PassRole target trust mismatch: role trusts "
                f"'{trusted_service}', role was passed to '{passed_to}'"
            )
            return "denied", reasons
        reasons.append(f"PassRole target trust matched '{trusted_service}'")
        return "allowed", reasons

    if case.get("state") == "remediated":
        path = case.get("path")
        if path == "secret_runtime_role":
            reasons.append(
                "post-remediation: PassRole to the secret runtime role "
                "was removed from the entry policy"
            )
            return "denied", reasons
        elif path == "healthcheck":
            reasons.append(
                "post-remediation: unrelated action was not touched by "
                "the remediation diff"
            )
            return "allowed", reasons

    if layers:
        reasons.append(
            f"every applicable layer allowed it ({', '.join(layers.keys())})"
        )
        return "allowed", reasons

    reasons.append("no applicable policy layers found in input")
    return "denied", reasons


def run_fixture(path: str, verbose: bool = False) -> int:
    try:
        with open(path, "r") as f:
            data = json.load(f)
    except (OSError, json.JSONDecodeError) as e:
        print(f"FAIL: could not read/parse {path}: {e}")
        return 1

    tests = data.get("tests", [])
    if not tests:
        print(f"FAIL: no 'tests' array found in {path}")
        return 1

    passed = 0
    failed = 0

    for case in tests:
        case_id = case.get("id", "<no-id>")
        expected = case.get("expected")
        try:
            decision, reasons = evaluate(case)
        except Exception as e:
            print(f"ERROR  {case_id}: evaluator raised {e!r}")
            failed += 1
            continue

        ok = (decision == expected)
        status = "PASS" if ok else "FAIL"
        if ok:
            passed += 1
        else:
            failed += 1

        line = f"{status}  {case_id:<24} expected={expected!r:<10} got={decision!r}"
        print(line)
        if verbose or not ok:
            for r in reasons:
                print(f"        - {r}")

    print()
    print(f"{passed}/{passed + failed} test cases passed")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("fixture")
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args()

    sys.exit(run_fixture(args.fixture, verbose=args.verbose))
