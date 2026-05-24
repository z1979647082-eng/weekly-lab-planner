# Calculation Rules

Use this file when calculating reagent amounts, solvent volumes, concentrations, ratios, or totals.

## Allowed Calculations

Calculate amounts only from explicit user-provided values, formulas, or ratios, such as:

- Solid-liquid ratio.
- Molar concentration.
- Mass concentration.
- Mass fraction.
- Volume fraction.
- Mass-volume percentage.
- Purity.
- Density.
- Solid content.
- Number of samples or parallel groups.
- Explicit scaling factor.

## Show The Calculation

Always show the calculation process in the booklet when a value is calculated.

Example format:

```text
计算：样品 2.00 g，固液比 1:20 (g:mL)，溶剂体积 = 2.00 × 20 = 40.0 mL。结果：40.0 mL（需核对）
```

## When Not To Calculate Final Amounts

Do not give a final calculated amount when required assumptions are unclear, including:

- Whether a percentage is w/w, v/v, or w/v.
- Density for converting between mass and volume.
- Purity for converting reagent mass to active amount.
- Solid content or moisture content.
- Hydrate form or molecular weight basis.
- Final volume versus added volume.
- Stock concentration or dilution target.
- Whether ratios apply to dry mass, wet mass, or total slurry mass.

In these cases, write the missing condition and ask the user.

## Labels

Use:

- `需核对`: calculated values for dangerous reagents, key reaction conditions, or important scaling.
- `待补充`: missing non-critical calculation detail.
- `阻塞`: missing condition prevents safe or valid calculation.

## Dangerous Or Critical Conditions

For hazardous reagents, sealed vessels, heating, pressure, strong acids/bases, or reaction-defining quantities:

- Show the calculation.
- Mark the result `需核对`.
- Do not treat the calculated value as final until the user confirms it.

## Totals Across The Week

Only calculate weekly totals when every daily value has a clear source or calculation.

If some daily values are missing, do not produce a misleading total. Write:

```text
周总量：无法可靠计算，原因：周三样品量缺失。
```
