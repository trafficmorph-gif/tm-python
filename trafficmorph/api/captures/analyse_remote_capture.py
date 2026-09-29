from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.capture_analyse_remote_request import CaptureAnalyseRemoteRequest
from typing import cast



def _get_kwargs(
    *,
    body: CaptureAnalyseRemoteRequest,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/captures/analyse-remote",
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
    body: CaptureAnalyseRemoteRequest,

) -> Response[Any]:
    """ Analyse a JSONL capture stored on a capture source

     Same preview as `/analyse`, but the capture is read from one of the user's capture sources (SFTP /
    S3) instead of being uploaded. Take `sourceId` from `GET /api/v1/capture-sources` and `path` from
    `GET /api/v1/capture-sources/{id}/files`. The file is streamed through the server and never stored,
    and nothing is created; only the source's `lastListedAt` / `lastError` are updated. Pair with
    `/import-remote` to commit the groups you want.

    **Limits.** Files larger than the remote-file cap (120 MB by default) are rejected, and the same row
    / line caps as `/analyse` apply. Calls for the same source are limited to one every 2 seconds by
    default (server-configurable), counted separately from `/import-remote` so analyse-then-import back
    to back is fine; a faster call gets 429 with `Retry-After`.

    Args:
        body (CaptureAnalyseRemoteRequest):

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
    body: CaptureAnalyseRemoteRequest,

) -> Response[Any]:
    """ Analyse a JSONL capture stored on a capture source

     Same preview as `/analyse`, but the capture is read from one of the user's capture sources (SFTP /
    S3) instead of being uploaded. Take `sourceId` from `GET /api/v1/capture-sources` and `path` from
    `GET /api/v1/capture-sources/{id}/files`. The file is streamed through the server and never stored,
    and nothing is created; only the source's `lastListedAt` / `lastError` are updated. Pair with
    `/import-remote` to commit the groups you want.

    **Limits.** Files larger than the remote-file cap (120 MB by default) are rejected, and the same row
    / line caps as `/analyse` apply. Calls for the same source are limited to one every 2 seconds by
    default (server-configurable), counted separately from `/import-remote` so analyse-then-import back
    to back is fine; a faster call gets 429 with `Retry-After`.

    Args:
        body (CaptureAnalyseRemoteRequest):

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

