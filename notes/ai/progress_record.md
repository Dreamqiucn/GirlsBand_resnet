# 学习进度记录

维护者：AI 辅导助手。最近更新：2026-12-08。

本文件汇总每日目标、实践、完成情况、工程操作、验证结果与当前状态。Day 1 至 Day 3 根据导入的历史记录整理；Day 4 至 Day 21 根据当前聊天及实际文件检查整理，Day 18 按用户要求跳过，Day 20 部分实现后由用户结束，Day 21 轻量复盘结束。历史记载与本次实测分别标明，不将代码运行成功等同于已完全掌握。

## 文件结构与维护规则

```text
notes/ai/
├── learning_plan.md           总体学习计划
├── daywork/
│   ├── day5.md                 第 5 天任务
│   ├── day6.md                 第 6 天任务
│   ├── day7.md                 第 7 天复盘补漏
│   ├── day8.md                 第 8 天任务
│   ├── day9.md                 第 9 天任务
│   ├── day10.md                第 10 天任务
│   ├── day11.md                第 11 天任务
│   ├── day12.md                第 12 天任务
│   ├── day13.md                第 13 天任务
│   ├── day14.md                第 14 天任务
│   ├── day15.md                第 15 天任务
│   ├── day16.md                第 16 天任务
│   ├── day17.md                第 17 天任务
│   ├── day19.md                第 19 天任务；Day 18 跳过
│   ├── day20.md                第 20 天任务
│   └── day21.md                第 21 天休息或复盘安排
├── records/
│   ├── day1-full-record.md     第 1 天历史记录
│   ├── day2-record.md          第 2 天历史记录
│   ├── day3-record.md          第 3 天历史记录
│   ├── day4-record.md          第 4 天记录
│   ├── day5-record.md          第 5 天记录
│   ├── day6-record.md          第 6 天记录
│   ├── day7-record.md          第 7 天记录
│   ├── day8-record.md          第 8 天记录
│   ├── day9-record.md          第 9 天记录
│   ├── day10-record.md         第 10 天记录
│   ├── day11-record.md         第 11 天记录
│   ├── day12-record.md         第 12 天记录
│   ├── day13-record.md         第 13 天记录
│   ├── day14-record.md         第 14 天记录
│   ├── day15-record.md         第 15 天记录
│   ├── day16-record.md         第 16 天记录
│   ├── day17-record.md         第 17 天记录
│   ├── day19-record.md         第 19 天记录；Day 18 跳过
│   ├── day20-record.md         第 20 天记录（部分实现后结束）
│   └── day21-record.md         第 21 天轻量复盘记录
└── progress_record.md         总进度与当前状态
```

- 每日任务保存为 daywork/dayn.md；具体问题与解释仅保存到 records/ 对应天数的文件，本文件不收录问答。
- 总体学习计划保存为 learning_plan.md，包含考核目标、阶段路线、每日学习方式与交付要求；接手时结合本文件的实际进度使用。
- Day 2 至 Day 4 的每日记录由已有总记录迁移整理；目前有 Day 5 至 Day 17、Day 19 至 Day 21 的独立任务文件，各天按实际范围归档；Day 18 跳过，Day 20 部分实现后按用户要求结束，Day 21 聊天复盘结束。
- 仅在当日任务完成后统一更新每日学习记录和本文件；日内提问与检查先在聊天中进行，不逐条即时更新。任务文件在布置时保存。
- AI 记录允许进入 Git；提交和推送由用户完成。
- 每天布置约 60 分钟的任务量，不限制实际耗时；布置后按用户需要提供帮助，不反复追加计划。
- 核心学习代码由用户动手；明确请求示范时提供示范。
- 优先实际功能和关键理解，有意义的验收通过后不机械要求重复简单步骤；功能正确的实现不强制照模板写。
- 不在回答末尾附加任务定位提示，也不自动打开任务文件。

## 背景与总目标

用户是大一数学系学生，有 Vue、JS 和小米手环小程序经验，正在恢复 Python 基础。

目标为大学计算机竞赛团队后端 AI 第一阶段考核：完成图像分类项目，使用 Python、NumPy、Pandas、Matplotlib 和 PyTorch，手写残差块、组装 ResNet、训练并展示预测；保留真实开发历史，准备仓库、说明、个人感悟和运行演示。考核要求来自历史计划转述，原始 PDF 未在当前聊天复核。

路线：Python 恢复与环境 → 数据分析 → PyTorch 初次训练 → 正式数据与手写 ResNet → 实验与交付。原计划约 16 周加 4 周机动，视频为可选参考。正式选题与具体截止日尚未确认。

## Day 1：环境与工程建立

日期：个人进度记录为 2026-10-09。来源：历史对话与 Day 1 记录。

- 历史环境盘点：Python 3.12.10、Git 2.47.1.windows.2，无 conda/uv，使用 venv。
- 工程从 Desktop/W 调整为 Desktop/image-class，虚拟环境位于 .venv。
- 历史 GPU 输出：RTX 5070 Ti Laptop GPU，12227 MiB 显存，驱动 616.92。系统内存容量未在当前聊天独立验证；PyTorch 安装版本需届时核对。
- 建立 GitHub 仓库 Dreamqiucn/image-class；历史记录有 27bf15a、cf16e2d 两次提交，当前聊天未重新验证远程状态。
- 当时 README.md 和 requirements.txt 为空，未实现的 check_env.py 空壳已被历史助手删除；环境检查脚本不能记为已完成。
- 项目说明与学习记录放在 notes 下，不在项目根目录新增 AI 说明。

## Day 2：列表与字典计数

日期：个人进度记录为 2026-10-10。来源：历史对话与当前文件状态。

- 已实现 count_labels(labels)，接收列表并返回统计字典。
- 当前文件已恢复返回字典。
- 代码已实现；独立理解练习和后续提交的完整证据未逐项确认。

## Day 3：真实目录与 pathlib

日期：个人进度记录为 2026-10-10。来源：历史对话与导入时的代码快照。

- scripts/count_file.py 已递归收集文件后缀，过滤 .venv、.git、__pycache__ 路径段。
- 已修复循环中覆盖统计结果的问题：收集完整列表后统一调用 count_labels。
- 路径过滤排除统计结果，但 rglob 仍可能遍历被排除目录，扫描成本尚未优化。
- 部分理解检查未见完整结果，不能记为全部通过。

## Day 4：拆分函数

日期：个人进度记录为 2026-10-10；当前聊天已复核代码。

- 已将目录遍历、统计与输出拆为 collect_suffixes、count_files、print_summary。
- count_labels 中不可达的第二条 return 已注释。
- 实际运行脚本统计 scripts 目录，得到 .py: 2、总文件数: 2，进程成功退出。核心代码完成，独立理解检查未全部确认。
- 用户反馈当天内容“只是拆分成了几个板块，没学东西”；后续教学结合具体输入输出说明拆分的作用。
- 按用户要求关闭 VS Code 自动建议弹窗、触发字符建议、灰色行内补全及 Tab 补全，并检查了对应设置。
- 已提供学习路线总览。

## Day 5：CSV 保存与路径重试

日期：2026-10-11。任务文件：daywork/day5.md。

- 已完成 save_csv(counts, p)，在 p 下创建 output 子目录，保存 suffixes.csv，写入中文表头及统计行，并接入主程序。
- 正常目录与空目录已实际验证：后缀统计、排除 .venv、CSV 表头和数据均正确，没有额外空行；空目录 CSV 仅有表头。
- 保存函数已加入不存在路径与文件路径的检查提示，将新输入转换为 Path 后递归重试。
- 实际验证“不存在路径 → 文件路径 → 有效目录”，提示正确，最终 CSV 内容正确。
- 结论：CSV 保存与保存目录重试核心任务已完成。独立理解检查未全部确认。
- 已知边界：主程序先统计再调用 save_csv；重试仅改变保存目录，不重新扫描或计算 counts，统计入口的路径校验尚未完善。
- 项目 .venv 的 pip 已由 25.0.1 升级为 26.2.1，并验证可用。
- 已统一每日任务、每日记录与总进度的存放位置；notes/ai/ 当前未被 .gitignore 排除。

## Day 6：工具验收与使用说明

日期：2026-10-12。任务文件：daywork/day6.md。实现与验证状态见下方接续点。

- VS Code 最新偏好已调整：恢复普通名称及触发字符的代码建议，继续关闭灰色行内补全；用户设置已修改并核对。
- 已将原 MyWay/PLAN.md 的总体计划整理到 notes/ai/learning_plan.md，保留原文件及原有路线，同步当前项目状态、每日任务量与记录规则。

## Day 7：第一周复盘与补漏

日期：2026-10-12。任务文件：daywork/day7.md。

- 按总体计划安排休息或补漏，本次约 20–30 分钟收尾任务：统计一次并复用结果、排除 output 后复测、补 README 与理解复盘。
- 开始时读取最新代码，未见上述收尾完成。独立目录连续运行实测：首次为 .py: 1、.txt: 1，第二次多出 .csv: 1，确认生成的输出文件被计入；结果排除待用户修改。
- 三项第一周理解复盘已通过。最新代码仅统计一次并复用结果，excluded 已加入 output；独立目录连续运行两次均得到 .py: 1、.txt: 2、总数 3，排除目录、CSV 表头与数据、打印的保存路径均正确。时间戳文件名已实现。
- 已读取用户新建的 week 1.md，内容是第一周学习总结。完整运行说明尚未包含，按用户此前暂不关注 README 的要求后续补充，不阻塞进入下一学习日。
- 第一周核心代码与理解收尾完成，本次在收尾后统一更新学习记录，没有代改核心代码或进行 Git 提交。

## Day 8：类与对象

日期：2026-10-12。任务文件：daywork/day8.md。

- 用户在 scripts/file_scanner.py 实现 Folderscanner，初始化保存 self.p 和 self.excluded，创建两个实例并打印配置。实际运行输出 data notes，正常退出。
- 类与实例、初始化时机、实例属性及 self 惯用命名已讲解纠正，未将初次回答误记为全部正确。
- 两个对象仍共享同一个排除集合，未在脚本中演示对象属性修改。用户明确要求跳过这两项简单验证、直接进入 Day 9，按调整后的范围结束本日，不将跳过项记作已实测通过。
- Day 8 记录在收尾时统一整理，未代改学习代码。

## Day 9：实例方法与统计

日期：2026-10-12。任务文件：daywork/day9.md。

- 用户给 Folderscanner 增加 collect_suffixes 和 count 方法，通过 self.p、self.excluded 使用实例配置，分别返回后缀列表及计数字典。
- 计数逻辑由用户直接写在方法内，功能符合目标；未强制改成调用示例辅助函数。
- 独立两组目录功能验收通过：A 为 .py: 1、.txt: 2、无后缀: 1，B 为 .md: 2；递归、排除规则和返回类型均正确。
- 关键理解表述已澄清，结合自主实现与功能结果，本日核心任务完成。记录在任务结束后统一更新，未代改代码或提交 Git。

## Day 10：继承、方法重写与 super

布置日期：2026-10-12。收尾日期：2026-10-13。任务文件：daywork/day10.md。

- 用户实现 Imagesacnner(Folderscanner)，重写 collect_suffixes，用 super 复用父类扫描和排除，lower 统一大小写，按 included 筛选；count 使用继承实现。
- 用户在父类初始化保存 included，父类及子类均接收三个参数，设计可用，未强制照示例重写初始化。
- 独立目录运行实际脚本验证通过：普通扫描包括大小写后缀和非图片；图片统计为 .jpg: 2、.png: 1、.jpeg: 1，排除目录文件未计入。
- 原定三种图片后缀的核心功能完成。额外 WebP 配置仍是 "webp"，缺少前导点，需改为 ".webp" 才支持该扩展；不影响原定核心验收结论。
- 本日概念与排错过程在结束后统一整理，未代改核心代码或进行 Git 提交。

## Day 11：异常报告、捕获与输入重试

日期：2026-10-14。任务文件：daywork/day11.md。

