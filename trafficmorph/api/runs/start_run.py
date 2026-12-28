from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.api_run_start_request import ApiRunStartRequest
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    id: int,
    *,
    body: ApiRunStartRequest | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/profiles/{id}/runs".format(id=quote(str(id), safe=""),),
    }

    
    if not isinstance(body, Unset):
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
    body: ApiRunStartRequest | Unset = UNSET,

) -> Response[Any]:
    """ Start a run with per-run options

     Same as `POST /start`, plus an optional dispatch `region`, history `tags`, iteration limit
    (`iterations`) and `scenarios` for this run. Without a body it behaves exactly like `/start`: the
    profile's default region, iteration limit and scenarios, no tags. A profile with `scenarios` runs
    together with the profiles they name, as one run. (A separate operation so the existing `start`
    signature in generated clients stays unchanged.)

    Args:
        id (int):
        body (ApiRunStartRequest | Unset): Optional per-run settings. The whole body may be
            omitted.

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
    body: ApiRunStartRequest | Unset = UNSET,

) -> Response[Any]:
    """ Start a run with per-run options

     Same as `POST /start`, plus an optional dispatch `region`, history `tags`, iteration limit
    (`iterations`) and `scenarios` for this run. Without a body it behaves exactly like `/start`: the
    profile's default region, iteration limit and scenarios, no tags. A profile with `scenarios` runs
    together with the profiles they name, as one run. (A separate operation so the existing `start`
    signature in generated clients stays unchanged.)

    Args:
        id (int):
        body (ApiRunStartRequest | Unset): Optional per-run settings. The whole body may be
            omitted.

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

