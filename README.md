# Micronix Robot Dataset

[![Validate robot dataset](https://github.com/payplatinum/micronix-robot-dataset/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/payplatinum/micronix-robot-dataset/actions/workflows/validate.yml)

Dated CSV exports from the Micronix robot catalog. Each row represents one model and specification field. Rows carry a source type, a configuration where available, a review date, and a source link.

| Release | Models | Rows | Download |
| --- | ---: | ---: | --- |
| 2026-12-08 | 42 | 181 | [Full catalog snapshot](robots-2026-12-08.csv) |
| 2026-12-03 | 10 | 32 | [Initial humanoid snapshot](robots-2026-12-03.csv) |

[Download the dated release](https://github.com/payplatinum/micronix-robot-dataset/releases/tag/2026-12-08) · [Field dictionary](DATA_DICTIONARY.md) · [Change log](CHANGELOG.md) · [SHA-256 checksum](SHA256SUMS)

## Read the data

- Use `robot_slug` and `metric` together to identify a row within a release.
- Read `value`, `value_max`, `unit`, and `qualifier` together. Empty values mark fields without a published number or value in the referenced record.
- Check `source_type`, `scope`, and `conditions_en` before comparing values across models. A sustained payload and a short-term peak describe different operating conditions.
- Use `configuration`, `checked_on`, and `source_url` to trace the value back to the reviewed model or document.

```sh
python3 validate.py robots-2026-12-08.csv
```

Cite **Micronix Robot Dataset**, the release date, and the date accessed. GitHub provides APA and BibTeX from [CITATION.cff](CITATION.cff). Each file reproduces the corresponding published Micronix snapshot. The catalog and the API show the current records, while these filenames identify fixed releases.

[Methodology and releases](https://micronix.info/en/robots/data/) · [Robot catalog](https://micronix.info/en/robots/) · [API](https://micronix.info/en/developers/)

[Report a specification correction](https://github.com/payplatinum/micronix-robot-dataset/issues/new?template=specification-correction.yml) · [License and reuse](LICENSE.md)
