#!/usr/bin/env python3
# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.
"""
Standalone generated Python SDK usage example.

Configuration:
  NEXUS_URL=http://localhost:5000/api/v1
  NEXUS_AUTH_TOKEN=...
  # or
  NEXUS_API_KEY=...
  NEXUS_API_SECRET=...
  # or local Docker auth-disabled development only
  NEXUS_ALLOW_AUTH_DISABLED=true

Optional write example:
  NEXUS_ORG_ID=1
  NEXUS_PROJECT_ID=1
  NEXUS_EXAMPLE_CLEANUP=true
"""

from __future__ import annotations

import json
import os
import sys
import uuid
from typing import Any

from deeplynx_nexus_client import AuthenticatedClient, Client
from deeplynx_nexus_client.api.organization import api_get_all_organizations
from deeplynx_nexus_client.api.project import api_get_a_project, api_get_all_projects
from deeplynx_nexus_client.api.project_class import (
    api_create_a_class_project,
    api_delete_a_class_project,
)
from deeplynx_nexus_client.api.project_data_source import (
    api_create_a_data_source_for_project,
    api_delete_a_data_source_for_project,
)
from deeplynx_nexus_client.api.project_tag import (
    api_create_a_tag_project,
    api_delete_a_tag_project,
)
from deeplynx_nexus_client.api.query import api_filter_records
from deeplynx_nexus_client.api.record import (
    api_attach_a_tag,
    api_create_a_record,
    api_delete_a_record,
)
from deeplynx_nexus_client.api.token import api_create_token
from deeplynx_nexus_client.api.user import api_get_current_user
from deeplynx_nexus_client.models.create_class_request_dto import CreateClassRequestDto
from deeplynx_nexus_client.models.create_data_source_request_dto import (
    CreateDataSourceRequestDto,
)
from deeplynx_nexus_client.models.create_record_request_dto import CreateRecordRequestDto
from deeplynx_nexus_client.models.create_tag_request_dto import CreateTagRequestDto
from deeplynx_nexus_client.models.create_token_dto import CreateTokenDto
from deeplynx_nexus_client.models.json_object import JsonObject


def env_bool(name: str, default: bool = False) -> bool:
    value = os.getenv(name)
    if value is None:
        return default
    return value.lower() in {"1", "true", "yes", "on"}


def get_token(base_url: str) -> str:
    direct_token = os.getenv("NEXUS_AUTH_TOKEN")
    if direct_token:
        return direct_token

    api_key = os.getenv("NEXUS_API_KEY")
    api_secret = os.getenv("NEXUS_API_SECRET")
    if api_key and api_secret:
        auth_client = Client(base_url=base_url, raise_on_unexpected_status=False)
        response = api_create_token.sync_detailed(
            client=auth_client,
            body=CreateTokenDto(
                api_key=api_key,
                api_secret=api_secret,
                expiration_minutes=60,
            ),
        )
        if int(response.status_code) != 200:
            body = response.content.decode("utf-8", errors="replace")
            raise SystemExit(f"Token request failed with {response.status_code}: {body}")
        return json.loads(response.content.decode("utf-8"))

    if env_bool("NEXUS_ALLOW_AUTH_DISABLED"):
        return "local-dev-auth-disabled"

    raise SystemExit(
        "Set NEXUS_AUTH_TOKEN, NEXUS_API_KEY/NEXUS_API_SECRET, "
        "or NEXUS_ALLOW_AUTH_DISABLED=true."
    )


def json_object(values: dict[str, Any]) -> JsonObject:
    payload = JsonObject()
    payload.additional_properties = values
    return payload


def field(model_or_dict: Any, name: str) -> Any:
    snake_name = "".join(
        f"_{char.lower()}" if char.isupper() else char for char in name
    ).lstrip("_")
    if hasattr(model_or_dict, snake_name):
        return getattr(model_or_dict, snake_name)
    if hasattr(model_or_dict, name):
        return getattr(model_or_dict, name)
    if isinstance(model_or_dict, dict):
        return model_or_dict.get(name) or model_or_dict.get(snake_name)
    raise KeyError(name)


def require_ok(response: Any, label: str) -> Any:
    if 200 <= int(response.status_code) < 300:
        return response.parsed
    body = response.content.decode("utf-8", errors="replace")
    raise RuntimeError(f"{label} failed with {response.status_code}: {body}")


def show_items(label: str, items: list[Any], limit: int = 5) -> None:
    print(f"\n{label} ({len(items)} shown up to {limit})")
    for item in items[:limit]:
        item_id = field(item, "id")
        item_name = field(item, "name")
        print(f"  {item_id}: {item_name}")


def run_read_examples(client: AuthenticatedClient, organization_id: int | None) -> None:
    current_user = require_ok(
        api_get_current_user.sync_detailed(client=client),
        "get current user",
    )
    print(f"Current user: {field(current_user, 'id')} {field(current_user, 'name')}")

    organizations = require_ok(
        api_get_all_organizations.sync_detailed(client=client, hide_archived=True),
        "list organizations",
    ) or []
    show_items("Organizations", organizations)

    if organization_id is not None:
        projects = require_ok(
            api_get_all_projects.sync_detailed(
                organization_id,
                client=client,
                hide_archived=True,
            ),
            "list projects",
        ) or []
        show_items("Projects", projects)


