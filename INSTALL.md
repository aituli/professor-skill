# 安装指南 / Installation Guide

## 系统要求 / Requirements

- OpenClaw >= 1.0.0
- Python 3.8+ (用于专业匹配工具)

## 安装步骤 / Installation Steps

### 1. 复制 Skill 文件

```bash
# 复制到 OpenClaw workspace
cp -r professor-skill ~/.openclaw/workspace/skills/
```

### 2. 验证安装

```bash
# 检查文件结构
ls -la ~/.openclaw/workspace/skills/professor-skill/

# 测试专业匹配器
python3 ~/.openclaw/workspace/skills/professor-skill/tools/discipline_matcher.py "Python代码问题"
```

### 3. 配置 OpenClaw

OpenClaw 会自动识别 `~/.openclaw/workspace/skills/` 目录下的 Skill。

重启 OpenClaw 或重新加载配置：

```bash
openclaw reload
```

## 使用方法 / Usage

### 基本使用

```
# 切换到特定专业
切换到计算机教授
切换到经济学教授

# 直接提问
/professor 计算机 帮我看这段代码
/professor 经济 解释通货膨胀
```

### 模式切换

```
切换到教学模式
切换到评审模式
切换到导师模式
```

### 查看专业列表

```
/professor list
/professor 列表
```

## 故障排除 / Troubleshooting

### Skill 未识别

检查文件位置是否正确：
```bash
ls ~/.openclaw/workspace/skills/professor-skill/SKILL.md
```

### 专业匹配器无法运行

检查 Python 版本：
```bash
python3 --version
```

## 更新 / Update

```bash
cd ~/.openclaw/workspace/skills/professor-skill
git pull  # 如果使用 git
```

或重新复制最新版本。

---

*Last Updated: 2026-04-13*
