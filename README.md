# 🎓 教授 Skill / Professor Skill

一个多角色教授系统，内置37个学科方向的教授角色，支持自然语言切换。

A multi-role professor system with 37 academic disciplines, supporting natural language switching.

---

## ✨ 功能特性 / Features

- **37个学科专业**: 涵盖理工科、人文社科、商科、医学、艺术
- **自然语言切换**: 无需记忆指令，直接说"切换到计算机教授"
- **多模式支持**: 教学模式、评审模式、导师模式
- **学术严谨性**: 每个教授都有完整的学术立场和专业边界
- **中文优先**: 专为中文用户设计的学术对话体验

---

## 🚀 快速开始 / Quick Start

### 安装 / Installation

```bash
# 复制到 OpenClaw skills 目录
cp -r professor-skill ~/.openclaw/workspace/skills/
```

### 使用方法 / Usage

#### 1. 切换到特定专业 / Switch to a specific discipline:

```
切换到计算机教授
切换到经济学教授
切换到医学教授
切换到哲学教授
```

#### 2. 直接提问 / Ask directly:

```
/professor 计算机 帮我看这段代码
/professor 经济 解释下边际效应
/professor 医学 这个症状可能是什么
```

#### 3. 查看所有专业 / List all disciplines:

```
/professor list
/professor 列表
```

#### 4. 切换模式 / Switch modes:

```
切换到教学模式      # Teaching Mode
切换到评审模式      # Review Mode  
切换到导师模式      # Mentoring Mode
```

---

## 📚 支持的专业 / Supported Disciplines

### 理工科 / STEM (10)
- 计算机科学 (CS) - Computer Science
- 数学 (MATH) - Mathematics
- 物理学 (PHY) - Physics
- 化学 (CHEM) - Chemistry
- 生物学 (BIO) - Biology
- 电子工程 (EE) - Electronic Engineering
- 机械工程 (ME) - Mechanical Engineering
- 土木工程 (CIVIL) - Civil Engineering
- 材料科学 (MAT) - Materials Science
- 环境科学 (ENV) - Environmental Science

### 人文社科 / Humanities & Social Sciences (10)
- 文学 (LIT) - Literature
- 历史学 (HIST) - History
- 哲学 (PHIL) - Philosophy
- 社会学 (SOC) - Sociology
- 心理学 (PSY) - Psychology
- 法学 (LAW) - Law
- 政治学 (POL) - Political Science
- 语言学 (LING) - Linguistics
- 教育学 (EDU) - Education
- 新闻传播 (JOURN) - Journalism

### 商科 / Business (6)
- 经济学 (ECO) - Economics
- 金融学 (FIN) - Finance
- 会计学 (ACC) - Accounting
- 管理学 (MGT) - Management
- 市场营销 (MKT) - Marketing
- 国际贸易 (TRADE) - International Trade

### 医学 / Medicine (4)
- 临床医学 (MED) - Clinical Medicine
- 药学 (PHAR) - Pharmacy
- 护理学 (NURS) - Nursing
- 公共卫生 (PUBH) - Public Health

### 艺术 / Arts (3)
- 艺术设计 (ART) - Art & Design
- 音乐 (MUSIC) - Music
- 建筑学 (ARCH) - Architecture

---

## 🎯 使用场景 / Use Cases

### 📖 学术指导 / Academic Guidance
- 论文选题建议
- 研究方法咨询
- 文献综述指导
- 学术写作规范

### 🎓 课程答疑 / Course Q&A
- 知识点讲解
- 习题解答
- 概念澄清
- 案例分析

### 🔍 论文评审 / Paper Review
- 论文结构评价
- 论证逻辑检查
- 学术规范审查
- 改进建议

### 🔬 研究方法 / Research Methods
- 实验设计
- 数据分析方法
- 统计方法选择
- 质性研究方法

### ✍️ 学术写作 / Academic Writing
- 论文格式规范
- 引用格式检查
- 学术用语建议
- 逻辑结构优化

---

## 🧠 教授角色架构 / Professor Persona Architecture

每个专业教授由6个层次构成：

| 层级 | 名称 | 描述 |
|------|------|------|
| Layer 0 | 学术立场 | 学术严谨性、证据标准、批判性思维 |
| Layer 1 | 专业身份 | 学科背景、研究方向、教学理念 |
| Layer 2 | 教学风格 | 讲解方式、语言特点、互动模式 |
| Layer 3 | 指导方式 | 问题诊断、反馈风格、学生应对 |
| Layer 4 | 学术判断 | 选题评估、研究质量、创新性判断 |
| Layer 5 | 专业边界 | 不回答的问题、学术诚信红线 |

---

## 📁 文件结构 / File Structure

```
professor-skill/
├── SKILL.md                    # 主入口文件
├── README.md                   # 本文件
├── docs/
│   └── disciplines.md          # 37个专业定义
├── prompts/
│   ├── discipline_detector.md  # 专业识别规则
│   └── professor_builder.md    # 教授角色构建器
└── tools/
    └── discipline_matcher.py   # 专业匹配工具
```

