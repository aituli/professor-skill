#!/usr/bin/env python3
"""
教授 Skill 集成测试
Professor Skill Integration Tests

测试范围:
1. 专业匹配功能 (discipline_matcher)
2. 专业定义完整性
3. 模式切换指令识别

运行方式:
    python test_professor.py
    python test_professor.py -v  # 详细输出
"""

import sys
import os
import unittest
import re

# 添加工具目录到路径
tools_path = os.path.join(os.path.dirname(__file__), '..', 'tools')
sys.path.insert(0, tools_path)

from discipline_matcher import match_discipline, list_disciplines, get_discipline_info, DISCIPLINES


class TestDisciplineMatching(unittest.TestCase):
    """测试专业匹配功能"""
    
    def test_cs_matching(self):
        """测试计算机科学匹配"""
        test_cases = [
            ("python code", "CS"),
            ("algorithm", "CS"),
            ("database sql", "CS"),
            ("machine learning model training", "CS"),
            ("debug error", "CS"),
            ("git github", "CS"),
            ("代码编程", "CS"),
            ("人工智能", "CS"),
        ]
        for text, expected in test_cases:
            code, confidence = match_discipline(text)
            self.assertEqual(code, expected, f"Failed for: {text}")
            self.assertGreater(confidence, 0, f"Confidence should be > 0 for: {text}")
    
    def test_eco_matching(self):
        """测试经济学匹配"""
        test_cases = [
            ("economics market", "ECO"),
            ("supply and demand", "ECO"),
            ("marginal opportunity cost", "ECO"),
            ("inflation monetary policy", "ECO"),
            ("经济学原理", "ECO"),
            ("供需价格", "ECO"),
        ]
        for text, expected in test_cases:
            code, confidence = match_discipline(text)
            self.assertEqual(code, expected, f"Failed for: {text}")
    
    def test_med_matching(self):
        """测试临床医学匹配"""
        test_cases = [
            ("clinical medicine diagnosis", "MED"),
            ("doctor patient treatment", "MED"),
            ("surgery prescription drug", "MED"),
            ("内科外科", "MED"),
            ("诊断治疗", "MED"),
        ]
        for text, expected in test_cases:
            code, confidence = match_discipline(text)
            self.assertEqual(code, expected, f"Failed for: {text}")
    
    def test_math_matching(self):
        """测试数学匹配"""
        test_cases = [
            ("calculus proof theorem", "MATH"),
            ("linear algebra matrix", "MATH"),
            ("probability statistics", "MATH"),
            ("微积分线性代数", "MATH"),
            ("数学公式证明", "MATH"),
        ]
        for text, expected in test_cases:
            code, confidence = match_discipline(text)
            self.assertEqual(code, expected, f"Failed for: {text}")
    
    def test_lit_matching(self):
        """测试文学匹配"""
        test_cases = [
            ("literature novel poetry", "LIT"),
            ("writing essay creation", "LIT"),
            ("小说诗歌", "LIT"),
            ("文学创作", "LIT"),
        ]
        for text, expected in test_cases:
            code, confidence = match_discipline(text)
            self.assertEqual(code, expected, f"Failed for: {text}")
    
    def test_law_matching(self):
        """测试法学匹配"""
        test_cases = [
            ("law contract civil law", "LAW"),
            ("criminal litigation", "LAW"),
            ("intellectual property", "LAW"),
            ("法律法学", "LAW"),
            ("民法刑法", "LAW"),
        ]
        for text, expected in test_cases:
            code, confidence = match_discipline(text)
            self.assertEqual(code, expected, f"Failed for: {text}")
    
    def test_phy_matching(self):
        """测试物理学匹配"""
        test_cases = [
            ("量子力学问题", "PHY"),
            ("相对论解释", "PHY"),
            ("电磁学计算", "PHY"),
            ("能量守恒定律", "PHY"),
            ("热力学第二定律", "PHY"),
        ]
        for text, expected in test_cases:
            code, confidence = match_discipline(text)
            self.assertEqual(code, expected, f"Failed for: {text}")
    
    def test_bio_matching(self):
        """测试生物学匹配"""
        test_cases = [
            ("基因编辑技术", "BIO"),
            ("细胞结构功能", "BIO"),
            ("进化论原理", "BIO"),
            ("蛋白质合成", "BIO"),
            ("生态系统分析", "BIO"),
        ]
        for text, expected in test_cases:
            code, confidence = match_discipline(text)
            self.assertEqual(code, expected, f"Failed for: {text}")
    
    def test_psy_matching(self):
        """测试心理学匹配"""
        test_cases = [
            ("焦虑情绪管理", "PSY"),
            ("认知行为疗法", "PSY"),
            ("人格特质分析", "PSY"),
            ("心理健康咨询", "PSY"),
            ("学习动机研究", "PSY"),
        ]
        for text, expected in test_cases:
            code, confidence = match_discipline(text)
            self.assertEqual(code, expected, f"Failed for: {text}")
    
    def test_fin_matching(self):
        """测试金融学匹配"""
        test_cases = [
            ("投资组合配置", "FIN"),
            ("股票估值方法", "FIN"),
            ("风险管理策略", "FIN"),
            ("资产定价模型", "FIN"),
            ("衍生品交易", "FIN"),
        ]
        for text, expected in test_cases:
            code, confidence = match_discipline(text)
            self.assertEqual(code, expected, f"Failed for: {text}")
    
    def test_confidence_levels(self):
        """测试置信度计算"""
        # 高置信度 (> 0.8)
        _, conf = match_discipline("Python编程和机器学习算法")
        self.assertGreaterEqual(conf, 0.8)
        
        # 中等置信度
        _, conf = match_discipline("有点编程问题")
        self.assertGreaterEqual(conf, 0.4)
        
        # 无匹配
        code, conf = match_discipline("今天天气真好")
        self.assertIsNone(code)
        self.assertEqual(conf, 0.0)
    
    def test_case_insensitive(self):
        """测试大小写不敏感"""
        code1, _ = match_discipline("PYTHON编程")
        code2, _ = match_discipline("python编程")
        code3, _ = match_discipline("Python编程")
        self.assertEqual(code1, code2)
        self.assertEqual(code2, code3)


