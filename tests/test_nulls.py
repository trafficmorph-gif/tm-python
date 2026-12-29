"""The server sends null for what a profile or run doesn't have. The
generator's from_dict raised on it for nested models, enums, dates and
lists; `make regen-client` patches that (see the Makefile)."""
import inspect
import re

import pytest

from trafficmorph import models
from trafficmorph.types import UNSET

OPTIONAL = re.compile(r'd\.pop\("([^"]+)", UNSET\)')
REQUIRED = re.compile(r'd\.pop\("([^"]+)"\)')

DECODABLE = [
    model
    for model in (getattr(models, name) for name in models.__all__)
    if hasattr(model, "from_dict") and not REQUIRED.search(inspect.getsource(model.from_dict))
]


@pytest.mark.parametrize("model", DECODABLE, ids=lambda m: m.__name__)
def test_every_optional_field_may_be_null(model) -> None:
    fields = OPTIONAL.findall(inspect.getsource(model.from_dict))
    model.from_dict(dict.fromkeys(fields)).to_dict()


def test_covers_the_responses_users_decode() -> None:
    names = {m.__name__ for m in DECODABLE}
    assert {"ApiProfileResponse", "ApiRunStatusResponse", "RunComparisonResponse"} <= names


def test_a_null_object_reads_as_a_missing_field() -> None:
    profile = models.ApiProfileResponse.from_dict(
        {"id": 7, "clientCertificate": None, "schedule": None, "scenarios": None, "region": None}
    )

    assert profile.id == 7
    assert profile.client_certificate is UNSET
    assert profile.scenarios is UNSET
    # A plain value stays None, as it always has.
    assert profile.region is None


def test_values_are_still_decoded() -> None:
    profile = models.ApiProfileResponse.from_dict(
        {"thresholds": [{"metric": "p95", "op": "<", "value": 200, "tags": None}], "createdAt": "2026-12-29T10:00:00Z"}
    )

    assert profile.thresholds[0].metric.value == "p95"
    assert profile.created_at.year == 2026
