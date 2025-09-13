#!/usr/bin/env python3
"""
Schema Analyzer for vnstock API responses
Analyzes saved CSV/JSON files to create SQL database schemas
"""

import pandas as pd
import json
import os
from pathlib import Path
from typing import Dict, List, Any

class SchemaAnalyzer:
    def __init__(self, data_dir: str):
        self.data_dir = data_dir
        self.schemas = {}

    def pandas_to_sql_type(self, dtype: str, sample_values: List = None) -> str:
        """Convert pandas dtype to SQL type with size hints"""

        if 'datetime' in str(dtype):
            return 'TIMESTAMP'
        elif 'int64' in str(dtype):
            return 'BIGINT'
        elif 'int32' in str(dtype) or 'int' in str(dtype):
            return 'INTEGER'
        elif 'float64' in str(dtype):
            return 'DECIMAL(15,4)'
        elif 'float32' in str(dtype) or 'float' in str(dtype):
            return 'REAL'
        elif 'bool' in str(dtype):
            return 'BOOLEAN'
        elif 'object' in str(dtype):
            # Analyze sample values to determine better type
            if sample_values:
                max_len = max(len(str(val)) for val in sample_values if pd.notna(val))
                if max_len <= 10:
                    return 'VARCHAR(20)'
                elif max_len <= 50:
                    return 'VARCHAR(100)'
                elif max_len <= 200:
                    return 'VARCHAR(500)'
                else:
                    return 'TEXT'
            return 'TEXT'
        else:
            return 'TEXT'

    def analyze_csv_file(self, file_path: str) -> Dict[str, Any]:
        """Analyze a CSV file and extract schema information"""
        try:
            df = pd.read_csv(file_path, index_col=0)

            # Extract table name from filename
            filename = Path(file_path).stem
            table_name = filename.split('_')[0] + '_' + filename.split('_')[1]
            if len(filename.split('_')) > 2:
                table_name += '_' + filename.split('_')[2]

            schema = {
                'table_name': table_name.lower(),
                'file_source': file_path,
                'row_count': len(df),
                'columns': {},
                'indexes': [],
                'constraints': [],
                'sample_data': {}
            }

            # Analyze index
            if df.index.name:
                index_dtype = str(df.index.dtype)
                schema['indexes'].append({
                    'name': 'PRIMARY KEY',
                    'column': df.index.name.lower(),
                    'type': self.pandas_to_sql_type(index_dtype),
                    'unique': True
                })

                # Add index as a column too
                schema['columns'][df.index.name.lower()] = {
                    'sql_type': self.pandas_to_sql_type(index_dtype),
                    'nullable': False,
                    'primary_key': True,
                    'pandas_dtype': index_dtype
                }

            # Analyze each column
            for col in df.columns:
                col_data = df[col]
                dtype = str(col_data.dtype)
                null_count = col_data.isnull().sum()
                unique_count = col_data.nunique()

                # Get sample non-null values
                non_null_values = col_data.dropna().head(5).tolist()

                schema['columns'][col.lower()] = {
                    'sql_type': self.pandas_to_sql_type(dtype, non_null_values),
                    'nullable': null_count > 0,
                    'unique_values': unique_count,
                    'null_percentage': round((null_count / len(df)) * 100, 2),
                    'pandas_dtype': dtype,
                    'sample_values': non_null_values
                }

                schema['sample_data'][col.lower()] = non_null_values

            return schema

        except Exception as e:
            return {'error': str(e), 'file': file_path}

    def analyze_json_file(self, file_path: str) -> Dict[str, Any]:
        """Analyze a JSON file and extract schema information"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)

            filename = Path(file_path).stem
            table_name = filename.split('_')[0] + '_' + filename.split('_')[1]

            schema = {
                'table_name': table_name.lower(),
                'file_source': file_path,
                'data_type': type(data).__name__,
                'columns': {},
                'sample_data': data
            }

            if isinstance(data, dict):
                schema['structure'] = 'key_value_pairs'
                for key, value in data.items():
                    schema['columns'][key.lower()] = {
                        'sql_type': self._infer_sql_type_from_value(value),
                        'sample_value': value,
                        'python_type': type(value).__name__
                    }
            elif isinstance(data, list) and len(data) > 0:
                schema['structure'] = 'array'
                schema['array_length'] = len(data)
                # Analyze first few items to infer structure
                sample_item = data[0] if data else {}
                if isinstance(sample_item, dict):
                    for key, value in sample_item.items():
                        schema['columns'][key.lower()] = {
                            'sql_type': self._infer_sql_type_from_value(value),
                            'sample_value': value,
                            'python_type': type(value).__name__
                        }

            return schema

        except Exception as e:
            return {'error': str(e), 'file': file_path}

    def _infer_sql_type_from_value(self, value) -> str:
        """Infer SQL type from a Python value"""
        if isinstance(value, bool):
            return 'BOOLEAN'
        elif isinstance(value, int):
            return 'INTEGER'
        elif isinstance(value, float):
            return 'DECIMAL(15,4)'
        elif isinstance(value, str):
            if len(value) <= 50:
                return 'VARCHAR(100)'
            elif len(value) <= 200:
                return 'VARCHAR(500)'
            else:
                return 'TEXT'
        elif value is None:
            return 'TEXT'  # Default for unknown
        else:
            return 'TEXT'

    def analyze_all_files(self) -> Dict[str, Any]:
        """Analyze all CSV and JSON files in the data directory"""
        results = {
            'csv_schemas': {},
            'json_schemas': {},
            'summary': {}
        }

        # Process CSV files
        csv_files = list(Path(self.data_dir).glob('*.csv'))
        for csv_file in csv_files:
            schema = self.analyze_csv_file(str(csv_file))
            results['csv_schemas'][csv_file.name] = schema

        # Process JSON files
        json_files = list(Path(self.data_dir).glob('*.json'))
        for json_file in json_files:
            schema = self.analyze_json_file(str(json_file))
            results['json_schemas'][json_file.name] = schema

        # Generate summary
        results['summary'] = {
            'total_csv_files': len(csv_files),
            'total_json_files': len(json_files),
            'unique_table_types': set(),
            'total_columns_analyzed': 0
        }

        # Collect unique table types and count columns
        for schema in results['csv_schemas'].values():
            if 'table_name' in schema:
                results['summary']['unique_table_types'].add(schema['table_name'])
                results['summary']['total_columns_analyzed'] += len(schema.get('columns', {}))

        for schema in results['json_schemas'].values():
            if 'table_name' in schema:
                results['summary']['unique_table_types'].add(schema['table_name'])
                results['summary']['total_columns_analyzed'] += len(schema.get('columns', {}))

        results['summary']['unique_table_types'] = list(results['summary']['unique_table_types'])

        return results

    def generate_sql_ddl(self, schemas: Dict[str, Any]) -> str:
        """Generate SQL DDL statements from schemas"""
        ddl_statements = []
        ddl_statements.append("-- VnStock API Database Schema")
        ddl_statements.append("-- Generated from actual API responses")
        ddl_statements.append("")

        # Group schemas by table name
        table_schemas = {}

        # Process CSV schemas
        for filename, schema in schemas['csv_schemas'].items():
            if 'error' not in schema and 'table_name' in schema:
                table_name = schema['table_name']
                if table_name not in table_schemas:
                    table_schemas[table_name] = []
                table_schemas[table_name].append(schema)

        # Generate DDL for each table
        for table_name, table_versions in table_schemas.items():
            # Use the schema with the most columns as the base
            base_schema = max(table_versions, key=lambda s: len(s.get('columns', {})))

            ddl_statements.append(f"-- Table: {table_name}")
            ddl_statements.append(f"-- Source: {base_schema['file_source']}")
            ddl_statements.append(f"-- Rows: {base_schema['row_count']}")
            ddl_statements.append(f"CREATE TABLE {table_name} (")

            columns = []
            for col_name, col_info in base_schema['columns'].items():
                nullable = "NULL" if col_info['nullable'] else "NOT NULL"
                pk = " PRIMARY KEY" if col_info.get('primary_key', False) else ""
                columns.append(f"    {col_name} {col_info['sql_type']}{pk} {nullable}")

            ddl_statements.append(",\n".join(columns))
            ddl_statements.append(");")
            ddl_statements.append("")

            # Add sample data as comments
            ddl_statements.append(f"-- Sample data for {table_name}:")
            for col_name, sample_values in base_schema.get('sample_data', {}).items():
                if sample_values:
                    ddl_statements.append(f"-- {col_name}: {sample_values[:3]}")
            ddl_statements.append("")
            ddl_statements.append("")

        return "\n".join(ddl_statements)

if __name__ == "__main__":
    data_dir = "/Users/sonph36/dev/demo/NghiaNQ/claude-code-learning/output/raw_response"

    analyzer = SchemaAnalyzer(data_dir)
    results = analyzer.analyze_all_files()

    # Save detailed schema analysis
    with open('../docs/api-schemas-analysis.json', 'w', encoding='utf-8') as f:
        # Make results JSON serializable
        serializable_results = {}
        for key, value in results.items():
            if isinstance(value, dict):
                serializable_results[key] = value
            else:
                serializable_results[key] = str(value)
        json.dump(serializable_results, f, indent=2, ensure_ascii=False, default=str)

    # Generate SQL DDL
    ddl = analyzer.generate_sql_ddl(results)
    with open('../docs/api-schemas.sql', 'w', encoding='utf-8') as f:
        f.write(ddl)

    # Create markdown documentation
    with open('../docs/api-schemas.md', 'w', encoding='utf-8') as f:
        f.write("# VnStock API Database Schemas\n\n")
        f.write("## Summary\n")
        f.write(f"- **CSV Files Analyzed**: {results['summary']['total_csv_files']}\n")
        f.write(f"- **JSON Files Analyzed**: {results['summary']['total_json_files']}\n")
        f.write(f"- **Unique Table Types**: {len(results['summary']['unique_table_types'])}\n")
        f.write(f"- **Total Columns**: {results['summary']['total_columns_analyzed']}\n\n")

        f.write("## Table Types Discovered\n")
        for table_type in sorted(results['summary']['unique_table_types']):
            f.write(f"- `{table_type}`\n")
        f.write("\n")

        f.write("## SQL DDL\n")
        f.write("```sql\n")
        f.write(ddl)
        f.write("```\n")

    print("Schema analysis complete!")
    print(f"Files analyzed: {results['summary']['total_csv_files']} CSV, {results['summary']['total_json_files']} JSON")
    print(f"Unique table types: {len(results['summary']['unique_table_types'])}")
    print(f"Generated: ../docs/api-schemas.md, ../docs/api-schemas.sql, ../docs/api-schemas-analysis.json")