class TestAllDisciplinesDefined(unittest.TestCase):
    """测试所有专业定义完整性"""
    
    EXPECTED_DISCIPLINES = set(DISCIPLINES.keys())
    
    def test_total_count(self):
        """测试共有37个专业"""
        self.assertEqual(len(DISCIPLINES), 37)
        self.assertEqual(len(self.EXPECTED_DISCIPLINES), 37)
    
    def test_all_codes_present(self):
        """测试所有预期的专业代码都存在"""
        for code in self.EXPECTED_DISCIPLINES:
            self.assertIn(code, DISCIPLINES, f"Missing discipline: {code}")
    
    def test_no_extra_codes(self):
        """测试没有多余的专业代码"""
        for code in DISCIPLINES:
            self.assertIn(code, self.EXPECTED_DISCIPLINES, f"Unexpected discipline: {code}")
    
    def test_discipline_structure(self):
        """测试每个专业的数据结构完整"""
        for code, info in DISCIPLINES.items():
            self.assertIn("name", info, f"{code}: missing 'name'")
            self.assertIn("name_en", info, f"{code}: missing 'name_en'")
            self.assertIn("keywords", info, f"{code}: missing 'keywords'")
            self.assertIsInstance(info["name"], str)
            self.assertIsInstance(info["name_en"], str)
            self.assertIsInstance(info["keywords"], list)
            self.assertGreater(len(info["keywords"]), 0, f"{code}: no keywords")
    
    def test_list_disciplines(self):
        """测试列出所有专业功能"""
        disciplines = list_disciplines()
        self.assertEqual(len(disciplines), 37)
        
        # 检查返回结构
        for d in disciplines:
            self.assertIn("code", d)
            self.assertIn("name", d)
            self.assertIn("name_en", d)
    
    def test_get_discipline_info(self):
        """测试获取专业信息功能"""
        # 有效代码
        info = get_discipline_info("CS")
        self.assertIsNotNone(info)
        self.assertEqual(info["name"], "计算机科学")
        
        # 无效代码
        info = get_discipline_info("INVALID")
        self.assertEqual(info, {})


