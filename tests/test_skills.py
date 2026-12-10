"""Exercise coverage bookkeeping separately from behavioral trials."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "skills/software-change-design"


class Handoff(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.p = Path(tmp.name) / "example"
        shutil.copytree(PACKAGE / "example", self.p)
        self.obs = json.loads((self.p / "observations.json").read_text())
        self.plan = json.loads((self.p / "plan.json").read_text())

    def invoke(self, code, *expected, release=True, plan=False):
        (self.p / "observations.json").write_text(json.dumps(self.obs))
        args = ["plan", "plan.json"] if plan else [
            "review", "plan.json", "observations.json", "--candidate", "change.md"]
        if release and not plan:
            args.extend(["--artifact", "bundle.md", "--target", "sandbox"])
        p = subprocess.run([sys.executable, "-B", PACKAGE / "scripts/handoff.py", *args],
                           cwd=self.p, text=True, capture_output=True)
        self.assertEqual(p.returncode, code, p.stdout + p.stderr)
        for value in expected:
            self.assertIn(value, p.stdout + p.stderr)

    def freeze(self):
        data = json.dumps(self.plan).encode()
        (self.p / "plan.json").write_bytes(data)
        self.obs["plan_sha256"] = hashlib.sha256(data).hexdigest()

    def test_complete_and_partial(self):
        self.invoke(0, "plan_sha256", plan=True)
        self.invoke(0, "integration eligible", "release eligible")
        self.obs["results"].pop()
        self.invoke(1, "R missing", "release insufficient")
        for key in ("target", "artifact_sha256"):
            del self.obs[key]
        self.invoke(0, "integration eligible", "release unassessed", release=False)

    def test_no_release_cases(self):
        self.plan["cases"].pop()
        self.freeze()
        self.obs["results"].pop()
        self.invoke(1, "release no planned checks", "release insufficient")

    def test_open_scope(self):
        self.plan["open"] = [dict(stage="release", question="Restore?")]
        self.freeze()
        self.invoke(1, "Restore?", plan=True)
        self.invoke(1, "integration eligible", "release insufficient")
        self.plan["open"][0]["stage"] = "integration"
        self.freeze()
        self.invoke(1, "integration insufficient", "release insufficient")

    def test_hold_survives_other_gap(self):
        self.obs["results"][0]["result"] = "fail"
        self.obs["results"][1]["result"] = "unknown"
        self.invoke(1, "integration hold", "release hold")

    def test_release_only_failure(self):
        self.obs["results"][1]["result"] = "fail"
        self.invoke(1, "integration eligible", "release hold")

    def test_changed_files(self):
        for name, stage in [("change.md", "integration"), ("plan.json", "integration"),
                            ("witness.md", "integration"), ("bundle.md", "release")]:
            path = self.p / name
            original = path.read_bytes()
            path.write_bytes(original + b" ")
            self.invoke(1, stage + " insufficient")
            path.write_bytes(original)
        (self.p / "witness.md").unlink()
        self.invoke(1, "missing or changed witness")

    def test_wrong_destination(self):
        self.obs["target"] = "elsewhere"
        self.invoke(1, "integration eligible", "release insufficient")

    def test_invalid(self):
        row = self.obs["results"][0]
        for key, value in [("id", "X"), ("result", "ok"), ("witness", "../outside"),
                           ("observation", ""), ("witness_sha256", "invalid")]:
            original = row[key]
            row[key] = value
            self.invoke(2, "error:")
            row[key] = original
        self.obs["results"].append(row)
        self.invoke(2, "duplicate result")
        self.plan["cases"].append(self.plan["cases"][0])
        self.freeze()
        self.invoke(2, "duplicate case")
        (self.p / "plan.json").write_text('{"x":1,"x":2}')
        self.invoke(2, "duplicate key")

    def test_lab_acceptance(self):
        # Use real L01 stdout as a witness. The independent lab supplies the verdict.
        self.plan.update(intent="Consult overdue notices", base="L01 starter",
                         owner="Agenda", boundaries="Local function", forbidden="No writes",
                         cases=[dict(id="I", stage="integration", input="L01 acceptance suite",
                                     expected="5/5", oracle="laboratorio/aceite.py")])
        self.freeze()
        for key in ("target", "artifact_sha256"):
            del self.obs[key]
        self.obs["results"].pop()
        for source, count, code in [("projeto/filtro.py", "3/5", 1), ("solucao.py", "5/5", 0)]:
            lab = ROOT / "laboratorio"
            data = (lab / source).read_bytes()
            candidate = self.p / "change.md"
            candidate.write_bytes(data)
            tested = self.p / "candidate.py"
            tested.write_bytes(data)
            p = subprocess.run([sys.executable, "-B", lab / "aceite.py", tested],
                               capture_output=True)
            self.assertEqual(p.returncode, code, p.stderr)
            self.assertIn(count.encode(), p.stdout)
            (self.p / "witness.md").write_bytes(p.stdout)
            self.obs["candidate_sha256"] = hashlib.sha256(data).hexdigest()
            self.obs["results"][0].update(result="fail" if code else "pass", observation=count,
                                         witness_sha256=hashlib.sha256(p.stdout).hexdigest())
            self.invoke(code, "integration hold" if code else "integration eligible", release=False)