- 用户在 Folderscanner 初始化中先检查路径存在，再检查是否目录；主动 raise OSError，普通与图片扫描器共享检查。
- 主程序 try/except OSError 配合 while 重试，成功后 break。实现位置与异常类型不同于示例，功能可用，未强制重写。
- 实际脚本正常目录验证通过：普通统计 .JPG、.png、.webp、.txt 各 1；图片统计 .jpg、.png、.webp 各 1，output 中图片排除。此前额外 WebP 的配置问题已修正并在本日实测通过。
- 空目录正常返回空字典；连续输入不存在路径、文件路径和有效目录，依次明确提示并最终完成统计。
- 用户修正 __main__ 下循环缩进，最新导入检查通过，没有询问、扫描、输出或异常。
- 核心任务完成，记录在收尾后统一整理。未触发真实系统故障，也未把示例的 ValueError/OSError 分类分支记作已实现。未代改核心代码或进行 Git 提交。

## Day 12：图片目录、路径与类别统计

布置日期：2026-10-14。收尾日期：2026-10-15。任务文件：daywork/day12.md。

- 用户给 Imagesacnner 增加 collect_samples 和 count_categories，以根目录第一层子目录名标注图片；类别内部递归扫描，嵌套图片保持所属第一层类别。
- collect_samples 返回类别目录字符串列表与 (图片绝对路径字符串, 类别) 列表；count_categories 取样本列表并按标签累加。保留实际可用的双返回值设计。
- 外层过滤非目录及排除目录；内层过滤非文件、排除路径段和不支持的后缀，大小写后缀正常识别。
- 独立目录最终实测：样本路径与标签精确三条，cat: 2、dog: 1；非图片、目录本身、根目录散放图片、根级与类别内部排除目录未计入。
- 空目录得到 ([], []) 和 {}；实际脚本运行退出码 0，输出正确类别数量。核心任务完成，收尾后统一整理记录。
- 按用户要求创建 sample_images 示例树，文件为空占位文件，并在 .gitignore 加入 /sample_images/，只读核对忽略规则生效。没有代改学习脚本，没有 Git 暂存、提交或推送。

## Day 13：图片清单 CSV、读回核对与模块复用

日期：2026-10-16。任务文件：daywork/day13.md。

- 用户新增 scripts/export_samples.py，导入 Imagesacnner 并只收集一次样本，保存到输入目录的 output/samples.csv，表头 path,label，使用 utf-8-sig 与空 newline。
- 读取函数通过 DictReader 和 list 得到实际 CSV 行，以 label 累加字典，打印读回数量与类别统计；采用传入数据根目录、函数内直接打印的自主组织方式。
- 独立中文及空格路径实测，实际脚本连续运行两次均读回 3 条、cat: 2、dog: 1。独立核对全部图片绝对路径及标签精确一致，输出文件与排除内容未混入样本。
- 空目录生成只有表头的 CSV，读回数量 0、类别统计 {}；模块导入无额外输入、扫描或输出。所有运行正常退出，无标准错误输出。
- 核心功能完成，问答与排错过程在收尾后统一整理。新入口未新增异常重试或自动相等断言，不记为已实现；本次由验收核对结果。
- 未代改学习脚本，没有 Git 暂存、提交或推送。

## Day 14：第二周轻量复盘与补漏

复盘日期：2026-10-16。整理日期：2026-10-17。任务文件：daywork/day14.md。

- 按休息或补漏日安排，用户完成口头复盘并要求开启 Day 15，按已进行的实际范围结束本日，不强制新增代码。
- 列表与行字典访问回答正确，列表与统计字典的职责已澄清；get 默认值与键插入的区别已讲解，未将纠正后尚无独立复述的内容记为已考核通过。
- 2026-10-17 最新读取确认 read_samples 仍在函数内打印，可选双返回值重构未做，不记为已实现或已验证。没有重跑 Day 13 已有的整套测试。
- 同期只读诊断 GitHub HTTPS 故障，原 OpenSSL 校验失败、临时 schannel 读取远程成功；用户自行设置仓库 schannel 后反馈恢复，后续读取确认配置存在。发现本地 Steamcommunity302 转接 GitHub 连接；没有修改 hosts、证书或加速器，也没有代为 Git 提交、合并或推送。
- 本日过程在结束后统一归档到 records/day14-record.md。

## Day 15：argparse 与自定义 CSV 输出

日期：2026-10-17。任务文件：daywork/day15.md。

- 用户在 export_samples.py 接入 argparse 位置参数 root 和可选 --output，使用 Path 转换，默认保存 root/output/samples.csv；支持 --help 和缺 root 的格式提示。
- save_samples 接收可选输出路径、创建目标 parent 并返回最终路径；主程序把返回值交给 read_samples，读取函数使用实际传入形参，收集、导出、读回流程已接通。
- 帮助不扫描或创建输出；默认导出与自定义多层目标父目录用例均通过，读回三条，cat: 2、dog: 1。缺 root 退出码 2，提示缺参数。
- 最后一处参数修正后，独立导入并在没有全局 csv_path 的情况下传路径读取通过，导入无副作用。只针对新改动补查，未机械重复已有测试。
- 用户明确不要求新增 try/except，按调整后的范围完成，未将异常友好处理或重试记为已实现。
- 记录在本日结束后统一整理，未代改学习脚本或 Git 暂存、提交、推送。第三周后续建议已根据用户要求补入总体计划。

## Day 16：JSON 配置与汇总保存

日期：2026-10-17。任务文件：daywork/day16.md。

- 用户建立 config/scanner.json，新增 --config，缺省使用该相对路径；json.load 读入 excluded/included 后参与扫描，保留 root 与 --output。
- read_samples 返回 rows/counts，主程序读取一次，save_summary 复用实际 CSV 读回数据保存 root、csv_path、total、counts 到 CSV 同级 summary.json。路径使用 as_posix，写入 ensure_ascii=False、indent=2，编码采用 utf-8-sig。
- 独立默认配置实测三条、cat: 2、dog: 1；仅 .jpg 配置配合自定义多层目录及中文输出文件名，实测一条、cat: 1，证明配置真正生效。
- 空目录汇总 total: 0、counts: {}。三种情况 CSV 与 JSON 读回的路径、标签、总数、类别和实际文件位置一致，数量统计仅打印一次，实际脚本均正常退出且无标准错误。
- 接受当前 CLI 脚本的模块全局配置与汇总组织方式，不强制改完整传参接口；未增加新的异常处理要求。
- 核心功能完成，问答与排错在收尾后统一保存，未代改核心脚本、用户配置或现有输出，也未 Git 暂存、提交或推送。

## Day 17：Pillow 真实图片读取

日期：2026-10-18。任务文件：daywork/day17.md。

- 用户新增 inspect_images.py，从 Imagesacnner.collect_samples 的样本结果提取路径并转换为 Path，逐张 with Image.open 读取 size 和 mode，输出名称、后缀、宽高和颜色模式。
- 实际使用 image-class-conda 运行，输入 1：saki.webp 为 400 × 1000、RGBA；shiomi.webp 为 1143 × 1647、RGBA；shiomi2.webp 为 1440 × 1920、RGB，退出码 0。Windows 文件属性独立确认 saki 为 400 × 1000。
- file_scanner 的路径改为 as_posix 字符串，样本元组仍保留类别。当前读图入口未单独逐行显示类别，使用固定 included/excluded；没有将 JSON 配置接入、完整解码检测或元信息 CSV 导出记成已完成。接受按读图核心目标收尾；用户随后明确跳过原 Day 18 元信息 CSV，不要求补做。
- Conda 环境 Pillow 12.3.0 可用，environment.yml 已包含 pillow；备用 .venv 安装 Pillow 13.0.0，requirements.txt 已记录。项目环境经历 Conda→venv→Conda 排查，当前 main 和 Conda，未切换 Git 分支。
- 实测当时脚本约 0.10 秒；依据扩展日志及源码，将项目终端 Shell 集成等待上限设为 500 毫秒，用户反馈运行响应改善，切回 Conda 后再次反馈正常。当前新终端直接激活 Conda，不再调用旧的按分支脚本；编辑器运行解释器已由实际命令确认指向 Conda。
- 核心功能完成后统一保存每日记录，未代改核心学习代码、未暂存、提交或推送 Git。详细问答仅在 records/day17-record.md。

## Day 19：集合、排序与类别编号

日期：2026-10-21。任务文件：daywork/day19.md。

- 用户在 inspect_images.py 中将扫描样本转成 set，提取标签并 sorted(set(labels))，使用 enumerate 生成类别字符串到整数的映射；丰川祥子为 0、汐见萤为 1。实际将映射保存为 output/labels.json。
- 独立临时真实图片目录运行实际脚本，正常 3 条样本得到 3 项集合；运行时倒序并添加一条重复后，4 条输入仍得到 3 项集合和完全相同的编号。JSON 独立读回与内存字典、预期一致；源代码和项目现有输出未改动。
- 用户明确不要求额外终端汇总输出，按核心目标收尾。去重对象是 (path, label) 元组；原 photos 读图列表未使用去重结果，保存函数尚依赖 output 目录已存在；没有将这些整合项记成已解决，Day 20 再按需要处理。
- 完成后统一保存 records/day19-record.md，详细问答仅在每日记录中。未代改核心代码，未暂存、提交、推送 Git。

## Day 20：已有工具整合（部分实现后结束）

日期：2026-10-21。任务文件：daywork/day20.md。用户明确结束本日，不继续修复，不标记全部功能或全部验收通过。

- 用户整合逐张 Image.open/load、坏图提示并继续、图片计数与属性汇总，以及 CSV、类别编号和汇总 JSON 保存。函数内计数和输出目录使用明确的 global 绑定，输出目录在输入路径检查后创建。
- 独立临时样本实测：三张真图和一张假 JPG，output 自动创建，坏图得到提示，汇总有效图片数为 3，但 CSV 为 4 条且编号仍含坏图独有类别；空类别未提示。有效样本未统一作为输出来源、配置未接入等限制如实保留。
- 原测试版本扫描 6 次；收尾只读确认用户已把 first 部分处理移出图片循环，最新源码仍有三处扫描调用，不把旧测试次数作为当前实测。按用户结束指令不再测试或改核心代码。
- 已统一整理 records/day20-record.md；总进度不收录具体问答。不自动要求下次补修这些遗留，不代 Git 暂存、提交、推送。

## Day 21：休息或轻量复盘（已结束）

日期：2026-10-21。任务文件：daywork/day21.md。用户选择聊天内重点问答，要求不按每天机械逐项复习，随后明确结束本日。

- 按实际问答复习函数与作用域、继承方法查找、数据容器、JSON、Path 属性、异常控制流和模块导入。正确回答与助手补充、纠正的部分分别记录；没有将全部知识点标为独立掌握。
- 路径 parent、continue 是否必要、函数所属模块的变量查找等细节在复盘中澄清，后续可随实践自然巩固，不追加考核或强制补修。
- 每日问答统一存入 records/day21-record.md；本日无核心代码修改、无依赖安装、无运行验收，也无 Git 暂存、提交或推送。Day 20 遗留继续按用户决定保留。

## Day 22：NumPy 数组入门（核心练习完成）

日期：2026-10-22。任务文件：daywork/day22.md。

- 用户自行创建 scripts/numpy_basics.py，分别构造四元素一维数组、三行四列二维数组，打印 shape、ndim、size、dtype，二维数组明确指定 float32。
- 收尾使用实际 Conda Python 验证 NumPy 2.5.4 可用；运行用户脚本与其中的一维函数，输出分别为 `(3, 4) 2 12 float32`、`(4,) 1 4 int64`，均正常执行。NumPy 由用户手动安装，助手未安装或修改环境配置。
- 按核心目标收尾，接受自主调整的二维形状，不强制补做所有示例变体。没有把未实践的乘法比较、默认小数 dtype 或未独立复答的解释记为已考核通过。
- 本日结束后统一整理 records/day22-record.md，总进度不收录具体问答；未代改核心代码，未 Git 暂存、提交或推送。下一学习日 Day 23 数组索引、切片与布尔筛选，等待用户要求开始。

