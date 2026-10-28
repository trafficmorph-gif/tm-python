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
        "url": "/api/v1/history/{id}".format(id=quote(str(id), safe=""),),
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
    """ Get a single run's full detail

     Returns the run's complete metric set: response-code distribution, latency quantiles, RPS / latency
    time series, secondary stats from response scripts (a JSON string; `steps` breaks follow-ups down by
    script step with status counts and p50/p95/p99 ms), the auto-comparison snapshot against baseline,
    and the verdict reasoning. This is the endpoint a CI step polls after `/profiles/{id}/start` to
    decide pass/fail. `thresholdStatus` is `PASS` or `FAIL` against the profile's own thresholds (null
    when it has none) and, unlike `autoVerdict`, is set as soon as the row exists; `thresholdResults`
    lists each threshold with the run's `actual` value.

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
    """ Get a single run's full detail

     Returns the run's complete metric set: response-code distribution, latency quantiles, RPS / latency
    time series, secondary stats from response scripts (a JSON string; `steps` breaks follow-ups down by
    script step with status counts and p50/p95/p99 ms), the auto-comparison snapshot against baseline,
    and the verdict reasoning. This is the endpoint a CI step polls after `/profiles/{id}/start` to
    decide pass/fail. `thresholdStatus` is `PASS` or `FAIL` against the profile's own thresholds (null
    when it has none) and, unlike `autoVerdict`, is set as soon as the row exists; `thresholdResults`
    lists each threshold with the run's `actual` value.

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

