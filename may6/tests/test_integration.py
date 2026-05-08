import sys
from pathlib import Path
import json


# Ensure the refactored package directory is on sys.path
ROOT = Path(__file__).resolve().parent.parent
MODULE_DIR = ROOT / "ai-assisted-coding-project-enrollment-manager"
sys.path.insert(0, str(MODULE_DIR))

from db import ConnectionFactory, create_tables, seed_sample_data
from repositories import CourseRepository, EnrollmentRepository
from services import EnrollmentService
from exporter import SnapshotExporter
from config import Config


def make_service(tmp_path):
    db_path = tmp_path / "test.db"
    cfg = Config(db_path=db_path, snapshot_path=tmp_path / "snapshot.json")
    conn_factory = ConnectionFactory(cfg.db_path)
    create_tables(conn_factory)
    seed_sample_data(conn_factory)
    course_repo = CourseRepository()
    enroll_repo = EnrollmentRepository()
    service = EnrollmentService(conn_factory, course_repo, enroll_repo, cfg)
    exporter = SnapshotExporter(conn_factory, course_repo, enroll_repo)
    return service, exporter, cfg


def test_available_courses_and_summary(tmp_path):
    service, exporter, cfg = make_service(tmp_path)
    keys = service.get_available_course_keys()
    assert len(keys) == 3
    summary = service.get_student_summary("u100")
    assert summary["total_records"] == 2
    assert summary["enrolled"] == 1
    assert summary["unenrolled"] == 1


def test_enroll_with_key_and_get_enrollments(tmp_path):
    service, exporter, cfg = make_service(tmp_path)
    user_id = "u100"
    email = "maya.patel@example.edu"
    rec = service.enroll_with_key(user_id, email, "DATA210-SPRING")
    assert rec is not None
    enrolls = service.get_student_enrollments(user_id)
    assert any(e["course_id"] == "DATA210" and e["status"] == "enrolled" for e in enrolls)
    summary = service.get_student_summary(user_id)
    assert summary["enrolled"] == 2


def test_soft_unenroll(tmp_path):
    service, exporter, cfg = make_service(tmp_path)
    user_id = "u100"
    ok = service.soft_unenroll_student(user_id, "MISY350")
    assert ok is True
    history = service.get_student_enrollment_history(user_id)
    assert any(h["course_id"] == "MISY350" and h["status"] == "unenrolled" for h in history)


def test_exporter_redacts_emails_by_default(tmp_path):
    service, exporter, cfg = make_service(tmp_path)
    snap_path = tmp_path / "snap.json"
    current_student = {"user_id": "u100", "name": "Maya", "email": "maya@example.edu"}
    exporter.export(snap_path, redact_emails=True, current_student=current_student)
    data = json.loads(snap_path.read_text(encoding="utf-8"))
    assert any(rec.get("email") == "<redacted>" for rec in data["enrollment_table"]) 
