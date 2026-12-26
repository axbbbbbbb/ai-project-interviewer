# AI 项目面试官 · AI Project Interviewer

让 Codex 读懂指定项目，再围绕你的贡献、系统取舍和故障处理逐题追问。适合 AI 应用、RAG、Agent 和后端开发岗位。

## 五分钟上手

将 [技能目录](skills/ai-project-interviewer) 整体复制到 Codex 用户技能目录下，保留 ai-project-interviewer 这一层。默认路径为 `~/.codex/skills/ai-project-interviewer/SKILL.md`。如果设置了 CODEX_HOME，使用其下的 skills 目录。已存在同名技能时先对比版本。开启新会话，在本仓库中输入以下任一请求。

```text
$ai-project-interviewer 根据 examples/project.md 模拟一场后端实习面试。每次只问一题，最后统一评分。
```

```text
$ai-project-interviewer 阅读我指定的项目源码和简历，重点追问 RAG 引用、Agent 的工具边界与故障恢复。答完一题就点评。
```

```text
$ai-project-interviewer 给当前项目出 12 道工程题，每题 2 道追问，生成离线 HTML 自测题库。
```

```text
$ai-project-interviewer 复盘刚才的面试，列出没有证据的说法，改写我最薄弱的一道回答，再给我一道变式练习。
```

## 追问示例

**面试官**　预约接口告诉用户“已接收”，提醒就一定送到了吗？

**候选人**　没有。后台任务会从内存队列里消费消息。

**面试官**　如果接口已经返回，后台还没取到消息，进程此时重启，用户会看到什么？

如果候选人已解释过重启风险，下一问可以改成“外部服务已投递、本地记录还没写入，怎样判断能否重试？”

## 离线示例

[练习项目](examples/project.md) · [结构化样例](examples/bank.json) · [HTML 成品](examples/demo.html)

下载并用浏览器打开 HTML，即可练习 3 道主问题和 6 道追问。模拟面试与评分由宿主模型完成。导出助手只做校验、转义和排版，使用 Python 3.9 及以上版本，无第三方依赖。在仓库根目录执行以下命令可生成新页面并运行测试。

```sh
python skills/ai-project-interviewer/scripts/render_bank.py examples/bank.json practice.html
python -m unittest discover -s tests
```

## 评测和隐私

普通练习默认 5 道主问题，每次只提一个问题。支持随时结束、跳过或请求提示。评分分别考察业务贡献、数据流、选型、可靠性和验证。未覆盖的能力不打分，具体规则见[复盘量表](skills/ai-project-interviewer/references/review.md)。

在有权使用的项目上练习。模型能否读到资料取决于宿主的权限和数据处理方式。使用脱敏副本，分享题库前核对其中的项目路径、指标和个人分工。示例全部虚构。
