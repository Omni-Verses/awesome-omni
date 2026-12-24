# Contributing

Additions and corrections are welcome. The easiest way is to open an issue with the paper link. For a pull request, edit a CSV file and rebuild the pages.

## What belongs here

A model or system belongs in `data/models.csv` if it handles **at least three modalities** of [`data/modalities.csv`](data/modalities.csv), counted over inputs and outputs, with text as one of them if it is used. Models that differ only in size or version share one row. Benchmarks and datasets should test or pair more than one modality, or cover a modality that is rarely covered.

## Add a model

1. Add one line to `data/models.csv`, in date order with the newest first.

   | Column | Content |
   |:--|:--|
   | `name`, `title` | Short name and full title of the paper |
   | `date` | Month of the first public version, `YYYY-MM` |
   | `paper`, `code`, `project` | Links. `code` only for an official repository; leave empty if there is none |
   | `venue` | For example `ICLR 2026`; empty for a preprint |
   | `section`, `group` | `common`: `understand`, `speak`, `generate` · `extended`: `alignment`, `connector`, `joint`, `other` · `domain`: `medicine`, `earth`, `embodied`, `science`, `sensing` · `agentic`: `coordination`, `tools`, `code`, `trained` |
   | `inputs`, `outputs` | Modality ids separated by `;`, only those with **reported results**. Use `other:some_name` if the map has no entry |
   | `inputs_shown_only`, `outputs_shown_only` | Modalities that are demonstrated or stated without a measurement |
   | `integration` | Main way of integration: `tools`, `alignment`, `connector`, `joint`, `other`, `undisclosed` |
   | `real_time` | `yes` if the paper describes responses in real time |

2. Run the script, which needs only Python 3. It checks the data and rebuilds the tables.

   ```bash
   python3 scripts/build.py
   ```

3. Commit the CSV file together with the rebuilt pages. In the pull request, name the table or figure of the paper that supports each modality.

Text between `<!-- BEGIN ... -->` and `<!-- END ... -->` in the README is generated, so please do not edit it by hand. Everything else can be edited directly.

## Add a benchmark, dataset or survey

Add a line to `data/benchmarks.csv`, `data/datasets.csv` or `data/surveys.csv` and run the same script.

## License of contributions

By contributing, you agree that code is released under the [MIT License](LICENSE) and entries under [CC BY 4.0](LICENSE-DATA).
