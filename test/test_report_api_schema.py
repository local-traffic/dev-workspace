"""The interface definition docs/report_api_v1.openapi.yaml is valid OpenAPI, its examples follow it, and it rejects
what report_api_v1.md rejects by shape. Fast, no edge or server needed: uv run pytest test"""

import copy
from pathlib import Path

import pytest
import yaml
from jsonschema import Draft202012Validator
from openapi_spec_validator import validate as validate_openapi_document

SPEC_PATH = Path(__file__).resolve().parent.parent / "docs" / "report_api_v1.openapi.yaml"
REPORT_API = yaml.safe_load(SPEC_PATH.read_text())


def schema_validator(schema_name: str) -> Draft202012Validator:
    referenced_schema = {"$ref": f"#/components/schemas/{schema_name}"} | {"components": REPORT_API["components"]}
    return Draft202012Validator(referenced_schema)


def example_buckets_request() -> dict:
    buckets_examples = REPORT_API["paths"]["/buckets"]["post"]["requestBody"]["content"]["application/json"]["examples"]
    return copy.deepcopy(buckets_examples["line_and_polygon_zone"]["value"])


def test_document_is_valid_openapi():
    validate_openapi_document(REPORT_API)


def test_every_request_example_follows_its_schema():
    buckets_content = REPORT_API["paths"]["/buckets"]["post"]["requestBody"]["content"]["application/json"]
    for example in buckets_content["examples"].values():
        schema_validator("BucketsRequest").validate(example["value"])


def test_answer_example_follows_its_schema():
    answer_content = REPORT_API["paths"]["/buckets"]["post"]["responses"]["200"]["content"]["application/json"]
    for example in answer_content["examples"].values():
        schema_validator("BucketsAnswer").validate(example["value"])


def test_unknown_fields_are_allowed():
    buckets_request = example_buckets_request()
    buckets_request["added_in_1_1"] = {"anything": True}
    buckets_request["buckets"][0]["added_in_1_1"] = 1
    schema_validator("BucketsRequest").validate(buckets_request)


def break_format(buckets_request: dict) -> None:
    buckets_request["format"] = "report/2.0"


def break_sent_at_time_zone(buckets_request: dict) -> None:
    buckets_request["sent_at"] = "2026-11-05T15:35:07+01:00"


def break_window_alignment(buckets_request: dict) -> None:
    buckets_request["buckets"][0]["start"] = "2026-11-05T14:27:00Z"


def break_class_name(buckets_request: dict) -> None:
    buckets_request["buckets"][0]["counts"]["in"]["tram"] = 1


def break_count_key(buckets_request: dict) -> None:
    buckets_request["buckets"][0]["counts"]["left"] = {"car": 1}


def break_observed_s(buckets_request: dict) -> None:
    buckets_request["buckets"][0]["observed_s"] = 301


def break_speed_bins(buckets_request: dict) -> None:
    buckets_request["buckets"][0]["speed_histogram"]["in"]["car"] = [0] * 41


def break_noise_bins(buckets_request: dict) -> None:
    buckets_request["buckets"][0]["noise_histogram"]["in"]["car"] = [0] * 31


def break_line_points(buckets_request: dict) -> None:
    buckets_request["zone_sets"][0]["zones"][0]["geometry"].append([0.5, 0.5])


def break_polygon_points(buckets_request: dict) -> None:
    buckets_request["zone_sets"][0]["zones"][1]["geometry"] = [[0.1, 0.7], [0.3, 0.7]]


def break_normalized_point(buckets_request: dict) -> None:
    buckets_request["zone_sets"][0]["zones"][0]["geometry"][0] = [1.2, 0.5]


def break_missing_software_version(buckets_request: dict) -> None:
    del buckets_request["software"]["version"]


def break_bucket_limit(buckets_request: dict) -> None:
    buckets_request["buckets"] = buckets_request["buckets"][:1] * 289


@pytest.mark.parametrize("break_request", [
    break_format,                    # RPT-ENV-1
    break_sent_at_time_zone,         # RPT-ENC-2
    break_window_alignment,          # RPT-BKT-2
    break_class_name,                # RPT-CLS-1
    break_count_key,                 # RPT-BKT-4
    break_observed_s,                # RPT-BKT-3
    break_speed_bins,                # RPT-BKT-10
    break_noise_bins,                # RPT-BKT-10
    break_line_points,               # RPT-ZON-1
    break_polygon_points,            # RPT-ZON-1
    break_normalized_point,          # RPT-ZON-1
    break_missing_software_version,  # RPT-ENV-3
    break_bucket_limit,              # RPT-BKT-1
])
def test_schema_rejects_what_the_rules_reject(break_request):
    buckets_request = example_buckets_request()
    break_request(buckets_request)
    assert not schema_validator("BucketsRequest").is_valid(buckets_request)
