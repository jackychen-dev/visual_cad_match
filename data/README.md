### Data folder

This folder contains:

- `subassemblies/`: CAD reference images for each subassembly (ISO-view JPEGs)
- `metadata.xlsx`: Excel database of component metadata

## Subassembly images

Place reference images in:

`data/subassemblies/<subassembly_id>.jpg`

Example:

- `data/subassemblies/station_1.jpg`
- `data/subassemblies/station_2.jpg`

## Excel required columns

The backend expects `metadata.xlsx` to contain these columns:

- `subassembly_id`
- `component_id`
- `component_name`
- `qty`

Optional columns:

- `description`
- `category`

## Example rows

| subassembly_id | component_id | component_name | qty | description | category |
|---|---|---|---:|---|---|
| station_1 | PN-001 | Bracket | 2 | Mounting bracket | Hardware |
| station_1 | PN-002 | Sensor | 1 | Pressure sensor | Sensors |

## Notes

- If `metadata.xlsx` is missing or invalid, the backend will return empty metadata and log a clear warning.


