import dataclasses
import typing  # needed for get_args on Optional fields

from classes import Uitspraak

_SKIP_FIELDS = {"bestandsnaam", "inhoud"}

_TYPE_MAP = {
    int:  "integer",
    str:  "string",
    bool: "boolean",
}


def get_uitspraak_schema() -> dict:
    properties = {}

    for f in dataclasses.fields(Uitspraak):
        if f.name in _SKIP_FIELDS:
            continue

        args = typing.get_args(f.type)
        inner = next((a for a in args if a is not type(None)), f.type)
        properties[f.name] = {"type": _TYPE_MAP[inner]}

    return {"type": "object", "properties": properties, "additionalProperties": False}
