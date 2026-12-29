#!/usr/bin/env python3
"""Deterministic structural validator for the Colmeia CTI favo.

Validates the YAML front-matter of every Markdown file in the hive areas
against its JSON Schema, then applies hive rules a schema cannot express:

  * ids are unique within each area; intake proposals agree with knowledge/;
  * bee ids exist in hive/registry.yaml;
  * no self-validation: validated_by never names produced_by;
  * canonical knowledge is validated by the guard, the architect and the arbiter;
  * intake/ holds drafts only, each with a proposal (new, update, deprecate);
  * ids, types, file names and folders agree;
  * material claims cite at least two independent publishers (distinct domains);
  * knowledge objects carry the body sections of knowledge/TEMPLATE.md (law 7);
  * dates are coherent and never in the future; references resolve (warnings);
  * approved or published products carry a human approval;
  * no credentials anywhere in the hive areas; only expected file types;
  * text that tries to instruct an agent is flagged for the guard (law 3, warning);
  * pilot perimeter: TLP:CLEAR only (--pilot).

Exit codes: 0 no errors, 1 errors found, 2 usage or configuration problem.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from dataclasses import asdict, dataclass, field
from pathlib import Path
from urllib.parse import urlparse

try:
    import yaml
    from jsonschema import Draft202012Validator, FormatChecker
except ImportError:  # pragma: no cover
    sys.stderr.write("Missing dependencies: pip install -r requirements.txt\n")
    sys.exit(2)

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hive_safety import scan_secrets, screen_injection  # noqa: E402

REPO = Path(__file__).resolve().parent.parent
SKIP_FILES = {"README.md", "INDEX.md", "TEMPLATE.md"}
# Body sections every knowledge object carries (knowledge/TEMPLATE.md, constitution section 6).
REQUIRED_SECTIONS = ["Summary", "Facts", "Inferences", "Uncertainties", "2LoD implications", "Change log"]
# File types allowed in the hive areas. Products may carry attachments; the rest is Markdown.
AREA_FILE_TYPES = {
    "knowledge/": {".md"},
    "intake/": {".md"},
    "hive/taskboard/": {".md"},
    "hive/messages/": {".md"},
    "hive/decisions/": {".md"},
    "products/": {".md", ".pdf", ".docx", ".xlsx", ".pptx", ".csv", ".json", ".png", ".jpg", ".jpeg", ".svg"},
    "validation/": {".md", ".yaml", ".yml", ".json", ".csv"},
}
TEXT_TYPES = {".md", ".csv", ".json", ".svg", ".yaml", ".yml"}
PRODUCT_FILE = re.compile(r"^\d{4}-\d{2}-\d{2}-[a-z0-9][a-z0-9-]*$")
ID_LIKE = re.compile(r"^((threat-actor|campaign|vulnerability|incident|identity|malware|sector|regulation|theme)--|PRD-|TASK-|MSG-)")
AREAS = [  # (folder prefix, schema file, kind)
    ("knowledge/", "knowledge-object.schema.json", "knowledge"),
    ("intake/", "knowledge-object.schema.json", "intake"),
    ("hive/taskboard/", "task.schema.json", "task"),
    ("hive/messages/", "message.schema.json", "message"),
    ("products/", "product.schema.json", "product"),
]
TYPE_FOLDERS = {
    "threat-actor": "actors",
    "campaign": "campaigns",
    "vulnerability": "vulnerabilities",
    "incident": "incidents",
    "identity": "third-parties",
    "malware": "malware",
    "sector": "sectors",
    "regulation": "regulation",
    "theme": "themes",
}
TASK_FOLDER_STATUS = {
    "open": {"open", "blocked"},
    "doing": {"doing", "blocked"},
    "done": {"done", "cancelled"},
}
REQUIRED_VALIDATORS = {"guard", "architect", "arbiter"}


@dataclass
class Finding:
    level: str  # "error" or "warning"
    path: str
    message: str


@dataclass
class Report:
    findings: list[Finding] = field(default_factory=list)
    files_checked: int = 0

    def error(self, path: str, message: str) -> None:
        self.findings.append(Finding("error", path, message))

    def warn(self, path: str, message: str) -> None:
        self.findings.append(Finding("warning", path, message))

    @property
    def errors(self) -> list[Finding]:
        return [f for f in self.findings if f.level == "error"]

    @property
    def warnings(self) -> list[Finding]:
        return [f for f in self.findings if f.level == "warning"]


def normalise(value):
    """YAML turns unquoted dates into date objects; the schemas expect ISO strings."""
    if isinstance(value, (dt.date, dt.datetime)):
        return value.isoformat()
    if isinstance(value, dict):
        return {str(k): normalise(v) for k, v in value.items()}
    if isinstance(value, list):
        return [normalise(v) for v in value]
    return value


def split_document(text: str) -> tuple[dict, str]:
    """Return (front-matter, body) of a Markdown document."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError("missing YAML front-matter (the file must start with '---')")
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            data = yaml.safe_load("\n".join(lines[1:i])) or {}
            if not isinstance(data, dict):
                raise ValueError("front-matter is not a mapping")
            return normalise(data), "\n".join(lines[i + 1:])
    raise ValueError("front-matter is not closed by a '---' line")


