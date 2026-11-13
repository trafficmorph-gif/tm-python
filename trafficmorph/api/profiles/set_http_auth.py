from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.http_auth_request import HttpAuthRequest
from typing import cast



def _get_kwargs(
    id: int,
    *,
    body: HttpAuthRequest,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/profiles/{id}/http-auth".format(id=quote(str(id), safe=""),),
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
    body: HttpAuthRequest,

) -> Response[Any]:
    """ Set a profile's HTTP auth

     Stores the credentials the profile's requests answer HTTP authentication with, replacing any.
    `basic` sends them on every request; `digest` answers the server's challenge, learned from its first
    401 on each host (that round trip counts as a request).

    They go only to the profile's target host (each host its variables can pick), never to other hosts a
    redirect or a follow-up reaches, and over plain http only when the target is http. A profile can't
    have both HTTP auth and its own `Authorization` header.

    Stored encrypted and never returned: the response and the profile's `httpAuth` give the type only.
    Runs on a remote region send them to its agents once, when the run starts, and only over `wss://` or
    to agents on a private network.

    Args:
        id (int):
        body (HttpAuthRequest): Credentials the profile's requests answer HTTP authentication
            with. Stored encrypted; only the type is ever returned.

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
    body: HttpAuthRequest,

) -> Response[Any]:
    """ Set a profile's HTTP auth

     Stores the credentials the profile's requests answer HTTP authentication with, replacing any.
    `basic` sends them on every request; `digest` answers the server's challenge, learned from its first
    401 on each host (that round trip counts as a request).

    They go only to the profile's target host (each host its variables can pick), never to other hosts a
    redirect or a follow-up reaches, and over plain http only when the target is http. A profile can't
    have both HTTP auth and its own `Authorization` header.

    Stored encrypted and never returned: the response and the profile's `httpAuth` give the type only.
    Runs on a remote region send them to its agents once, when the run starts, and only over `wss://` or
    to agents on a private network.

    Args:
        id (int):
        body (HttpAuthRequest): Credentials the profile's requests answer HTTP authentication
            with. Stored encrypted; only the type is ever returned.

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