## Day 23：NumPy 索引、切片与布尔筛选（已完成）

日期：2026-10-22。任务文件：daywork/day23.md。

- 用户在 scripts/numpy_basics.py 自行新增 answer_3 至 answer_7，实现行列索引、整行整列选取、负下标切片、布尔筛选与整数索引/切片的 shape 对比。
- 使用实际 Conda Python 执行五段新练习，取值、区域 shape=(2,2)、条件筛选边界以及 (4,) 与 (1,4) 的形状差别全部符合预期，退出码 0。
- 本日五项实践完成，未追加口头考核，未代改核心代码或环境。结束后统一整理 records/day23-record.md，未 Git 暂存、提交或推送。下一学习日 Day 24：reshape、转置与轴顺序。

## Day 24：reshape、转置与轴顺序（核心完成）

日期：2026-10-23。任务文件：daywork/day24.md。

- 用户自行新增 answer_8 至 answer_11，完成多种二维 reshape、-1 推算、二维转置与 reshape 排列对比、三维 transpose(2,0,1)。
- 收尾前将 reshape(1,-1) 改为 reshape(-1)，并补上转置元素比较。使用实际 Conda Python 复查两个修改函数，比较结果为 True，一维与四行三列结果正确，退出码 0；其余新函数在首次检查已正常运行，未机械重复。
- 按核心范围完成，不要求额外打印全部 shape；未将当前未展示的二维输入展平记为已实践。每日问答与过程统一整理到 records/day24-record.md，未代改核心代码、环境或操作 Git。
- 下一学习日 Day 25：逐元素计算、dtype 转换与像素缩放到 0–1，等待用户要求开始。

## Day 25：逐元素计算、类型转换与像素缩放（核心完成）

日期：2026-10-23。任务文件：daywork/day25.md。

- 用户自行新增 answer_12 至 answer_15，实现数组乘法（含 (3,4) 与 (4,) 广播）、astype(np.float32)、uint8 模拟像素缩放及浮点/整数范围对比。
- 实际 Conda Python 执行四段新练习，计算正确；缩放前后 shape=(2,3)，输出 float32；250 加 10 在 float32 与 uint8 下分别为 260、4，退出码 0。
- 接受核心范围完成，未练习的加法示例、像素 0/255 端点不记为已实践，不要求机械补做。成果和问答结束后统一归档到 records/day25-record.md，Day 24 补充问答存入对应旧记录；未代改核心代码、环境或操作 Git。
- 下一学习日 Day 26：广播与 axis，以及 sum、mean、min、max 按轴统计，等待用户要求开始。

## Day 26：广播与 axis 按轴统计（核心完成）

日期：2026-10-24。任务文件：daywork/day26.md。

- 用户自行新增 answer_day26，完成 (3,4) 与 (4,)、(3,1) 的广播、整体及按轴 sum/mean/min/max、keepdims 保留轴与逐行减均值。
- 实际 Conda Python 运行当前脚本入口，整体统计为 78、6.5、1、12，按轴结果正确；行均值列为 2.5、6.5、10.5，减均值后每行为 [-1.5,-0.5,0.5,1.5]，退出码 0。
- 接受合并广播表达式和现有输出格式，不额外要求 shape 打印。注释草稿不记为已运行。结束后统一整理 records/day26-record.md，未代改核心代码、环境或操作 Git。
- 下一学习日 Day 27：真实图片转 NumPy 数组、形状与通道、局部像素和通道均值，等待用户要求开始。

## Day 27：真实图片数组与通道统计（核心完成）

日期：2026-10-25。任务文件：daywork/day27.md。

- 用户自行编写 scripts/image_numpy.py，使用 Pillow 转 RGB、NumPy 建数组，计算通道均值并转 float32 缩放到 0 至 1。
- Mac 当前 Conda Python 实际运行，原图 RGB 数组为 (1647,1143,3)、uint8；三个通道均值约为 [139.9086135,139.34916476,139.23287018]；缩放结果保持 shape、为 float32，min=0、max=1，正常退出。
- 属性及像素、区域、红通道打印当前已注释；只读检查表达式形状正确。0:9 得到 9×9，符合任务文件不超过 10×10 的范围，但注释和“R平均值”标签需注意准确性，不要求机械补打印。
- 按核心目标收尾，详细解释和理解边界保存到 records/day27-record.md。此前 inspect_images.py 修复由用户放弃，问题继续保留；未重新修改 Python 文件，未安装依赖或操作 Git。
- 首次收尾后按用户要求进行补充问答，随后用户明确结束 Day 27。代码实践完成；轴编号与不带 keepdims 的形状判断仍不稳定，部分带 keepdims 的三维结果回答正确，不记全部独立掌握。后续随实践巩固，不追加考试或强制补做，具体问答保存于当日记录。
- 下一学习日 Day 28 休息或可选补漏，之后 Day 29 学习 Pandas，等待用户要求开始。

## Day 28：休息或轻量补漏（已结束）

日期：2026-10-26。任务文件：daywork/day28.md。

- 用户选择聊天内轻量复盘，主动要求扩展问题范围，覆盖数组属性与切片、计算、reshape、类型转换和像素缩放；随后明确结束本日。
- 正确回答、助手补充纠正及未作答项分别记录在 records/day28-record.md，不将已讲解内容一律记为独立掌握。仍需巩固部分后续随实践复用，不追加考试或补做，不撤销已完成实践。
- 本日没有新增核心代码、运行验收或依赖安装；结束后统一更新学习记录，未操作 Git。下一学习日 Day 29 Pandas 的 Series 与 DataFrame，等待用户要求开始。

## Day 29：Pandas 的 Series 与 DataFrame（核心完成）

日期：2026-10-27。任务文件：daywork/day29.md。

- 用户自行新增 scripts/pandas_basics.py，创建 Series 及 path、label、width 三列样本表，打印内容、基本属性、前两行与标签列。
- 实际 Conda Python 确认 Pandas 3.1.0 可用，Series shape=(3,)，DataFrame shape=(3,3)，单独 label 列为 Series，脚本正常退出；验收进程使用 UTF-8 输出核对中文。width 是文本占位，不记为真实宽度或数值列。
- 经用户明确授权，补充整理的 NumPy 笔记另存 notes/knowledge/numpy_ai.md，原 notes/knowledge/numpy.md 已恢复用户旧稿；示例执行与形状表核对通过，不计为用户新增学习实践。
- 每日结果和问答结束后统一保存到 records/day29-record.md；未代改核心学习代码、安装依赖或操作 Git。下一学习日 Day 30：read_csv、选列与 loc/iloc，等待用户要求开始。

## Day 30：读取 CSV、选列与 loc/iloc（核心完成）

日期：2026-10-27。任务文件：daywork/day30.md。

- 用户在 scripts/pandas_basics.py 新增 day30，读取三行两列的实际 CSV，使用当前 Path、Label 表头选择列及多列表格，并按位置取行。
- 为副本设置 [10,20,30] 索引，通过 iloc[1] 与 loc[20] 选到同一条样本，正确体现位置与标签的区别。实际 Conda Python 执行成功，shape=(3,2)，所有当前选取结果正确，退出码 0。
- 接受选择 Path 列、对比整行等价实现，不要求补齐所有切片组合。每日结果与问答统一保存到 records/day30-record.md；未代改核心代码、环境或进行 Git 暂存、提交、推送。
- 下一学习日 Day 31：条件筛选、缺失值与重复记录处理，等待用户要求开始。

## Day 31：条件筛选、缺失值与重复记录（按当前范围结束）

日期：2026-10-28。任务文件：daywork/day31.md。

- 用户自行编写并运行条件组合筛选、缺失数量检查、按必要列 dropna、按路径 drop_duplicates，当前脚本正常退出。
- dropna 与 drop_duplicates 当前分别作用于原表，尚未串联成清理后的最终表；前后行数及 duplicated 未在当前代码执行。用户明确按现有范围结束并开始 Day 32，不把未执行内容标成已完成，也不强制补做。
- 当日过程与问答统一保存 records/day31-record.md。用户希望今后代码例子配对应输出；下一学习日 Day 32 学习 value_counts、groupby 及类别占比。

## Day 32：value_counts 与 groupby（按当前范围结束）

日期：2026-10-28。任务文件：daywork/day32.md。

- 用户自行创建五条样本表，运行路径计数、有效宽度值的占比、按标签分组计数和宽度均值；实际 Conda Python 输出正确，退出码 0。
- 用户指出不同列使用 value_counts 方法相同，明确要求结束。接受当前范围，不要求机械补写标签占比；脚本未单独执行 label.value_counts，不记为已执行。重复路径按记录计数，不记为不同图片。
- 问答及验证结束后保存 records/day32-record.md；未代改核心代码或环境。下一学习日 Day 33：map/merge 映射角色名称和整数编号、检查未匹配项，等待用户要求开始。

## Day 33：map、merge 与角色编号（核心练习完成）

日期：2026-10-29。任务文件：daywork/day33.md。

- 用户自行新增 day33，创建样本表，使用字典 map、isna 找未匹配项、补充映射，并使用 merge 左连接独立编号表。
- 实际 Conda Python 运行成功：B 首次未匹配，补充映射后四行均匹配；左连接保留四行，右表未包含的 C 输出缺失。两表同名 n 列分别成为 n_x、n_y。
- map 部分自主使用字符串，整数编号由合并右表演示；没有把 map 示例记为整数映射或正式角色编号。详细问题与结果在 records/day33-record.md。下一学习日 Day 34 为整理样本和统计表，等待用户要求开始；未代改核心代码、环境或操作 Git。

## Day 34：保存样本与类别统计表（核心完成）

日期：2026-10-30。任务文件：daywork/day34.md。

- 用户自行新增 day34，串联缺失清理和路径去重，以两次 value_counts 分别获得 counts、ratio，组装 DataFrame 并 reset_index，保存两份 CSV，用 csv.DictReader 读回统计表。
- Mac 当前 Conda Python 实际确认 Pandas 3.1.0 可用；在临时工作目录准备 output 后运行原脚本，正常退出。验收读回两表确认三条有效练习记录、A=2/B=1、占比总和接近 1、无额外索引列，项目现有输出未覆盖。
- 接受自主文件名和 counts 列名；未打印前后行数、自动创建目录、用户未自行读回样本表等不记为已实现，按核心范围收尾，不机械补做。详细问答、环境与编辑器操作保存在 records/day34-record.md。
- 未代改核心学习代码、安装 Pandas 或操作 Git。下一学习日 Day 35 休息或可选复盘，之后 Day 36 学习 Matplotlib，等待用户要求开始。

## Day 35：休息或轻量复盘（已结束）

日期：2026-11-01。用户选择通过聊天复盘 Pandas 与 NumPy，明确结束当日；整理了 Pandas 知识笔记。具体问答与仍需巩固的内容见 records/day35-record.md。本日不计新增代码实践，下一学习日为 Day 36 Matplotlib，等待用户要求开始。

## Day 36：Matplotlib 入门与柱状图（按现有范围结束）

用户自行编写三个模拟类别的柱状图，包含标题及坐标轴标签，并修正 subplot/subplots 错误；Matplotlib 可导入，但后台未能确认图形窗口及修改数量后的运行。问答见 records/day36-record.md。用户选择继续 Day 37，学习亮度直方图。

## Day 37：图片亮度直方图（按现有范围结束）

用户自行编写图片转灰度、数组展平及 32 组亮度直方图代码；图形窗口、分布观察和修改组数的效果未确认，问答见 records/day37-record.md。用户选择进入 Day 38，学习展示图片网格。

## Day 38：imshow 与图片网格（按现有范围结束）

用户编写两张图片及对应类别标题的网格代码，截图显示两张图片；初始中文标题为方框，代码已设置中文字体，设置后效果未确认。问答见 records/day38-record.md。用户选择进入 Day 39。

