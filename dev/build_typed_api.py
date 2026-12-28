from argparse import ArgumentParser
from pathlib import Path
from typing import Any, TypedDict

import yaml


class Spec(TypedDict):
    format: str | None
    description: str | None
    additionalProperties: dict[str, Any] | None
    properties: dict[str, Any] | None
    anyOf: list[dict[str, Any]] | None
    type: str | None
    enum: list[str] | None
    required: bool | None
    items: dict[str, str] | None


class SchemaParser:
    def __init__(self, schema_file: Path) -> None:
        self.schema_file = schema_file
        self._schema = self.load_spec(self.schema_file)
        self.components: dict[str, Spec] = {}
        self.comp_types: dict[str, str] = {}
        self._preload()
        self.parsed = ''

    def load_spec(self, spec: Path) -> dict[str, Any]:
        return yaml.load(spec.open(), yaml.CFullLoader)

    def _get_schema_dict(self, spec: dict[str, Any]) -> Spec:
        return {
            'format': spec.get('format'),
            'description': spec.get('description'),
            'additionalProperties': spec.get('additionalProperties'),
            'properties': spec.get('properties'),
            'anyOf': spec.get('anyOf'),
            'type': spec.get('type'),
            'enum': spec.get('enum'),
            'required': spec.get('required'),
            'items': spec.get('items'),
        }

    def is_alias(self, spec: Spec) -> bool:
        return spec.get('format') is not None

    def is_typed_dict(self, spec: Spec) -> bool:
        return spec.get('type') == 'object' and spec.get('properties') is not None

    def is_enum(self, spec: Spec) -> bool:
        return spec.get('enum') is not None

    def _preload(self) -> None:
        for name, schema in self._schema['components']['schemas'].items():
            schema = self._get_schema_dict(schema)
            for _, prop in (schema['properties'] or {}).items():
                # deref
                if '$ref' in prop:
                    prop['type'] = prop.pop('$ref').split('/')[-1]
            self.components[name] = schema

    def get_enum_type(self, type: str | None) -> str:
        if type == 'string':
            return 'str, Enum'
        return 'Enum'

    def convert_type(self, type_name: str, ref: Spec | None = None, comp: Spec | None = None) -> str:
        if type_name == 'array':
            if ref is not None:
                return f'list[{type_name}]'
        if type_name == 'string':
            return 'str'
        if type_name == 'boolean':
            return 'bool'
        if type_name == 'integer':
            return 'int'
        return type_name

    def parse_enum(self, name: str, comp: Spec) -> str:
        header = f'class {name}({self.get_enum_type(comp["type"])}):'
        lines = [header]
        if comp['enum'] is not None:
            for opt in comp['enum']:
                lines.append(f'    {opt} = auto()')
        return '\n'.join(lines)

    def parse_typed_dict(self, name: str, comp: Spec) -> str:
        header = f'class {name}(TypedDict):'
        lines = [header]
        for prop_name, prop in (comp['properties'] or {}).items():
            if 'type' not in prop:
                print(f'ERROR: {prop_name} has no type ({prop})')
            prop_type = self.convert_type(
                prop['type'],
                self.components.get(prop['type']),
                prop,
            )
            lines.append(f'    {prop_name}: {prop_type}')
        return '\n'.join(lines)

    def parse(self) -> None:
        for comp_name, comp in self.components.items():
            type = '...'
            if self.is_typed_dict(comp):
                type = 'TypedDict'
                print(self.parse_typed_dict(comp_name, comp))
            elif self.is_enum(comp):
                type = 'Enum'
                # print(self.parse_enum(comp_name, comp))
            elif self.is_alias(comp):
                type = 'Alias'


parser = SchemaParser(Path('api_spec/main/openapi.yaml'))

parser.parse()
