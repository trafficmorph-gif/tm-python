from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.update_checks_request import UpdateChecksRequest
from typing import cast



def _get_kwargs(
    id: int,
    *,
    body: UpdateChecksRequest,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/profiles/{id}/checks".format(id=quote(str(id), safe=""),),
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
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateChecksRequest,

) -> Response[Any]:
    r""" Replace a profile's checks

     Sets the profile's response checks and leaves every other field alone. Body: `{\"checks\":
    [{\"name\": \"ok\", \"type\": \"status\", \"values\": [\"2xx\"]}]}`; `[]` removes them. A body
    without `checks` is rejected with 400 rather than read as `[]`. Types: `status`, `latency`,
    `bodyContains`, `bodyNotContains`, `json`, `header` (see `CheckRule`). Up to 20; names unique per
    step.

    Every response of the check's step counts as passed or failed; runs report the counts live (`GET
    /profiles/{id}/status`) and in history (`checkResults`), and a `checks` threshold gates on the pass
    rate. A run in progress keeps the checks it started with.

    Args:
        id (int):
        body (UpdateChecksRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateChecksRequest,

) -> Response[Any]:
    r""" Replace a profile's checks

     Sets the profile's response checks and leaves every other field alone. Body: `{\"checks\":
    [{\"name\": \"ok\", \"type\": \"status\", \"values\": [\"2xx\"]}]}`; `[]` removes them. A body
    without `checks` is rejected with 400 rather than read as `[]`. Types: `status`, `latency`,
    `bodyContains`, `bodyNotContains`, `json`, `header` (see `CheckRule`). Up to 20; names unique per
    step.

    Every response of the check's step counts as passed or failed; runs report the counts live (`GET
    /profiles/{id}/status`) and in history (`checkResults`), and a `checks` threshold gates on the pass
    rate. A run in progress keeps the checks it started with.

    Args:
        id (int):
        body (UpdateChecksRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

