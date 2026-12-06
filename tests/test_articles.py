"""Проверки длинных Telegram-статей (L1–L3). Запуск: python tests/test_articles.py [файл прогона]."""

import json
import math
import re
import sys
import unittest
from pathlib import Path


HERE = Path(__file__).resolve().parent
RUN = HERE / "article_run.json"

AI_SLOP_PATTERNS = (
    r"это не просто\b",
    r"речь не о\b",
    r"в современном мире\b",
    r"на сегодняшний день\b",
    r"подводя итог\b",
    r"давайте разбер[её]мся\b",
    r"играет ключевую роль\b",
    r"время покажет\b",
    r"служит напоминанием\b",
    r"подч[её]ркивая важность\b",
    r"отражая более широкую тенденцию\b",
    r"выступает в качестве\b",
    r"тектонический сдвиг\b",
    r"открывая новые горизонты\b",
    r"главное\s*[—-]\s*соблюдать баланс\b",
    r"с одной стороны.*с другой стороны",
)


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def strip_code(text):
    text = re.sub(r"```[\s\S]*?```", "", text)
    return re.sub(r"`[^`\n]+`", "", text)


def split_sentences(text):
    # Разбивка на предложения с защитой сокращений и времени вида 07:30 / 11:00.
    prose = re.sub(r"```[\s\S]*?```", "", text)
    chunks = re.split(r"(?<=[.!?…])\s+(?=[А-ЯЁA-Z«\"—*>\U0001F300-\U0001FAFF])", prose.strip())
    return [c.strip() for c in chunks if c.strip()]


def sentence_word_counts(text):
    counts = []
    for sent in split_sentences(text):
        words = re.findall(r"[А-ЯЁа-яёA-Za-z0-9-]+", sent)
        if words:
            counts.append(len(words))
    return counts


