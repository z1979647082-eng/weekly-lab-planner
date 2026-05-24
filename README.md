# weekly-lab-planner

`weekly-lab-planner` is a Codex skill for turning research experiment plans into printable weekly lab booklets. It helps organize rough notes, SOPs, literature excerpts, tables, screenshots, or mixed planning materials into an editable Markdown booklet and an A4 Word `.docx` file.

The goal is practical bench use: a weekly overview, daily execution sheets, reagent/sample amounts, instruments and consumables, safety/waste checks, timelines, and handwritten record areas.

## Suitable Scenarios

This skill is designed for experimental research workflows, including but not limited to:

- Chemistry experiments.
- Materials synthesis or characterization.
- Biology or microbiology workflows.
- Environmental sample treatment or analysis.
- Food analysis.
- Agriculture and forestry experiments.
- Biomass and bio-based materials research.
- Multi-day sample preparation, extraction, purification, reaction, culture, measurement, or characterization workflows.

Example topics may include cellulose pretreatment, esterification reactions, dioxane lignin extraction, LCC material preparation, microbial culture, environmental sample digestion, food component analysis, or materials synthesis. These are examples, not default project assumptions.

## Outputs

The skill can produce:

- An editable Markdown experiment booklet.
- A printable Word `.docx` booklet generated from Markdown.

Default booklet sections include:

- Cover.
- Weekly overview.
- Reagent, sample, and consumable summary.
- Daily experiment execution sheets.
- Sample numbering table.
- Unconfirmed parameters.
- Advisor/supervisor confirmation items.
- Version change log.

Each daily sheet includes:

`日期 / 今日目标 / 实验前检查 / 试剂与用量 / 仪器与耗材 / 分步流程 / 时间轴 / 安全与废液 / 实验记录 / 异常情况 / 当日总结 / 明日准备`

The skill also supports multiple experiments on the same day. Each experiment gets its own goals, amounts, procedure, safety/waste section, and record area, while the day shares one timeline, abnormal-events area, summary, and tomorrow-preparation section.

## What This Skill Cannot Do

This skill does not replace:

- A supervisor, PI, advisor, or lab manager.
- Official SOPs.
- SDS documents.
- Institutional safety training.
- Local waste-disposal rules.
- Biosafety rules.

It must not invent critical experiment parameters. Sample amount, reagent mass/volume, concentration, temperature, time, pressure, sealed-vessel conditions, instrument settings, safety handling, and waste categories must come from user-provided plans, SOPs, lab notes, literature, or explicitly authorized literature lookup.

If critical information is missing, the skill should mark it as `[阻塞：需用户确认]` and ask before producing a final ready-to-run execution sheet.

## Safety and Responsibility

Generated experiment plans must be checked by the user, advisor, supervisor, or responsible lab manager before use.

Hazardous reagents, organic solvents, strong acids/bases, flammable/toxic/irritating materials, heating, reflux, sealed vessels, pressure, centrifugation, high-temperature equipment, low-temperature/liquid nitrogen work, biological samples, microorganisms, and waste handling must follow local rules and SDS guidance.

This skill only organizes, formats, calculates from supplied values, and checks for missing information. It does not grant final safety authorization.

## Installation

Place the skill folder in your Codex skills directory:

```text
~/.codex/skills/weekly-lab-planner
```

On Windows, the equivalent is typically:

```text
%USERPROFILE%\.codex\skills\weekly-lab-planner
```

The skill folder should contain `SKILL.md`, `references/`, `assets/`, `scripts/`, and optional repository files such as `README.md`, `LICENSE`, `.gitignore`, and `examples/`.

## Basic Usage

Ask Codex for tasks such as:

```text
Use weekly-lab-planner to turn these notes into next week's printable experiment booklet.
```

```text
把这个 SOP 和表格整理成周计划和每日实验执行单，输出 Markdown 和 Word。
```

```text
帮我排下周实验：周一做样品预处理，周二做萃取，周三做表征。缺参数先问我。
```

Recommended workflow:

1. Provide the week/date range.
2. Provide rough notes, SOPs, tables, or literature excerpts.
3. Let the skill extract experiments and missing information.
4. Confirm any blocking parameters.
5. Generate an editable Markdown booklet.
6. Export the Markdown booklet to Word `.docx`.

## Word Export

The Word export script converts a Markdown booklet into an A4 `.docx`.

```powershell
python path\to\weekly-lab-planner\scripts\build_lab_booklet_docx.py input.md output.docx
```

The script supports a small, predictable Markdown subset:

- Headings.
- Paragraphs.
- Ordered and unordered lists.
- Checkboxes.
- Pipe tables.
- Page breaks using `\pagebreak`.

It also checks for unresolved double-brace template placeholders and replaces them with `[待补充]` during export, while printing a warning.

The script requires `python-docx`:

```powershell
pip install python-docx
```

## File Structure

```text
weekly-lab-planner/
  SKILL.md
  README.md
  LICENSE
  .gitignore
  examples/
    example-simple-week.md
    example-output-booklet.md
  references/
    lab-booklet-schema.md
    safety-rules.md
    calculation-rules.md
    project-context-template.md
    user-research-context.example.md
  assets/
    booklet-template.md
  scripts/
    build_lab_booklet_docx.py
```

## Project Context

The skill is generic by default. Users can personalize it by filling in:

```text
references/project-context-template.md
```

The example file below shows one possible filled context:

```text
references/user-research-context.example.md
```

That example is not a default rule and should not be treated as the research direction of every user.

## Examples

See:

- `examples/example-simple-week.md`: input notes for a simple generic experiment week.
- `examples/example-output-booklet.md`: an example generated Markdown booklet.
