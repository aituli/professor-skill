#!/usr/bin/env python3
"""
专业匹配器 - 根据用户输入自动识别学科领域
Discipline Matcher - Automatically identify academic discipline from user input
"""

import re
import sys
from typing import Dict, List, Tuple, Optional

# 专业定义和触发词
DISCIPLINES = {
    # STEM
    "CS": {
        "name": "计算机科学",
        "name_en": "Computer Science",
        "keywords": [
            "代码", "编程", "程序", "算法", "python", "java", "c++", "javascript", 
            "bug", "报错", "调试", "debug", "数据库", "sql", "前端", "后端", 
            "api", "接口", "系统", "架构", "人工智能", "ai", "机器学习", 
            "深度学习", "神经网络", "模型训练", "数据结构", "排序", "查找",
            "时间复杂度", "空间复杂度", "操作系统", "网络", "协议", "服务器",
            "部署", "docker", "k8s", "kubernetes", "函数", "循环", "递归",
            "git", "github", "leetcode", "力扣"
        ]
    },
    "MATH": {
        "name": "数学",
        "name_en": "Mathematics",
        "keywords": [
            "数学", "高数", "微积分", "calculus", "线性代数", "概率论", "统计学",
            "证明", "定理", "公式", "方程", "equation", "函数", "function",
            "极限", "limit", "导数", "derivative", "积分", "integral", "矩阵",
            "matrix", "向量", "vector", "特征值", "eigenvalue", "行列式",
            "determinant", "空间", "几何", "geometry", "拓扑", "topology"
        ]
    },
    "PHY": {
        "name": "物理学",
        "name_en": "Physics",
        "keywords": [
            "物理", "physics", "力学", "mechanics", "电磁学", "electromagnetism",
            "光学", "optics", "热力学", "thermodynamics", "量子", "quantum",
            "牛顿", "newton", "爱因斯坦", "einstein", "相对论", "relativity",
            "波动", "wave", "粒子", "particle", "能量", "energy", "守恒",
            "conservation", "电路", "circuit", "电阻", "resistance", "电流",
            "current", "电压", "voltage", "磁场", "magnetic", "电场", "electric"
        ]
    },
    "CHEM": {
        "name": "化学",
        "name_en": "Chemistry",
        "keywords": [
            "化学", "chemistry", "有机化学", "organic", "无机化学", "inorganic",
            "物理化学", "physical chemistry", "分析化学", "analytical",
            "分子", "molecule", "原子", "atom", "反应", "reaction", "方程式",
            "equation", "化合物", "compound", "催化剂", "catalyst", "合成",
            "synthesis", "实验", "experiment", "滴定", "titration", "色谱",
            "chromatography", "光谱", "spectrum"
        ]
    },
    "BIO": {
        "name": "生物学",
        "name_en": "Biology",
        "keywords": [
            "生物", "biology", "细胞", "cell", "基因", "gene", "dna", "rna",
            "蛋白质", "protein", "酶", "enzyme", "代谢", "metabolism", "进化",
            "evolution", "生态", "ecology", "物种", "species", "遗传", "genetics",
            "分子生物", "molecular", "微生物", "microorganism", "人体", "human body",
            "解剖", "anatomy", "生理", "physiology", "病理", "pathology"
        ]
    },
    "EE": {
        "name": "电子工程",
        "name_en": "Electronic Engineering",
        "keywords": [
            "电子", "electronics", "电路", "circuit", "芯片", "chip", "半导体",
            "semiconductor", "集成电路", "ic", "integrated circuit", "信号",
            "signal", "通信", "communication", "嵌入式", "embedded", "fpga",
            "verilog", "硬件", "hardware", "电压", "voltage", "电流", "current",
            "电阻", "resistance", "电容", "capacitor", "电感", "inductor", "频谱",
            "spectrum"
        ]
    },
    "ME": {
        "name": "机械工程",
        "name_en": "Mechanical Engineering",
        "keywords": [
            "机械", "mechanical", "力学", "mechanics", "材料", "material", "应力",
            "stress", "应变", "strain", "强度", "strength", "刚度", "stiffness",
            "cad", "solidworks", "制造", "manufacturing", "加工", "machining",
            "机床", "machine tool", "3d打印", "3d printing", "热力学", "thermodynamics",
            "流体力学", "fluid mechanics", "传热", "heat transfer", "振动", "vibration"
        ]
    },
    "CIVIL": {
        "name": "土木工程",
        "name_en": "Civil Engineering",
        "keywords": [
            "土木", "civil", "建筑", "architecture", "结构", "structure", "桥梁",
            "bridge", "道路", "road", "地基", "foundation", "混凝土", "concrete",
            "钢筋", "rebar", "设计", "design", "施工", "construction", "测量",
            "surveying", "bim", "造价", "cost", "抗震", "seismic", "荷载", "load",
            "安全系数", "safety factor"
        ]
    },
    "MAT": {
        "name": "材料科学",
        "name_en": "Materials Science",
        "keywords": [
            "材料", "materials", "金属", "metal", "陶瓷", "ceramic", "高分子",
            "polymer", "复合材料", "composite", "纳米", "nano", "晶体", "crystal",
            "相变", "phase transition", "性能", "property", "硬度", "hardness",
            "韧性", "toughness", "导电性", "conductivity", "冶金", "metallurgy",
            "加工", "processing", "表征", "characterization"
        ]
    },
    "ENV": {
        "name": "环境科学",
        "name_en": "Environmental Science",
        "keywords": [
            "环境", "environment", "环保", "environmental protection", "污染",
            "pollution", "生态", "ecology", "可持续发展", "sustainable",
            "气候变化", "climate change", "水处理", "water treatment", "大气",
            "atmosphere", "土壤", "soil", "废物", "waste", "能源", "energy",
            "碳排放", "carbon emission", "环评", "eia", "监测", "monitoring",
            "治理", "remediation"
        ]
    },
    # Humanities & Social Sciences
    "LIT": {
        "name": "文学",
        "name_en": "Literature",
        "keywords": [
            "文学", "literature", "小说", "novel", "诗歌", "poetry", "散文", "essay",
            "写作", "writing", "创作", "creation", "修辞", "rhetoric", "鲁迅",
            "红楼梦", "莎士比亚", "shakespeare", "经典", "classic", "名著",
            "masterpiece", "文学批评", "literary criticism", "文学理论", "literary theory",
            "比较文学", "comparative literature"
        ]
    },
    "HIST": {
        "name": "历史学",
        "name_en": "History",
        "keywords": [
            "历史", "history", "朝代", "dynasty", "古代", "ancient", "近代",
            "modern", "世界史", "world history", "考古", "archaeology", "文物",
            "cultural relic", "史料", "historical material", "文献", "document",
            "档案", "archive", "事件", "event", "人物", "figure", "制度",
            "institution", "思想史", "intellectual history"
        ]
    },
    "PHIL": {
        "name": "哲学",
        "name_en": "Philosophy",
        "keywords": [
            "哲学", "philosophy", "形而上学", "metaphysics", "认识论", "epistemology",
            "伦理学", "ethics", "逻辑", "logic", "康德", "kant", "黑格尔", "hegel",
            "尼采", "nietzsche", "海德格尔", "heidegger", "苏格拉底", "socrates",
            "柏拉图", "plato", "存在", "existence", "真理", "truth", "价值",
            "value", "意识", "consciousness", "自由意志", "free will"
        ]
    },
    "SOC": {
        "name": "社会学",
        "name_en": "Sociology",
        "keywords": [
            "社会学", "sociology", "社会", "society", "文化", "culture", "阶层",
            "class", "群体", "group", "组织", "organization", "调查", "survey",
            "问卷", "questionnaire", "访谈", "interview", "田野", "fieldwork",
            "民族志", "ethnography", "社会结构", "social structure", "社会变迁",
            "social change", "社会问题", "social problem"
        ]
    },
    "PSY": {
        "name": "心理学",
        "name_en": "Psychology",
        "keywords": [
            "心理", "psychology", "认知", "cognition", "行为", "behavior", "情绪",
            "emotion", "人格", "personality", "发展", "development", "社会心理",
            "social psychology", "实验", "experiment", "测量", "measurement",
            "问卷", "questionnaire", "统计", "statistics", "脑科学", "brain science",
            "咨询", "counseling", "治疗", "therapy", "临床", "clinical", "心理健康",
            "mental health"
        ]
    },
    "LAW": {
        "name": "法学",
        "name_en": "Law",
        "keywords": [
            "法律", "law", "法学", "legal", "民法", "civil law", "刑法", "criminal law",
            "宪法", "constitutional law", "合同法", "contract", "知识产权",
            "intellectual property", "律师", "lawyer", "法官", "judge", "诉讼",
            "litigation", "庭审", "trial", "判决", "judgment", "法条", "legal provision",
            "案例", "case", "权利", "right", "义务", "obligation", "责任",
            "liability", "违法", "illegal", "犯罪", "crime"
        ]
    },
    "POL": {
        "name": "政治学",
        "name_en": "Political Science",
        "keywords": [
            "政治", "politics", "政府", "government", "国家", "state", "政策",
            "policy", "治理", "governance", "国际关系", "international relations",
            "民主", "democracy", "专制", "autocracy", "意识形态", "ideology",
            "权力", "power", "选举", "election", "公共管理", "public administration",
            "行政管理", "administration", "比较政治", "comparative politics"
        ]
    },
    "LING": {
        "name": "语言学",
        "name_en": "Linguistics",
        "keywords": [
            "语言", "linguistics", "语法", "grammar", "语义", "semantics", "语用",
            "pragmatics", "语音", "phonetics", "phonology", "句法", "syntax",
            "方言", "dialect", "语音学", "词汇学", "lexicology", "社会语言学",
            "sociolinguistics", "计算语言学", "computational linguistics", "翻译",
            "translation", "对比语言学", "contrastive linguistics"
        ]
    },
    "EDU": {
        "name": "教育学",
        "name_en": "Education",
        "keywords": [
            "教育", "education", "教学", "teaching", "学习", "learning", "课程",
            "curriculum", "课堂", "classroom", "教师", "teacher", "学生", "student",
            "教学法", "pedagogy", "教育心理学", "educational psychology", "教育技术",
            "educational technology", "在线教育", "online education", "评估",
            "assessment", "考试", "examination", "成绩", "grade", "能力", "competency"
        ]
    },
    "JOURN": {
        "name": "新闻传播",
        "name_en": "Journalism",
        "keywords": [
            "新闻", "journalism", "媒体", "media", "传播", "communication", "记者",
            "journalist", "采访", "interview", "报道", "report", "编辑", "edit",
            "新媒体", "new media", "社交媒体", "social media", "舆论", "public opinion",
            "公关", "public relations", "广告", "advertising", "传播学",
            "communication studies", "媒介研究", "media studies", "新闻伦理",
            "journalism ethics"
        ]
    },
    # Business
    "ECO": {
        "name": "经济学",
        "name_en": "Economics",
        "keywords": [
            "经济", "economics", "经济学", "微观", "micro", "宏观", "macro",
            "市场", "market", "供需", "supply and demand", "价格", "price",
            "边际", "marginal", "机会成本", "opportunity cost", "效用", "utility",
            "博弈", "game theory", "均衡", "equilibrium", "垄断", "monopoly",
            "增长", "growth", "通胀", "inflation", "失业", "unemployment",
            "货币政策", "monetary policy", "财政政策", "fiscal policy"
        ]
    },
    "FIN": {
        "name": "金融学",
        "name_en": "Finance",
        "keywords": [
            "金融", "finance", "投资", "investment", "股票", "stock", "债券",
            "bond", "基金", "fund", "期货", "futures", "期权", "options",
            "估值", "valuation", "风险", "risk", "收益", "return", "资产",
            "asset", "负债", "liability", "现金流", "cash flow", "银行", "bank",
            "保险", "insurance", "证券", "securities", "衍生品", "derivatives",
            "投资组合", "portfolio"
        ]
    },
    "ACC": {
        "name": "会计学",
        "name_en": "Accounting",
        "keywords": [
            "会计", "accounting", "财务", "finance", "报表", "statement", "资产负债表",
            "balance sheet", "利润表", "income statement", "现金流量表", "cash flow statement",
            "审计", "audit", "税务", "tax", "成本", "cost", "预算", "budget",
            "会计准则", "accounting standards", "借方", "debit", "贷方", "credit",
            "记账", "bookkeeping", "核算", "accounting"
        ]
    },
    "MGT": {
        "name": "管理学",
        "name_en": "Management",
        "keywords": [
            "管理", "management", "战略", "strategy", "组织", "organization",
            "领导力", "leadership", "人力资源", "human resources", "hr", "运营",
            "operations", "决策", "decision", "计划", "planning", "控制", "control",
            "协调", "coordination", "激励", "motivation", "团队", "team",
            "商业模式", "business model", "创新", "innovation", "变革", "change",
            "企业文化", "corporate culture"
        ]
    },
    "MKT": {
        "name": "市场营销",
        "name_en": "Marketing",
        "keywords": [
            "营销", "marketing", "市场", "market", "品牌", "brand", "广告",
            "advertising", "推广", "promotion", "销售", "sales", "客户", "customer",
            "定位", "positioning", "4p", "消费者行为", "consumer behavior", "调研",
            "research", "细分", "segmentation", "数字营销", "digital marketing",
            "社交媒体", "social media", "内容营销", "content marketing"
        ]
    },
    "TRADE": {
        "name": "国际贸易",
        "name_en": "International Trade",
        "keywords": [
            "贸易", "trade", "进出口", "import export", "关税", "tariff", "wto",
            "国际商务", "international business", "跨境电商", "cross-border e-commerce",
            "汇率", "exchange rate", "外汇", "foreign exchange", "结算", "settlement",
            "信用证", "letter of credit", "报关", "customs declaration", "全球市场",
            "global market", "供应链", "supply chain", "贸易壁垒", "trade barrier"
        ]
    },
    # Medicine
    "MED": {
        "name": "临床医学",
        "name_en": "Clinical Medicine",
        "keywords": [
            "医学", "medicine", "临床", "clinical", "医生", "doctor", "患者",
            "patient", "症状", "symptom", "诊断", "diagnosis", "治疗", "treatment",
            "内科", "internal medicine", "外科", "surgery", "专科", "specialty",
            "检查", "examination", "化验", "lab test", "影像", "imaging", "手术",
            "surgery", "病例", "case", "处方", "prescription", "药物", "drug",
            "medicine", "剂量", "dosage", "副作用", "side effect"
        ]
    },
    "PHAR": {
        "name": "药学",
        "name_en": "Pharmacy",
        "keywords": [
            "药学", "pharmacy", "药物", "drug", "药理", "pharmacology", "药剂",
            "pharmaceutics", "药代动力学", "pharmacokinetics", "药效学", "pharmacodynamics",
            "处方", "prescription", "制剂", "formulation", "胶囊", "capsule",
            "片剂", "tablet", "注射剂", "injection", "临床试验", "clinical trial",
            "药品注册", "drug registration", "gmp"
        ]
    },
    "NURS": {
        "name": "护理学",
        "name_en": "Nursing",
        "keywords": [
            "护理", "nursing", "护士", "nurse", "病人", "patient", "照护",
            "care", "健康", "health", "康复", "rehabilitation", "临床护理",
            "clinical nursing", "护理程序", "nursing process", "护理评估",
            "nursing assessment", "护理伦理", "nursing ethics", "护理管理",
            "nursing management", "社区护理", "community nursing"
        ]
    },
    "PUBH": {
        "name": "公共卫生",
        "name_en": "Public Health",
        "keywords": [
            "公共卫生", "public health", "流行病学", "epidemiology", "预防医学",
            "preventive medicine", "健康", "health", "疾病控制", "disease control",
            "疫苗", "vaccine", "传染病", "infectious disease", "卫生统计",
            "health statistics", "健康政策", "health policy", "环境卫生",
            "environmental health", "职业卫生", "occupational health", "营养",
            "nutrition"
        ]
    },
    # Arts
    "ART": {
        "name": "艺术设计",
        "name_en": "Art & Design",
        "keywords": [
            "艺术", "art", "设计", "design", "美术", "fine arts", "视觉",
            "visual", "色彩", "color", "构图", "composition", "创意", "creativity",
            "平面设计", "graphic design", "工业设计", "industrial design", "ui",
            "ux", "动画", "animation", "摄影", "photography", "素描", "sketch",
            "油画", "oil painting", "雕塑", "sculpture", "版画", "printmaking"
        ]
    },
    "MUSIC": {
        "name": "音乐",
        "name_en": "Music",
        "keywords": [
            "音乐", "music", "作曲", "composition", "演奏", "performance", "乐器",
            "instrument", "声乐", "vocal", "乐理", "music theory", "和声",
            "harmony", "古典", "classical", "流行", "pop", "爵士", "jazz",
            "民族", "folk", "管弦", "orchestra", "钢琴", "piano", "吉他",
            "guitar", "曲式分析", "musical form", "音乐史", "music history",
            "音乐教育", "music education"
        ]
    },
    "ARCH": {
        "name": "建筑学",
        "name_en": "Architecture",
        "keywords": [
            "建筑", "architecture", "建筑设计", "architectural design", "空间",
            "space", "结构", "structure", "立面", "facade", "平面", "plan",
            "城市规划", "urban planning", "景观", "landscape", "室内", "interior",
            "历史建筑", "historic architecture", "可持续建筑", "sustainable architecture",
            "绿色建筑", "green building", "参数化设计", "parametric design"
        ]
    }
}


