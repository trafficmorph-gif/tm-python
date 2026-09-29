from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="UserRegionResponse")



@_attrs_define
class UserRegionResponse:
    """ 
        Attributes:
            region_code (str | Unset):
            display_name (str | Unset):
            is_local (bool | Unset):
            agent_count (int | Unset):
            connected_count (int | Unset):
     """

    region_code: str | Unset = UNSET
    display_name: str | Unset = UNSET
    is_local: bool | Unset = UNSET
    agent_count: int | Unset = UNSET
    connected_count: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        region_code = self.region_code

        display_name = self.display_name

        is_local = self.is_local

        agent_count = self.agent_count

        connected_count = self.connected_count


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if region_code is not UNSET:
            field_dict["regionCode"] = region_code
        if display_name is not UNSET:
            field_dict["displayName"] = display_name
        if is_local is not UNSET:
            field_dict["isLocal"] = is_local
        if agent_count is not UNSET:
            field_dict["agentCount"] = agent_count
        if connected_count is not UNSET:
            field_dict["connectedCount"] = connected_count

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        region_code = d.pop("regionCode", UNSET)

        display_name = d.pop("displayName", UNSET)

        is_local = d.pop("isLocal", UNSET)

        agent_count = d.pop("agentCount", UNSET)

        connected_count = d.pop("connectedCount", UNSET)

        user_region_response = cls(
            region_code=region_code,
            display_name=display_name,
            is_local=is_local,
            agent_count=agent_count,
            connected_count=connected_count,
        )


        user_region_response.additional_properties = d
        return user_region_response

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
