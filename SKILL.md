---
name: weekly-lab-planner
description: Create editable Markdown and printable Word weekly lab experiment booklets for research experiments. Use when the user asks to plan weekly experiments, generate printable lab booklets, convert SOPs, literature notes, tables, screenshots, or rough notes into daily experiment execution sheets, organize reagent/sample amounts, calculate supplied ratios, list instruments and consumables, handle safety/waste checks, build timelines and lab record pages, or split multi-day workflows into weekly plans and daily bench-ready sheets. Suitable for chemistry, materials, biology, environmental, food, agriculture, forestry, biomass, and related experimental research. The skill can structure supplied plans but must not invent critical experimental conditions.
---

# Weekly Lab Planner

Create a weekly lab booklet from experiment plans, SOPs, literature notes, tables, screenshots, or rough pasted text. Produce an editable Markdown booklet first, then use `scripts/build_lab_booklet_docx.py` when the user wants a printable Word `.docx`.

This is a general experiment planning tool. If the user provides personal research context or project context, use it to organize the booklet. Do not treat examples in this skill as every user's default research direction.

## Trigger Rules

Use this skill when the user asks to:

- Plan next week's experiments.
- Generate a printable experiment booklet.
- Convert SOPs, literature notes, tables, screenshots, or rough notes into daily experiment execution sheets.
- Organize reagent/sample amounts, instruments, consumables, safety/waste handling, time axis, and lab records.
- Split a multi-day experimental workflow into a weekly plan and daily execution sheets.
- Create printable plans for chemistry, materials, biology, environmental, food, agriculture, forestry, biomass, or related lab work.
- Create a bench-ready workflow that can be printed and followed during experiments.

Example scenarios include, but are not limited to: cellulose pretreatment, esterification reactions, dioxane lignin extraction, LCC material preparation, microbial culture workflows, environmental sample treatment, food analysis, materials synthesis, extraction/purification, and characterization planning.

Do not use this skill for ordinary calendar planning that does not include lab procedures, reagent/sample amounts, safety/waste handling, or experiment records.

## Context Rules

- Default to a general lab-planning workflow.
- If the user provides project background, use it for grouping, terminology, repeated instruments, common hazards, and preferred output format.
- If no project background is provided, ask only for the minimum context needed to organize the week.
- Use `references/project-context-template.md` when a user wants to set up their own reusable context.
- Use `references/user-research-context.example.md` only as an example of a filled project context. It is not a required rule for all users.
- Never infer exact experiment parameters from background context alone.

## Core Rules

- Organize, rewrite, structure, and check supplied experiment plans.
- Do not fabricate critical experiment conditions.
- Treat these as critical: sample amount, reagent mass or volume, concentration, temperature, time, pressure, sealed-vessel condition, instrument setting, safety handling, and waste category.
- Critical conditions must come from user-provided plans, SOPs, lab notes, literature, or user-authorized literature lookup.
- If any critical condition is missing, ask the user before generating the final daily execution sheet.
- Mark non-critical missing information as `[待补充]`.
- Mark missing or ambiguous critical information as `[阻塞：需用户确认]`.
- Mark literature-derived or unconfirmed suggested conditions as `[待导师确认]`.
- Do not leave template placeholders such as double-brace placeholders in a formal booklet.
- Do not search literature by default.
- Search or use external literature only when the user explicitly says things like "帮我查", "补参考条件", "根据文献整理", or provides a specific paper/link/PDF.
- Label literature-derived conditions with source attribution and `[待导师确认]`.
- For calculations, follow `references/calculation-rules.md`.
- For safety and waste decisions, follow `references/safety-rules.md`.
- Use `assets/booklet-template.md` as the structural template, not as final text to copy unchanged.

## Input Handling

Accept mixed inputs:

- Rough notes copied from chat or notebooks.
- Tables from Word, Excel, Notion, or messages.
- SOP text.
- Literature excerpts or provided PDF/Word contents.
- Images or screenshots if available in the conversation.
- Constraints such as available days, instrument booking, advisor priorities, sample readiness, or biological/material handling requirements.

First extract information into structured experiment entries before drafting the booklet.

For each experiment, identify:

- Experiment name.
- Project/research topic.
- Goal.
- Planned date or preferred date.
- Sample/reagent/organism/material identity.
- Sample amount or batch size.
- Reagents, concentrations, and quantities.
- Procedure conditions.
- Instruments and consumables.
- Safety hazards, biosafety concerns, and waste category.
- Waiting steps and cross-day dependencies.
- Expected output, characterization, observation, or measurement.
- Records to collect.
- Missing or uncertain items.

## Missing Information Workflow

Before finalizing the booklet:

1. List missing or ambiguous items.
2. Separate blocking critical items from non-critical blanks.
3. Ask the user for blocking critical items.
4. Use `[待补充]` only for non-critical blanks.
5. Use `[阻塞：需用户确认]` for any missing critical value that affects safety or result validity.
6. If the user asks for reference values from literature, label them `文献参考` and `[待导师确认]`.