def match_discipline(text: str) -> Tuple[Optional[str], float]:
    """
    根据输入文本匹配最合适的专业
    
    Args:
        text: 用户输入文本
        
    Returns:
        (专业代码, 置信度) 或 (None, 0)
    """
    text_lower = text.lower()
    scores = {}
    
    for code, info in DISCIPLINES.items():
        score = 0
        for keyword in info["keywords"]:
            # 精确匹配（作为一个完整词）
            pattern = r'\b' + re.escape(keyword.lower()) + r'\b'
            matches = len(re.findall(pattern, text_lower))
            if matches > 0:
                # 根据词长给予不同权重
                weight = min(len(keyword) / 5, 2)  # 词越长，权重越高，最高2
                score += matches * weight
        
        if score > 0:
            scores[code] = score
    
    if not scores:
        return None, 0.0
    
    # 找到得分最高的专业
    best_match = max(scores.items(), key=lambda x: x[1])
    code, score = best_match
    
    # 计算置信度
    if score >= 5:
        confidence = 1.0
    elif score >= 3:
        confidence = 0.8
    elif score >= 1.5:
        confidence = 0.6
    else:
        confidence = 0.4
    
    return code, confidence


def get_discipline_info(code: str) -> Dict:
    """获取专业信息"""
    return DISCIPLINES.get(code, {})


