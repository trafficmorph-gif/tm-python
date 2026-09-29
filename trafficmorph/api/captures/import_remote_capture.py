from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.capture_import_remote_request import CaptureImportRemoteRequest
from typing import cast



def _get_kwargs(
    *,
    body: CaptureImportRemoteRequest,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/captures/import-remote",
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
    body: CaptureImportRemoteRequest,

) -> Response[Any]:
    """ Import selected endpoints from a capture stored on a capture source

     Same atomic commit as `/import`, but the capture is read from one of the user's capture sources and
    `selections` is an inline JSON object rather than a string field. The server re-analyses the file
    (no state is kept between `/analyse-remote` and `/import-remote`), matches each selection by
    `(method, urlSkeleton)`, and persists each match as a profile, plus a variables set when the group
    has variable positions. Either every selection lands or none. Taken profile names are auto-suffixed
    `(2)`, `(3)`, ... rather than rejected; the response carries the final names.

    **Retry safety.** A 200 means the import committed: a transport error while closing the remote
    stream after a successful import is logged, not returned. A 400 or 429 means nothing was imported.

    **Limits.** Same size cap and row / line caps as `/analyse-remote`. Calls for the same source are
    limited to one every 2 seconds by default (server-configurable), separately from `/analyse-remote`;
    a faster call gets 429 with `Retry-After`.

    Args:
        body (CaptureImportRemoteRequest):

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
    body: CaptureImportRemoteRequest,

) -> Response[Any]:
    """ Import selected endpoints from a capture stored on a capture source

     Same atomic commit as `/import`, but the capture is read from one of the user's capture sources and
    `selections` is an inline JSON object rather than a string field. The server re-analyses the file
    (no state is kept between `/analyse-remote` and `/import-remote`), matches each selection by
    `(method, urlSkeleton)`, and persists each match as a profile, plus a variables set when the group
    has variable positions. Either every selection lands or none. Taken profile names are auto-suffixed
    `(2)`, `(3)`, ... rather than rejected; the response carries the final names.

    **Retry safety.** A 200 means the import committed: a transport error while closing the remote
    stream after a successful import is logged, not returned. A 400 or 429 means nothing was imported.

    **Limits.** Same size cap and row / line caps as `/analyse-remote`. Calls for the same source are
    limited to one every 2 seconds by default (server-configurable), separately from `/analyse-remote`;
    a faster call gets 429 with `Retry-After`.

    Args:
        body (CaptureImportRemoteRequest):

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

