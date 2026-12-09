# BF1 可部署机枪（Deployable Vickers HMG）

把《战地1》支援兵的 **迫击炮（高爆）** 改成一挺可以放下来的 **维克斯重机枪**：拿出装备 → 放下 → 按 E 上枪开火。

- 只改 **一个字段**，不新建资产，不加新解锁项
- 用 Bundle Manager 补全资源包后 **所有地图都能用**
- 在离线版 + BF1BOT 机器人环境下长期实测可玩

> **English summary**
> In Frosty Editor, change the `Vehicle` field of the HE mortar gadget's `VehicleProjectileEntityData`
> (`Gameplay/Gadgets/Support/Mortar/Mortar_HE`) to `GBR_VickersHMG_Wheeled`, then run
> **Tools → Bundle Manager → Complete Bundles** so the Vickers tree is added to `weaponsbundlecommon`.
> One field, no new assets, works on every map. Offline / single-player use only.

---

## 目录

- [原理](#原理)
- [需要的东西](#需要的东西)
- [安装步骤](#安装步骤)
- [用脚本改字段（可选）](#用脚本改字段可选)
- [Bundle Manager 在 BF1 上要改的地方](#bundle-manager-在-bf1-上要改的地方)
- [常见问题](#常见问题)
- [已知限制](#已知限制)
- [致谢与许可](#致谢与许可)

---

## 原理

BF1 的迫击炮本质上是一个 **会"发射"出一辆载具的武器**：
`Mortar_HE` 里有一个 `VehicleProjectileEntityData`，它的 `Vehicle` 字段决定放下去的是什么载具（原本是迫击炮本身）。

把这个字段指向固定机枪的载具蓝图 `GBR_VickersHMG_Wheeled`，放下去的就变成机枪；预览外形、放置判定、按 E 进入都沿用迫击炮原有的逻辑。

难点只在于 **资源加载**：机枪蓝图原本只在它自己的蓝图包 `vehicle_stationary_mg` 里，只有某些地图会加载。
Bundle Manager 的 **Complete Bundles** 会把机枪整套资源（连同网络注册表、MVDB 条目）加进武器通用包
`win32/gameplay/weapons/bundling/weaponsbundlecommon`，这个包每张图都会加载，所以哪张图都能放。

## 需要的东西

| 东西 | 说明 |
|---|---|
| 《战地1》PC 版 | 需要能用 `-dataPath "ModData/Editor"` 加载 Frosty 生成的 ModData |
| Frosty Editor 1.0.6.3 | BF1 配置 |
| Bundle Manager 插件 | Mophead 为 SWBF2 写的插件，要按 [下文](#bundle-manager-在-bf1-上要改的地方) 改过才能在 BF1 上正常运行 |
| （可选）FrostyMcpPlugin + Python 3 + `pip install mcp` | 只有想用脚本改字段时才需要 |

## 安装步骤

1. **打开资产**
   在 Frosty 的 Data Explorer 里找到 `Gameplay/Gadgets/Support/Mortar/Mortar_HE` 并打开。

2. **找到载具弹体对象**
   在对象列表里找到 `VehicleProjectileEntityData`（实例 GUID `75ac3b23-4d9c-88d1-baa4-52f32abfdd4d`）。

3. **改 `Vehicle` 字段**，指向：

   | 项 | 值 |
   |---|---|
   | 资产 | `Gameplay/Vehicles/GBR_VickersHMG/GBR_VickersHMG_Wheeled` |
   | file GUID | `d7f7f905-ac0d-4c0b-a428-a2e047cc95e4` |
   | class GUID | `690abb5c-7b7e-4609-b37a-2db46c2f6287` |

   在 Frosty 里可以先在 Data Explorer 选中机枪蓝图，再到 `Vehicle` 字段上用"从选中资产赋值"。

4. **补全资源包**
   菜单 **Tools → Bundle Manager → Complete Bundles**，等它跑完。
   ⚠️ **绝对不要点 Clear Bundles。**

5. **保存并生成 ModData**
   Ctrl+S 保存项目，点工具栏的 **Launch**，等日志出现 `Done`（会重新生成 `ModData\Editor`）。

6. **启动游戏**
   用 `-dataPath "ModData/Editor"` 启动，例如在游戏目录放一个 bat：
   ```bat
   @echo off
   cd /d "%~dp0"
   start "" "%~dp0BF1OFFLINE.exe" -dataPath "ModData/Editor"
   ```
   （可执行文件名按你自己的版本改。）

7. **进游戏测试**
   支援兵带上「迫击炮（高爆）」，拿出来、对准地面放下，出现的就是维克斯机枪，按 E 上去开火。

## 用脚本改字段（可选）

`apply_mg.py` 通过 FrostyMcpPlugin 桥完成第 3 步，并把改前、改后的值读回来核对：

```powershell
$env:FROSTY_MCP_SERVER = "<FrostyMcpPlugin 目录>\MCP_Server\mcp_frosty.py"
python apply_mg.py
```

跑完后仍需在 Frosty 里做第 4～5 步（Complete Bundles、保存、Launch）。

## Bundle Manager 在 BF1 上要改的地方

原插件是给 SWBF2 写的，在 BF1 上直接跑会报错或漏东西。能用的版本改了三处：

1. **包名统一转小写再比较**：BF1 的资源包名大小写和 SWBF2 不一致，不转换会找不到包。
2. **继承日志遇到重复键不抛异常**：BF1 里同名条目会重复出现，原代码直接崩。
3. **MVDB 材质字段**：BF1 的 MVDB 材质条目用 `Material` / `MaterialVariation`，不是 SWBF2 的 `TextureParameters`。

原插件没有附带许可证文件，所以本仓库 **不分发** 改过的 DLL 或源码，只写出改动点，请自行在原源码上修改编译。

## 常见问题

**Q：放下去还是迫击炮？**
A：游戏没吃到修改。确认 Frosty 点过 Launch，`ModData\Editor\patch\layout.toc` 的修改时间是最新的，并且游戏是带 `-dataPath "ModData/Editor"` 启动的。

**Q：某些地图放下去就闪退？**
A：多半没跑 Complete Bundles，机枪资源只在部分地图加载。跑一次再保存、Launch。

**Q：之前手动加过的资源包改动不见了？**
A：Complete Bundles 每次运行都会先清掉它以前做的包修改，再按当前改过的资产重做；手动加进包或网络注册表的内容会被覆盖，需要重新加。

**Q：机器人也会放机枪吗？**
A：会拿就会放。用 BF1BOT 的话建议在它的设置里禁止机器人使用 `U_Mortar_HE`。

## 已知限制

- 游戏里只有两种迫击炮装备：空爆（`U_Mortar`）和高爆（`U_Mortar_HE`）。本做法 **占用高爆迫击炮**，空爆迫击炮保持原样。
- **不能新增解锁项**：部署界面的名称和图标来自离线后端的物品目录，新 ID 不会显示，甚至会让菜单崩溃，只能借用已有装备。
- 换成 **FK96 野战炮** 只改字段和跑 Complete Bundles 还不够，要再手动补 6 个动画资源，做法见 [BF1-Deployable-FK96](https://github.com/luochenggongcn/BF1-Deployable-FK96)。
- 换成 **BL 9.2 攻城炮** 要补 1 个动画资源，而且只能在本来就有 BL9 的地图上用，做法见 [BF1-Deployable-BL9](https://github.com/luochenggongcn/BF1-Deployable-BL9)。

## 致谢与许可

- B站 UP 主 [**bili_19547018715**](https://www.bilibili.com/video/BV1GQ1yzLEXg)
- [Frosty Toolsuite](https://github.com/CadeEvs/FrostyToolsuite)
- Mophead 的 Bundle Manager 插件
- FrostyMcpPlugin

本仓库中的说明文档和 `apply_mg.py` 以 MIT 许可发布（见 `LICENSE`）。游戏资源版权归 EA / DICE 所有。

**仅限离线单机使用，请勿用于任何联网对战。**
