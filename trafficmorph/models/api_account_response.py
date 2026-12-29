from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.api_account_response_deployment_mode import ApiAccountResponseDeploymentMode
from ..models.api_account_response_subscription_status import ApiAccountResponseSubscriptionStatus
from ..models.api_account_response_subscription_type import ApiAccountResponseSubscriptionType
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.account_features import AccountFeatures
  from ..models.account_limits import AccountLimits
  from ..models.account_usage import AccountUsage





T = TypeVar("T", bound="ApiAccountResponse")



@_attrs_define
class ApiAccountResponse:
    """ The calling account's plan, the limits the server enforces, current usage against them, and which plan-gated
    features are available. Read it before creating profiles or starting runs to stay within limits. Unless a field says
    otherwise, a limit of 0 means "none allowed", not "unlimited".

        Attributes:
            deployment_mode (ApiAccountResponseDeploymentMode | Unset): `CLOUD` (hosted service: plans, trial, monthly
                request quota) or `SELF_HOSTED` (on-prem install: no trial, no monthly quota, every account gets the highest
                plan's limits unless an admin set per-account overrides).
            subscription_type (ApiAccountResponseSubscriptionType | Unset): Plan tier. In `CLOUD` the limits below derive
                from it; in `SELF_HOSTED` every account gets `BUSINESS` limits whatever is stored here.
            subscription_status (ApiAccountResponseSubscriptionStatus | Unset): Billing state of the paid subscription;
                `NONE` when there is none (trial accounts, self-hosted installs).
            trial_ends_at (datetime.datetime | None | Unset): When the free trial ends (or ended). Null when the account has
                no trial clock, and always null in `SELF_HOSTED`.
            trial_expired (bool | Unset): True once `trialEndsAt` has passed and the subscription isn't `ACTIVE`. The API
                then answers 403 `{"error":"trial_expired"}` to every call except during a grace period (`graceEndsAt`). Always
                false in `SELF_HOSTED`.
            grace_ends_at (datetime.datetime | None | Unset): End of the grace period that follows a canceled subscription;
                until then the API stays available even though `trialExpired` is true. Null when no grace period is running.
            limits (AccountLimits | Unset): Effective limits for this account: the plan's defaults with any per-account
                admin overrides applied.
            usage (AccountUsage | Unset): Current consumption of the account's limits.
            features (AccountFeatures | Unset): Plan-gated capabilities available to this account.
     """

    deployment_mode: ApiAccountResponseDeploymentMode | Unset = UNSET
    subscription_type: ApiAccountResponseSubscriptionType | Unset = UNSET
    subscription_status: ApiAccountResponseSubscriptionStatus | Unset = UNSET
    trial_ends_at: datetime.datetime | None | Unset = UNSET
    trial_expired: bool | Unset = UNSET
    grace_ends_at: datetime.datetime | None | Unset = UNSET
    limits: AccountLimits | Unset = UNSET
    usage: AccountUsage | Unset = UNSET
    features: AccountFeatures | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.account_features import AccountFeatures
        from ..models.account_limits import AccountLimits
        from ..models.account_usage import AccountUsage
        deployment_mode: str | Unset = UNSET
        if not isinstance(self.deployment_mode, Unset):
            deployment_mode = self.deployment_mode.value


        subscription_type: str | Unset = UNSET
        if not isinstance(self.subscription_type, Unset):
            subscription_type = self.subscription_type.value


        subscription_status: str | Unset = UNSET
        if not isinstance(self.subscription_status, Unset):
            subscription_status = self.subscription_status.value


        trial_ends_at: None | str | Unset
        if isinstance(self.trial_ends_at, Unset):
            trial_ends_at = UNSET
        elif isinstance(self.trial_ends_at, datetime.datetime):
            trial_ends_at = self.trial_ends_at.isoformat()
        else:
            trial_ends_at = self.trial_ends_at

        trial_expired = self.trial_expired

        grace_ends_at: None | str | Unset
        if isinstance(self.grace_ends_at, Unset):
            grace_ends_at = UNSET
        elif isinstance(self.grace_ends_at, datetime.datetime):
            grace_ends_at = self.grace_ends_at.isoformat()
        else:
            grace_ends_at = self.grace_ends_at

        limits: dict[str, Any] | Unset = UNSET
        if not isinstance(self.limits, Unset):
            limits = self.limits.to_dict()

        usage: dict[str, Any] | Unset = UNSET
        if not isinstance(self.usage, Unset):
            usage = self.usage.to_dict()

        features: dict[str, Any] | Unset = UNSET
        if not isinstance(self.features, Unset):
            features = self.features.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if deployment_mode is not UNSET:
            field_dict["deploymentMode"] = deployment_mode
        if subscription_type is not UNSET:
            field_dict["subscriptionType"] = subscription_type
        if subscription_status is not UNSET:
            field_dict["subscriptionStatus"] = subscription_status
        if trial_ends_at is not UNSET:
            field_dict["trialEndsAt"] = trial_ends_at
        if trial_expired is not UNSET:
            field_dict["trialExpired"] = trial_expired
        if grace_ends_at is not UNSET:
            field_dict["graceEndsAt"] = grace_ends_at
        if limits is not UNSET:
            field_dict["limits"] = limits
        if usage is not UNSET:
            field_dict["usage"] = usage
        if features is not UNSET:
            field_dict["features"] = features

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.account_features import AccountFeatures
        from ..models.account_limits import AccountLimits
        from ..models.account_usage import AccountUsage
        d = dict(src_dict)
        _deployment_mode = d.pop("deploymentMode", UNSET)
        deployment_mode: ApiAccountResponseDeploymentMode | Unset
        if _deployment_mode is None or isinstance(_deployment_mode, Unset):
            deployment_mode = UNSET
        else:
            deployment_mode = ApiAccountResponseDeploymentMode(_deployment_mode)




        _subscription_type = d.pop("subscriptionType", UNSET)
        subscription_type: ApiAccountResponseSubscriptionType | Unset
        if _subscription_type is None or isinstance(_subscription_type, Unset):
            subscription_type = UNSET
        else:
            subscription_type = ApiAccountResponseSubscriptionType(_subscription_type)




        _subscription_status = d.pop("subscriptionStatus", UNSET)
        subscription_status: ApiAccountResponseSubscriptionStatus | Unset
        if _subscription_status is None or isinstance(_subscription_status, Unset):
            subscription_status = UNSET
        else:
            subscription_status = ApiAccountResponseSubscriptionStatus(_subscription_status)




        def _parse_trial_ends_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                trial_ends_at_type_0 = isoparse(data)



                return trial_ends_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        trial_ends_at = _parse_trial_ends_at(d.pop("trialEndsAt", UNSET))


        trial_expired = d.pop("trialExpired", UNSET)

        def _parse_grace_ends_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                grace_ends_at_type_0 = isoparse(data)



                return grace_ends_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        grace_ends_at = _parse_grace_ends_at(d.pop("graceEndsAt", UNSET))


        _limits = d.pop("limits", UNSET)
        limits: AccountLimits | Unset
        if _limits is None or isinstance(_limits, Unset):
            limits = UNSET
        else:
            limits = AccountLimits.from_dict(_limits)




        _usage = d.pop("usage", UNSET)
        usage: AccountUsage | Unset
        if _usage is None or isinstance(_usage, Unset):
            usage = UNSET
        else:
            usage = AccountUsage.from_dict(_usage)




        _features = d.pop("features", UNSET)
        features: AccountFeatures | Unset
        if _features is None or isinstance(_features, Unset):
            features = UNSET
        else:
            features = AccountFeatures.from_dict(_features)




        api_account_response = cls(
            deployment_mode=deployment_mode,
            subscription_type=subscription_type,
            subscription_status=subscription_status,
            trial_ends_at=trial_ends_at,
            trial_expired=trial_expired,
            grace_ends_at=grace_ends_at,
            limits=limits,
            usage=usage,
            features=features,
        )


        api_account_response.additional_properties = d
        return api_account_response

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
