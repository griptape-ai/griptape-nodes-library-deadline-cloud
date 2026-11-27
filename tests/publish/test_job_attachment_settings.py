"""Tests for building job attachment settings from a ``GetQueue`` response.

The settings are built from the fields they use, so other keys in the response must not raise.
"""

from __future__ import annotations

import re
from pathlib import Path

from deadline.job_attachments.models import JobAttachmentS3Settings

from publish.utils import job_attachment_settings_from_queue

_LIBRARY_DIR = Path(__file__).resolve().parents[2] / "griptape_nodes_library_deadline_cloud"


def test_settings_built_from_named_fields() -> None:
    queue_response = {
        "queueId": "queue-123",
        "jobAttachmentSettings": {
            "s3BucketName": "my-bucket",
            "rootPrefix": "DeadlineCloud",
            "someOtherField": {"key": "value"},
        },
    }

    settings = job_attachment_settings_from_queue(queue_response)

    assert settings == JobAttachmentS3Settings(s3BucketName="my-bucket", rootPrefix="DeadlineCloud")


def test_no_settings_built_by_unpacking_a_mapping() -> None:
    pattern = re.compile(r"JobAttachmentS3Settings\(\s*\*\*")
    offenders = [
        str(path.relative_to(_LIBRARY_DIR))
        for path in _LIBRARY_DIR.rglob("*.py")
        if pattern.search(path.read_text(encoding="utf-8"))
    ]

    assert offenders == [], f"Build JobAttachmentS3Settings from named fields, not **: {offenders}"
