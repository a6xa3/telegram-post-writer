"""Проверки восьми учебных брифов. Запуск: python tests/test_posts.py [файл прогона]."""

import json
import sys
import unittest
from pathlib import Path
from xml.etree import ElementTree


HERE = Path(__file__).resolve().parent
RUN = HERE / "round-3.json"
MD_SPECIAL = r"_*[]()~`>#+-=|{}.!"


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def markdown_meeting(raw):
    """Разобрать только формат брифа E: одно выделение, обычный текст и конечная ссылка."""
    title = r"*Кадр \(дубль 2\)*"
    link = "[Записаться](https://example.org/meet-2)"
    if raw.count(title) != 1 or not raw.endswith(link):
        raise ValueError("E: проверь выделение названия и адрес конечной ссылки")
    body = raw[:-len(link)].replace(title, title[1:-1])
    out = []
    i = 0
    while i < len(body):
        char = body[i]
        if char == "\\":
            i += 1
            if i == len(body) or not 1 <= ord(body[i]) <= 126:
                raise ValueError("E: неверная escape-последовательность")
            char = body[i]
        elif char in MD_SPECIAL:
            raise ValueError(f"E: служебный символ {char!r} требует экранирования")
        out.append(char)
        i += 1
    return "".join(out) + "Записаться"


def visible(case, raw):
    if case["mode"] == "html-caption":
        root = ElementTree.fromstring(f"<root>{raw}</root>")
        return "".join(root.itertext())
    if case["mode"] == "mdv2":
        return markdown_meeting(raw)
    return raw


class TelegramPosts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases = {case["id"]: case for case in load_json(HERE / "cases.json")}
        cls.posts = load_json(RUN)

    def test_delivery_and_visible_lengths(self):
        self.assertEqual(self.posts.keys(), self.cases.keys())
        for key, case in self.cases.items():
            with self.subTest(case=key):
                result = self.posts[key]
                if case["mode"] == "two-plain":
                    self.assertIsInstance(result, list)
                    self.assertEqual(len(result), 2)
                    parts = result
                else:
                    parts = [result]
                for part in parts:
                    self.assertIsInstance(part, str)
                    self.assertTrue(part.strip())
                    text = visible(case, part)
                    self.assertLessEqual(len(text), case["max_chars"])
                    if case["mode"] in ("plain", "two-plain"):
                        self.assertNotRegex(part, r'\*\*|```|</?(?:b|strong|i)>|\]\(https?://')

    def test_a_service_details(self):
        text = self.posts["A"].lower()
        for detail in ("сред", "двор", "сквер", "звон"):
            self.assertIn(detail, text)
        self.assertRegex(text, r"(?<!\d)10(?::00)?(?!\d)")
        self.assertRegex(text, r"(?<!\d)14(?::00)?(?!\d)")

    def test_b_verbatim_quote(self):
        self.assertIn("«После третьего зала запись обрывается»", self.posts["B"])

    def test_b_reported_issue_stays_attributed(self):
        # Две фактические подмены, которые обнаружили критики в первых прогонах.
        text = self.posts["B"].lower()
        self.assertNotRegex(text, r"сказали нам|мы не записали")
        self.assertNotIn("у кого оборвалась запись", text)

    def test_c_only_the_hours_are_bold(self):
        raw = self.posts["C"]
        html = ElementTree.fromstring(f"<root>{raw}</root>")
        self.assertEqual([node.tag for node in list(html.iter())[1:]], ["b"])
        self.assertFalse(html[0].attrib)
        self.assertRegex(html[0].text or "", r"^(?:с )?12:00(?:\s*[–—−-]\s*| до )16:00$")
        self.assertIn("«Ключи & бирки»", "".join(html.itertext()))
        self.assertIn("&amp;", raw)

    def test_d_scope_and_closing_question(self):
        text = self.posts["D"].rstrip()
        self.assertTrue(text.endswith("?"))
        self.assertIn("четверг", text.lower())

    def test_e_markdown_payload(self):
        text = markdown_meeting(self.posts["E"])
        self.assertIn("15 мая", text)
        self.assertIn("19:00", text)

    def test_f_numbers_and_lottery(self):
        text = self.posts["F"].lower()
        self.assertRegex(text, r"\b80\b|восемьдесят|восьмидесят")
        self.assertRegex(text, r"\b20\b|двадцат")
        self.assertIn("жреб", text)

    def test_g_spoken_numbers(self):
        text = self.posts["G"].lower()
        self.assertNotRegex(text, r"\d")
        self.assertRegex(text, r"\b(?:шестнадцат\w*|четыр\w*)\b")
        self.assertRegex(text, r"\b(?:восемнадцат\w*|шесть|шести)\b")
        self.assertRegex(text, r"тридцат\w*\s+дв\w*")
        self.assertRegex(text, "слушател")

    def test_h_two_independent_messages(self):
        first, second = self.posts["H"]
        self.assertRegex(first.lower(), r"книг|книж")
        self.assertRegex(second.lower(), r"книг|книж")
        self.assertRegex(second.lower(), "билет")
        self.assertNotRegex(first + "\n" + second, r"(?m)^\s*[12][./)]\s")

    def test_literal_parentheses_must_survive_markdown(self):
        sample = r"*Кадр \(дубль 2\)* 15 мая, 19:00\. [Записаться](https://example.org/meet-2)"
        self.assertEqual(markdown_meeting(sample), "Кадр (дубль 2) 15 мая, 19:00. Записаться")
        with self.assertRaises(ValueError):
            markdown_meeting(sample.replace(r"\.", "."))


if __name__ == "__main__":
    if len(sys.argv) > 1 and not sys.argv[1].startswith("-"):
        RUN = Path(sys.argv.pop(1))
    unittest.main()
