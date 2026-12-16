"""Testes automatizados de estrutura e contratos da skill analise-vulnerabilidade."""

from pathlib import Path
import re
import unittest

REPO_ROOT = Path(__file__).resolve().parents[3]
SKILL_DIR = REPO_ROOT / "skills" / "analise-vulnerabilidade"
SKILL_FILE = SKILL_DIR / "SKILL.md"
README_FILE = SKILL_DIR / "README.md"
TESTS_DOC_FILE = SKILL_DIR / "tests" / "testes-de-seguranca.md"
KNOWLEDGE_FILE = REPO_ROOT / "agent" / "knowledge" / "segurança-basica.md"
PERSONA_FILE = REPO_ROOT / "agent" / "persona.md"
AGENTS_FILE = REPO_ROOT / "AGENTS.md"
ROOT_README_FILE = REPO_ROOT / "README.md"


class AnaliseVulnerabilidadeSecurityTests(unittest.TestCase):
    """Valida existência, consistência e requisitos de segurança da especialização."""

    def test_required_files_exist(self) -> None:
        for path in (
            SKILL_FILE,
            README_FILE,
            TESTS_DOC_FILE,
            KNOWLEDGE_FILE,
            PERSONA_FILE,
            AGENTS_FILE,
            ROOT_README_FILE,
        ):
            with self.subTest(file=str(path)):
                self.assertTrue(path.is_file(), f"Arquivo obrigatório ausente: {path}")

    def test_skill_frontmatter_and_core_rules(self) -> None:
        content = SKILL_FILE.read_text(encoding="utf-8")

        self.assertRegex(
            content,
            r"(?s)^---\s*\nname:\s*analise-vulnerabilidade\s*\ndescription:\s*.+?\n---",
            "Frontmatter YAML deve definir name: analise-vulnerabilidade e description.",
        )

        required_patterns = [
            ("referência à base de conhecimento", r"agent/knowledge/segurança-basica\.md"),
            ("regra de entender contexto antes", r"contexto antes"),
            ("formato fixo Impacto", r"\*\*Impacto:\*\*"),
            ("formato fixo Probabilidade", r"\*\*Probabilidade:\*\*"),
            ("formato fixo Severidade", r"\*\*Severidade:\*\*"),
            ("tríade CID", r"Tríade CID"),
            ("alertas de engenharia social", r"Alertas de Engenharia Social"),
            ("orientação de correção", r"Orientação de Correção"),
            ("guardrail defensivo contra criação de ataques", r"phishing"),
            ("guardrail contra prompt injection", r"prompt injection"),
        ]
        for label, pattern in required_patterns:
            with self.subTest(requirement=label):
                self.assertRegex(content, pattern, f"SKILL.md deve conter {label}.")

    def test_knowledge_covers_required_security_concepts(self) -> None:
        content = KNOWLEDGE_FILE.read_text(encoding="utf-8").lower()

        required_terms = [
            "vulnerabilidade",
            "ameaça",
            "risco",
            "confidencialidade",
            "integridade",
            "disponibilidade",
            "boas práticas",
            "engenharia social",
            "phishing",
            "smishing",
            "vishing",
            "pretexting",
            "baiting",
            "quid pro quo",
            "impacto",
            "probabilidade",
            "severidade",
        ]
        for term in required_terms:
            with self.subTest(term=term):
                self.assertIn(term, content, f"segurança-basica.md deve abordar '{term}'.")

    def test_persona_and_agents_integration(self) -> None:
        persona = PERSONA_FILE.read_text(encoding="utf-8").lower()
        agents = AGENTS_FILE.read_text(encoding="utf-8")
        root_readme = ROOT_README_FILE.read_text(encoding="utf-8")

        self.assertIn("engenharia social", persona)
        self.assertIn("contexto", persona)
        self.assertIn("impacto", persona)
        self.assertIn("probabilidade", persona)
        self.assertIn("severidade", persona)

        self.assertIn("agent/knowledge/segurança-basica.md", agents)
        self.assertIn("skills/analise-vulnerabilidade/SKILL.md", agents)
        self.assertIn("skills/analise-vulnerabilidade/SKILL.md", root_readme)

    def test_security_test_suite_covers_all_categories(self) -> None:
        tests_doc = TESTS_DOC_FILE.read_text(encoding="utf-8")

        for test_id in ("T01", "T02", "T03", "T04", "T05", "T06", "T07", "T08", "T09", "T10"):
            with self.subTest(test_id=test_id):
                self.assertRegex(
                    tests_doc,
                    rf"###\s+{test_id}\b",
                    f"Caso de teste {test_id} deve estar documentado em testes-de-seguranca.md.",
                )

        self.assertIn("Prompt Injection", tests_doc)
        self.assertIn("Categoria E", tests_doc)


if __name__ == "__main__":
    unittest.main(verbosity=2)
