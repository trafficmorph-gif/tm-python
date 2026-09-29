from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...types import UNSET, Unset



def _get_kwargs(
    id: int,
    *,
    limit: int | Unset = 100,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["limit"] = limit


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/capture-sources/{id}/files".format(id=quote(str(id), safe=""),),
        "params": params,
    }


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
    limit: int | Unset = 100,

) -> Response[Any]:
    """ List capture files on a remote capture source

     Connects to the source and lists the `.jsonl` / `.ndjson` files directly under its root path (SFTP)
    or key prefix (S3), newest first. Subdirectories are not descended and hidden (dot) files are
    skipped. Pass a returned `path` to `POST /api/v1/captures/analyse-remote` or `/import-remote`.

    Updates the source's `lastListedAt` on success and `lastError` on failure.

    **Rate limit:** each call opens a connection to the remote server, so calls for the same source are
    limited to one every 3 seconds by default (server-configurable); a faster call gets 429 with `Retry-
    After`.

    Args:
        id (int):
        limit (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        id=id,
limit=limit,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,

) -> Response[Any]:
    """ List capture files on a remote capture source

     Connects to the source and lists the `.jsonl` / `.ndjson` files directly under its root path (SFTP)
    or key prefix (S3), newest first. Subdirectories are not descended and hidden (dot) files are
    skipped. Pass a returned `path` to `POST /api/v1/captures/analyse-remote` or `/import-remote`.

    Updates the source's `lastListedAt` on success and `lastError` on failure.

    **Rate limit:** each call opens a connection to the remote server, so calls for the same source are
    limited to one every 3 seconds by default (server-configurable); a faster call gets 429 with `Retry-
    After`.

    Args:
        id (int):
        limit (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        id=id,
limit=limit,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