def read_front_matter(path: Path) -> dict:
    return split_document(path.read_text(encoding="utf-8"))[0]


def missing_sections(body: str) -> list[str]:
    headings = {m.group(1).strip().lower() for m in re.finditer(r"^#{2,3}\s+(.+?)\s*#*\s*$", body, re.MULTILINE)}
    return [s for s in REQUIRED_SECTIONS if s.lower() not in headings]


def check_dates(report: Report, rel: str, data: dict, today: dt.date) -> None:
    """Dates in the future are typos or fabrication; one day of slack covers time zones."""
    horizon = today + dt.timedelta(days=1)
    stamps = [("created", data.get("created")), ("last_updated", data.get("last_updated")),
              ("approved_on", data.get("approved_on"))]
    stamps += [(f"sources/{i}/{k}", s.get(k)) for i, s in enumerate(data.get("sources", [])) for k in ("accessed", "published")]
    stamps += [(f"validated_by/{i}/date", v.get("date")) for i, v in enumerate(data.get("validated_by", []))]
    for where, value in stamps:
        if value and dt.date.fromisoformat(value) > horizon:
            report.error(rel, f"{where} {value} is in the future")


def publisher_domain(url: str) -> str:
    """Approximate the registrable domain, used as a proxy for the publisher."""
    host = (urlparse(url).hostname or "").lower()
    if host.startswith("www."):
        host = host[4:]
    parts = host.split(".")
    if len(parts) >= 3 and len(parts[-1]) == 2 and parts[-2] in {"co", "com", "org", "gov", "ac", "net"}:
        return ".".join(parts[-3:])
    return ".".join(parts[-2:])


def load_registry(root: Path) -> set[str]:
    for candidate in (root / "hive" / "registry.yaml", REPO / "hive" / "registry.yaml"):
        if candidate.exists():
            data = yaml.safe_load(candidate.read_text(encoding="utf-8")) or {}
            return {b["id"] for b in data.get("bees", []) if "id" in b}
    raise FileNotFoundError("hive/registry.yaml not found")


def load_schema(name: str) -> Draft202012Validator:
    schema = json.loads((REPO / "schemas" / name).read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema, format_checker=FormatChecker())


def collect(root: Path):
    for prefix, schema, kind in AREAS:
        base = root / prefix
        if not base.exists():
            continue
        for path in sorted(base.rglob("*.md")):
            if path.name not in SKIP_FILES:
                yield path, schema, kind


def check_tlp(report: Report, rel: str, data: dict, pilot: bool) -> None:
    if pilot and data.get("tlp") != "CLEAR":
        report.error(rel, f"pilot perimeter: TLP:{data.get('tlp')} is not allowed (TLP:CLEAR only)")


def check_knowledge(report, rel, path, data, kind, bees, pilot, today, body=""):
    obj_type = data["type"]
    missing = missing_sections(body)
    if missing:
        report.error(rel, f"body is missing sections (knowledge/TEMPLATE.md): {', '.join(missing)}")
    prefix, _, slug = data["id"].partition("--")
    if prefix != obj_type:
        report.error(rel, f"id prefix '{prefix}' does not match type '{obj_type}'")
    if slug != path.stem:
        report.error(rel, f"file name must be '{slug}.md' to match the id")

    producer = data["produced_by"]["bee"]
    if producer not in bees:
        report.error(rel, f"produced_by.bee '{producer}' is not in hive/registry.yaml")
    validator_bees = [v["bee"] for v in data["validated_by"]]
    for bee in validator_bees:
        if bee not in bees:
            report.error(rel, f"validated_by bee '{bee}' is not in hive/registry.yaml")
        if bee == producer:
            report.error(rel, f"self-validation: '{bee}' both produced and validated this object")

    if kind == "intake":
        if data["status"] != "draft":
            report.error(rel, "intake/ holds drafts only: status must be 'draft'")
        if "proposal" not in data:
            report.error(rel, "intake drafts need 'proposal: new | update | deprecate'")
    else:
        expected = TYPE_FOLDERS[obj_type]
        if path.parent.name != expected:
            report.error(rel, f"type '{obj_type}' belongs in knowledge/{expected}/")
        if data["status"] == "draft":
            report.error(rel, "canonical knowledge cannot be a draft")
        if "proposal" in data:
            report.error(rel, "'proposal' is only for intake drafts")
        missing = REQUIRED_VALIDATORS - set(validator_bees)
        if missing:
            report.error(rel, f"canonical knowledge must be validated by: {', '.join(sorted(missing))}")

    if data["materiality"] == "material":
        domains = {publisher_domain(s["url"]) for s in data["sources"]}
        if len(domains) < 2:
            report.error(rel, "material claim needs at least 2 independent publishers (distinct source domains)")

    check_tlp(report, rel, data, pilot)

    created = dt.date.fromisoformat(data["created"])
    updated = dt.date.fromisoformat(data["last_updated"])
    review = dt.date.fromisoformat(data["review_by"])
    if updated < created:
        report.error(rel, "last_updated is earlier than created")
    if review <= created:
        report.error(rel, "review_by must be later than created")
    if kind == "knowledge" and data["status"] == "validated" and review < today:
        report.warn(rel, f"review_by {review.isoformat()} has passed: re-validate or deprecate")
    check_dates(report, rel, data, today)


