from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.update_thresholds_request import UpdateThresholdsRequest
from typing import cast



def _get_kwargs(
    id: int,
    *,
    body: UpdateThresholdsRequest,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/profiles/{id}/thresholds".format(id=quote(str(id), safe=""),),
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
    body: UpdateThresholdsRequest,

) -> Response[Any]:
    r""" Replace a profile's thresholds

     Sets the profile's pass/fail thresholds and leaves every other field alone — the way to keep
    thresholds in a repository and apply them from CI without resending the whole profile. Body:
    `{\"thresholds\": [{\"metric\": \"p95\", \"op\": \"<\", \"value\": 200}]}`; `[]` removes them. A
    body without `thresholds` (e.g. a mistyped key) is rejected with 400 rather than read as `[]`.
    Metrics: `p50`, `p75`, `p95`, `p99` (ms), `errorRate` (percent), `avgRps`, `peakRps`, `requests`
    (how many), `checks` (percent of checks passed), the request phases (`waiting`, `tls`, …, in ms),
    `bytesSent`, `bytesReceived`, and `custom`: a metric `name` the response script records. The last
    three kinds and `requests` take a `stat`, e.g. `p95` or `total`. Operators: `<`, `<=`, `>`, `>=`. Up
    to 20. A threshold can measure a follow-up `step` (latency, `errorRate`, `requests` and `checks`),
    one `check`, and with `abortOnFail` stop the run as soon as it fails.

    A run in progress keeps the thresholds it started with. A threshold whose metric has no data (e.g. a
    latency limit on a run where nothing got a response) fails; only `requests` is 0 then.

    Args:
        id (int):
        body (UpdateThresholdsRequest):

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
    body: UpdateThresholdsRequest,

) -> Response[Any]:
    r""" Replace a profile's thresholds

     Sets the profile's pass/fail thresholds and leaves every other field alone — the way to keep
    thresholds in a repository and apply them from CI without resending the whole profile. Body:
    `{\"thresholds\": [{\"metric\": \"p95\", \"op\": \"<\", \"value\": 200}]}`; `[]` removes them. A
    body without `thresholds` (e.g. a mistyped key) is rejected with 400 rather than read as `[]`.
    Metrics: `p50`, `p75`, `p95`, `p99` (ms), `errorRate` (percent), `avgRps`, `peakRps`, `requests`
    (how many), `checks` (percent of checks passed), the request phases (`waiting`, `tls`, …, in ms),
    `bytesSent`, `bytesReceived`, and `custom`: a metric `name` the response script records. The last
    three kinds and `requests` take a `stat`, e.g. `p95` or `total`. Operators: `<`, `<=`, `>`, `>=`. Up
    to 20. A threshold can measure a follow-up `step` (latency, `errorRate`, `requests` and `checks`),
    one `check`, and with `abortOnFail` stop the run as soon as it fails.

    A run in progress keeps the thresholds it started with. A threshold whose metric has no data (e.g. a
    latency limit on a run where nothing got a response) fails; only `requests` is 0 then.

    Args:
        id (int):
        body (UpdateThresholdsRequest):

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