def run_write_examples(
    client: AuthenticatedClient,
    organization_id: int,
    project_id: int,
    cleanup: bool,
) -> None:
    marker = uuid.uuid4().hex[:8]
    created: list[tuple[str, int]] = []

    require_ok(
        api_get_a_project.sync_detailed(
            organization_id,
            project_id,
            client=client,
            hide_archived=True,
        ),
        "get project",
    )

    data_source = require_ok(
        api_create_a_data_source_for_project.sync_detailed(
            project_id,
            client=client,
            body=CreateDataSourceRequestDto(
                name=f"SDK Quickstart Datasource {marker}",
                description="Created by the Python SDK quickstart example",
                type_="manual",
            ),
        ),
        "create datasource",
    )
    data_source_id = field(data_source, "id")
    created.append(("datasource", data_source_id))

    class_response = require_ok(
        api_create_a_class_project.sync_detailed(
            project_id,
            client=client,
            body=CreateClassRequestDto(
                name=f"SDKQuickstartClass{marker}",
                description="Created by the Python SDK quickstart example",
            ),
        ),
        "create class",
    )
    class_id = field(class_response, "id")
    created.append(("class", class_id))

    tag = require_ok(
        api_create_a_tag_project.sync_detailed(
            project_id,
            client=client,
            body=CreateTagRequestDto(name=f"sdk-quickstart-{marker}"),
        ),
        "create tag",
    )
    tag_id = field(tag, "id")
    created.append(("tag", tag_id))

    record = require_ok(
        api_create_a_record.sync_detailed(
            organization_id,
            project_id,
            client=client,
            data_source_id=data_source_id,
            body=CreateRecordRequestDto(
                name=f"SDK Quickstart Record {marker}",
                description="Created by the Python SDK quickstart example",
                original_id=f"sdk-quickstart-{marker}",
                properties=json_object({"source": "python-sdk-quickstart"}),
                class_id=class_id,
            ),
        ),
        "create record",
    )
    record_id = field(record, "id")
    created.append(("record", record_id))

    require_ok(
        api_attach_a_tag.sync_detailed(
            organization_id,
            project_id,
            record_id,
            client=client,
            tag_id=tag_id,
        ),
        "attach tag",
    )

    query_results = require_ok(
        api_filter_records.sync_detailed(
            organization_id,
            client=client,
            user_query="SDK Quickstart",
            project_ids=[project_id],
            hide_archived=True,
        ),
        "query records",
    ) or []
    print(f"\nCreated record {record_id}; query returned {len(query_results)} result(s).")

    if cleanup:
        print("Cleaning up example resources.")
        cleanup_created(client, organization_id, project_id, created)
    else:
        print("Leaving example resources in place because NEXUS_EXAMPLE_CLEANUP=false.")


def cleanup_created(
    client: AuthenticatedClient,
    organization_id: int,
    project_id: int,
    created: list[tuple[str, int]],
) -> None:
    for resource_type, resource_id in reversed(created):
        try:
            if resource_type == "record":
                response = api_delete_a_record.sync_detailed(
                    organization_id,
                    project_id,
                    resource_id,
                    client=client,
                )
            elif resource_type == "tag":
                response = api_delete_a_tag_project.sync_detailed(
                    project_id,
                    resource_id,
                    client=client,
                )
            elif resource_type == "class":
                response = api_delete_a_class_project.sync_detailed(
                    project_id,
                    resource_id,
                    client=client,
                )
            elif resource_type == "datasource":
                response = api_delete_a_data_source_for_project.sync_detailed(
                    project_id,
                    resource_id,
                    client=client,
                )
            else:
                continue

            if int(response.status_code) >= 400:
                print(
                    f"  cleanup warning: {resource_type} {resource_id} "
                    f"returned {response.status_code}",
                    file=sys.stderr,
                )
        except Exception as exc:
            print(
                f"  cleanup warning: {resource_type} {resource_id}: {exc}",
                file=sys.stderr,
            )


def main() -> None:
    base_url = os.getenv("NEXUS_URL", "http://localhost:5000/api/v1").rstrip("/")
    organization_id = os.getenv("NEXUS_ORG_ID")
    project_id = os.getenv("NEXUS_PROJECT_ID")
    cleanup = env_bool("NEXUS_EXAMPLE_CLEANUP", default=True)

    client = AuthenticatedClient(
        base_url=base_url,
        token=get_token(base_url),
        raise_on_unexpected_status=False,
    )

    org_id = int(organization_id) if organization_id else None
    proj_id = int(project_id) if project_id else None

    run_read_examples(client, org_id)

    if org_id is None or proj_id is None:
        print(
            "\nSet NEXUS_ORG_ID and NEXUS_PROJECT_ID to run create/query examples."
        )
        return

    run_write_examples(client, org_id, proj_id, cleanup)


if __name__ == "__main__":
    main()