def check_task(report, rel, path, data, kind, bees, pilot, today, body=""):
    if data["id"] != path.stem:
        report.error(rel, "file name must equal the task id")
    if data["bee"] not in bees:
        report.error(rel, f"bee '{data['bee']}' is not in hive/registry.yaml")
    folder = path.parent.name
    allowed = TASK_FOLDER_STATUS.get(folder)
    if allowed is None:
        report.error(rel, "tasks live in hive/taskboard/open, doing or done")
    elif data["status"] not in allowed:
        report.error(rel, f"status '{data['status']}' does not belong in {folder}/")
    if data["status"] in {"open", "doing"} and "due" in data:
        if dt.date.fromisoformat(data["due"]) < today:
            report.warn(rel, f"task is overdue (due {data['due']})")


def check_message(report, rel, path, data, kind, bees, pilot, today, body=""):
    if data["id"] != path.stem:
        report.error(rel, "file name must equal the message id")
    for role in ("from", "to"):
        if data[role] not in bees:
            report.error(rel, f"{role} '{data[role]}' is not in hive/registry.yaml")
    if path.parent.name != data["to"]:
        report.error(rel, f"message must sit in the recipient's inbox hive/messages/{data['to']}/")
    if data["from"] == data["to"]:
        report.warn(rel, "message addressed to its own sender")


def check_product(report, rel, path, data, kind, bees, pilot, today, body=""):
    if path.parent.name != data["cadence"]:
        report.error(rel, f"cadence '{data['cadence']}' belongs in products/{data['cadence']}/")
    if not PRODUCT_FILE.match(path.stem):
        report.error(rel, "product file name must be <YYYY-MM-DD>-<slug>.md")
    check_dates(report, rel, data, today)
    producer = data["produced_by"]["bee"]
    if producer not in bees and producer != "archive":
        report.error(rel, f"produced_by.bee '{producer}' is not in hive/registry.yaml")
    if not data["reused"] and producer != "archive":
        report.warn(rel, "reused is empty (law 1, read before you produce): acceptable only for a first edition")
    if data["status"] in {"approved", "published"}:
        approver = (data.get("approved_by") or "").strip()
        if not approver:
            report.error(rel, f"status '{data['status']}' needs approved_by (a person)")
        elif approver in bees:
            report.error(rel, f"approved_by '{approver}' is a bee: committee products need human approval")
    check_tlp(report, rel, data, pilot)


CHECKS = {
    "knowledge": check_knowledge,
    "intake": check_knowledge,
    "task": check_task,
    "message": check_message,
    "product": check_product,
}


