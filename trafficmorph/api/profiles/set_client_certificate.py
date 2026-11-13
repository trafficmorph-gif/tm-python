from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.client_certificate_request import ClientCertificateRequest
from typing import cast



def _get_kwargs(
    id: int,
    *,
    body: ClientCertificateRequest,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/profiles/{id}/client-certificate".format(id=quote(str(id), safe=""),),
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
    body: ClientCertificateRequest,

) -> Response[Any]:
    """ Set a profile's client certificate

     Stores the certificate the profile's requests present to servers that ask for one (mutual TLS),
    replacing any. Send `certificatePem` (the certificate, optionally followed by its intermediates) and
    `privateKeyPem` (unencrypted PKCS#8), or `pkcs12Base64` and `password`. The key is stored encrypted
    and never returned: the response and the profile's `clientCertificate` say which certificate it is.

    Runs on a remote region send the certificate to its agents once, when the run starts, and only over
    `wss://` or to agents on a private network. A run in progress keeps the certificate it started with.

    Args:
        id (int):
        body (ClientCertificateRequest): A client certificate to present to servers that ask for
            one. Send either `certificatePem` and `privateKeyPem`, or `pkcs12Base64` and `password`.
            Stored encrypted; the key is never returned.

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
    body: ClientCertificateRequest,

) -> Response[Any]:
    """ Set a profile's client certificate

     Stores the certificate the profile's requests present to servers that ask for one (mutual TLS),
    replacing any. Send `certificatePem` (the certificate, optionally followed by its intermediates) and
    `privateKeyPem` (unencrypted PKCS#8), or `pkcs12Base64` and `password`. The key is stored encrypted
    and never returned: the response and the profile's `clientCertificate` say which certificate it is.

    Runs on a remote region send the certificate to its agents once, when the run starts, and only over
    `wss://` or to agents on a private network. A run in progress keeps the certificate it started with.

    Args:
        id (int):
        body (ClientCertificateRequest): A client certificate to present to servers that ask for
            one. Send either `certificatePem` and `privateKeyPem`, or `pkcs12Base64` and `password`.
            Stored encrypted; the key is never returned.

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

