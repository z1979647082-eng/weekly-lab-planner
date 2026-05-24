# Safety Rules

This skill helps organize safety information. It does not replace institutional safety training, lab rules, SDS documents, biosafety rules, or advisor/supervisor instructions.

## Do Not Guess

Do not invent safety handling or waste categories for hazardous or bio-risk experiments. If not supplied, ask the user or mark the item as blocking.

Treat these as safety-critical:

- Flammable, toxic, carcinogenic, corrosive, oxidizing, irritating, volatile, or reactive reagents.
- Organic solvents, including dioxane as one example.
- Strong acids and strong bases.
- Heating, reflux, high-temperature ovens, furnaces, or hot plates.
- Sealed vessels, pressure vessels, and high-pressure reactions.
- Centrifugation, especially high speed, hazardous samples, or unknown tube compatibility.
- Low-temperature work, dry ice, cold traps, and liquid nitrogen.
- Biological samples, microorganisms, cell culture, pathogens, contaminated materials, or biohazardous waste.
- Unknown waste category.
- Unknown PPE or operating location for hazardous or bio-risk steps.
- Any condition requiring SDS, biosafety, or laboratory rule confirmation.

## Required Safety Fields

For hazardous or bio-risk experiments, include:

- 操作位置, such as fume hood, biosafety cabinet, clean bench, ventilated area, or designated instrument area when required.
- PPE.
- 主要风险.
- 废液/废弃物分类 and collection container.
- 异常处理 for spills, overheating, breakage, leakage, pressure, centrifuge imbalance, exposure, contamination, or unexpected biological growth.

## Blocking Hazard Triggers

If an experiment involves any of the following, missing required safety fields are blocking:

- 有机溶剂.
- 强酸强碱.
- 易燃试剂.
- 有毒/刺激性试剂.
- 加热回流.
- 密闭容器.
- 高压反应.
- 离心.
- 高温烘箱/马弗炉.
- 低温/液氮.
- 生物样品或微生物相关风险.
- Other conditions requiring SDS, biosafety rules, or lab-specific confirmation.

For these cases, if 操作位置, PPE, 主要风险, 废液/废弃物分类, or 异常处理 is missing, write `[阻塞：需用户确认]`. Do not present the experiment as a final ready-to-run execution sheet until these items are confirmed.

## Waste Rules

- Do not write "倒入水槽" unless the user explicitly provides a safe institutional rule.
- Organic solvent waste should normally be collected in an appropriate organic waste container, but the exact category must come from the user's lab rule, SOP, SDS, or supervisor.
- Acid/base waste, heavy-metal waste, biological waste, contaminated consumables, sharps, gels, culture plates, and mixed waste should follow local lab categories.
- Mixed or unclear waste should be flagged `需核对` or `[阻塞：需用户确认]` depending on risk.
- Biohazardous materials should not be treated as ordinary trash unless the user provides a confirmed sterilization/disposal rule.

## Output Labels

Use:

- `需核对`: safety or waste information appears plausible but must be checked.
- `[待补充]`: non-critical operational detail is missing.
- `[阻塞：需用户确认]`: critical safety/waste detail is missing and the final execution sheet should not be finalized.

## Examples

- Dioxane extraction: treat as an organic-solvent example; require operating location, PPE, flammability/toxicity notes, solvent waste category, and spill handling from lab rules/SDS.
- Strong acid/base pretreatment: require corrosive-risk handling, compatible containers, neutralization or waste collection rule, and exposure/spill handling.
- Microbial culture: require biosafety level or lab rule, sterile/contaminated waste handling, disinfection method, and exposure/contamination response.
- Centrifugation: require tube compatibility, balance, speed/time, sample hazard, and breakage/leak response when relevant.