## Day 39：折线图、图例与保存（核心完成）

用户编写两条模拟损失曲线并设置图例、坐标轴和保存；已查看 PNG，曲线与图例正常显示，数据为模拟值。问答见 records/day39-record.md。用户选择进入 Day 40。

## Day 40：混淆矩阵与热力图（按现有范围结束）

用户编写模拟混淆矩阵热力图及对角线判断代码；图形窗口未确认。问答见 records/day40-record.md。用户选择进入 Day 41。

## Day 41：图片数据分析（按现有范围结束）

用户编写图片 RGB 像素均值计算、按角色分组和柱状图代码，并修正 RGB 转换后的数组来源。图形窗口和实际数值未独立验证；完整明细表及图表标题、坐标轴标签未在当前代码中单独输出。详细问答见 records/day41-record.md。下一学习日 Day 42 休息或可选补漏。

## Day 43：NumPy 数组组合（按现有范围结束）

用户编写 axis=0 拼接、stack 模拟图片批次和 copy 练习；部分补充组合与视图修改未执行，脚本未独立运行。详细问答见 records/day43-record.md；用户选择进入 Day 44。

## Day 44：NumPy 条件和矩阵运算（按现有范围结束）

用户编写 where、clip、argmax、逐元素及矩阵乘法练习，代码已检查但未独立运行；详细问答见 records/day44-record.md。用户选择进入 Day 45。

## Day 45：随机数、种子和打乱（按现有范围结束）

用户编写生成随机整数、同种子比较与 permutation 练习；代码已检查但未独立运行。问答见 records/day45-record.md，用户选择进入 Day 46。

## Day 46：Pandas 数据整理（按现有范围结束）

用户编写表格拼接、标签清理、数值转换、缺失填补及排序练习，并修正清理对象；代码已检查但未独立运行，问答见 records/day46-record.md。下一学习日为 Day 47。

## Day 47：Pandas 分组汇总与条件赋值（按现有范围结束）

用户编写多类别分组统计和缺失状态标记；stats 未打印，代码未独立运行，详情见 records/day47-record.md。用户明确结束并开始 Day 48。

## Day 48：Matplotlib 多图与散点图（核心完成）

用户完成模拟尺寸散点图、类别数量柱状图、多图布局及 PNG 保存；已查看生成图片。详情见 records/day48-record.md。

## Day 49：休息或可选复盘（已结束）

用户选择结束休息日，不要求练习；计划次日开始 Day 50 PyTorch。详情见 records/day49-record.md。

## Day 50：PyTorch 环境和首次运算（核心完成）

用户安装 torch 2.14.1+cu130；手动调用其 day50()，CPU 和 RTX 5070 Ti 的 CUDA 前向及反向运算通过。具体结果与问答见 records/day50-record.md，用户开始 Day 51。

## Day 51：Tensor 创建、属性和 NumPy 转换（核心完成）

用户完成 Tensor 创建、dtype 转换及 NumPy 共享与副本练习，实际运行成功；zeros 已创建但未打印。详情见 records/day51-record.md，下一学习日 Day 52 等待用户开始。

## Day 52：Tensor 运算、形状与设备（核心完成）

用户实现加法、形状变化和 CUDA 计算后返回 CPU；在 Conda 环境实际运行成功，详情见 records/day52-record.md。用户开始 Day 53。

## Day 53：自动求导与计算图（核心完成）

用户实现 x**x 求导、梯度累积与清零；实际运行结果约 6.7726、13.5452、6.7726，详情见 records/day53-record.md。用户开始 Day 54。

## Day 54：nn.Module 与线性层（核心完成）

用户自行搭建两层网络，分别对两条模拟样本前向计算，输出及层参数形状检查通过；模型未训练。详情见 records/day54-record.md，用户开始 Day 55。

## Day 55：分类分数、标签与交叉熵（核心完成）

实际运行验证了固定标签时的损失变化和反向求导。详情见 records/day55-record.md。用户进入 Day 56，可选择休息或复盘。

## Day 56：PyTorch 基础复盘（已结束）

用户完成聊天复盘，覆盖 Tensor、自动求导、网络层和分类评估。具体问答见 records/day56-record.md。下一学习日 Day 57 学习 Dataset。

## Day 57：Dataset 读取图片和标签（核心完成）

用户编写 Dataset 子类并实际运行通过，确认可查询长度和读取单条 RGB 图片及整数标签。具体问答见 records/day57-record.md。下一学习日为 Day 58 DataLoader。

## Day 58：DataLoader 批量读取图片（已完成）

三张图片转换为 64×64 RGB Tensor，按两张一批载入。实测批次形状为 (2, 3, 64, 64) 和 (1, 3, 64, 64)，详见 records/day58-record.md。

## Day 59：图像预处理与训练集、验证集（按当前范围结束）

使用同一切分点划分三张样本，为训练集和验证集分别创建 Dataset 和 DataLoader。单独取批验证通过，两份样本无重叠，验证图重复读取一致。脚本入口目前仍遍历原来读取全量样本的 loader。见 [Day 59 记录](records/day59-record.md)。

## Day 60：训练循环（已完成）

用户在 Mac 上完成训练练习，个人笔记记录了 20 轮训练，观察到训练 loss 下降。本地提交已包含前向、交叉熵、清梯度、反向传播和 SGD 更新。详见 [Day 60 记录](records/day60-record.md)。

## Day 61：固定小批次训练（核心完成）

从 DataLoader 取一次两张图片，复用该批次做 20 次参数更新。Windows 实测，从首次更新前到第 20 次更新前，loss 从约 0.6656 降到 0.0206，正确数从 1/2 增到 2/2。见 [Day 61 记录](records/day61-record.md)。

## Day 62：完整训练循环与每轮统计（核心完成）

每轮遍历两批共三张训练图，每批更新参数，轮末汇总按样本数加权的平均 loss 和正确数。Windows 实测跑完 20 轮，首轮平均 loss 约 0.5382，末轮约 0.0096，末轮正确数 3/3。见 [Day 62 记录](records/day62-record.md)。

## Day 63：第八周轻量复盘（已结束）

完成四道聊天内复盘题，范围涵盖训练循环和指标统计。见 [Day 63 记录](records/day63-record.md)。

## Day 64：Conv2d 与卷积输出形状（核心完成）

在实际 RGB 图片上完成三组 stride 和 padding 的卷积前向练习。输入为 64×64，stride=1、padding=1 保留高宽。见 [Day 64 记录](records/day64-record.md)。

## Day 65：ReLU、最大池化与展平（补记）

核对 Day 65 提交，已实现 Conv2d、ReLU、MaxPool2d 和 Flatten，并逐层打印形状。Linear 分类层在 Day 66 接入并经过训练验证。见 [Day 65 记录](records/day65-record.md)。

## Day 66：简单 CNN 与训练循环（核心完成）

日期：2026-11-22。用户自行搭建卷积、激活、池化、展平和两类线性分类层，结合交叉熵、SGD 和 20 轮批训练；根据反馈补充每批加权以及按三张样本求每轮均值。Mac Conda Python 实际运行正常，本次首轮 loss 约 0.5391、正确数 2/3，末轮 loss 约 0.0117、正确数 3/3。此为少量训练样本上的随机实验，非验证结果。详细过程与限制见 records/day66-record.md。

下一学习日为 Day 67，学习 train/eval 与 no_grad。

## Day 67：验证模式与验证 loss（按用户调整范围核心完成）

日期：2026-11-22。用户自行增加每轮 train/eval 切换与 no_grad 验证，修正验证数据翻转、loss 来源和分母；用户明确不想计算 accuracy，保留正确数。Mac Conda Python 实际运行 20 轮正常，验证集 1 张，本次末轮验证 loss 约 0.0035、正确数 1/1，不能作为泛化结论。具体问答与统计范围见 records/day67-record.md。

## Day 68：记录并绘制训练与验证 loss（核心完成）

日期：2026-11-22。用户自行记录每轮真实平均 loss，写 20 行 CSV 并绘制两条曲线；根据反馈补上标题和坐标轴。Mac Conda Python 在独立临时目录实际运行最新代码正常，CSV 及带标题、坐标轴和图例的 PNG 检查通过；用户 output 现有 PNG 尚为补标签前的旧图，未被验收覆盖。具体过程与限制见 records/day68-record.md。

## Day 69：模型参数保存、加载与预测（按当前范围核心完成）

日期：2026-11-23。用户在训练函数末尾保存 state_dict，在同一文件另设 day69 预测函数并作为入口；读取权重、eval/no_grad、逐图输出路径与预测名称。Mac 实际运行两图正常，独立核对加载模型参数与现有文件一致；未重跑训练或对比保存前后 logits。模型输出只有 0、1 两类，不能识别字典额外写出的 GPT/DeepSeek。详情见 records/day69-record.md。

## Day 70：第九周轻量复盘（已结束）

用户复述了从图片预处理到模型参数更新的流程，并确认结束当天复盘。详见 [Day 70 记录](records/day70-record.md)。

## Day 71：确定首版角色与图片范围（已完成）

确定 29 个角色类别和编号，AI同人分组包含三个独立角色。接受官方立绘、原作截图和名单内的 AI 人设图，单人照优先。见 [Day 71 记录](records/day71-record.md)。

## Day 72–74：正式图片收集、清洗与同源分组（已完成）

日期：2026-11-24 至 2026-11-26。完成 29 个类别图片收集、文字与单人主体裁切、精确重复与坏帧剔除、RGB 与尺寸规范化（最长边不超过 1600）以及感知哈希同源分组（`group_id`）。最终汇总为 4,507 张图片、29 个类别、4,407 个独立 `group_id`（含 90 个多图同源组共 190 张图），登记于 `data/manifests/sources.csv` 与 `data/manifests/samples.csv`。

## Day 75：按分组分层划分训练、验证与测试集（按当前范围核心完成）

日期：2026-11-26。用户自行编写 `scripts/split_dataset.py`，过滤 `exclude_from_train == 0`，以固定随机种子 `42` 按 `class_id` 升序分层、对类内唯一 `group_id` 排序后随机打乱，按 `70% / 15% / 15%` 切分并导出 `data/manifests/train_csv.csv`（3,187 行）、`data/manifests/val_csv.csv`（659 行）、`data/manifests/test_csv.csv`（661 行）。独立核验总行数 4,507 守恒，`path`、`group_id`、`sha256` 跨集合零交集，29 类在三份清单中全覆盖，重复运行文件哈希完全一致。详见 [Day 75 记录](records/day75-record.md)。

## Day 76：用三大库分析正式数据类别分布与图片样例（按当前范围核心完成）

日期：2026-11-26。用户自行编写 `scripts/analyze_dataset.py`，串联 Pandas、NumPy、Matplotlib 与 Pillow，对 `data/manifests/samples.csv` 统计 29 类样本分布与宽高均值，绘制带 45° 倾斜中文标签的 29 类样本数量分布柱状图（`output/角色图片数目统计.png`），并使用 `df.groupby("class_id").sample(1).sample(4)` 随机抽取 4 个不同角色图片转为 NumPy 数组，绘制含总标题、子图路径标题与底部 `宽 x 高` 尺寸标签的 `(1, 4)` 样例网格图（`output/随机图片.png`）。独立查看两张输出图片均显示正常。详见 [Day 76 记录](records/day76-record.md)。

## Day 77：第十周轻量复盘（已结束）

日期：2026-11-27。完成第 10 周三道概念复盘（`group_id` 同源防泄露、`class_id` 分层保证各集覆盖全部 29 类、`exclude_from_train` 排除标记与 `test_csv.csv` 严格隔离，以及类别不均衡和长宽比差异在评估与预处理阶段的应对思路）。结合人工二次清洗、宽屏单人裁剪、3 位 AI 娘各补齐至 100 张并移除 `sha256` 列后的最新清单实测（4,540 张、29 类、78% 位于 `0.6..1.4` 长宽比、最小尺寸 `181×160`、`train/val/test = 3,204 / 669 / 667`），用户与助手确认定稿冻结首版正式数据集，不再继续改图。详见 [Day 77 记录](records/day77-record.md)。

