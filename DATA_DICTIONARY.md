# Robot dataset dictionary

The UTF-8 CSV contains one row per `robot_slug` and `metric` within a release. Use a CSV parser to preserve quoted fields. [Micronix methodology](https://micronix.info/en/robots/data/)

| Field | Meaning |
| --- | --- |
| `dataset_version` | Identifier of the dated release. Use it when citing a snapshot. |
| `published_on` | Snapshot publication date in ISO format. |
| `robot_slug` | Stable model identifier used in the Micronix catalog. |
| `robot` | Published name of the model or variant. |
| `manufacturer` | Manufacturer name as recorded in the catalog. |
| `metric` | Identifier of the specification field. |
| `value` | Reported value, or the lower end of a range. This can be numeric or textual, such as a protection classification. |
| `value_max` | Upper end when the source provides a range. |
| `unit` | Unit recorded for the value, such as `kg`, `mm`, `min` or `USD`. |
| `qualifier` | Qualifier attached to the value, if available. |
| `source_type` | Evidence classification. See below. |
| `configuration` | The configuration, hardware version or model used by the source. |
| `scope` | Code for the applicable measurement or offer, if known. |
| `conditions_en` | English explanation of the measurement conditions, if documented. |
| `checked_on` | Date the source was checked in ISO format. |
| `source_url` | Link to the supporting page or document. |

## Source types

- `catalogue` identifies a value carried by a catalog entry with a model-level source.
- `manufacturer` identifies an individually reviewed manufacturer value.
- `independent` and `estimate` distinguish third-party findings and estimates when present in a release.
- `undisclosed` means the cited record gives no verified value for the field.
- `quote` means price information requires an offer from the supplier.

Read `value` with its unit, qualifier, configuration and conditions. An empty field indicates unavailable information. The `value_max` field also stays blank for single values. Use numeric analysis only for compatible units and measurement conditions.
