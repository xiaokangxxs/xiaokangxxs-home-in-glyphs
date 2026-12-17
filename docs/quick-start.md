# 家在字里 · 快速开始

[中文](#中文) · [English](#english)

## 中文

### 手机上看图

到[十组样例](../examples/README.md)，点任意一组的「对照」打开大图。要保存干净的作品，选「原图」；想看局部，选「局部」。原图没有标题和编号，局部取自同一张原图。

### 做自己的图

打开 [SKILL.md](../SKILL.md)。助手支持导入技能就用该文件；不支持导入时，也可以把正文粘贴给支持生图和看图的助手，然后发送：「我姓康，家乡是河北唐县。做一张无字主图，并从这张图裁一个细节。」换成你的姓和家乡即可，不用提供姓名、门牌或私人照片。成像要求以原版[提示词手册](../references/prompt-playbook.md)为准。

### 用原图重新排版

排版脚本**不生成图片**，也不需要生图 API。准备 Python 3、Pillow 和本地可合法使用的中文宋体、黑体。以下命令在仓库根目录执行，以唐县图为例；替换字体路径。只在实际字体文件的简中 face 索引为 2 时使用这两个 `--*-index 2` 参数；单独的字体文件通常用默认的 0。

```bash
python3 -m pip install Pillow
python3 scripts/compose_collection.py assets/atlas/01-source.jpg ./rendered-v4 \
  --number 1 --title '康 · 河北唐县' \
  --caption '蓝门外，枣从小篮滚到了台阶上。' \
  --crop 0.455 0.268 0.230 0.199 \
  --serif /path/to/NotoSerifCJK-Regular.ttc --serif-index 2 \
  --sans /path/to/NotoSansCJK-Regular.ttc --sans-index 2
python3 scripts/verify_atlas.py
```

- 结果在 `rendered-v4/`：`01-overview.jpg` 和 `01-detail.jpg` 为 1200×1600；`01-pair.jpg` 为 1344×912。重用同一个输出目录和同一个编号会覆盖这三张排版图，不会更改源图。
- `--crop` 是相对原图的 `左、上、宽、高`（0–1）；其它九组可查 [atlas.json](../examples/atlas.json)。要还原发布时的**原件字节**，直接用仓库内成品，不依赖另一个系统重新导出。
- 校验命令检查**仓库内**的 40 张图，不检查新输出，也不替代人工核对字形、动作和地方资料。

**授权说明：**本仓库没有附带统一许可证，也不分发字体。公开可查看不等于允许商用、二次分发或改编。发布自己制作的图，仍要核对参考素材、字体和生成工具各自的条款。作品是 AI 微缩摄影风格创作，不是实景、地图或实体模型照片。

## English

- **Browse:** [Ten examples](../examples/README.md) link to each original plate, overview, detail and comparison (原图 / 全貌 / 局部 / 对照). The detail comes from the same original.
- **Create:** [SKILL.md](../SKILL.md) is the agent-skill file. [SKILL.en.md](../SKILL.en.md) is its English guide, not the file to install. In an image-capable assistant, provide a Chinese surname and hometown; no name, address or personal photograph is needed.
- **Typeset:** The command above makes the three layout views from an existing image. Set the font paths and TTC indexes for your machine. The verifier checks the repository’s published files, not text correctness or new exports.
- **Reuse:** No repository-wide license or font files are included. Public visibility alone does not grant a general license to redistribute or commercialize the contents.