## Day 78：复核卷积层输入输出维度（按当前范围核心完成）

日期：2026-11-27。用户自行编写 `scripts/torch_week12.py`，在 Mac 上用 `torch.randn` 验证三组卷积维度：保尺寸 `3×3`（`16->16, s=1, p=1`）输出 `[2, 16, 56, 56]`；下采样 `3×3`（`16->16, s=2, p=1` 接 `s=1, p=1`）经修复循环传值 bug 后输出 `[2, 16, 28, 28]`；`1×1` 跳跃卷积（`16->32, s=2, p=0`）对 `56×56` 与 `55×55` 输入均输出 `[2, 32, 28, 28]`。Mac Conda Python（`torch 2.15.0`）实测通过。讨论涵盖 `device` 变量、`mps` 与 CPU 选择、`2p - k = -1` 与向下取整对齐规律，以及主分支/跳跃分支作用。详见 [Day 78 记录](records/day78-record.md)。

## Day 79：BatchNorm 与训练/推理状态切换（已完成）

日期：2026-11-27。按用户偏好采用精简单函数方案，用户在 `scripts/torch_week12.py` 编写 `day79()`，串联 `Conv2d(3, 8, 3, padding=1, bias=False)` 与 `nn.BatchNorm2d(8)`，实测 `bn.train()` 下输出保持 `[2, 8, 4, 4]` 且更新 `running_mean`，切换 `bn.eval()` 后单样本 `x[:1]` 顺利输出 `[1, 8, 4, 4]` 且 `running_mean` 保持冻结不变。Mac Conda Python（`torch 2.15.0`）实测通过。当日问答覆盖 ResNet 残差原理、深层 `7×7×512` 语义特征、梯度驱动卷积核学习以及 `Conv -> BN -> ReLU` 作用。详见 [Day 79 记录](records/day79-record.md)。

## Day 80：残差连接 x + F(x)（按当前范围核心完成）

日期：2026-11-27。用户在 `scripts/torch_week12.py` 编写 `day80()`，用 `nn.Sequential` 搭建 `Conv -> BN -> ReLU -> Conv -> BN` 主分支并独立保留 `x` 完成 `out = torch.relu(fx + x)`。过程中排查修复 `Conv2d` 第四个位置参数 `stride` 与 `padding=1` 遗漏及 `out.shape` 笔误，Mac Conda Python 实测输出三个 `torch.Size([2, 16, 56, 56])`，并准确解释第二个 `ReLU` 放在 `+ x` 之后是为了让残差 `fx` 可正可负。详见 [Day 80 记录](records/day80-record.md)。

## Day 81：封装同通道、同尺寸的 BasicBlock（核心完成）

日期：2026-11-28。用户在 `scripts/torch_week12.py` 实现 `BasicBlock(channels)`，通过 `block(x)` 接收每批数据。Windows 实测输入和输出均为 `(2, 16, 56, 56)`。见 [Day 81 记录](records/day81-record.md)。

## Day 82：用 1×1 卷积对齐跳跃分支（核心完成）

用户用 `1×1` 卷积和 BN 实现投影分支。Windows 实测输入为 `(2, 16, 56, 56)`，两条分支和最终输出均为 `(2, 32, 28, 28)`。见 [Day 82 记录](records/day82-record.md)。

## Day 83 残差块的前向与反向传播（按当前范围结束）

用户在同一个函数中实例化两种残差块。Mac 实测投影块对 `(2, 16, 56, 56)` 完成前向和反向传播，输出 `(2, 32, 28, 28)`。同尺寸和奇数高宽分组及逐项梯度检查留作可选补漏。见 [Day 83 记录](records/day83-record.md)。

## Day 84 残差块轻量复盘（已结束）

用户答对奇数高宽的投影块输出形状，随后改用代码理解题，讨论投影分支未参与输出时怎样排查梯度。用户确认结束并开始 Day 85。见 [Day 84 记录](records/day84-record.md)。

## Day 85 串联 ResNet18 的前两个阶段（已完成）

用户在 `scripts/torch_week13.py` 自行实现前两个阶段。Mac 实测从随机入口特征 `(2, 64, 56, 56)` 出发，两个阶段的输出分别为 `(2, 64, 56, 56)` 和 `(2, 128, 28, 28)`。见 [Day 85 记录](records/day85-record.md)。

## Day 86 搭建 ResNet18 的入口（核心完成）

用户在 `scripts/torch_week13.py` 实现 ResNet18 入口，接入前两个残差阶段。Mac 实测最大池化输出 `(2, 64, 56, 56)`，两个残差阶段输出 `(2, 64, 56, 56)` 和 `(2, 128, 28, 28)`。见 [Day 86 记录](records/day86-record.md)。

## Day 87 补齐 ResNet18 的四个残差阶段（核心完成）

用户在 `scripts/torch_week13.py` 中接上 `stage3` 和 `stage4`。Mac 实测四个阶段输出形状均符合预期，最终为 `(2, 512, 7, 7)`。见 [Day 87 记录](records/day87-record.md)。

## Day 88 接上 ResNet18 的分类头（核心完成）

用户在 `scripts/torch_week13.py` 接上自适应平均池化、展平和 29 类线性层。Mac 实测逐层输出 `(2, 512, 1, 1)`、`(2, 512)` 和 `(2, 29)`。见 [Day 88 记录](records/day88-record.md)。

## Day 89 和 Day 90 真实图片反向传播与小样本训练（已完成）

用户在 `scripts/torch_week13.py` 的 `day90()` 合做两天练习。Mac 实测真实图片能完成前向和反向传播，入口卷积和分类层均有有效梯度。同两张图训练 30 步后，交叉熵由 3.990 降至 0.032，两张图的预测均与标签一致。见 [Day 89 记录](records/day89-record.md) 和 [Day 90 记录](records/day90-record.md)。

## Day 91 第十二周收尾（已结束）

用户为两图训练加上训练后的预测输出。Mac 实测随机抽取的一批样本预测为 `[2, 22]`，与同批标签一致。见 [Day 91 记录](records/day91-record.md)。

## Day 92 搭建正式训练集与验证集的 Dataset（核心完成）

用户在 `scripts/character_dataset.py` 实现共用 `CharacterDataset`。Mac 实测完整遍历 3,204 张训练图和 669 张验证图，图片和标签张量符合预期，两份数据各覆盖 29 类。见 [Day 92 记录](records/day92-record.md)。

## Day 93 集中配置 ResNet 训练参数（核心完成）

用户在 `scripts/train_resnet.py` 用字典配置 ResNet 训练。Mac 实测沿用 `for` 循环训练一批，批大小 8 和 4 分别输出 `(8, 29)` 和 `(4, 29)`，两个配置下均完成一次 SGD 参数更新。见 [Day 93 记录](records/day93-record.md)。

## Day 94 跑通正式训练的第一轮（核心完成）

用户在 `scripts/train_resnet.py` 完成基线训练入口。Mac MPS 实测跑完 401 批、3,204 张图，用时 38.228 秒，平均训练 loss 为 3.368345。见 [Day 94 记录](records/day94-record.md)。

## Day 95 根据验证集保存最佳模型（核心完成）

用户在 Windows CUDA 上跑完 20 轮训练与验证。旧 CSV 的 loss 总和已换算成平均值，当前代码直接记录平均值。独立重算确认保存权重的验证 loss 为 1.3763，与第 13 轮的最低值一致。见 [Day 95 记录](records/day95-record.md)。

## Day 96 保存 checkpoint 并续训（核心完成）

用户在 `scripts/train_resnet.py` 接入模型、SGD 和日志恢复。实际 checkpoint 与 CSV 均记录第 1 至第 4 轮，Mac MPS 短测成功从第 5 轮继续训练并追加日志。见 [Day 96 记录](records/day96-record.md)。

## Day 97 独立加载基线模型与曲线查看（已完成）

日期：2026-12-02。用户在 `scripts/train_resnet.py` 顶层抽离 `build_resnet`，并新建独立脚本 `scripts/eval_baseline.py` 加载 40 轮训练保存的最佳权重 `output/model.pth` 遍历全部 669 张验证图片（未读取测试集）。Mac MPS 实测验证平均 loss 为 `1.3067176795`（与 `output/record.csv` 第 32 轮最低记录一致），验证准确率 `72.35%`，将全量样本预测对照保存至 `output/val_result.csv`，并产出 40 轮训练/验证曲线图 `output/baseline_loss_curve.png`。见 [Day 97 记录](records/day97-record.md)。

## Day 98 第十四周休息与收尾（已结束）

日期：2026-12-02。第 14 周正式训练与评估工作已于 Day 97 全部完成。当天梳理并确认了训练每轮验证与独立 `eval_baseline.py` 评估的职责分工，以及训练曲线不必混入模型评估脚本，随后按休息日结束 Day 98。见 [Day 98 记录](records/day98-record.md)。

## Day 99 评估指标与逐类分析（按当前范围核心完成）

日期：2026-12-02。用户在 `scripts/eval_metrics.py` 读取 `output/val_result.csv`，使用 Pandas 统计总体准确率（`0.7235`）、29 个角色各自的精确率/召回率/`F1` 以及 `Macro` 平均（`0.7335 / 0.7285 / 0.7228`），按 `f1` 升序保存至 `output/val_metrics.csv`（交叉验算 29 类结果 100% 准确）。识别出短板前三为 `汐见萤`（`F1=0.400`，低召回）、`gpt娘`（`F1=0.541`，低精确率）和 `三角初华`（`F1=0.577`）。详见 [Day 99 记录](records/day99-record.md)。

## Day 100 验证集混淆矩阵与易混角色定位（已完成）

日期：2026-12-03 至 2026-12-04。用户在 `scripts/eval_confusion.py` 按 `class_id` 顺序生成 29×29 混淆矩阵热力图 `output/val_confusion.png`（非零格标注数字并自动切换黑白字色），并用 `groupby(["人物", "预测"]).size()` 排序列出 Top 10 错认配对。实测定位出 `汐见萤 -> gpt娘`（6）、`高松灯 -> 祐天寺若麦`（6）、`卢帕 -> 海老冢智`（4）、`若叶睦 -> 要乐奈`（4）、`三角初华 -> 和泉朋花`（4）及 GBC 团内互混等集中错误。详见 [Day 100 记录](records/day100-record.md)。

## Day 101 错例整理与图像归因（已完成）

日期：2026-12-04。用户在 `scripts/eval_errors.py` 横向合并验证清单与预测结果，筛出 185 条错例导出 `output/val_errors.csv`（186 行含表头），统计出作品内认错 56 张、作品外认错 129 张，并绘制 8 张抽样错例网格图 `output/val_errors_grid.png`。结合真实错图定位了全身竖图人物偏小模糊、纯背影/遮挡无正脸、强舞台光与特殊造型反差以及跨作品发色配色撞车四类主要原因。详见 [Day 101 记录](records/day101-record.md)。

## Day 102 对照汐见萤的正确与错误样例（已完成）

用户复用 `scripts/eval_errors.py`，对照正确预测与被误认成 gpt娘的汐见萤图片各 3 张。Mac 实测六张均按 `128×128` 显示。错图既有近景也有脸部细节较弱的远景，正确组的白衣黑领带较一致。见 [Day 102 记录](records/day102-record.md)。

## Day 103 数据增强安全边界讨论（按轻量方案结束）

日期：2026-12-06。因水平翻转与子图网格绘图已多次实践，经沟通采用轻量方案，未重复编写预览脚本，在聊天内完成第 16 周动漫人物增强边界核对：用户准确判别 `ColorJitter` 中亮度/对比度相对安全而 `hue` 改色相会破坏发色/瞳色特征，以及 `RandomResizedCrop` 默认 `0.08` 易裁出无意义局部。见 [Day 103 记录](records/day103-record.md)。

## Day 104 基线总结与第 16 周实验定案（已完成）