def validate(root: Path, pilot: bool = False, today: dt.date | None = None) -> Report:
    root = root.resolve()
    today = today or dt.date.today()
    report = Report()
    bees = load_registry(root)
    validators: dict[str, Draft202012Validator] = {}
    ids: dict[str, dict[str, str]] = {kind: {} for _, _, kind in AREAS}
    proposals: dict[str, tuple[str, str | None]] = {}

    check_files(report, root)
    refs: list[tuple[str, str, str]] = []  # (file, field, reference) resolved after the scan
    for path, schema_name, kind in collect(root):
        rel = path.relative_to(root).as_posix()
        report.files_checked += 1
        try:
            data, body = split_document(path.read_text(encoding="utf-8"))
        except UnicodeDecodeError:
            report.error(rel, "file is not valid UTF-8 text")
            continue
        except (ValueError, yaml.YAMLError) as exc:
            report.error(rel, str(exc).splitlines()[0])
            continue
        injection = screen_injection(body)
        if injection:
            report.warn(rel, f"text that may try to instruct an agent ({'; '.join(injection)}): guard to review (law 3)")
        if schema_name not in validators:
            validators[schema_name] = load_schema(schema_name)
        schema_errors = sorted(validators[schema_name].iter_errors(data), key=lambda e: list(map(str, e.absolute_path)))
        for err in schema_errors:
            where = "/".join(str(p) for p in err.absolute_path) or "(root)"
            report.error(rel, f"schema: {where}: {err.message}")
        if schema_errors:
            continue  # semantic checks assume a schema-valid document

        doc_id = data["id"]
        if doc_id in ids[kind]:
            report.error(rel, f"duplicate id '{doc_id}' (also in {ids[kind][doc_id]})")
        else:
            ids[kind][doc_id] = rel
        if kind == "intake":
            proposals[doc_id] = (rel, data.get("proposal"))
        CHECKS[kind](report, rel, path, data, kind, bees, pilot, today, body)
        for fld in ("related", "reused", "knowledge_updates", "depends_on"):
            refs += [(rel, fld, str(r)) for r in data.get(fld, [])]

    for doc_id, (rel, proposal) in proposals.items():
        canonical = ids["knowledge"].get(doc_id)
        if proposal == "new" and canonical:
            report.error(rel, f"proposal 'new' collides with canonical {canonical}: use 'update'")
        if proposal in {"update", "deprecate"} and not canonical:
            report.error(rel, f"proposal '{proposal}' targets '{doc_id}', which is not in knowledge/")

    known = {i for area in ids.values() for i in area}
    for rel, fld, ref in refs:
        if ref.startswith(("http://", "https://")):
            continue  # external references are the guard's to check
        if "/" in ref or ref.endswith(".md"):
            target = (root / ref).resolve()
            if not target.is_relative_to(root):
                report.error(rel, f"{fld} '{ref}' points outside the favo")
            elif not target.exists():
                report.warn(rel, f"{fld} '{ref}' does not exist")
        elif ID_LIKE.match(ref) and ref not in known:
            report.warn(rel, f"{fld} '{ref}' is not a known id")
    return report


def check_files(report: Report, root: Path) -> None:
    """Every file in the hive areas: expected type, valid text, no credentials."""
    for prefix, allowed in AREA_FILE_TYPES.items():
        base = root / prefix
        if not base.exists():
            continue
        for path in sorted(p for p in base.rglob("*") if p.is_file()):
            rel = path.relative_to(root).as_posix()
            if path.is_symlink():
                report.error(rel, "symbolic links are not allowed in the favo")
                continue
            suffix = path.suffix.lower()
            if path.name == ".gitkeep":
                continue
            if suffix not in allowed:
                report.error(rel, f"file type '{suffix or path.name}' is not allowed in {prefix} (allowed: {', '.join(sorted(allowed))})")
                continue
            if suffix in TEXT_TYPES:
                try:
                    text = path.read_text(encoding="utf-8")
                except UnicodeDecodeError:
                    continue  # reported by the front-matter pass for Markdown; binary-looking data otherwise
                kinds = scan_secrets(text)
                if kinds:
                    report.error(rel, f"possible credential ({', '.join(kinds)}): secrets never go in the repository")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate the structure of the Colmeia CTI favo.")
    parser.add_argument("paths", nargs="*", help="limit the report to these files (relative to the root)")
    parser.add_argument("--root", default=str(REPO), help="favo root to scan (default: repository root)")
    parser.add_argument("--pilot", action="store_true", help="enforce the pilot perimeter (TLP:CLEAR only)")
    parser.add_argument("--json", action="store_true", help="print a JSON report")
    args = parser.parse_args(argv)

    root = Path(args.root).resolve()
    try:
        report = validate(root, pilot=args.pilot)
    except FileNotFoundError as exc:
        print(f"ERROR   {exc}", file=sys.stderr)
        return 2

    findings = report.findings
    if args.paths:
        wanted = set()
        for p in args.paths:
            p = Path(p).as_posix()
            wanted.add(p[2:] if p.startswith("./") else p)
        findings = [f for f in findings if f.path in wanted]
    errors = [f for f in findings if f.level == "error"]
    warnings = [f for f in findings if f.level == "warning"]

    if args.json:
        print(json.dumps({
            "files_checked": report.files_checked,
            "errors": len(errors),
            "warnings": len(warnings),
            "findings": [asdict(f) for f in findings],
        }, indent=2))
    else:
        for f in findings:
            print(f"{f.level.upper():7} {f.path}: {f.message}")
        print(f"{report.files_checked} files checked · {len(errors)} errors · {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):  # Windows consoles default to a legacy code page
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
