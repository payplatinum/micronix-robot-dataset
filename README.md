# Micronix Robot Dataset

Dated CSV exports from the Micronix robot catalog. Each row represents one model and specification field. Rows carry a source type, a configuration where available, a review date, and a source link.

| Release | Models | Rows | Download |
| --- | ---: | ---: | --- |
| 2026-12-08 | 42 | 181 | [Full catalog snapshot](robots-2026-12-08.csv) |
| 2026-12-03 | 10 | 32 | [Initial humanoid snapshot](robots-2026-12-03.csv) |

## Read the data

- Use `robot_slug` and `metric` together to identify a row within a release.
- Read `value`, `value_max`, `unit`, and `qualifier` together. Empty values mark fields without a published number or value in the referenced record.
- Check `source_type`, `scope`, and `conditions_en` before comparing values across models. A sustained payload and a short-term peak describe different operating conditions.
- Use `configuration`, `checked_on`, and `source_url` to trace the value back to the reviewed model or document.

```sh
python3 validate.py robots-2026-12-08.csv
```

Cite **Micronix Robot Dataset**, the release date, and the date accessed. Each file reproduces the corresponding published Micronix snapshot. The catalog and the API show the current records, while these filenames identify fixed releases.

[Methodology and releases](https://micronix.info/en/robots/data/) · [Robot catalog](https://micronix.info/en/robots/) · [API](https://micronix.info/en/developers/)