日期：2026-12-06。用户撰写 `notes/week15&baseline_summary.md` 总结第 14–15 周基线表现（`72.35%` 准确率、过拟合）并独立指出“MyGO/Mujica/梦限大跨作品同画风、AI 同人同作品多画风”的数据本质洞察；同时确定第 16 周待验证改进方向：安全数据增强、正则化/学习率调度以及 `224×224` 输入分辨率。见 [Day 104 记录](records/day104-record.md)。

## Day 105 第十五周休息日（按跳过收尾）

日期：2026-12-06。按用户节奏直接结束第 15 周休息日并进入第 16 周对比实验阶段。见 [Day 105 记录](records/day105-record.md)。

## Day 106 实验防覆盖改造与对照表建立（按当前范围核心完成）

日期：2026-12-06。用户在 `scripts/train_resnet.py` 新增 `exp_name` 配置并将模型、checkpoint、日志 CSV 与曲线图保存路径改为按实验名与设备区分，在 Mac MPS 跑通 1 轮 `day106` 冒烟测试后恢复 `batch_size=16`、`epochs=40` 基准并通过语法检查；在 `scripts/eval_baseline.py` 增加 `model_path` 配置键；新建 `notes/experiment.csv` 登记首条 `week14_mac` 基线成绩（`1.3067 / 72.35% / 0.7228`）。详见 [Day 106 记录](records/day106-record.md)。

## Day 107 读图内存缓存提速与安全数据增强对比实验（已完成）

日期：2026-12-07。用户在 Windows（RTX 5070 Ti）完成读图瓶颈排查并将 `scripts/character_dataset.py` 改为 `128×128` 内存 `uint8` 缓存与 `transform=None` 接口，在 `scripts/train_resnet.py` 仅对训练集接入 `RandomHorizontalFlip(0.5)` + `RandomResizedCrop(128, scale=(0.75, 1.0))` + `ColorJitter(brightness=0.2, contrast=0.2)` 并设 `exp_name="day107aug"`（其余超参控制不变）；应用户要求统一将训练与 4 个评估脚本的输出整理至 `output/<exp_name>/` 目录及 `_<exp_name>_<device>` 命名。Windows CUDA 实跑 40 轮并交叉验算全量 669 张验证集：`best_val_loss = 0.8655`（第 34 轮，基线 `1.3067`）、`val_acc = 79.97%`（`535/669`，基线 `72.35%`）、`Macro-F1 = 0.7973`（基线 `0.7228`），末轮 `train_loss = 0.2361`，过拟合显著缓解且原短板角色（`汐见萤`/`gpt娘`/`三角初华`）均明显回升；结果已登记至 `notes/experiment.csv`，两项理解核对均准确通过。详见 [Day 107 记录](records/day107-record.md)。

## Day 108 正则化与学习率调度对比实验（已完成）

日期：2026-12-07。用户将 `CharacterDataset` 与训练/评估脚本统一接入 `img_size` 参数，在 `scripts/train_resnet.py` 新增 `weight_decay=5e-4`、`CosineAnnealingLR` 学习率余弦衰减与 `bfloat16` `autocast` 提速。保持 `img_size=128` 与 `day107aug` 增强不变在 Mac MPS 跑完 40 轮 `day108reg`（约 11 分钟），交叉验算全量 669 张验证集：`best_val_loss = 0.7888`（较 `day107aug` 下降 `0.0767`）、`val_acc = 80.12%`（`536/669`）、`Macro-F1 = 0.7966`，且第 27–40 轮验证曲线彻底消除后期震荡并稳在 `0.79..0.84`；结果已登记至 `notes/experiment.csv`。详见 [Day 108 记录](records/day108-record.md)。

## Day 109 预训练模型与迁移学习参考对比（已完成）

日期：2026-12-07。用户在独立参考脚本 `scripts/transfer_test.py` 中加载官方 `ResNet18_Weights.DEFAULT` 预训练权重并将分类头改为 29 类，保持 `128×128` 与安全数据增强，在 Mac MPS 上以 `lr=0.002`、`weight_decay=5e-4` 和 `CosineAnnealingLR` 微调 15 轮。独立加载保存的 `output/transfer/model_resnet18_mps.pth` 复核 669 张验证集：`val_loss = 0.3245`、`val_acc = 90.73%`（`607/669`），已记入 `notes/experiment.csv` 作为外部迁移学习参考上限，主线交卷仍保留手写 ResNet。详见 [Day 109 记录](records/day109-record.md)。

## Day 110 Pandas 汇总与实验对比绘图（已完成）

日期：2026-12-08。用户在昨日 Windows 补充完成 `day107aug224`（`0.5649 / 85.95%`）、`day108reg224`（`0.5448 / 84.60%`）和 `transfer_224_cuda`（`0.1891 / 94.6%`）并同步至 `data/experiment.csv` 后，编写 `scripts/plot_experiment.py` 清洗百分比与缺失值、算出相对基线提升 `delta_acc`，并绘制双子图 `output/plot_experiment.png` 区分展示 5 组手写 ResNet 与 2 组预训练参考的准确率与 `best_val_loss`，结合效果与代价讨论了候选模型选择。详见 [Day 110 记录](records/day110-record.md)。

## Day 111 根据验证集确定最终模型并锁定配置（已完成）

日期：2026-12-08。用户补充完成 `day111ls`（训练 `ls=0.1`，标准 `val_loss(ls=0) 0.5703 / 86.70% / Macro-F1 0.8634`）与 `day111`（`ls=0`，`best_val_loss 0.5570 / 85.65% / Macro-F1 0.8541`）两组 60 轮 `224×224` 对比实验并同步至 `data/experiment.csv`；在以 `ls=0` 公平口径复测后，最终改锁全场手写成绩最高的 `day111_ls` 权重至 `output/final/final_resnet18.pth`（SHA-256 与原权重一致），并通过 `scripts/final_json.py` 更新 `configs/model.json`（含权重路径、预处理规格、训练超参、验证指标与 29 类映射）。独立按 `configs/model.json` 加载权重复核全量 669 张验证集（未碰 `test_csv.csv`）得到 `580/669`（`86.6966%`）、`val_loss(ls=0) = 0.5703`，与记录精确一致。详见 [Day 111 记录](records/day111-record.md)。

## Day 112 第十六周休息日（按跳过收尾）

日期：2026-12-08。按用户节奏直接结束第 16 周休息日，准备进入第 17 周最终评估与交付阶段。见 [Day 112 记录](records/day112-record.md)。

## Day 113 对隔离测试集做最终评估，保存指标与混淆矩阵（已完成）

日期：2026-12-09。用户独立编写 `scripts/eval_test.py`，读取 `configs/model.json`（转换 `classes` 字符串键为整数键）并加载锁定权重 `output/final/final_resnet18.pth`（`day111_ls`），以无增强预处理和标准交叉熵（`ls=0`）对全部 667 张隔离测试图（`data/manifests/test_csv.csv`）完成封关评估。实测 `test_loss = 0.5209`、`test_acc = 88.01%`（`587/667`）、`Macro-Precision = 0.8828`、`Macro-Recall = 0.8805`、`Macro-F1 = 0.8790`（29 类全部 `F1 > 0.70`，最低 `河原木桃香 0.7059`、最高 `deepseek娘 1.0`），并将逐张明细 `output/final/final_result.csv`、29 类指标 `output/final/final_metrics.csv` 与 29×29 混淆矩阵 `output/final/final_confusion.png` 归档保存；测试后严格遵守原则未回改模型或调参。详见 [Day 113 记录](records/day113-record.md)。

## Day 114 整理单张图片预测入口，展示角色名称与模型输出分数（已完成）

日期：2026-12-09。用户独立编写基于 FastAPI + Uvicorn 的推理后台 `scripts/api_server.py`（监听 `127.0.0.1:1030`，只读 `configs/model.json` 与 `output/final/final_resnet18.pth`，不依赖数据集 CSV），配合搭建 `web/` Vue 3 + Vite 展示前端（`127.0.0.1:2008`，支持点击/拖拽/粘贴传图、默认 Top-5 与全部 29 位概率分布、底部 29 位角色头像面板）及根目录跨平台一键启动脚本 `run.py`。联调中定位并修复了透明抠图直转 `RGB` 变黑底引起的误判（增加透明底铺白底与透明全身立绘偏上聚焦裁剪，保持单视角推理，实测纯田真奈立绘 `top1 = 0.8300`）。详见 [Day 114 记录](records/day114-record.md)。

## Day 115 整理入口、项目更名与 Web 端增强（已完成）

日期：2026-12-09 ~ 2026-12-10。完成训练/验证/测试/预测四大入口对 `configs/model.json`（`data/models/final.pth`）与 29 类映射的统一核对，修复 CI 与 `environment.yml` 并同步更名仓库与本地环境为 `GirlsBand_resnet`；新增前端手动裁剪、3 标签模型档案（更新 10 组对比图）、`< 35%` 低置信度拒识提示与 GitHub Star 按钮，并接入 `scripts/export_onnx.py` + `onnxruntime-web` 与 `.github/workflows/deploy-pages.yml` 实现 GitHub Pages 纯前端在线推理。详见 [Day 115 记录](records/day115-record.md)。

## Day 116 完善 README、ONNX 轻量化与服务器轻量部署（已完成）

日期：2026-12-10。将浏览器端模型升级为 FP16 存储导出（体积由 `42.68 MiB` 减半至 `21.35 MiB`，669 张验证集精度零损失保持 `86.70%`），补齐历史实验产物并打包 `output/GirlsBand_resnet_models_v1.0.0.zip` 供 Release 归档；完成 [README.md](../../README.md) 文档撰写与 `photos/` 清理；新增零 PyTorch 依赖的 `scripts/api_server_onnx.py` 与 `deploy/` 容器配置、更新 `web/src/App.vue` 支持服务端 `/api/info` 优先探测与 GitHub Pages 自动回退，并完成国内服务器 `agent`（`/home/agent/girlsband-resnet`）Python `.venv` + `systemd` 自启（内存约 `190.1 MB`）及 1Panel OpenResty HTTPS 反向代理（`band.dreamqiu.cn.conf`）部署与严格 TLS 推理实测（`高松灯 95.41%`，`188.30 ms`）。详见 [Day 116 记录](records/day116-record.md)。

## Day 117 撰写项目说明和个人感悟（已完成）

日期：2026-12-10。用户在 [README.md](../../README.md) 中完成完整项目介绍与个人学习历程/感悟撰写，涵盖 17 周从 Python、NumPy / Pandas / Matplotlib 到 PyTorch MLP / CNN / ResNet-18 的学习脉络、交叉熵 loss 与 ResNet 残差网络结构自述、数据与训练/评估方法总结，以及对小样本二创图来源不均和 AI 画风误判局限的分析。详见 [Day 117 记录](records/day117-record.md)。

## Day 118 完善仓库、优化服务器与交付收官（已完成）

日期：2026-12-11。完成 `agent` 服务器并发线程池 + `threading.Lock()` 加固与 OpenResty `/api/predict` 单 IP 限流（`2r/s`，超限 JSON `429`）；更新 `plot_experiment.png` 并同步线上、为 `dreamqiu.cn` 域名底部添加备案号 `鲁ICP备2026040204号-1` 并上线验证，新增 `notes/ai/web.md` 归档 Web 与部署变更记录；完善 `README.md` 徽章与排版、嵌入两张高清演示截图（`docs/web_demo.png`、`docs/web_roster.jpg`）并补全 `requirements.txt` / `environment.yml` 依赖清单，整理 Release `v1.0.0` 发布与后续视频补录。详见 [Day 118 记录](records/day118-record.md)。

## Day 119 第一阶段收官总结与二三阶段总路线制定（已完成）