class TelegramArticles(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases = {case["id"]: case for case in load_json(HERE / "article_cases.json")}
        cls.articles = load_json(RUN)

    def test_presence_lengths_and_clean_plain_text(self):
        self.assertEqual(self.articles.keys(), self.cases.keys())
        for key, case in self.cases.items():
            with self.subTest(case=key):
                text = self.articles[key]
                self.assertIsInstance(text, str)
                length = len(text.strip())
                self.assertGreaterEqual(length, max(1600, case["min_chars"]))
                self.assertLessEqual(length, min(4096, case["max_chars"]))
                prose = strip_code(text)
                self.assertNotRegex(prose, r"(?m)^#{1,6}\s|^\|.*\|$")
                self.assertNotRegex(prose, r":[a-z][a-z0-9_+-]+:")
                self.assertNotRegex(text, r"</?(?:b|strong|i|em)>")
                self.assertNotRegex(text, r"(?i)^\s*вот\s+(?:готовый\s+)?пост\b")
                # Ни в одном из брифов L1–L4 не заказаны ссылки или сноски.
                self.assertNotRegex(text, r"(?im)https?://|www\.|t\.me/|\[(?:\d+|\^[^\]\n]+)\]|^источники\s*:")

                if case["mode"] == "telegram-rich":
                    # L4 явно заказывает разметку. Здесь проверяется её запись в JSON прогона.
                    stripped = text.strip()
                    self.assertFalse(
                        stripped.startswith("```") and stripped.endswith("```"),
                        f"{key}: весь пост обёрнут в блок кода целиком",
                    )
                    self.assertRegex(text, r"\*\*[^*\n]+\*\*")
                    blocks = re.compile(r"(?ms)^```[^`\n]*\n(.*?)^```[ \t]*$")
                    self.assertTrue(
                        any(code.strip() for code in blocks.findall(text)),
                        f"{key}: нет закрытого блока с кодом",
                    )
                    outside_blocks = blocks.sub("", text)
                    self.assertRegex(outside_blocks, r"(?m)^>[ \t]+\S")
                    if key == "L4":
                        for command in ("pg_dump", "pg_restore", "cron"):
                            self.assertIn(f"`{command}`", outside_blocks)
                    self.assertRegex(text, r"[\U0001F300-\U0001FAFF\u2600-\u27BF]")
                else:
                    self.assertNotRegex(text, r"\*\*|```|\]\(https?://")
                    self.assertNotRegex(text, r"(?m)^>\s|\|\|")

    def test_zero_ai_slop_phrases(self):
        for key, text in self.articles.items():
            lowered = text.lower()
            for pattern in AI_SLOP_PATTERNS:
                with self.subTest(case=key, pattern=pattern):
                    self.assertNotRegex(lowered, pattern)

    def test_burstiness_and_paragraph_variation(self):
        for key, text in self.articles.items():
            with self.subTest(case=key):
                counts = sentence_word_counts(text)
                self.assertGreaterEqual(len(counts), 10)
                self.assertTrue(any(c <= 5 for c in counts), f"{key}: нет коротких ударных фраз <= 5 слов")
                self.assertTrue(any(c >= 18 for c in counts), f"{key}: нет длинных периодов >= 18 слов")
                mean = sum(counts) / len(counts)
                stdev = math.sqrt(sum((c - mean) ** 2 for c in counts) / len(counts))
                self.assertGreater(stdev, 4.0, f"{key}: слишком ровная длина предложений (stdev={stdev:.2f})")

                paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
                self.assertGreaterEqual(len(paragraphs), 5)
                para_lens = [len(p) for p in paragraphs]
                self.assertLess(min(para_lens), 120, f"{key}: нет короткого абзаца-перелома")
                self.assertGreater(max(para_lens), 240, f"{key}: нет плотного содержательного абзаца")

    def test_l2_documentary_facts_and_quotes(self):
        text = self.articles["L2"]
        for required in (
            "14 ноября",
            "03:40",
            "165 °C",
            "245 °C",
            "07:30",
            "28",
            "140",
            "68 000",
            "29 400",
            "6 500",
            "«Вызывать аварийного мастера сейчас — четыре часа простоя и двадцать четыре тысячи только за ночной выезд. Пробуй печь на нижнем ярусе малыми партиями, к обеду разберёмся»",
            "«Сегодня печём по полторы сотни позже — после 11:00. Простите за вчерашние пустые полки»",
            "«Я сэкономил на ночном вызове, а потерял дневную кассу и два ведра закваски, которую вели четыре дня»",
        ):
            self.assertIn(required, text)
        outside_quotes = re.sub(r"«[^»]*»", "", text)
        self.assertNotRegex(
            outside_quotes.lower(),
            r"\b(?:мы|нам|нами|нас|наш(?:|а|е|и|его|ему|им|ем|ей|ю|ими|их))\b",
        )

    def test_l3_humanizer_preserves_facts_and_caveats(self):
        text = self.articles["L3"]
        for required in ("42", "68%", "35", "18%", "22:00", "19:00"):
            self.assertIn(required, text)
        self.assertRegex(text.lower(), r"тр[её]х\s+пилотн\w*\s+филиал\w*\s+из\s+двенадцати")
        self.assertRegex(text.lower(), r"бумажн\w*\s+книг")

    def test_russian_grammar_and_typography(self):
        grammar_errors = (
            r"\bпо\s+приезду\b",
            r"\bпо\s+окончанию\b",
            r"\bпо\s+прил[её]ту\b",
            r"\bпо\s+прибытию\b",
            r"\bсогласно\s+расписания\b",
            r"\bоплатить\s+за\s+",
            r"\bв\s+течении\s+(?:дня|недели|месяца|года|часа|двух|тр[её]х)\b",
            r"\bв\s+следствии\b",
            r"\bполуторах\b",
            r"\bтрое\s+женщин\b",
            r"\d+,\d+\s+процентов\b",
            r"\bвс[её]-таки,",
            r",\s*якобы,",
            r",\s*вряд\s+ли,",
        )
        for key, text in self.articles.items():
            with self.subTest(case=key):
                prose = strip_code(text)
                self.assertNotIn('"', prose, f"{key}: прямые кавычки вместо «ёлочек»")
                self.assertNotIn(",»", prose, f"{key}: запятая внутри закрывающих кавычек")
                self.assertNotRegex(
                    prose,
                    r"[А-ЯЁа-яё]{3,}\.»",
                    f"{key}: точка внутри закрывающих кавычек (американская пунктуация)",
                )
                lowered = prose.lower()
                for pattern in grammar_errors:
                    self.assertNotRegex(lowered, pattern)

    def test_telegram_format_variations_contract(self):
        root = HERE.parent
        fmt = (root / "skills/telegram-writer/references/telegram-format.md").read_text(encoding="utf-8")
        tw = (root / "skills/telegram-writer/SKILL.md").read_text(encoding="utf-8")
        hm = (root / "skills/humanizer/SKILL.md").read_text(encoding="utf-8")

        self.assertIn('<a id="variations"></a>', fmt)
        for token in (
            "[^1]",
            ":fire:",
            "<tg-emoji",
            "<tg-spoiler>",
            "<blockquote expandable>",
            "**>",
        ):
            self.assertIn(token, fmt)

        for skill in (tw, hm):
            self.assertIn("telegram-format.md#variations", skill)
            self.assertIn("telegram-format.md#copy-publish", skill)

        anchor = '<a id="copy-publish"></a>'
        self.assertIn(anchor, fmt)
        examples = re.findall(
            r"(?ms)^<!-- copy-example:start -->\n(.*?)\n^<!-- copy-example:end -->$",
            fmt.partition(anchor)[2],
        )
        expected = (
            "Вход со двора\n\n«Мы открываемся в десять», — сказал администратор.\n\n"
            "• Начало в 10:00.\n\n• Назовите команду help."
        )
        self.assertEqual(examples, [expected])

    def test_desktop_spacing_example(self):
        guide = HERE.parent / "skills/telegram-writer/references/telegram-format.md"
        examples = re.findall(
            r"(?ms)^<!-- desktop-spacing:start -->\n(.*?)\n^<!-- desktop-spacing:end -->$",
            guide.read_text(encoding="utf-8"),
        )
        blocks = ["**Заголовок**", "Начало текста.", "> Цитата.", "```\n2 + 2\n```", "Конец текста."]
        # Проверяем исходник для Desktop; обычный текст проверяется отдельно выше.
        self.assertEqual(examples, ["\n\n<br>\n\n".join(blocks)])


if __name__ == "__main__":
    if len(sys.argv) > 1 and not sys.argv[1].startswith("-"):
        RUN = Path(sys.argv.pop(1))
    unittest.main()
