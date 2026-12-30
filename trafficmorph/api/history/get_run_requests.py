from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.get_run_requests_format import GetRunRequestsFormat
from ...types import UNSET, Unset



def _get_kwargs(
    id: int,
    *,
    format_: GetRunRequestsFormat | Unset = GetRunRequestsFormat.JSONL,
    failed: bool | Unset = False,
    limit: int | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_format_: str | Unset = UNSET
    if not isinstance(format_, Unset):
        json_format_ = format_.value

    params["format"] = json_format_

    params["failed"] = failed

    params["limit"] = limit


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/history/{id}/requests".format(id=quote(str(id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | str | None:
    if response.status_code == 200:
        response_200 = response.text
        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | str]:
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
    format_: GetRunRequestsFormat | Unset = GetRunRequestsFormat.JSONL,
    failed: bool | Unset = False,
    limit: int | Unset = UNSET,

) -> Response[Any | str]:
    """ Download a run's single requests

     The requests a run kept one by one, oldest first, its follow-ups included: for looking into errors
    and slow responses. Only runs of a profile with `httpOptions.requestLog` keep them; the run's
    `requestLog` field says how many of how many (`kept`, `total`, `failedKept`, `failedTotal`). When
    not all are kept they are an even sample, but failed ones have a larger share in it than in the run,
    so take rates and percentiles from the run itself. Fields, the CSV's columns: `time` (when it was
    sent, by the clock of the server or agent), `scenario`, `step` (`primary` or the follow-up's),
    `method`, `url` (the profile's, with its macros; a follow-up's without its query), `csvRows` (the
    row of each variables set it was filled from, the header being row 1), `status` (0 without a
    response; `error` then says why: `timeout`, `dns`, `connect`, `tls`, `reset`, `blocked_address`,
    `capacity`, `cancelled`, `invalid_request`, `agent`, `other`), `latencyMs`, `blockedMs`, `dnsMs`,
    `connectingMs`, `tlsMs`, `sendingMs`, `waitingMs`, `receivingMs`, `bytesSent`, `bytesReceived`,
    `redirects`, `traceId`, `failedChecks`, `tags` (those of the request by name, as `httpOptions.tags`
    or the script gave them; in CSV `plan=gold; type=page`). JSON lines leave out fields without a
    value.

    Args:
        id (int):
        format_ (GetRunRequestsFormat | Unset):  Default: GetRunRequestsFormat.JSONL.
        failed (bool | Unset):  Default: False.
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | str]
     """


    kwargs = _get_kwargs(
        id=id,
format_=format_,
failed=failed,
limit=limit,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    format_: GetRunRequestsFormat | Unset = GetRunRequestsFormat.JSONL,
    failed: bool | Unset = False,
    limit: int | Unset = UNSET,

) -> Any | str | None:
    """ Download a run's single requests

     The requests a run kept one by one, oldest first, its follow-ups included: for looking into errors
    and slow responses. Only runs of a profile with `httpOptions.requestLog` keep them; the run's
    `requestLog` field says how many of how many (`kept`, `total`, `failedKept`, `failedTotal`). When
    not all are kept they are an even sample, but failed ones have a larger share in it than in the run,
    so take rates and percentiles from the run itself. Fields, the CSV's columns: `time` (when it was
    sent, by the clock of the server or agent), `scenario`, `step` (`primary` or the follow-up's),
    `method`, `url` (the profile's, with its macros; a follow-up's without its query), `csvRows` (the
    row of each variables set it was filled from, the header being row 1), `status` (0 without a
    response; `error` then says why: `timeout`, `dns`, `connect`, `tls`, `reset`, `blocked_address`,
    `capacity`, `cancelled`, `invalid_request`, `agent`, `other`), `latencyMs`, `blockedMs`, `dnsMs`,
    `connectingMs`, `tlsMs`, `sendingMs`, `waitingMs`, `receivingMs`, `bytesSent`, `bytesReceived`,
    `redirects`, `traceId`, `failedChecks`, `tags` (those of the request by name, as `httpOptions.tags`
    or the script gave them; in CSV `plan=gold; type=page`). JSON lines leave out fields without a
    value.

    Args:
        id (int):
        format_ (GetRunRequestsFormat | Unset):  Default: GetRunRequestsFormat.JSONL.
        failed (bool | Unset):  Default: False.
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | str
     """


    return sync_detailed(
        id=id,
client=client,
format_=format_,
failed=failed,
limit=limit,

    ).parsed