日期：2026-12-13。作为第 17 周收官日（`7×17=119`），完成第一阶段全面复盘总结并核查服务器 `agent`（2 vCPU / 1.6 GiB RAM / Docker 29.6.1）与 DeepSeek 多模态接口条件；制定 [stage2_3_plan.md](stage2_3_plan.md)（第二阶段 `Day 120–147` 按轻颗粒度争取期末前完成，第三阶段 `3.1`–`3.6` 留待寒假推进），确立 Git 提交全部由用户自行完成，以及 `2026-12-14` 起至期末考结束的 `19:00–21:00` 晚自习 AI 强硬门禁。详见 [Day 119 记录](records/day119-record.md)。

## Day 120 Transformer 核心概念核对与多模态输入（已完成）

日期：2026-12-13。完成 5 题基线核对并梳理端到端 5 幕矩阵流，重点追问并打通因果掩码与 KV Cache、$Q K^T$ 矩阵语义、$W_Q/W_K/W_V$ 维度均分、$1/\sqrt{d_k}$ 严格方差推导、BPE 分词器 vs `nn.Embedding` 查表原理、位置编码三代演进（Learned / 正弦余弦 / RoPE）及 ViT 图片切块多模态输入。详见 [Day 120 记录](records/day120-record.md)。

## Day 121 手写极简 Self-Attention（已完成）

日期：2026-12-14。用户在 `scripts/transformer/self_attention.py` 亲手用 PyTorch 实现缩放点积注意力 $(Q K^T)/\sqrt{d_k}$、上三角因果掩码与 `softmax` 权重，并完成进阶封装 `SampleSelfAttention(nn.Module)`（含 `W_q / W_k / W_v / W_o` 与残差输出 `self.W_o(out) + x`，实测输出 `(2, 4, 16)` 且无 `nan`）。过程中排查掩码误填 `+inf` 致 `nan` 与 `__init__` 隐式引用全局 `T` 的隐患，理清 `B / T / d_model / d_k` 与 `@` 批量矩阵乘语义，并通过 2 道思考题验收。详见 [Day 121 记录](records/day121-record.md)。

## Day 122 OpenCV 安装与图像读写（已完成）

日期：2026-12-15。用户在 `GirlsBand_resnet` 环境安装 `opencv-python`（`5.1.0`），亲手编写并运行 `scripts/opencv/cv_read_write.py` 完成 `cv2.imread` 读图、`cv2.cvtColor(..., cv2.COLOR_BGR2RGB)` 通道转换、`cv2.imwrite` 写图与 `np.fromfile + cv2.imdecode` 中文路径读图，生成 `output/opencv/day122.png` 与 `day122_vs.png`，并厘清 PIL `(W, H)` 与 OpenCV `(H, W, C)` 维度顺序及 BGR/RGB 通道转换要求。详见 [Day 122 记录](records/day122-record.md)。

## Day 123 OpenCV 缩放与 ROI 裁剪（已完成）

日期：2026-12-15。用户将 OpenCV 练习统一整合至 `scripts/opencv/cv.py`（`day122()` 与 `day123()`），在 `day123()` 中跑通 `shape[:2]`、固定尺寸 `(224, 224)` 与按比例 `fx=0.5, fy=0.5` 缩放及 `img[y1:y2, x1:x2]` ROI 切片与 1×4 对比输出；思考题准确写出切片写法，并重点厘清 `img.shape`（先高后宽）与 `cv2.resize(img, (W, H))`（先宽后高）的顺序差异。详见 [Day 123 记录](records/day123-record.md)。

## Day 124 OpenCV 绘制边框与英文标签（已完成）

日期：2026-12-16。用户在 `scripts/opencv/cv.py` 新增 `day124()`，完成 `canvas = img.copy()`、模拟人物边框 `cv2.rectangle(..., 2)`、`cv2.getTextSize` 测量、实心文字背景条 `cv2.rectangle(..., -1)` 与 `cv2.putText(..., cv2.LINE_AA)` 英文标签并保存 `output/opencv/day124_bbox.png`。过程中排查误转 RGB 再 `imwrite` 导致的偏色及坐标写串问题，明确 BGR 全链路一致规则与矩形左上右下/文字左下坐标原点，并通过 2 道思考题验收。详见 [Day 124 记录](records/day124-record.md)。

## Day 125 OpenCV 进阶可视化与工具函数封装（已完成）

日期：2026-12-16。用户在 `scripts/opencv/cv.py` 封装 `read_image`、`draw_box_cn`（OpenCV 边框 + PIL `msyh.ttc` 中文标签与自适应底色条）和 `apply_mask`（`cv2.addWeighted` 半透明掩膜叠加），串联输出 `output/opencv/day125_bbox.png`；梳理 `ndarray`/BGR 与 `PIL.Image`/RGB 双步互转规则，排查 `draw` 误传与 `apply_mask` 覆盖前序画框问题，并通过 2 道思考题验收。详见 [Day 125 记录](records/day125-record.md)。

## Day 126 第十八周轻量复盘（已完成）

日期：2026-12-17。完成第 18 周（Transformer 核心概念与 `SampleSelfAttention(nn.Module)` 手写 + OpenCV 读写/缩放/裁剪/中文绘制/掩膜叠加工具封装）轻量复盘。通过 3 题快问快答复核：再次巩固 NumPy 形状/切片先高后宽 `(y, x)` 与 OpenCV 函数参数先宽后高 `(x, y)` 的顺序差异，并准确答出 BGR/RGB 转换边界与因果掩码填 `-inf` 的数学原因，第 18 周正式收官。详见 [Day 126 记录](records/day126-record.md)。

## Day 127 YOLO 环境安装与首次推理（已完成）

日期：2026-12-17。在 `GirlsBand_resnet` 环境安装 `ultralytics 8.4.244`（保持 `torch 2.14.1+cu130` CUDA 完好）；用户亲手编写 `scripts/yolo/YOLO_basic.py`，用 `yolo11n.pt` 对 5 人乐队合照 `data/raw/millsage.webp` 完成首次检测推理并输出 `output/yolo/day127_result.png`（5 位角色均检出 `person`，并直观观察到低置信度 `0.26` 重叠框），同时通过 2 道思考题验收。详见 [Day 127 记录](records/day127-record.md)。

## Day 128 解析 YOLO 输出数据结构（已完成）

日期：2026-12-17。用户在 `scripts/yolo/YOLO_basic.py` 新增 `day128()`，解析 `boxes.xyxy`（`(5, 4)`）、`boxes.conf`（`cuda:0`）与 `boxes.cls`，用 `map(int, ...)` 逐框提取坐标/宽高/类别名并统计 `person` 且 `conf >= 0.5` 的数量（`4`，直观定位贝斯遮挡低置信度 `0.2645` 框），厘清 `int` 转换、`cuda:0` 张量转 NumPy 需先 `.cpu()` 及 Python `and` vs `&` 区别。详见 [Day 128 记录](records/day128-record.md)。

## Day 129 YOLO + OpenCV 自定义绘制与阈值过滤（已完成）

日期：2026-12-19。用户在 `scripts/yolo/YOLO_basic.py` 新增 `day129()` 与 `draw_yolo()`，跨目录复用 `scripts/opencv/cv.py` 的 `read_image` 与 `draw_box_cn` 为 5 人乐队合照绘制多色边框与中文置信度标签并输出 `output/yolo/day129.png`；排查修复 `cls_id == "person"` bug，厘清推理确定性、单次低阈值推理复用的性能意义及高低阈值漏检/误检权衡。详见 [Day 129 记录](records/day129-record.md)。

## Day 130 动漫人物 / 头部检测模型选型验证（已完成）

日期：2026-12-19。下载 DeepGHS `anime_person_n.pt`（`v1.1_n`，`5.9 MB`）与 `anime_head_n.pt`（`v2.0_n_yv11`，`5.3 MB`）至 `data/models/`；用户在 `scripts/yolo/YOLO_basic.py` 新增 `day130()` 完成 3 模型 × 3 图横向实测：`coco_person` 在 5 人合照漏检贝斯手（4 框）、`anime_person` 检出 5 框但重叠大、**`anime_head` 检出 5 框零重叠且最稳（`0.88–0.90`）**。正式锁定 `anime_head_n.pt` 接后续 ResNet-18 识别（保留 `anime_person_n.pt` 供后续 SAM 按需使用），并更新晚自习门禁为周日至周四 `19:00–21:00`。详见 [Day 130 记录](records/day130-record.md)。

## Day 131 打通「单框裁剪 → ResNet-18 识别」（已完成）

日期：2026-12-20。用户亲手编写 `scripts/yolo_resnet.py`，首次打通 `anime_head_n.pt` 单框检测 → OpenCV 切片裁头 → 对齐 `configs/model.json` 预处理（`BGR2RGB` + `224` + `CHW` + `/255.0`）→ 第一阶段手写 `ResNet-18`（`data/models/final.pth`），成功将全身立绘 `millsage_hotaru_001.webp` 识别为 **`汐见萤`**；排查 `[0]`、字符串键与 `probs` 索引问题，并理清推理 batch `(1, 3, 224, 224)` 与 `labels` 边界。详见 [Day 131 记录](records/day131-record.md)。

## Day 132 实现多人物同框自动识别流水线（已完成）

日期：2026-12-22。用户升级 `scripts/yolo_resnet.py`（封装 `predict_crop()`、防越界/空图保护、低置信度 `< 0.35` 拒识），在 5 人乐队合照 `data/raw/millsage.webp` 上输出 `output/yolo/resnet.png`，**5 位成员 5/5 全部识别正确且零重叠**（琴平凪 `0.67`、滨崎茉幌 `0.74`、汐见萤 `0.57`、和泉朋花 `0.92`、伊泽枣 `0.96`），正式补齐第一阶段多人识别短板；厘清 `img` 裁图/`canvas` 画框原则、`softmax(...)[0]` 与 `torch.stack` 批量推理写法。详见 [Day 132 记录](records/day132-record.md)。

## Day 133 第十九周轻量复盘（已完成）

日期：2026-12-22。完成第 19 周（`ultralytics` 安装、`boxes` 解析、自定义中文绘制、3 模型横向选型锁定 `anime_head_n.pt`、`YOLO + ResNet-18` 多人同框 **5/5 全中**）轻量复盘。通过 3 题快问快答复核，巩固头部检测选型理由、CUDA 张量 `.cpu().numpy()`、`img/canvas` 分离与 `max/min` 防越界保护，第 19 周正式收官。详见 [Day 133 记录](records/day133-record.md)。

## Day 134 SAM 环境准备与最小推理（已完成）

日期：2026-12-23。直接复用 `ultralytics 8.4.244` 内置 `SAM` 加载 `data/models/sam2.1_t.pt`（`74.5 MB`），用户在 `scripts/sam/sam_basic.py` 以中心前景点提示跑通 `millsage_hotaru_001.webp` 像素分割并输出 `output/sam/day134.png`（得分 `0.84`，`masks=(1, 1461, 696)` `bool`，峰值显存仅 `481.8 MB`）。排查 `ouput` 静默写失败，明确 `(N, H, W)` 第 1 维为掩膜数。详见 [Day 134 记录](records/day134-record.md)。

## Day 135 Point Prompt 多点正负提示练习（已完成）

日期：2026-12-24。用户在 `scripts/sam/sam_basic.py` 完成 `day135_A/B/C()` 三组点提示对比（`millsage.webp`）：单前景点未命中主体、双前景点精准抠出中央汐见萤（`0.95`）、叠加贝斯琴身背景负点 `0` 排除干扰（`0.94`），并用 `cv2.circle` 可视化提示点；掌握联合点提示 `points=[pts], labels=[lbls]` 嵌套规则并通过思考题验收。详见 [Day 135 记录](records/day135-record.md)。

## Day 136 Box Prompt 框提示与掩膜数据结构（已完成）

日期：2026-12-24。用户在 `scripts/sam/sam_basic.py` 新增 `day136()`，排查 `boxes` vs `bboxes` 后跑通框提示分割 `output/sam/day136.png`，提取 `shape=(1050, 1486), dtype=bool, 像素=201548, 占比=12.92%, IoU=0.954`；厘清 `mask.mean()`（前景占比）及双框输出 `(2, H, W)` 顺序。详见 [Day 136 记录](records/day136-record.md)。

