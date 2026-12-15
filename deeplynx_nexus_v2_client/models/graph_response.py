# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.graph_link import GraphLink
    from ..models.graph_node import GraphNode


T = TypeVar("T", bound="GraphResponse")


@_attrs_define
class GraphResponse:
    """
    Attributes:
        nodes (list[GraphNode] | None | Unset):
        links (list[GraphLink] | None | Unset):
    """

    nodes: list[GraphNode] | None | Unset = UNSET
    links: list[GraphLink] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        nodes: list[dict[str, Any]] | None | Unset
        if isinstance(self.nodes, Unset):
            nodes = UNSET
        elif isinstance(self.nodes, list):
            nodes = []
            for nodes_type_1_item_data in self.nodes:
                nodes_type_1_item = nodes_type_1_item_data.to_dict()
                nodes.append(nodes_type_1_item)

        else:
            nodes = self.nodes

        links: list[dict[str, Any]] | None | Unset
        if isinstance(self.links, Unset):
            links = UNSET
        elif isinstance(self.links, list):
            links = []
            for links_type_1_item_data in self.links:
                links_type_1_item = links_type_1_item_data.to_dict()
                links.append(links_type_1_item)

        else:
            links = self.links

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if nodes is not UNSET:
            field_dict["nodes"] = nodes
        if links is not UNSET:
            field_dict["links"] = links

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.graph_link import GraphLink
        from ..models.graph_node import GraphNode

        d = dict(src_dict)

        def _parse_nodes(data: object) -> list[GraphNode] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                nodes_type_1 = []
                _nodes_type_1 = data
                for nodes_type_1_item_data in _nodes_type_1:
                    nodes_type_1_item = GraphNode.from_dict(nodes_type_1_item_data)

                    nodes_type_1.append(nodes_type_1_item)

                return nodes_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[GraphNode] | None | Unset, data)

        nodes = _parse_nodes(d.pop("nodes", UNSET))

        def _parse_links(data: object) -> list[GraphLink] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                links_type_1 = []
                _links_type_1 = data
                for links_type_1_item_data in _links_type_1:
                    links_type_1_item = GraphLink.from_dict(links_type_1_item_data)

                    links_type_1.append(links_type_1_item)

                return links_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[GraphLink] | None | Unset, data)

        links = _parse_links(d.pop("links", UNSET))

        graph_response = cls(
            nodes=nodes,
            links=links,
        )

        graph_response.additional_properties = d
        return graph_response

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