def list_disciplines() -> List[Dict]:
    """列出所有专业"""
    return [
        {"code": code, "name": info["name"], "name_en": info["name_en"]}
        for code, info in DISCIPLINES.items()
    ]


def main():
    """命令行入口"""
    if len(sys.argv) < 2:
        print("用法: python discipline_matcher.py '<用户输入>'")
        print("   或: python discipline_matcher.py --list")
        sys.exit(1)
    
    if sys.argv[1] == "--list":
        print("支持的专业列表:")
        for d in list_disciplines():
            print(f"  {d['code']}: {d['name']} ({d['name_en']})")
        sys.exit(0)
    
    text = sys.argv[1]
    code, confidence = match_discipline(text)
    
    if code:
        info = get_discipline_info(code)
        print(f"专业: {info['name']} ({code})")
        print(f"英文名: {info['name_en']}")
        print(f"置信度: {confidence:.0%}")
    else:
        print("无法识别专业")
        print("请尝试指定以下专业之一:")
        categories = {
            "理工科": ["CS", "MATH", "PHY", "CHEM", "BIO", "EE", "ME", "CIVIL", "MAT", "ENV"],
            "人文社科": ["LIT", "HIST", "PHIL", "SOC", "PSY", "LAW", "POL", "LING", "EDU", "JOURN"],
            "商科": ["ECO", "FIN", "ACC", "MGT", "MKT", "TRADE"],
            "医学": ["MED", "PHAR", "NURS", "PUBH"],
            "艺术": ["ART", "MUSIC", "ARCH"]
        }
        for cat, codes in categories.items():
            names = [DISCIPLINES[c]["name"] for c in codes if c in DISCIPLINES]
            print(f"  {cat}: {', '.join(names)}")


if __name__ == "__main__":
    main()