async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    format_: GetRunRequestsFormat | Unset = GetRunRequestsFormat.JSONL,
    failed: bool | Unset = False,
    limit: int | Unset = UNSET,

) -> Response[Any | str]:
    """ Download a run's single requests

     The requests a run kept one by one, oldest first, its follow-ups included: for looking into errors
    and slow responses. Only runs of a profile with `httpOptions.requestLog` keep them; the run's
    `requestLog` field says how many of how many (`kept`, `total`, `failedKept`, `failedTotal`). When
    not all are kept they are an even sample, but failed ones have a larger share in it than in the run,
    so take rates and percentiles from the run itself. Fields, the CSV's columns: `time` (when it was
    sent, by the clock of the server or agent), `scenario`, `step` (`primary` or the follow-up's),
    `method`, `url` (the profile's, with its macros; a follow-up's without its query), `csvRows` (the
    row of each variables set it was filled from, the header being row 1), `status` (0 without a
    response; `error` then says why: `timeout`, `dns`, `connect`, `tls`, `reset`, `blocked_address`,
    `capacity`, `cancelled`, `invalid_request`, `agent`, `other`), `latencyMs`, `blockedMs`, `dnsMs`,
    `connectingMs`, `tlsMs`, `sendingMs`, `waitingMs`, `receivingMs`, `bytesSent`, `bytesReceived`,
    `redirects`, `traceId`, `failedChecks`, `tags` (those of the request by name, as `httpOptions.tags`
    or the script gave them; in CSV `plan=gold; type=page`). JSON lines leave out fields without a
    value.

    Args:
        id (int):
        format_ (GetRunRequestsFormat | Unset):  Default: GetRunRequestsFormat.JSONL.
        failed (bool | Unset):  Default: False.
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | str]
     """


    kwargs = _get_kwargs(
        id=id,
format_=format_,
failed=failed,
limit=limit,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: int,
    *,
    client: AuthenticatedClient | Client,
    format_: GetRunRequestsFormat | Unset = GetRunRequestsFormat.JSONL,
    failed: bool | Unset = False,
    limit: int | Unset = UNSET,

) -> Any | str | None:
    """ Download a run's single requests

     The requests a run kept one by one, oldest first, its follow-ups included: for looking into errors
    and slow responses. Only runs of a profile with `httpOptions.requestLog` keep them; the run's
    `requestLog` field says how many of how many (`kept`, `total`, `failedKept`, `failedTotal`). When
    not all are kept they are an even sample, but failed ones have a larger share in it than in the run,
    so take rates and percentiles from the run itself. Fields, the CSV's columns: `time` (when it was
    sent, by the clock of the server or agent), `scenario`, `step` (`primary` or the follow-up's),
    `method`, `url` (the profile's, with its macros; a follow-up's without its query), `csvRows` (the
    row of each variables set it was filled from, the header being row 1), `status` (0 without a
    response; `error` then says why: `timeout`, `dns`, `connect`, `tls`, `reset`, `blocked_address`,
    `capacity`, `cancelled`, `invalid_request`, `agent`, `other`), `latencyMs`, `blockedMs`, `dnsMs`,
    `connectingMs`, `tlsMs`, `sendingMs`, `waitingMs`, `receivingMs`, `bytesSent`, `bytesReceived`,
    `redirects`, `traceId`, `failedChecks`, `tags` (those of the request by name, as `httpOptions.tags`
    or the script gave them; in CSV `plan=gold; type=page`). JSON lines leave out fields without a
    value.

    Args:
        id (int):
        format_ (GetRunRequestsFormat | Unset):  Default: GetRunRequestsFormat.JSONL.
        failed (bool | Unset):  Default: False.
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | str
     """


    return (await asyncio_detailed(
        id=id,
client=client,
format_=format_,
failed=failed,
limit=limit,

    )).parsed