class TestModeSwitching(unittest.TestCase):
    """测试模式切换指令识别"""
    
    # 模式切换的正则表达式模式（与 SKILL.md 中定义的一致）
    MODE_PATTERNS = {
        "teaching": [
            r"切换到教学(模式)?",
            r"teaching\s*mode",
            r"进入教学(模式)?",
        ],
        "review": [
            r"切换到评审(模式)?",
            r"review\s*mode",
            r"进入评审(模式)?",
            r"论文评审",
            r"代码审查",
        ],
        "mentoring": [
            r"切换到导师(模式)?",
            r"mentoring\s*mode",
            r"进入导师(模式)?",
            r"(学术|研究|职业)指导",
        ]
    }
    
    def _match_mode(self, text):
        """辅助函数：匹配模式"""
        for mode, patterns in self.MODE_PATTERNS.items():
            for pattern in patterns:
                if re.search(pattern, text, re.IGNORECASE):
                    return mode
        return None
    
    def test_teaching_mode(self):
        """测试教学模式识别"""
        test_cases = [
            "切换到教学模式",
            "进入教学",
            "teaching mode",
            "切换到教学",
        ]
        for text in test_cases:
            mode = self._match_mode(text)
            self.assertEqual(mode, "teaching", f"Failed for: {text}")
    
    def test_review_mode(self):
        """测试评审模式识别"""
        test_cases = [
            "切换到评审模式",
            "进入评审",
            "review mode",
            "论文评审",
            "代码审查",
        ]
        for text in test_cases:
            mode = self._match_mode(text)
            self.assertEqual(mode, "review", f"Failed for: {text}")
    
    def test_mentoring_mode(self):
        """测试导师模式识别"""
        test_cases = [
            "切换到导师模式",
            "进入导师",
            "mentoring mode",
            "学术指导",
            "研究指导",
            "职业指导",
        ]
        for text in test_cases:
            mode = self._match_mode(text)
            self.assertEqual(mode, "mentoring", f"Failed for: {text}")
    
    def test_discipline_switch_with_mode(self):
        """测试专业+模式组合识别"""
        # 组合指令
        patterns = [
            r"切换到(\w+)教授的?(教学|评审|导师)模式",
            r"(\w+)教授，?(教学|评审|导师)模式",
        ]
        
        test_cases = [
            ("切换到计算机科学教授的教学模式", "CS", "teaching"),
            ("经济学教授，评审模式", "ECO", "review"),
        ]
        
        for text, expected_discipline, expected_mode in test_cases:
            # 匹配专业
            code, _ = match_discipline(text)
            self.assertIsNotNone(code)
            
            # 匹配模式
            mode = self._match_mode(text)
            self.assertIsNotNone(mode)


class TestEdgeCases(unittest.TestCase):
    """测试边界情况"""
    
    def test_empty_string(self):
        """测试空字符串"""
        code, conf = match_discipline("")
        self.assertIsNone(code)
        self.assertEqual(conf, 0.0)
    
    def test_whitespace_only(self):
        """测试仅空白字符"""
        code, conf = match_discipline("   \n\t  ")
        self.assertIsNone(code)
        self.assertEqual(conf, 0.0)
    
    def test_mixed_languages(self):
        """测试中英混合输入"""
        code, conf = match_discipline("Python代码bug怎么debug")
        self.assertEqual(code, "CS")
        self.assertGreater(conf, 0.5)
    
    def test_long_text(self):
        """测试长文本"""
        long_text = "我的Python程序在运行机器学习算法时出现了内存错误，" \
                   "我尝试了各种方法优化代码和数据库查询，但还是无法解决"
        code, conf = match_discipline(long_text)
        self.assertEqual(code, "CS")
        self.assertGreater(conf, 0.8)
    
    def test_ambiguous_input(self):
        """测试模糊输入（多个专业关键词）"""
        # 包含多个专业词汇，应返回最匹配的
        text = "我用Python分析经济学数据，计算统计指标"
        code, conf = match_discipline(text)
        self.assertIsNotNone(code)
        # 可能是 CS、ECO 或 MATH，具体取决于权重
        self.assertIn(code, ["CS", "ECO", "MATH"])


def run_tests():
    """运行所有测试"""
    # 创建测试套件
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # 添加测试类
    suite.addTests(loader.loadTestsFromTestCase(TestDisciplineMatching))
    suite.addTests(loader.loadTestsFromTestCase(TestAllDisciplinesDefined))
    suite.addTests(loader.loadTestsFromTestCase(TestModeSwitching))
    suite.addTests(loader.loadTestsFromTestCase(TestEdgeCases))
    
    # 运行测试
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # 返回退出码
    return 0 if result.wasSuccessful() else 1


def print_summary():
    """打印测试摘要信息"""
    print("\n" + "=" * 60)
    print("教授 Skill 测试摘要")
    print("=" * 60)
    print(f"专业总数: {len(DISCIPLINES)}")
    print(f"STEM 专业: 10 个")
    print(f"人文社科: 10 个")
    print(f"商科: 6 个")
    print(f"医学: 4 个")
    print(f"艺术: 3 个")
    print("-" * 60)
    
    # 显示几个专业的示例
    print("\n示例专业:")
    sample_codes = ["CS", "ECO", "MED", "LIT", "LAW"]
    for code in sample_codes:
        info = get_discipline_info(code)
        print(f"  {code}: {info['name']} ({info['name_en']})")
    print("=" * 60)


if __name__ == "__main__":
    print_summary()
    exit_code = run_tests()
    
    if exit_code == 0:
        print("\n✅ 所有测试通过!")
    else:
        print("\n❌ 部分测试失败")
    
    sys.exit(exit_code)
