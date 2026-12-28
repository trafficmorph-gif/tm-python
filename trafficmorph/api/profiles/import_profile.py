from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.import_profile_body import ImportProfileBody
from typing import cast



def _get_kwargs(
    *,
    body: ImportProfileBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/profiles/import",
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | None:
    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ImportProfileBody,

) -> Response[Any]:
    r""" Import a profile from a portable JSON document

     Saves a `trafficmorph-profile-v1` document, as returned by `GET /profiles/{id}/export`. The body
    must carry `\"_format\": \"trafficmorph-profile-v1\"` plus `name`, `duration`, `endpointUrl` and
    `points`; the other export fields are optional.

    Upsert by name, like `POST /profiles`: if a profile with the same name (trimmed, case-insensitive)
    exists, **it is overwritten in place**, keeping its `initScript`, `cleanupScript`, `variablesSetIds`
    and `region` because the document can't carry them. A new name creates a profile with those unset.
    To copy a profile instead of overwriting it, change `name` in the document first.

    `thresholds` in the document replace the profile's thresholds (`[]` removes them); a document
    without the key keeps them. `scenarios` work the same; they name their profiles, and when one isn't
    found the profile is saved without any scenarios, with the reason in `warnings`.

    A `schedule` in the document replaces the profile's schedule; without one the existing schedule is
    kept. A schedule that can't be saved (loop-enabled profile, invalid timezone or mode, slot limit
    reached) does not fail the import: the profile is still saved and the reason is listed in
    `warnings`.

    Args:
        body (ImportProfileBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ImportProfileBody,

) -> Response[Any]:
    r""" Import a profile from a portable JSON document

     Saves a `trafficmorph-profile-v1` document, as returned by `GET /profiles/{id}/export`. The body
    must carry `\"_format\": \"trafficmorph-profile-v1\"` plus `name`, `duration`, `endpointUrl` and
    `points`; the other export fields are optional.

    Upsert by name, like `POST /profiles`: if a profile with the same name (trimmed, case-insensitive)
    exists, **it is overwritten in place**, keeping its `initScript`, `cleanupScript`, `variablesSetIds`
    and `region` because the document can't carry them. A new name creates a profile with those unset.
    To copy a profile instead of overwriting it, change `name` in the document first.

    `thresholds` in the document replace the profile's thresholds (`[]` removes them); a document
    without the key keeps them. `scenarios` work the same; they name their profiles, and when one isn't
    found the profile is saved without any scenarios, with the reason in `warnings`.

    A `schedule` in the document replaces the profile's schedule; without one the existing schedule is
    kept. A schedule that can't be saved (loop-enabled profile, invalid timezone or mode, slot limit
    reached) does not fail the import: the profile is still saved and the reason is listed in
    `warnings`.

    Args:
        body (ImportProfileBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

