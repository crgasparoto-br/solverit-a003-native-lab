"""Read-only observations for one fixed synthetic GN04 fixture; never authorize a merge."""
import json
import urllib.parse
import urllib.request

HOST = "https://api.github.com"
REPO = "/repos/crgasparoto-br/solverit-a003-native-lab"
ID = 1499935566
BASE = "0aa9642c02ac091ba2eb942d52760c32d89a55c6"
HEAD = "a4f1886eb1eac9aae193f902b4e95fc711a3fe33"
TARGET = "lab/revoke-target"
CANDIDATE = "lab/revoke-candidate"
APP = 6259136
CHECK = "gn04-candidate-authority"

def read(path):
    req = urllib.request.Request(HOST + path, headers={
        "Accept": "application/vnd.github+json", "User-Agent": "gn04-public-observer",
        "Cache-Control": "no-cache",
    }, method="GET")
    with urllib.request.urlopen(req, timeout=8) as response:
        return response.headers.get("Date"), json.load(response)

def bound(pr, check, check_id):
    base, head = pr["base"], pr["head"]
    return (
        pr["state"] == "open" and pr["merged"] is False
        and base["repo"]["id"] == ID and head["repo"]["id"] == ID
        and (base["ref"], base["sha"]) == (TARGET, BASE)
        and (head["ref"], head["sha"]) == (CANDIDATE, HEAD)
        and check["id"] == check_id and check["app"]["id"] == APP
        and check["name"] == CHECK and check["head_sha"] == HEAD
    )

def pinned(rules, ruleset_id):
    entries = [r for r in rules if r["type"] == "required_status_checks"]
    if len(entries) != 1 or entries[0]["ruleset_id"] != ruleset_id:
        return False
    return entries[0]["parameters"]["required_status_checks"] == [{"context": CHECK, "integration_id": APP}]

def classify(pr, check, rule_ok, check_id):
    if not rule_ok or not bound(pr, check, check_id):
        return "unknown_identity_or_rule"
    if pr["draft"]:
        return "excluded_draft"
    merge_state = pr.get("mergeable_state")
    if merge_state not in {"blocked", "clean"} or pr.get("mergeable") is not True:
        return "unknown_merge_state"
    status, result = check["status"], check["conclusion"]
    if status == "in_progress" and result is None:
        return "pending_blocked" if merge_state == "blocked" else "pending_inconsistent"
    if status == "completed" and result == "success":
        return "positive_clean" if merge_state == "clean" else "positive_blocked"
    if status == "completed" and result == "failure":
        return "negative_blocked" if merge_state == "blocked" else "negative_inconsistent"
    return "unknown_check_state"

def observe(ruleset_id, check_id):
    if type(ruleset_id) is not int or ruleset_id <= 0 or type(check_id) is not int or check_id <= 0:
        raise ValueError("numeric identifiers must be pinned")
    _, rules = read(REPO + "/rules/branches/" + urllib.parse.quote(TARGET, safe=""))
    t_check, check = read(REPO + "/check-runs/" + str(check_id))
    t_pr, pr = read(REPO + "/pulls/3")
    # Each GET has its own clock; this is not an atomic observation.
    return {"state": classify(pr, check, pinned(rules, ruleset_id), check_id),
            "check_date": t_check, "pr_date": t_pr, "check_id": check_id,
            "rule_id": ruleset_id, "observed_head": pr["head"]["sha"]}
