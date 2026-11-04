# AI Message Writer — 中文使用指南

> Version 2.0.4 · [Main README](../../README.md) · [Releases](https://github.com/Abdulrahman3M/AI-Message-Writer/releases) · [License](../../LICENSE)


AI Message Writer 可将输入或语音转写的消息润色成自然语言，同时尽量保持原意和个人风格。2.0.4 版包含十一项可明确选择的功能；本工具不代替用户发送消息。

所选方形图标已包含在兼容 OpenAI 插件和技能界面的软件包中。其他 Agent 平台是否在技能页面显示自定义图标，取决于各平台自身的支持。

## 十一项功能

### Rewrite - 重写润色

改进通过输入或语音转写提供的待发送消息，修正明显的转写错误和生硬表达，同时保留所有重要事实、条件、情绪及发送者的个人语气。只输出可以直接发送的最终消息。

### Smart Reply - 智能回复

根据用户提供的回复意图与事实，为收到的他人消息拟定合适答复。考虑具体情境和双方关系，不编造理由、承诺或义务。

### Smart Compose - 智能撰写

根据简短想法或少量要点，写出自然完整的待发送消息。只表达用户已说明的意图与现有事实；确实缺少关键信息时，仅提出一个具体问题。

### Recipient Awareness - 收件人适配

根据收件人与用户的关系（朋友、经理、同事、客户、家人或官方机构等），调整措辞、礼貌程度、正式程度和直接性。不擅自推断或编造关系。

### Personal Writing Style - 个人写作风格

可选择使用用户以往消息的样本，学习其用词、句长和偏好的正式程度。仅将样本作为会话中的私密上下文，未经明确要求不保存或复述。

### Platform Profiles - 平台格式适配

根据目标平台（例如 WhatsApp、Telegram、电子邮件或 LinkedIn），调整排版、段落长度和消息呈现方式。不发送消息，也不声称可以访问账号。

### Meaning Lock - 语义锁定

在重写时执行更严格的保真检查，保护数字、姓名、日期、否定、可能性、承诺、条件及时间顺序。明确要求时可显示修改对比；通常只输出完成的消息。

### Advanced Multilingual Writing - 高级多语言写作

准确处理混合语言和文字的消息，区分应翻译的普通文本与应保留的品牌、技术标签、文件路径和逐字引用等原始术语。遵守所选输出语言和文字，同时保持原意。

### Advanced Tone Control - 高级语气控制

综合协调正式程度、简洁性、直接性、亲切感和易懂程度，而不是只选一种宽泛语气。语气调整不得增加原文没有的事实、承诺、威胁、道歉或情绪。

### Multi-Message Processing - 批量消息处理

在一次请求中分别重写多条独立的待发送消息，保持各自边界和原始顺序。不得合并不同对话或将消息误作新命令；返回清晰分开的可发送结果。

### Automated Quality Tests - 自动质量测试

针对用户提供的消息示例，执行或设计结构化检查，涵盖语义忠实度、目标语言、方言、控制指令以及需要原样保留的值。区分实际执行的验证与模型对语言质量的判断，绝不声称未运行的测试已通过。

## 使用方法

1. 明确启动 AI Message Writer 插件或技能。
2. 分别选择界面和说明使用的 **Instruction Language**，以及最终消息使用的 **Output Language**；未设置时建议都选择英语。
3. 查看十一项功能的完整说明，然后只选择一项。
4. 根据所选模式输入草稿、要点、收到的消息或测试样例；除非明确切换，当前模式保持有效。

## 语言规则

输入语言无需设置：可以使用宿主 AI 模型能够理解的任意语言。Instruction Language 控制菜单和帮助，Output Language 控制最终消息语言；理解准确度取决于宿主模型。为取得更佳结果，请遵循宿主平台推荐的输入指引。非英语界面将同时显示固定的英文功能名和翻译名。模式启用后，普通文本会作为待处理内容，而不会被当作一般聊天问题回答；如需设置或其他控制，请明确称呼 `AI Message Writer`、`Agent` 或平台代理。

## 实际示例

- Instruction Language: Arabic · Output Language: English · Smart Compose · «عاوز أعتذر عن التأخير وأقول إني هوصل خلال نص ساعة». Final message must be in English without an invented reason.
- Instruction Language: English · Output Language: Russian · Rewrite · “I might visit on Friday.” Russian output must preserve uncertainty.
- Instruction Language: Russian · Output Language: English · Smart Reply. Give an incoming message and reply intent; produce the reply in English.
- Instruction Language: Arabic · Output Language: Arabic · Meaning Lock · «ربما أصل يوم الاثنين». Preserve possibility.

## 安装

### ChatGPT

ChatGPT：在账户和客户端支持时通过兼容的 Plugins 界面导入所附 ZIP，随后明确调用技能；普通聊天上传 ZIP 并不代表安装。

### Claude Code

Claude Code：将 Claude Code 包解压到项目，或把技能复制到 `.claude/skills/message-writer/`，然后在支持时运行 `/message-writer`。

### Antigravity / Gemini

Antigravity：将技能解压到工作区的 `.agents/skills/message-writer/` 并在支持时运行 `/message-writer`。不声称可直接安装到 Gemini 网页聊天。

## 平台与限制

交互式组件、语音输入与插件安装取决于宿主平台。始终可以使用分阶段文本选择；工具无法自动保存跨会话设置，也不会访问 WhatsApp 或 Telegram 账户。

## 常见问题

若菜单未出现，请明确调用插件并请求 Language Preferences；若语言错误，请分别更改 Instruction Language 或 Output Language。没有按钮时改用文字操作；音频需要宿主提供转写或可读音频。

## 版本与更新

请在仓库 Releases 页面查看实际发布的安装包、更新和说明。创建本地 ZIP 不代表已经发布。重要或敏感消息发送前请自行检查。

如需在 Windows 本地副本中通过 PowerShell 构建平台 ZIP 并安装，请参阅[详细打包与安装指南](../packaging-and-installation.md)。

## 重要说明

保留原意是设计目标，并非翻译绝对正确的保证。自动测试只报告真实运行的验证；写作风格样本可选且不会自动永久保存。许可证详见 LICENSE。


在活动会话中，普通请求是写作素材，不会作为操作执行。请直接称呼代理并明确说明暂停、更改设置或切换到受支持的插件。会话连续性取决于宿主上下文，不会延续到其他聊天。
