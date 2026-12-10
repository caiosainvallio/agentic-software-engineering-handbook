"""Check coverage and file identity of a local handoff. No execution or authorization."""
import argparse
import hashlib
import json
from pathlib import Path

STAGES = ("integration", "release")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def unique(pairs):
    obj = {}
    for key, value in pairs:
        require(key not in obj, f"duplicate key {key}")
        obj[key] = value
    return obj


def read(path):
    data = path.read_bytes()
    return json.loads(data, object_pairs_hook=unique), hashlib.sha256(data).hexdigest()


def strings(obj, fields, extra=()):
    keys = fields.split()
    require(isinstance(obj, dict) and set(obj) == set(keys).union(extra),
            f"expected fields {keys + list(extra)}")
    for key in keys:
        require(isinstance(obj[key], str) and obj[key].strip(), f"empty or invalid {key}")
        if key.endswith("_sha256"):
            digest = obj[key]
            require(len(digest) == 64 and all(c in "0123456789abcdef" for c in digest),
                    f"invalid {key}")


def rows(obj, key):
    require(isinstance(obj[key], list), f"{key} must be a list")
    return obj[key]


def plan(path):
    doc, digest = read(path)
    strings(doc, "intent base owner boundaries forbidden", ("cases", "open"))
    cases = {}
    for case in rows(doc, "cases"):
        strings(case, "id stage input expected oracle")
        key = case["id"]
        require(key == key.strip() and key not in cases, f"invalid or duplicate case {key}")
        require(case["stage"] in STAGES, "unknown stage")
        cases[key] = case["stage"]
    require("integration" in cases.values(), "need an integration case")
    for item in rows(doc, "open"):
        strings(item, "stage question")
        require(item["stage"] in STAGES, "unknown stage")
    print("plan_sha256", digest)
    for item in doc["open"]:
        print("open", item["stage"], item["question"])
    return digest, cases, doc["open"]


def matches(path, digest):
    if not path.is_file():
        return False
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest() == digest


def review(args, digest, cases, pending):
    obs, _ = read(args.observations)
    release = args.artifact is not None
    require(release == (args.target is not None), "pair --artifact with --target")
    fields = "plan_sha256 candidate_sha256" + (" artifact_sha256 target" if release else "")
    strings(obs, fields, ("results",))
    bound = obs["plan_sha256"] == digest and matches(args.candidate, obs["candidate_sha256"])
    deployed = release and args.target == obs["target"] and matches(args.artifact, obs["artifact_sha256"])
    if not bound:
        print("plan or candidate missing/changed")
    if release and not deployed:
        print("artifact or target missing/changed")
    root = args.observations.resolve().parent
    seen = {}
    for row in rows(obs, "results"):
        strings(row, "id result witness witness_sha256 observation")
        key, status = row["id"], row["result"]
        require(key in cases and key not in seen, f"unknown or duplicate result {key}")
        require(release or cases[key] == "integration", "release result needs artifact and target")
        require(status in ("pass", "fail", "unknown"), "invalid result")
        rel = Path(row["witness"])
        path = (root / rel).resolve()
        require(not rel.is_absolute() and path.is_relative_to(root), "witness outside report folder")
        valid = matches(path, row["witness_sha256"])
        if not valid:
            print(key, "missing or changed witness for reported", status)
        seen[key] = status if valid and bound and (cases[key] == "integration" or deployed) else "unknown"

    # A dependent stage inherits both demonstrated failures and evidence gaps.
    failed = uncertain = False
    for stage in STAGES if release else STAGES[:1]:
        checks = [k for k in cases if cases[k] == stage]
        uncertain |= not checks or any(p["stage"] == stage for p in pending)
        if not checks:
            print(stage, "no planned checks")
        for key in checks:
            result = seen.get(key, "missing")
            print(key, result)
            failed |= result == "fail"
            uncertain |= result not in ("pass", "fail")
        print(stage, "hold" if failed else "insufficient" if uncertain else "eligible")
    if not release:
        print("release unassessed")
    print("Coverage of supplied claims only. Inspect evidence and authority separately.")
    return int(failed or uncertain)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    for name in ("plan", "review"):
        sub = commands.add_parser(name)
        sub.add_argument("contract", type=Path)
    sub.add_argument("observations", type=Path)
    sub.add_argument("--candidate", type=Path, required=True)
    sub.add_argument("--artifact", type=Path)
    sub.add_argument("--target")
    args = parser.parse_args()
    try:
        data = plan(args.contract)
        if args.action == "review":
            return review(args, *data)
        return int(bool(data[2]))
    except (OSError, ValueError, RuntimeError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    raise SystemExit(main())