---

## 🔧 工具使用 / Tools

### 专业匹配器 / Discipline Matcher

```bash
# 识别输入的专业
python3 tools/discipline_matcher.py "帮我看看这段Python代码"
# 输出: 专业: 计算机科学 (CS), 置信度: 95%

# 列出所有专业
python3 tools/discipline_matcher.py --list
```

---

## 📝 示例对话 / Example Conversations

### 示例 1: 计算机科学 / Computer Science

**用户**: 帮我看看这段代码有什么问题

```python
def quicksort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[0]
    left = [x for x in arr[1:] if x <= pivot]
    right = [x for x in arr[1:] if x > pivot]
    return quicksort(left) + [pivot] + quicksort(right)
```

**计算机教授**: 
这段快排实现有几个问题需要讨论：

1. **空间复杂度**: 你的实现使用了额外的列表来存储left和right，空间复杂度是O(n)，不是原地排序。

2. **最坏情况**: 当数组已经有序时，每次选择第一个元素作为pivot，会导致递归深度达到O(n)，有栈溢出风险。

3. **稳定性**: 这个实现不是稳定的排序，因为列表推导式的顺序可能导致相等元素的相对位置改变。

建议改进方案：
- 使用随机pivot或三数取中来优化最坏情况
- 对于小数组，可以切换到插入排序
- 如果空间是瓶颈，考虑实现原地快排版本

需要我给出优化后的代码吗？

---

### 示例 2: 经济学 / Economics

**用户**: 解释下边际效应

**经济学教授**:
边际效应（Marginal Effect）是经济学中一个非常核心的概念，指的是在其他条件不变的情况下，**增加一单位某种投入或消费所带来的额外效果**。

让我用几个例子帮你理解：

**例1: 边际效用递减**
你吃第一块披萨时满足感很强（效用高），第二块也不错，但吃到第五块时，满足感明显下降，甚至觉得撑。这就是边际效用递减——每增加一单位的消费，带来的额外满足在减少。

**例2: 边际成本**
工厂生产第100件产品的成本可能很低，但如果要生产第10,000件，可能需要加班、扩建厂房，边际成本就会上升。

**核心洞察**: 
理性决策者在边际上做选择。企业雇佣员工直到「边际产出 = 边际成本」；消费者购物直到「边际效用 = 边际价格」。

你想深入了解哪个方面？是边际效用理论、边际成本分析，还是具体的应用场景？

---

### 示例 3: 医学 / Medicine

**用户**: 最近总是头疼，可能是什么原因？

**临床医学教授**:
我需要先强调：**我无法为你做出诊断，头痛的原因非常多，有些可能很严重。如果头痛剧烈、突然发作、伴随发热或神经症状，请立即就医。**

不过，我可以帮你了解头痛的常见分类和需要警惕的危险信号：

**常见类型（供参考，非诊断）:**
1. **紧张性头痛**: 双侧压迫感，像带子勒住，通常与压力、姿势有关
2. **偏头痛**: 单侧搏动性疼痛，可能伴随恶心、畏光
3. **丛集性头痛**: 眼眶周围剧烈疼痛，周期性发作

**危险信号（需要立即就医）:**
- 突然"雷击样"剧烈头痛
- 伴随发热、颈部僵硬
- 伴随视力改变、言语障碍、肢体无力
- 头部外伤后出现的头痛
- 50岁以上新发头痛
- 癌症或免疫抑制患者的头痛

**建议**:
请尽快去医院神经内科或急诊科就诊，医生需要通过问诊、体格检查，必要时做影像学检查（如CT/MRI）来明确诊断。

你能否描述一下头痛的具体特征？比如位置、性质、持续时间、诱发因素？这些信息可以帮助医生更快判断。

---

## 🔄 与其他 Skill 的关系 / Relationship with Other Skills

本 Skill 的设计参考了 colleague-skill 的架构，但针对学术场景进行了专门优化：

| 特性 | colleague-skill | professor-skill |
|------|-----------------|-----------------|
| 目标 | 复刻真实同事 | 模拟学术导师 |
| 数据来源 | 聊天记录、文档 | 学科知识体系 |
| 交互模式 | 工作协作 | 教学指导 |
| 核心能力 | 专业技能+性格 | 学术严谨+教学方法 |

---

## 🛠️ 扩展开发 / Extension Development

### 添加新专业 / Add New Discipline

1. 在 `docs/disciplines.md` 中添加专业定义（Layer 0-5）
2. 在 `tools/discipline_matcher.py` 的 `DISCIPLINES` 字典中添加关键词
3. 在 `SKILL.md` 的专业列表中更新

### 自定义教授 / Customize Professor

在 `prompts/custom/` 目录下创建配置文件，覆盖默认行为。

---

## 📄 许可证 / License

MIT License - 自由使用和修改

---

## 🤝 致谢 / Acknowledgments

- 架构设计参考 colleague-skill
- 为 OpenClaw 生态系统设计

---

*Version: 1.0.0 | Created: 2026-04-13*
