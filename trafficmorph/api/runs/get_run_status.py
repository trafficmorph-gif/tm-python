from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors




def _get_kwargs(
    id: int,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/profiles/{id}/status".format(id=quote(str(id), safe=""),),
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

) -> Response[Any]:
    """ Get the live status of a profile's run

     Returns the in-flight run's progress: status, elapsed time, requests sent, response-code counts,
    current RPS and the last minute of 5-second buckets (RPS, outcome ratios, latency percentiles). Poll
    this instead of subscribing to the WebSocket. `IDLE` when nothing is running. A run that has sent
    everything stays `RUNNING` until its last responses are in, about 30 seconds at most; once a run
    finishes, its final metrics and verdict are in `/api/v1/history`.

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        id=id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,

) -> Response[Any]:
    """ Get the live status of a profile's run

     Returns the in-flight run's progress: status, elapsed time, requests sent, response-code counts,
    current RPS and the last minute of 5-second buckets (RPS, outcome ratios, latency percentiles). Poll
    this instead of subscribing to the WebSocket. `IDLE` when nothing is running. A run that has sent
    everything stays `RUNNING` until its last responses are in, about 30 seconds at most; once a run
    finishes, its final metrics and verdict are in `/api/v1/history`.

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        id=id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