## 当前接续点

正式选题为“动漫人物识别”。Day 42 休息日未记为已进行。Day 64 Conv2d 核心练习已完成，Day 65 已补记逐层观察和展平练习。Day 66 至 Day 69 按实际范围核心完成，Day 70 轻量复盘已结束。Day 71 至 Day 76 已完成 29 类正式数据集收集、清洗、同源分组、划分与三大库分析，定稿数据集为 4,540 张、29 类、4,437 个 `group_id`（`train/val/test = 3,204 / 669 / 667`）。Day 77 第十一周轻量复盘与数据封版已结束。Day 78 卷积维度复核、Day 79 `BatchNorm` 状态切换、Day 80 残差连接和 Day 81 同尺寸 `BasicBlock` 均已完成。Day 82 投影分支核心完成。Day 83 按当前练习范围结束，Day 84 轻量复盘已结束。Day 85 已完成前两个残差阶段的串联。Day 86 已搭建并验证 ResNet18 的入口。Day 87 已补齐四个残差阶段。Day 88 已接上全局平均池化和 29 类分类层。Day 89 和 Day 90 合做，已通过真实图片的反向传播和小样本训练检查。Day 91 已验收训练后预测。Day 92 已实现并完整遍历正式训练集与验证集。Day 93 的训练参数已通过单批验证。Day 94 已在 Mac MPS 上跑完正式训练一轮。Day 95 已接入验证、最佳模型保存和每轮日志。Day 96 已保存并验证恢复训练状态。Day 97 已通过独立评估脚本复现验证 loss `1.3067`（准确率 `72.35%`）、导出验证预测结果并保存 40 轮训练/验证曲线。Day 98 第十四周休息与职责梳理已结束。Day 99 已完成总体 `accuracy` 与 29 类 `precision`/`recall`/`F1` 评估并导出 `output/val_metrics.csv`。Day 100 已绘制 29×29 混淆矩阵并定位 Top 10 易混配对。Day 101 已导出 185 条错例清单与网格图并完成错误归因。Day 102 已完成汐见萤的正确与错误样例对照。Day 103 已按轻量方案确认数据增强安全边界。Day 104 已完成基线总结并敲定第 16 周对比实验方向，Day 105 休息日跳过收尾。Day 106 已完成防覆盖输出改造与对比表。Day 107–109 已完成安全增强、`weight_decay` + 余弦退火、`224×224` 及预训练参考 7 组完整对比，Day 110 已用 Pandas 与 Matplotlib 完成汇总可视化与效果/代价分析。Day 111 已完成最终手写模型锁定（`day111_ls` -> `output/final/final_resnet18.pth` 与 `configs/model.json`）并独立复核验证集 `86.70%`（`580/669`、`val_loss(ls=0)=0.5703`，严守未碰 `test_csv.csv`）。Day 112 休息日按跳过收尾。Day 113 已完成隔离测试集 667 张封关评估（`test_loss = 0.5209`、`test_acc = 88.01%`、`Macro-F1 = 0.8790`）并保存指标与混淆矩阵至 `output/final/`。Day 114 已完成单张图片预测后台 `scripts/api_server.py`、Vue 3 + Vite Web 前端 `web/` 及一键启动脚本 `run.py` 并联调通过。Day 115 已完成四端入口与配置核对、仓库/环境更名 `GirlsBand_resnet`、前端裁剪与模型档案增强及 GitHub Pages ONNX 静态部署。Day 116 已完成 ONNX FP16 减半导出、历史模型 Release 归档包、`README.md` 撰写，以及国内服务器 `agent` 轻量 ONNX Runtime + `systemd` + 1Panel HTTPS 反代上线验证（待公网 DNS 切换 `band.dreamqiu.cn -> 47.101.204.246`）。Day 117 已完成项目完整说明、技术原理自述、个人学习感悟与模型局限总结。Day 118 已完成国内服务器并发加固与限流、线上图表与备案号同步、Web 变更记录归档及仓库最终完善（徽章、实景截图、依赖清单与 Release 规划）。Day 119 已完成（第 17 周第一阶段正式收官，定稿 `stage2_3_plan.md` 与晚自习 `19:00–21:00` 门禁规则）。Day 120 已完成（Transformer 端到端矩阵流、Tokenizer/Embedding、位置编码三代演进、因果掩码与 KV Cache、$QK^T/\sqrt{d_k}$ 方差推导及 ViT 多模态输入核对）。Day 121 已完成（在 `scripts/transformer/self_attention.py` 亲手实现缩放点积注意力、上三角因果掩码并封装 `SampleSelfAttention(nn.Module)` 含输出投影与残差连接，排查 `+inf` 致 `nan` 与作用域 `T` 隐患并完成思考题验收）。Day 122 已完成（安装 `opencv-python` `5.1.0`，在 `scripts/opencv/cv_read_write.py` 跑通 `imread`/BGR→RGB/`imwrite` 及中文路径 `fromfile+imdecode`，明确 `(H,W,C)` 与 BGR/RGB 规则）。Day 123 已完成（整合至 `scripts/opencv/cv.py` 的 `day123()`，跑通 `shape[:2]`、固定/按比例 `cv2.resize` 与 `img[y1:y2, x1:x2]` ROI 切片，厘清 NumPy 先高后宽与 OpenCV 参数先宽后高的区别）。Day 124 已完成（在 `scripts/opencv/cv.py` 的 `day124()` 中完成 `img.copy()`、矩形边框、`cv2.getTextSize` + 实心文字背景条与 `cv2.putText` 抗锯齿英文标签并保存正常 BGR 效果图，厘清 BGR 存图与矩形左上右下/文字左下坐标约定）。Day 125 已完成（在 `scripts/opencv/cv.py` 封装 `read_image`、`draw_box_cn`（OpenCV + PIL `msyh.ttc` 中文标签与自适应底色条）与 `apply_mask`（`cv2.addWeighted` 半透明掩膜叠加）并串联输出，厘清 `ndarray`/BGR 与 `PIL.Image`/RGB 双步互转并通过思考题验收）。Day 126 第十八周轻量复盘已完成（通过 3 题快问快答复核并再次巩固 NumPy 先高后宽与 OpenCV 参数先宽后高、BGR/RGB 边界及因果掩码 `-inf` 原理，第 18 周收官）。Day 127 已完成（安装 `ultralytics 8.4.244` 且 `torch 2.14.1+cu130` CUDA 完好，亲手编写 `scripts/yolo/YOLO_basic.py` 用 `yolo11n.pt` 跑通 5 人乐队合照检测并输出 `output/yolo/day127_result.png`，完成思考题验收）。Day 128 已完成（在 `scripts/yolo/YOLO_basic.py` 新增 `day128()`，提取 `boxes.xyxy`/`conf`/`cls` 与类别名并统计 `conf>=0.5` 过滤结果，厘清 `int` 坐标转换、`cuda:0` 转 NumPy 需先 `.cpu()` 及 Python `and` vs `&` 区别）。Day 129 已完成（在 `scripts/yolo/YOLO_basic.py` 新增 `day129()` 与 `draw_yolo()`，跨目录复用 `read_image` 与 `draw_box_cn` 完成 5 人合照多色边框与中文置信度标签绘制，排查 `cls_id == "person"` 并厘清推理确定性与阈值权衡）。Day 130 已完成（对比 `coco_person` / `anime_person` / `anime_head`，正式锁定 `anime_head_n.pt` 作为 ResNet-18 角色识别前端，5 人合照 `5/5` 零重叠 `0.88–0.90`）。Day 131 已完成（在 `scripts/yolo_resnet.py` 首次打通 `anime_head_n.pt` 裁头 → `configs/model.json` 预处理 → 手写 `ResNet-18` 识别，精准输出 `汐见萤`）。Day 132 已完成（在 `scripts/yolo_resnet.py` 实现多人同框识别流水线，`output/yolo/resnet.png` 在 `millsage.webp` 上 **5/5 全中**）。Day 133 第十九周轻量复盘已完成（通过 3 题快问快答复核，巩固头部检测选型、`.cpu().numpy()`、`img/canvas` 分离与防越界保护，第 19 周收官）。Day 134 已完成（复用 `ultralytics` 内置 `SAM` 加载 `sam2.1_t.pt`，跑通中心前景点像素分割，峰值显存 `481.8 MB`，`masks=(1, 1461, 696)` `bool`）。Day 135 已完成（在 `scripts/sam/sam_basic.py` 完成 `day135_A/B/C` 三组点提示对比：单点空掩膜、双前景点 `0.95` 抠出汐见萤、加负点 `0` 排干扰 `0.94`，掌握 `points=[pts]` 嵌套规则）。Day 136 已完成（在 `scripts/sam/sam_basic.py` 的 `day136()` 跑通 `bboxes` 框提示分割，`IoU=0.954`、占比 `12.92%`，厘清 `mask.mean()` 与 `(2, H, W)`）。下一项为第 20 周 **Day 137**（SAM 掩膜可视化与抠图练习：复用 `apply_mask` 叠加半透明轮廓与透明底抠图）。

第一周路径检查、统计复用、输出排除与跨工作目录运行已完成；用户已写 week 1.md 学习总结，完整使用说明按用户要求后续补充，不阻塞当前学习。

第一周核心收尾完成；Day 8 按用户调整范围结束，Day 9 至 Day 17 按已记录范围完成，Day 18 跳过，Day 19 核心完成。Day 20 部分实现后由用户结束，未通过部分已归档，不强制补修。Day 21 聊天内轻量复盘已按用户要求结束，Day 22 NumPy 核心练习已完成，Day 23 五项新练习已完成，Day 24 至 Day 27 核心完成，Day 28 轻量复盘已结束，Day 29、Day 30 Pandas 核心练习完成，Day 31、Day 32 按用户指定的当前范围结束，Day 33、Day 34 核心练习完成，Day 35 复盘已结束，Day 36 至 Day 38 按现有范围结束，Day 39 核心完成，Day 40、Day 41 按现有范围结束，Day 43 至 Day 47 按现有范围结束，Day 48 核心完成，Day 49 休息结束，Day 50 至 Day 55 核心完成。Day 56 复盘已结束，Day 57 Dataset 核心完成。Day 58 DataLoader 已完成。Day 59 按当前范围结束，Day 60 已完成，Day 61 至 Day 62 核心完成，Day 63 轻量复盘已结束，Day 64 核心完成，Day 65 已补记逐层观察和展平练习，Day 66 核心完成，Day 67 按用户调整范围核心完成，Day 68 至 Day 69 核心完成，Day 70 轻量复盘已结束。Day 71 至 Day 82 已完成，Day 83 按当前范围结束。Day 84 轻量复盘已结束，Day 85 动手练习已完成。Day 86 核心完成。Day 87 核心完成。Day 88 核心完成。Day 89 和 Day 90 已完成，Day 91 已结束，Day 92 核心完成，Day 93 核心完成，Day 94、Day 95 核心完成，Day 96 核心完成，Day 97 已完成，Day 98 已结束，Day 99 按当前范围核心完成，Day 100 已完成，Day 101 已完成，Day 102 已完成，Day 103 按轻量方案结束，Day 104 已完成，Day 105 跳过收尾，Day 106 按当前范围核心完成，Day 107 已完成，Day 108 已完成，Day 109 已完成，Day 110 已完成，Day 111 已完成，Day 112 跳过收尾，Day 113 已完成，Day 114 已完成，Day 115 已完成，Day 116 已完成，Day 117 已完成，Day 118 已完成，Day 119 已完成，Day 120 已完成，Day 121 已完成，Day 122 已完成，Day 123 已完成，Day 124 已完成，Day 125 已完成，Day 126 轻量复盘已完成，Day 127 已完成，Day 128 已完成，Day 129 已完成，Day 130 已完成，Day 131 已完成，Day 132 已完成，Day 133 轻量复盘已完成，Day 134 已完成，Day 135 已完成，Day 136 已完成，下一项 Day 137。任务验收通过后默认自动结算；不替写核心代码，不提交、推送。
