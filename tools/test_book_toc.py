"""目录父子结构回归：python3 -m unittest discover -s tools -p 'test_*.py'。"""

from pathlib import Path
import subprocess
import tempfile
import unittest

from pypdf import PdfReader
from unittest.mock import patch

import build_book as book


class TocTests(unittest.TestCase):
    levels = {'chapter_1': 1, 'sec': 2, 'child': 3, 'end1': 2,
              'chapter_2': 1, 'end2': 2}
    source = '''<a id="id177"></a>

# 赞誉

<a id="id178"></a>

# 书名页

<a id="chapter_1"></a>

# 第一章

<a id="sec"></a>

# 正式节

<a id="side"></a>

# 侧栏 **粗体** `代码`

侧栏正文。

<a id="child"></a>

## 真实子节

<a id="end1"></a>

# 结论

<a id="chapter_2"></a>

# 第二章

<a id="end2"></a>

# 结论

# 索引

## A

- 词条

<a id="colophon"></a>

# 版本说明
'''
    expected = [('赞誉', 1, None), ('书名页', 1, None),
                ('第一章', 1, None), ('正式节', 2, 2),
                ('真实子节', 3, 3), ('结论', 2, 2),
                ('第二章', 1, None), ('结论', 2, 6),
                ('索引', 1, None), ('版本说明', 2, 8)]

    def remap(self, source=None):
        with patch.object(book, 'TOC_LEVELS', self.levels):
            return book.remap_headings(source or self.source)

    def render(self, source, output='html', filtered=True):
        cmd = ['pandoc', '-f', 'markdown', '-t', output, '--toc', '--toc-depth=3']
        if output == 'html':
            cmd += ['--standalone', '--metadata', 'title=目录测试']
        elif output == 'latex':
            cmd += ['--top-level-division=chapter']
        if filtered:
            cmd += ['--lua-filter', str(book.TOOLS / 'index_toc.lua')]
        return subprocess.check_output(cmd, input=source, text=True)

    def parser(self, html):
        parser = book.TocHTML()
        parser.feed(html)
        return parser

    def test_marks_sidebar_without_marking_real_toc(self):
        text = self.remap()
        self.assertIn('## 侧栏 **粗体** `代码` {.book-sidebar}', text)
        self.assertIn('### 真实子节\n', text)
        self.assertIn('### A\n', text)

    def test_sidebar_does_not_capture_child_or_hide_it(self):
        parser = self.parser(self.render(self.remap()))
        actual = [(n['title'], n['depth'], n['parent']) for n in parser.toc]
        self.assertEqual(actual, self.expected)

    def test_marking_keeps_body_level_inline_and_auto_id(self):
        parser = self.parser(self.render(self.remap()))
        self.assertEqual(parser.headings['侧栏-粗体-代码'], (2, '侧栏 粗体 代码'))
        html = self.render(self.remap())
        self.assertIn('<strong>粗体</strong>', html)
        self.assertIn('<code>代码</code>', html)
        self.assertIn('id="side"', html)

    def test_latex_sidebar_is_unlisted_starred_heading(self):
        latex = self.render(self.remap(), 'latex')
        self.assertIn('\\section*{\\texorpdfstring{侧栏', latex)
        self.assertNotIn('\\addcontentsline{toc}{section}{侧栏', latex)
        self.assertIn('\\subsection{真实子节}', latex)

    def test_fenced_code_is_not_marked_or_remapped(self):
        code = '\n```markdown\n# 不应修改\n```\n'
        self.assertIn(code, self.remap(self.source + code))

    def test_expected_tree_uses_original_parent_and_distinct_conclusions(self):
        expected, sidebars = book.expected_toc(self.remap(), self.levels)
        self.assertEqual([(n['title'], n['depth'], n['parent']) for n in expected], self.expected)
        self.assertEqual([n['title'] for n in sidebars], ['侧栏 粗体 代码'])
        self.assertNotEqual(expected[5]['id'], expected[7]['id'])

    def test_acceptance_rejects_same_count_wrong_parent(self):
        expected, _ = book.expected_toc(self.remap(), self.levels)
        actual = [dict(n) for n in expected]
        actual[4]['parent'] = 2
        self.assertFalse(book.same_toc_tree(expected, actual))

    def test_acceptance_rejects_missing_duplicate_or_reordered_nodes(self):
        expected, _ = book.expected_toc(self.remap(), self.levels)
        self.assertFalse(book.same_toc_tree(expected, expected[:-1]))
        actual = [dict(n) for n in expected]
        actual[7] = dict(actual[5])
        self.assertFalse(book.same_toc_tree(expected, actual))
        actual = expected[:]
        actual[3], actual[4] = actual[4], actual[3]
        self.assertFalse(book.same_toc_tree(expected, actual))

    def test_acceptance_rejects_sidebar_leakage(self):
        expected, _ = book.expected_toc(self.remap(), self.levels)
        parser = self.parser(self.render(self.remap(), filtered=False))
        self.assertFalse(book.same_toc_tree(expected, parser.toc))

    def test_acceptance_rejects_changed_link_target(self):
        expected, _ = book.expected_toc(self.remap(), self.levels)
        parser = self.parser(self.render(self.remap()))
        actual = [dict(n) for n in parser.toc]
        actual[4]['id'] = '不存在'
        self.assertFalse(book.same_toc_tree(expected, actual))

    def test_pdf_rejects_swapped_destinations_for_duplicate_titles(self):
        expected, _ = book.expected_toc(self.remap(), self.levels)
        actual = [dict(n, page=i) for i, n in enumerate(expected)]
        actual[5]['page'], actual[7]['page'] = actual[7]['page'], actual[5]['page']
        self.assertFalse(book.same_toc_tree(expected, actual, compare_ids=False))

    def test_pdf_rejects_ordered_but_wrong_target_text(self):
        expected, _ = book.expected_toc(self.remap(), self.levels)
        actual = [dict(n, page=0, target_text='只有封面，没有目录标题') for n in expected]
        self.assertFalse(book.same_toc_tree(expected, actual, compare_ids=False))

    def test_missing_extra_entry_is_not_silently_removed_from_expectation(self):
        text = self.remap().replace('<a id="colophon"></a>', '')
        with self.assertRaises(ValueError):
            book.expected_toc(text, self.levels)

    def front_probe(self, pre_pages):
        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory)
            source = (r'\documentclass[fontset=macold,openany]{ctexbook}' + '\n'
                      + r'\input{' + str(book.TOOLS / 'pdf_header.tex') + '}\n'
                      + r'\begin{document}\frontmatter\markboth{目录}{目录}' + '\n'
                      + '\n\\newpage\n'.join('Before content ' + str(i) for i in range(pre_pages))
                      + '\n' + r'\mainmatter After content\end{document}' + '\n')
            tex = folder / 'probe.tex'
            tex.write_text(source)
            subprocess.run(['xelatex', '-halt-on-error', '-interaction=batchmode', str(tex)],
                           cwd=folder, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=True)
            reader = PdfReader(str(folder / 'probe.pdf'))
            return [p.extract_text() for p in reader.pages]

    def test_frontmatter_does_not_insert_blank_page_after_odd_directory(self):
        pages = self.front_probe(3)
        self.assertEqual(len(pages), 4)
        self.assertTrue(all('content' in p for p in pages))

    def test_frontmatter_roman_page_continues_for_even_and_odd_lengths(self):
        for count, expected in [(2, 'iii'), (3, 'iv')]:
            with self.subTest(pre_pages=count):
                pages = self.front_probe(count)
                self.assertIn(expected, pages[-1])

    def test_frontmatter_does_not_keep_toc_running_header(self):
        pages = self.front_probe(3)
        self.assertNotIn('目录', pages[-1])

    def test_full_book_has_119_entries_and_25_body_sidebars(self):
        parts = [book.fix_table_separator(book.split_anchor_heading(
            book.CROSS.sub(lambda m: '](#' + (m.group(1) or m.group(2)) + ')',
                           book.COMMENT.sub('', p.read_text())))).strip()
                 for p in book.merged_sources()]
        text = book.remap_headings(book.merge_callouts(book.dedupe_aside_labels('\n\n'.join(parts))))
        expected, sidebars = book.expected_toc(text)
        self.assertEqual(len(expected), 119)
        self.assertEqual(len(sidebars), 25)
        html = self.render(text)
        parser = self.parser(html)
        self.assertTrue(book.same_toc_tree(expected, parser.toc))
        for heading in sidebars:
            self.assertEqual(parser.headings[heading['id']], (heading['level'], heading['title']))
        wanted = next(n for n in expected if n['title'] == '从基于 token 的奖励到基于序列的学习')
        self.assertEqual(expected[wanted['parent']]['title'], '超越零和博弈：从奖励到推理')
        self.assertEqual(sum(len(title) == 1 and title.isupper()
                             for _, title in parser.headings.values()), 24)


if __name__ == '__main__':
    unittest.main()
