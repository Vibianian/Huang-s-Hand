# Huang's Hand - 学术论文风格迁移工具

基于黄建永老师团队SCI论文分析提炼的学术写作风格迁移工具。

## 功能

- **中译英**：将中文内容翻译为英文学术论文风格
- **风格润色**：将英文改写为符合目标导师/期刊的风格
- **多场景支持**：论文正文、摘要、基金申请书、审稿回复

## 适用场景

- 撰写SCI论文需要润色
- 将中文摘要翻译为英文
- 回复审稿意见需要正式表达
- 写作基金申请书需要英文版

## 安装方法

### 方法1：从源安装（推荐）

将本文件夹复制到 Claude Code 的 skills 目录：

```bash
# 复制到 document-skills 插件目录
cp -r huangss_hand ~/.claude/plugins/cache/anthropic-agent-skills/document-skills/3d5951151859/skills/
```

### 方法2：手动安装

1. 克隆本仓库到本地
2. 复制 `huangss_hand` 文件夹到你的 Claude Code skills 目录：
   - Windows: `C:\Users\<用户名>\.claude\plugins\cache\anthropic-agent-skills\document-skills\3d5951151859\skills\`
   - Mac/Linux: `~/.claude/plugins/cache/anthropic-agent-skills/document-skills/3d5951151859/skills/`

## 使用方法

### 触发方式

当你说以下内容时，skill会自动触发：
- "翻译"、"润色"、"风格"、"改写"
- "学术论文"、"摘要"、"审稿回复"、"基金申请"
- 直接要求用特定风格改写

### 工作模式

1. **一次性处理**：直接输出润色后的完整内容
2. **交互式修改**：逐句对比，让用户选择是否接受修改

## 风格特征

基于9篇SCI论文（Nature Communications, Cell, Composites Part B等）分析得出：

### 句式特点
- 广泛使用被动语态
- 复杂句式（although, whereas, however）
- 常用 "Here, we develop/demonstrate..." 开头

### 高频动词
- demonstrate, achieve, develop, investigate
- exhibit, indicate, show, reveal

### 过渡词
- however (20次), whereas (14次), therefore (13次), thus (16次)

详见 [style_guide.md](references/style_guide.md)

## 文件结构

```
huangss_hand/
├── SKILL.md              # 主skill文件
├── references/
│   └── style_guide.md   # 详细风格指南
└── scripts/
    └── analyze_style.py  # 风格分析脚本
```

## 扩展风格

如需分析新的参考文档，可运行：

```bash
python scripts/analyze_style.py /path/to/papers/
```

## 注意事项

- 本skill基于黄建永老师团队论文分析，适用于生物医用材料、力学生物学领域
- 翻译/润色结果仅供参考，建议结合具体期刊要求调整
- 保持科学准确性，修改不应改变原意

## License

MIT License

## 作者

Vibiania

## 更新日志

- 2025-03-16: 初始版本，基于9篇SCI论文分析
