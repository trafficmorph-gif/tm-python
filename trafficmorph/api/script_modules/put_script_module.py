from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.script_module_request import ScriptModuleRequest
from typing import cast



def _get_kwargs(
    name: str,
    *,
    body: ScriptModuleRequest,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/script-modules/{name}".format(name=quote(str(name), safe=""),),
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
    name: str,
    *,
    client: AuthenticatedClient | Client,
    body: ScriptModuleRequest,

) -> Response[Any]:
    """ Add or replace a script module

     Stores the module, replacing one of the same name. Runs that are live keep what they started with. A
    module can import others. It is parsed now, but whether what it imports is there is checked when a
    run starts. An account has at most 100 modules of 512 KB each; one script can import up to 50 of
    them, 2 MB in all.

    Args:
        name (str):
        body (ScriptModuleRequest): A script module to store.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        name=name,
body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    name: str,
    *,
    client: AuthenticatedClient | Client,
    body: ScriptModuleRequest,

) -> Response[Any]:
    """ Add or replace a script module

     Stores the module, replacing one of the same name. Runs that are live keep what they started with. A
    module can import others. It is parsed now, but whether what it imports is there is checked when a
    run starts. An account has at most 100 modules of 512 KB each; one script can import up to 50 of
    them, 2 MB in all.

    Args:
        name (str):
        body (ScriptModuleRequest): A script module to store.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        name=name,
body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