Do not quietly fill critical blanks with common values.

## Safety Blocking Rules

Use `references/safety-rules.md`.

If an experiment involves organic solvents, strong acids/bases, flammable reagents, toxic or irritating reagents, heating/reflux, sealed vessels, high pressure, centrifugation, high-temperature ovens or furnaces, low-temperature/liquid nitrogen work, biological samples, microbial risks, or any condition requiring SDS/lab-rule confirmation, require the safety fields defined in `safety-rules.md`.

If any required safety field is missing, mark it `[阻塞：需用户确认]` and do not generate the final ready-to-run execution version for that experiment. A draft may be produced only if clearly labeled as a draft with blocking items.

## Calculation Rules

Use `references/calculation-rules.md`.

Only calculate from explicit user-provided solid-liquid ratio, concentration, density, purity, solid content, formula, or recipe. Always show the calculation process. If w/w, v/v, w/v, density, purity, or solid content is unclear, do not provide a final amount. For dangerous reagents or key reaction conditions, mark calculated results `需核对`.

## One Day With Multiple Experiments

Support multiple experiments on the same day.

When a day has multiple experiments:

- Keep one daily sheet for the date.
- Give each experiment its own subsection.
- For each experiment, separately list: 今日目标, 试剂与用量, 仪器与耗材, 分步流程, 安全与废液, 实验记录.
- Share one day-level 时间轴, 异常情况, 当日总结, and 明日准备.
- In the shared timeline, label which experiment each time block belongs to.
- In safety and waste sections, do not merge hazards across experiments in a way that hides experiment-specific risk.

## Booklet Workflow

1. Confirm the week/date range if missing.
2. Parse the provided materials.
3. Extract experiments and classify them by project or research topic.
4. Check critical parameters, calculations, safety, and waste handling.
5. Ask for missing blocking information.
6. Draft the editable Markdown booklet using the structure in `assets/booklet-template.md` and `references/lab-booklet-schema.md`.
7. Save the Markdown output in the user's requested location. If unspecified, save it in the current workspace with a clear name such as `weekly-lab-booklet-YYYY-MM-DD.md`.
8. Run `scripts/build_lab_booklet_docx.py` to create the Word file when requested, usually next to the Markdown file with the same base name.
9. Review the generated content against the final checklist.
10. Report remaining `[待补充]`, `[阻塞：需用户确认]`, `[待导师确认]`, and `需核对` items.

## Default Booklet Sections

Use the structure in `references/lab-booklet-schema.md`:

- 封面
- 周总览
- 试剂与耗材总清单
- 每日实验执行单
- 样品编号表
- 未确认参数
- 待导师确认事项
- 版本修改记录

Each daily sheet must include:

`日期 / 今日目标 / 实验前检查 / 试剂与用量 / 仪器与耗材 / 分步流程 / 时间轴 / 安全与废液 / 实验记录 / 异常情况 / 当日总结 / 明日准备`

For days with multiple experiments, repeat the experiment-specific sections per experiment and keep the shared day-level sections once.

## Word Export

Use:

```powershell
python path\to\weekly-lab-planner\scripts\build_lab_booklet_docx.py INPUT.md OUTPUT.docx
```

In a local Codex installation, replace `path\to\weekly-lab-planner` with the actual skill folder path, for example a folder under `~/.codex/skills/weekly-lab-planner`.

In the Codex desktop environment, a bundled Python runtime may work best when it includes `python-docx`:

```powershell
python path\to\weekly-lab-planner\scripts\build_lab_booklet_docx.py INPUT.md OUTPUT.docx
```

The script expects a Markdown booklet and creates an A4 Word document with headings, tables, checkboxes, page breaks before daily sheets, and blank record areas suitable for printing.

The script checks for unresolved double-brace placeholders. By default it replaces them with `[待补充]` during export and prints a warning. The Markdown source should still be cleaned before final delivery.

If `python-docx` is unavailable, install it only if the environment allows package installation, or tell the user that Word export cannot run in the current environment.

## Final Checklist

Before delivering outputs, verify:

- No template placeholders remain in the formal booklet.
- No critical experiment condition was invented.
- Blocking missing items were asked about or marked `[阻塞：需用户确认]`.
- The final execution version is not presented as ready-to-run if blocking safety or critical parameter items remain.
- Non-critical blanks are marked `[待补充]`.
- Literature-derived or unconfirmed suggested conditions are marked `[待导师确认]`.
- Calculated amounts show the calculation process.
- Dangerous or key reaction calculations are marked `需核对`.
- Hazardous or bio-risk experiments include operation location, PPE, main risk, waste category, and abnormal handling.
- If a day has multiple experiments, experiment-specific sections are separated and day-level timeline/summary sections are shared.
- Every day has a goal, procedure, record area, abnormal-events area, summary, and tomorrow-preparation area.
- Markdown and Word outputs contain the same experiment content.
