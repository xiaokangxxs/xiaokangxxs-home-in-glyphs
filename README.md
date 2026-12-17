<p align="right"><strong>简体中文</strong> · <a href="README.en.md">English</a></p>

# 家在字里 · Home in Glyphs

<p align="center"><a href="examples/README.md"><img src="assets/atlas/cover.jpg" width="100%" alt="家在字里 · 十个姓，十种回家的路。岩石、院落与屋瓦构成姓氏的笔画。"></a></p>

**给一个姓、一座家乡。远看认得出姓，近看有一件事可找。**

石路、屋檐和院墙搭出笔画，字里面的空处是真正的院子和水面。走近唐县的「康」，蓝门外有几颗枣滚到了台阶上。右边放大的台阶就取自左边那张图，不另生一张。

[浏览十组作品](examples/README.md) · [快速上手](docs/quick-start.md) · [使用 Skill](SKILL.md) · [完整提示词](references/prompt-playbook.md) · [下载仓库 ZIP](https://github.com/xiaokangxxs/xiaokangxxs-home-in-glyphs/archive/refs/heads/main.zip)

<p align="center"><a href="assets/atlas/01-pair.jpg"><img src="assets/atlas/01-pair.jpg" width="760" alt="康 · 河北唐县：左边是完整的石砌康字，右边是同一张图里蓝门与台阶上的红枣。"></a></p>

<p align="center"><a href="assets/atlas/01-source.jpg">康 · 唐县无字原图</a> · <a href="assets/atlas/01-detail.jpg">蓝门与台阶</a> · <a href="examples/README.md#specimen-01">图录说明与取材来源</a></p>

## 十地新作

| 从哪里看 | 图录 |
| :--- | :--- |
| **看留白。** 泉州的「吕」由两座红砖院构成；徽州的「田」保留四个天井。 | [吕 · 泉州](examples/README.md#specimen-03) · [田 · 徽州](examples/README.md#specimen-04) |
| **看字与字的间隔。** 吉安的「欧阳」是左右两座独立的构筑，不把复姓接成一个新字。 | [欧阳 · 吉安](examples/README.md#specimen-05) |
| **看可以住进去的笔画。** 苏州的水巷有码头，成都的折角能坐下来喝茶，广州的屋架能装一扇彩玻窗。 | [江 · 苏州](examples/README.md#specimen-06) · [李 · 成都](examples/README.md#specimen-09) · [何 · 广州](examples/README.md#specimen-10) |

[完整十组图录：原图、正面、局部、双卡与取材出处](examples/README.md)

## 做一件自己的微缩藏品

在支持生成和查看图片的助手里使用 [SKILL.md](SKILL.md)。支持技能目录的宿主可加载项目目录；不支持时，粘贴技能正文，再给一句话：

```text
我姓康，家乡是河北唐县。做一张能读出「康」的微缩主图，
再从同一张原图放大一处生活细节。请保留无字原图。
```

1. **先认字。** 用正确字形做轮廓参考。先看点、钩、围合和复姓的字缝；缩到 240px 宽、没有标题还认不出，就先修字。
2. **再认地方。** 选一种看得见、有来源的地方材料或物件。别让各地只剩同一排瓦、一块托盘。
3. **最后找细节。** 冻结无字主图，沿同一张图裁切，再单独排字。每件样例都能顺着裁切坐标回到原图。

不需要上传真人照片、门牌或真实住址。作品是 AI 生成的虚构微缩摄影风格图，不是实体模型实拍、某户住宅档案或姓氏考证。[V4 创作图解](docs/making-v4.md) · [制作手册](references/prompt-playbook.md) · [图录与裁切数据](examples/atlas.json)

## 验证与维护

图库里有 10 张无字主图（1086 × 1448）、20 张单卡（1200 × 1600）和 10 张双卡（1344 × 912）。浏览不需要安装。已保存的图卡可离线用 Python、Pillow 和已授权的中文字体重新排版，无需调用生图接口：

```bash
python3 scripts/compose_collection.py --help
python3 scripts/verify_atlas.py
```

校验涵盖 JPEG 解码、尺寸、裁切边界和 SHA-256；字形、人物动作以及取材陈述仍要目检。查看图录末尾的 [历史存档](examples/README.md#archive)，或参阅[提交要求](CONTRIBUTING.md)与[版本记录](CHANGELOG.md)。

## 星标趋势 / Star History

<a href="https://www.star-history.com/?repos=xiaokangxxs%2Fxiaokangxxs-home-in-glyphs&amp;type=date&amp;legend=top-left">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=xiaokangxxs/xiaokangxxs-home-in-glyphs&amp;type=date&amp;legend=top-left&amp;theme=dark">
    <img src="https://api.star-history.com/chart?repos=xiaokangxxs/xiaokangxxs-home-in-glyphs&amp;type=date&amp;legend=top-left" alt="家在字里在 GitHub 的星标趋势图">
  </picture>
</a>

图表读取 GitHub 星标记录，第三方图表可能有缓存。[查看 GitHub 实时星标列表](https://github.com/xiaokangxxs/xiaokangxxs-home-in-glyphs/stargazers)。
