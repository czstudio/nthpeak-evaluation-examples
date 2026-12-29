# Game repository asset inventories

Continue https://www.nthpeak.tech/blog/game-asset-rights-matrix. Run python3 manifest.py then python3 verify.py in this directory with CPython 3.10+ and assertions. These overwrite packages.csv and coverage.csv. [References](reading.md).

This checks a hypothetical evidence register for delivery to an external evaluation contractor. No real game assets, customers or contracts were tested. The register lists build, logic, scene, texture and source_map. Unlisted means no matching record for that use in our toy register. It does not mean prohibited or unlicensed. A listed item is not a legal conclusion either. This is an inventory exercise, not legal advice.

We enumerate all 64 switch settings, not 64 unique asset sets. Build includes logic and scene. Scene references texture. Texture and font reference each other, so a visited set matters. Six switches govern audio via scene, alternate_font via logic, theme_image via texture, source_map via logic, unused_demo shipped directly with build, and a shortcut from logic to font. Edges represent inclusion or dependencies. A shallow scan follows at most two edges. Full traversal finds the missing font in every setting. Adding a matching font record leaves four settings with no missing records. The shortcut makes a deep dependency visible without changing the full asset set. The accompanying table shows the distributions of missing counts at the three checks. Treat all settings as a finite stress test, not a prevalence estimate.

中文。每行代表一种导出开关组合。未匹配仅表示假设的证据登记表缺少相应用途的记录，不能推断授权是否合法。请核对实际交付包与合同。
