from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.export_profile_response_200 import ExportProfileResponse200
from typing import cast



def _get_kwargs(
    id: int,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/profiles/{id}/export".format(id=quote(str(id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ExportProfileResponse200 | None:
    if response.status_code == 200:
        response_200 = ExportProfileResponse200.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ExportProfileResponse200]:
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

) -> Response[ExportProfileResponse200]:
    """ Export a profile as a portable JSON document

     Returns the profile as a `trafficmorph-profile-v1` document, the same file the web UI's Export
    button downloads. Feed it to `POST /profiles/import` to restore it or copy it to another account.

    Fields: `_format`, `name`, `duration`, `loop`, `endpointUrl`, `httpMethod`, `requestPayload`,
    `requestHeaders`, `points`, `interpolationMode`, `loadModel`, `thinkTimeMinMs`, `thinkTimeMaxMs`,
    `iterations`, `scenarios`, `thresholds`, `responseScript`, `callbackUrl`, `readinessUrl`,
    `autoAlertEnabled`, `autoAlertMinSeverity`, `autoAlertCooldownMinutes`, `autoAlertRecipients`, and
    `schedule` (`mode`, `timezone`, `notifyEmails`, `slots`) only when the profile has one.

    Not included: the profile id, `initScript`, `cleanupScript`, `variablesSetIds`, `region` and the
    callback secret. Use `GET /profiles/{id}` for the full profile.

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ExportProfileResponse200]
     """


    kwargs = _get_kwargs(
        id=id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: int,
    *,
    client: AuthenticatedClient | Client,

) -> ExportProfileResponse200 | None:
    """ Export a profile as a portable JSON document

     Returns the profile as a `trafficmorph-profile-v1` document, the same file the web UI's Export
    button downloads. Feed it to `POST /profiles/import` to restore it or copy it to another account.

    Fields: `_format`, `name`, `duration`, `loop`, `endpointUrl`, `httpMethod`, `requestPayload`,
    `requestHeaders`, `points`, `interpolationMode`, `loadModel`, `thinkTimeMinMs`, `thinkTimeMaxMs`,
    `iterations`, `scenarios`, `thresholds`, `responseScript`, `callbackUrl`, `readinessUrl`,
    `autoAlertEnabled`, `autoAlertMinSeverity`, `autoAlertCooldownMinutes`, `autoAlertRecipients`, and
    `schedule` (`mode`, `timezone`, `notifyEmails`, `slots`) only when the profile has one.

    Not included: the profile id, `initScript`, `cleanupScript`, `variablesSetIds`, `region` and the
    callback secret. Use `GET /profiles/{id}` for the full profile.

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ExportProfileResponse200
     """


    return sync_detailed(
        id=id,
client=client,

    ).parsed

async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient | Client,

) -> Response[ExportProfileResponse200]:
    """ Export a profile as a portable JSON document

     Returns the profile as a `trafficmorph-profile-v1` document, the same file the web UI's Export
    button downloads. Feed it to `POST /profiles/import` to restore it or copy it to another account.

    Fields: `_format`, `name`, `duration`, `loop`, `endpointUrl`, `httpMethod`, `requestPayload`,
    `requestHeaders`, `points`, `interpolationMode`, `loadModel`, `thinkTimeMinMs`, `thinkTimeMaxMs`,
    `iterations`, `scenarios`, `thresholds`, `responseScript`, `callbackUrl`, `readinessUrl`,
    `autoAlertEnabled`, `autoAlertMinSeverity`, `autoAlertCooldownMinutes`, `autoAlertRecipients`, and
    `schedule` (`mode`, `timezone`, `notifyEmails`, `slots`) only when the profile has one.

    Not included: the profile id, `initScript`, `cleanupScript`, `variablesSetIds`, `region` and the
    callback secret. Use `GET /profiles/{id}` for the full profile.

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ExportProfileResponse200]
     """


    kwargs = _get_kwargs(
        id=id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: int,
    *,
    client: AuthenticatedClient | Client,

) -> ExportProfileResponse200 | None:
    """ Export a profile as a portable JSON document

     Returns the profile as a `trafficmorph-profile-v1` document, the same file the web UI's Export
    button downloads. Feed it to `POST /profiles/import` to restore it or copy it to another account.

    Fields: `_format`, `name`, `duration`, `loop`, `endpointUrl`, `httpMethod`, `requestPayload`,
    `requestHeaders`, `points`, `interpolationMode`, `loadModel`, `thinkTimeMinMs`, `thinkTimeMaxMs`,
    `iterations`, `scenarios`, `thresholds`, `responseScript`, `callbackUrl`, `readinessUrl`,
    `autoAlertEnabled`, `autoAlertMinSeverity`, `autoAlertCooldownMinutes`, `autoAlertRecipients`, and
    `schedule` (`mode`, `timezone`, `notifyEmails`, `slots`) only when the profile has one.

    Not included: the profile id, `initScript`, `cleanupScript`, `variablesSetIds`, `region` and the
    callback secret. Use `GET /profiles/{id}` for the full profile.

    Args:
        id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ExportProfileResponse200
     """


    return (await asyncio_detailed(
        id=id,
client=client,

    )).parsed
