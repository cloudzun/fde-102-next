#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""style-lint.py —— 《FDE 实战》教材与实验中心格式与体例检查

覆盖范围：
  - textbook/*.md（含 00_导读与体例说明.md；章节专属规则仅对 第NN章_*.md 生效）
  - labs/*.md（README.md 仅做结构/代码/渲染/安全检查）
  - labs/lab-datasets/README.md（存在时纳入检查）

主要检查项：
  1. 章节固定尾部四节及顺序（仅 textbook 第NN章）
  2. ## N.x 编号连续（仅 textbook 第NN章）
  3. 裸代码块（未标语言，支持 ``` 与 ~~~，兼容 ??? note 内 4 空格缩进）
  4. 连续 Alert 标记、嵌套 Alert、嵌套引用块（> >）
  5. 语义标签式裸引用块（WARN）
  6. 混合分隔链 / 单位被拆开
  7. 图号连续 + mermaid 图与图题配对（仅 textbook 第NN章）
  8. 「下一章」覆盖（末章第 17 章豁免）+ 章首定位/学习目标（仅 textbook 第NN章）
  9. 文件尾单换行、标题中英空格、复选框前空行、嵌套缩进
 10. 中文散文引号口径：使用弯引号 “”，禁混用裸半角 "（跳过代码/行内代码/HTML/URL/CSV/Mermaid）
 11. Python-Markdown 渲染后零裸露 **（安装 markdown 库时启用；含 pymdownx.details 折叠块）
 12. Mermaid flowchart LR / graph LR 节点数 <= 4（超过请用 TB/TD）
 13. gstack 八环节列表禁用 → 施工 / 环节四：施工（应使用 build）
 14. 跨章小节引用有效性（第 N 章 N.x / N.x.y 须存在于对应章节标题，覆盖全部 17 章）
 15. 引用块内版面指代（WARN）

用法：
    python scripts/style-lint.py            # 只报 ERROR / WARN 摘要，有 ERROR 时退出码 1
    python scripts/style-lint.py -v         # 逐条列出明细
"""
from __future__ import print_function

import io
import os
import re
import sys

try:
    import markdown as md_lib
except ImportError:
    md_lib = None

try:
    import pymdownx.details  # noqa: F401
    HAS_PYMDOWNX_DETAILS = True
except ImportError:
    HAS_PYMDOWNX_DETAILS = False

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEXTBOOK = os.path.join(ROOT, 'textbook')
LABS = os.path.join(ROOT, 'labs')
DATASETS_README = os.path.join(LABS, 'lab-datasets', 'README.md')
VERBOSE = '-v' in sys.argv or '--verbose' in sys.argv

FINAL_CHAPTER = 17
TAIL_SECTIONS = ['反模式与红线', '本章小结', '练习与思考', '延伸阅读']
ALERT_LABELS = r'(注意|提示|警告|风险|红线|纪律|反模式|前提|重要|口径)'
UNIT_RIGHT = ('月', '日', '年', '小时', '分钟', '次', '人', '台', '卡', '天',
              '周', '季', '千字', '百万', '万', '亿', '元', 's', 'kWh', 'tokens')
MERMAID_KEYWORDS = {
    'subgraph', 'end', 'direction', 'style', 'classdef', 'class',
    'linkstyle', 'click', 'acctitle', 'accdescr', 'flowchart', 'graph',
    'tb', 'td', 'bt', 'rl', 'lr',
}

ERRORS = []
WARNS = []


def err(label, line, msg):
    ERRORS.append((label, line, msg))


def warn(label, line, msg):
    WARNS.append((label, line, msg))


def parse_fences(lines):
    """返回 (裸开栏行号列表, mermaid块列表[(start_line, body)], 围栏内行号集合)

    兼容 MkDocs `??? note "..."` / `???+ note "..."` 折叠块内缩进 4 空格的代码围栏。
    """
    bare = []
    mermaid_blocks = []
    in_fence_lines = set()
    open_char = None
    open_len = 0
    open_lang = ''
    open_start = 0
    open_indent = 0
    buf = []

    for i, line in enumerate(lines, 1):
        m_open = re.match(r'^([ \t]*)(`{3,}|~{3,})(.*)$', line)
        if open_char is None:
            if m_open:
                indent_str = m_open.group(1).expandtabs(4)
                fence = m_open.group(2)
                rest = m_open.group(3).strip()
                open_char = fence[0]
                open_len = len(fence)
                open_indent = len(indent_str)
                open_lang = rest.split()[0].lower() if rest else ''
                open_start = i
                buf = []
                in_fence_lines.add(i)
                if not open_lang:
                    bare.append(i)
        else:
            in_fence_lines.add(i)
            m_close = re.match(
                r'^([ \t]*)(' + re.escape(open_char) + r'{' + str(open_len) + r',})\s*$', line
            )
            if m_close:
                if open_lang == 'mermaid':
                    mermaid_blocks.append((open_start, '\n'.join(buf)))
                open_char = None
                open_len = 0
                open_lang = ''
                open_indent = 0
                buf = []
            else:
                # 剥离与开栏等宽的前导缩进，便于折叠块内 Mermaid 语法解析
                expanded = line.expandtabs(4)
                if open_indent and len(expanded) >= open_indent and not expanded[:open_indent].strip():
                    buf.append(expanded[open_indent:])
                else:
                    buf.append(line)
    return bare, mermaid_blocks, in_fence_lines


def find_details_lines(lines, in_fence_lines):
    """识别 `??? note` / `???+ note` 折叠块覆盖的行号集合"""
    in_details = set()
    active = False
    for i, line in enumerate(lines, 1):
        if i in in_fence_lines:
            if active:
                in_details.add(i)
            continue
        if re.match(r'^\?{3}\+?\s+\w+', line):
            active = True
            in_details.add(i)
        elif active:
            if not line.strip() or line.startswith('    ') or line.startswith('\t'):
                in_details.add(i)
            else:
                active = False
    return in_details


def strip_frontmatter(raw):
    """去掉 YAML frontmatter，保持行数一致"""
    if raw.startswith('---\n'):
        end = raw.find('\n---\n', 4)
        if end != -1:
            n_nl = raw[:end + 5].count('\n')
            return ('\n' * n_nl) + raw[end + 5:]
    return raw


def strip_noise_lines(lines, in_fence_lines):
    """逐行清理代码/行内代码/HTML标签/Markdown链接目标/URL/属性列表，保留行号"""
    out = []
    in_html_comment = False
    for i, line in enumerate(lines, 1):
        if i in in_fence_lines:
            out.append('')
            continue
        s = line
        if in_html_comment:
            end = s.find('-->')
            if end == -1:
                out.append('')
                continue
            s = s[end + 3:]
            in_html_comment = False
        s = re.sub(r'<!--.*?-->', '', s)
        if '<!--' in s:
            s = s[:s.find('<!--')]
            in_html_comment = True

        # 行内代码（支持双反引号等）
        s = re.sub(r'``[^`]*``', ' ', s)
        s = re.sub(r'`[^`\n]*`', ' ', s)
        # Markdown 引用式链接定义 [id]: url "title"
        if re.match(r'^\s*\[[^\]]+\]:\s*\S+', s):
            out.append('')
            continue
        # 去掉 MkDocs 折叠块标题行 `??? note "标题"` 中的外层引号以免误判散文引号
        if re.match(r'^\?{3}\+?\s+\w+\s+"', s):
            s = re.sub(r'^(\?{3}\+?\s+\w+\s+)"([^"]*)"', r'\1\2', s)
        # 去掉 Markdown 链接/图片目标及可选标题，保留链接文字
        s = re.sub(r'\]\(\s*(?:<[^>]+>|[^\s)"\']+)(?:\s+"[^"]*"|\s+\'[^\']*\')?\s*\)', ']()', s)
        # 去掉 HTML 标签及其属性（含 href="..." / class="..."）
        s = re.sub(r'<[^>]+>', ' ', s)
        # 去掉 Markdown attr_list 属性块（如 {: .cls data-k="v" }）
        s = re.sub(r'\{[:.]?[^{}\n]*[=.#][^{}\n]*\}', ' ', s)
        # 去掉裸 URL
        s = re.sub(r'https?://\S+', ' ', s)
        # 去掉 key="value" 形式的代码/CLI/XML 属性片段
        s = re.sub(r'\b[A-Za-z_][\w.-]*="[^"]*"', ' ', s)
        out.append(s)
    return out


def is_csv_like(line):
    """粗判 CSV 行，避免误报 CSV 样本中的半角引号"""
    s = line.strip()
    if s.startswith('|'):
        return False
    if re.search(r',"[^"]*",', s) or (s.count(',') >= 2 and re.search(r'(^|,)"[^"]*"(,|$)', s)):
        return True
    return False


def count_mermaid_nodes(body):
    """统计 Mermaid flowchart/graph 块中的逻辑节点 ID 数"""
    lines = body.splitlines()
    if not lines:
        return False, 0
    header = lines[0].strip()
    if not re.match(r'^(flowchart|graph)\s+(LR|RL)\b', header, re.I):
        return False, 0

    nodes = set()
    arrow_re = re.compile(
        r'(?:<-->|o--o|x--x|-.->|==>|-->|---|-\.-|===|--\s+[^>]+-->|==\s+[^>]+==>|-\.\s+[^.]+-\.->)'
    )
    node_id_re = re.compile(r'^([A-Za-z_\u4e00-\u9fff][\w\u4e00-\u9fff-]*)\s*(?:[\[\(\{>]|:::|$)')

    for raw_line in lines[1:]:
        s = raw_line.strip()
        if not s or s.startswith('%%'):
            continue
        low = s.lower()
        first_word = re.split(r'\s+', low, 1)[0]
        if first_word in MERMAID_KEYWORDS:
            continue
        s_clean = re.sub(r'\|[^|]*\|', ' ', s)
        s_clean = re.sub(r'"[^"]*"', '""', s_clean)
        parts = arrow_re.split(s_clean)
        for part in parts:
            for seg in part.split('&'):
                seg = seg.strip()
                if not seg:
                    continue
                m = node_id_re.match(seg)
                if m:
                    nid = m.group(1)
                    if nid.lower() not in MERMAID_KEYWORDS:
                        nodes.add(nid)
    return True, len(nodes)


def build_chapter_headings():
    """扫描 textbook/第NN章_*.md，提取所有 ## / ### / #### 小节号（覆盖全部 17 章）"""
    headings = {}
    if not os.path.isdir(TEXTBOOK):
        return headings
    for fn in os.listdir(TEXTBOOK):
        m = re.match(r'^第(\d+)章.*\.md$', fn)
        if not m:
            continue
        ch = int(m.group(1))
        raw = io.open(os.path.join(TEXTBOOK, fn), encoding='utf-8').read()
        secs = set(re.findall(r'(?m)^#{2,4}\s+(\d+\.\d+(?:\.\d+)?)\b', raw))
        headings[ch] = secs
    return headings


def check_rendered_bold(label, raw):
    """用 Python-Markdown 渲染 HTML，检测代码块外是否残留字面 **"""
    if md_lib is None:
        return
    clean_src = strip_frontmatter(raw)
    exts = ['tables', 'fenced_code', 'sane_lists', 'attr_list', 'md_in_html', 'admonition']
    if HAS_PYMDOWNX_DETAILS:
        exts.append('pymdownx.details')
    html = md_lib.markdown(clean_src, extensions=exts)
    html = re.sub(r'<!--[\s\S]*?-->', '', html)
    html = re.sub(r'<pre[\s\S]*?</pre>', '', html, flags=re.I)
    html = re.sub(r'<code[\s\S]*?</code>', '', html, flags=re.I)
    html = re.sub(r'<script[\s\S]*?</script>', '', html, flags=re.I)
    html = re.sub(r'<style[\s\S]*?</style>', '', html, flags=re.I)
    text = re.sub(r'<[^>]+>', ' ', html)
    for m in re.finditer(r'\*\*', text):
        start = max(0, m.start() - 18)
        end = min(len(text), m.end() + 18)
        snippet = re.sub(r'\s+', ' ', text[start:end]).strip()
        err(label, 0, '渲染后残留字面 **：%s' % snippet[:50])
        break


def lint_file(label, path, kind, chapter_headings):
    """kind: 'chapter' | 'guide' | 'lab' | 'lab_readme'"""
    raw = io.open(path, encoding='utf-8').read()
    raw_lf = raw.replace('\r\n', '\n')
    lines = raw_lf.split('\n')
    chm = re.search(r'第(\d+)章', os.path.basename(path))
    ch = int(chm.group(1)) if chm else 0

    bare, mermaid_blocks, in_fence_lines = parse_fences(lines)
    in_details_lines = find_details_lines(lines, in_fence_lines)
    prose_lines = strip_noise_lines(lines, in_fence_lines)
    prose = '\n'.join(prose_lines)

    # 1. 裸代码块（所有文件）
    for line_no in bare:
        err(label, line_no, '裸代码块（未标语言）')

    # 2. Mermaid 水平布局 >4 节点（所有文件）
    for start_line, body in mermaid_blocks:
        is_lr, n_nodes = count_mermaid_nodes(body)
        if is_lr and n_nodes > 4:
            err(label, start_line, 'Mermaid 水平布局（LR/RL）节点数 %d > 4，请改为 flowchart TB' % n_nodes)

    # 3. 连续 Alert 标记（所有文件）
    for i in range(len(lines) - 1):
        if i + 1 in in_fence_lines:
            continue
        if re.match(r'^> \[!\w+\]\s*$', lines[i]) and re.match(r'^> \[!\w+\]', lines[i + 1]):
            err(label, i + 1, '连续 Alert 标记（渲染为空框）')

    # 4. 嵌套引用块 / 嵌套 Alert（所有文件）
    for i, l in enumerate(lines, 1):
        if i in in_fence_lines:
            continue
        if re.match(r'^> > \[!\w+\]', l):
            err(label, i, '嵌套 Alert：%s' % l.strip()[:36])
        elif re.match(r'^\s*>\s*>', l):
            err(label, i, '嵌套引用块（> >）影响排版，请展平或改用正文/Alert：%s' % l.strip()[:36])

    # 5. 文件尾单换行（所有文件）
    if not raw_lf.endswith('\n'):
        err(label, len(lines), '文件末尾缺换行')
    elif raw_lf.endswith('\n\n'):
        err(label, len(lines), '文件末尾多余空行')

    # 6. gstack 八环节禁用 → 施工 / 环节四：施工（排除“→ 施工图”“→ 施工力”）
    for i, s in enumerate(prose_lines, 1):
        if re.search(r'→\s*施工(?!图|力|阶段|队|方|者)|环节四[：:]\s*施工(?!图|力)', s):
            err(label, i, 'gstack 流程疑似误用“施工”（应使用 build）：%s' % lines[i - 1].strip()[:44])

    # 7. 跨章小节引用检查（所有文件，排除行内代码与代码块）
    for i, s in enumerate(prose_lines, 1):
        for cm in re.finditer(r'第\s*(\d+)\s*章[的\s·：]*(\d+\.\d+(?:\.\d+)?)', s):
            target_ch = int(cm.group(1))
            target_sec = cm.group(2)
            if target_ch not in chapter_headings:
                continue
            if target_sec not in chapter_headings[target_ch]:
                err(label, i, '跨章小节引用失效：%s（第 %d 章无此标题）' % (cm.group(0), target_ch))

    # 8. Python-Markdown 渲染后零裸露 **（所有文件）
    check_rendered_bold(label, raw_lf)

    # 9. 复选框列表前必须有空行（所有文件，支持折叠块内 4 空格缩进）
    for i, l in enumerate(lines, 1):
        if i in in_fence_lines:
            continue
        if re.match(r'^(    )?- \[ \]', l):
            prev = lines[i - 2] if i >= 2 else ''
            if prev.strip() and not re.match(r'^(    )?([-*]|\d+\.|^\s)', prev):
                if not re.match(r'^\?{3}\+?\s+\w+', prev):
                    err(label, i, '复选框列表前缺空行（会渲染成纯文本）')

    # 10. 中文散文引号口径：统一使用弯引号 “”，禁混用裸半角 "
    if kind != 'lab_readme':
        for i, s in enumerate(prose_lines, 1):
            if not s or '"' not in s:
                continue
            if not re.search(r'[\u4e00-\u9fff]', s):
                continue
            if is_csv_like(lines[i - 1]):
                continue
            err(label, i, '中文散文残留半角双引号 "（请改用弯引号 “”）：%s' % lines[i - 1].strip()[:44])

    # 11. 语义标签式裸引用块（WARN，非 lab_readme）
    if kind != 'lab_readme':
        for i, l in enumerate(lines, 1):
            if i in in_fence_lines:
                continue
            if re.match(r'^> \*\*' + ALERT_LABELS + r'[^*]{0,10}：\*\*', l):
                prev = lines[i - 2] if i >= 2 else ''
                if not re.match(r'^> \[!\w+\]', prev):
                    warn(label, i, '语义标签式裸引用块，宜改为 `> [!NOTE] 标签`：%s' % l[:34])

    # 12. 混合分隔链 / 单位被拆开（WARN / ERROR）
    TOKEN = r'[\u4e00-\u9fffA-Za-z0-9][\u4e00-\u9fffA-Za-z0-9.+#%\-]*'
    for m in re.finditer(r'(?<![\w/])(' + TOKEN + r'(?:\s*/\s*' + TOKEN + r')+)(?![\w/])', prose):
        c = m.group(1)
        if ' / ' in c and re.search(r'\S/\S', c):
            items = re.split(r'\s*/\s*', c)
            if any(it in UNIT_RIGHT for it in items):
                continue
            if c.startswith('本地/微调'):
                continue
            warn(label, 0, '混合链（同一串里 / 与 " / " 并存）：%s' % c)

    for m in re.finditer(r'\d+\s*元\s*/\s*月', prose):
        if ' / ' in m.group(0):
            err(label, 0, '价格单位被拆开：%s' % m.group(0))
    for m in re.finditer(r'tokens?\s*/\s*(日|次|s)\b', prose):
        if ' / ' in m.group(0):
            err(label, 0, '单位被拆开：%s' % m.group(0))

    # 13. 标题中英无空格 + 嵌套缩进 + 引用块版面指代
    for i, l in enumerate(lines, 1):
        if i in in_fence_lines:
            continue
        m = re.match(r'^#{2,4}\s+(.*)$', l)
        if m and re.search(r'[\u4e00-\u9fff][A-Za-z]|[A-Za-z][\u4e00-\u9fff]', m.group(1)):
            if not re.search(r'实操[一二三四五六]B?|Lab4B', m.group(1)):
                warn(label, i, '标题中英文之间缺空格：%s' % m.group(1)[:40])
        if i not in in_details_lines and re.match(r'^  \d+\.\s', l) and not re.match(r'^    ', l):
            warn(label, i, '疑似嵌套子列表只缩进 2 空格（应 4 空格）')
        if kind == 'chapter' and l.startswith('>') and re.search(
            r'见上表|见下表|见上图|见下图|如上图|如上表|如下图所示|见右图|见左图', l
        ):
            warn(label, i, '引用块内依赖版面的指代：%s' % l.strip()[:40])

    # ---- 以下仅对 textbook 第NN章 生效 ----
    if kind != 'chapter':
        return

    heads = re.findall(r'(?m)^##\s+(.+?)\s*$', raw_lf)
    for s in TAIL_SECTIONS:
        if not any(h.startswith(s) for h in heads):
            err(label, 0, '缺固定尾部节「## %s」' % s)
    order = [next((i for i, h in enumerate(heads) if h.startswith(s)), -1) for s in TAIL_SECTIONS]
    if all(o >= 0 for o in order) and order != sorted(order):
        err(label, 0, '固定尾部节顺序不对：%s' % order)

    nums = [int(m) for m in re.findall(r'(?m)^##\s+%d\.(\d+)\s' % ch, raw_lf)]
    if nums and nums != list(range(1, len(nums) + 1)):
        err(label, 0, '小节编号不连续：%s' % nums)

    caps = re.findall(r'(?m)^\*图\s*%d-(\d+)' % ch, raw_lf)
    capn = [int(x) for x in caps]
    if capn and capn != list(range(1, len(capn) + 1)):
        err(label, 0, '图号不连续：%s' % capn)

    n_mermaid = len(mermaid_blocks)
    if n_mermaid != len(capn):
        err(label, 0, 'mermaid 图 %d 张，图题 %d 条——每张图都要带 `*图 N-x：标题*`' % (n_mermaid, len(capn)))

    if ch != FINAL_CHAPTER and '下一章' not in raw_lf:
        warn(label, 0, '缺「下一章」导航（应写在「延伸阅读」最后一条）')

    head_zone = raw_lf[:raw_lf.find('\n## ') if '\n## ' in raw_lf else len(raw_lf)]
    if '**本章定位：**' not in head_zone:
        err(label, 0, '章首缺「**本章定位：**」')
    if '**本章学习目标：**' not in head_zone:
        err(label, 0, '章首缺「**本章学习目标：**」')
    if '## 本章导学' in raw_lf:
        err(label, 0, '仍存在已废弃的「## 本章导学」容器')
    for bad in ('**本章产出：**', '**前置知识：**', '**章节地图：**'):
        if bad in raw_lf:
            err(label, 0, '仍存在已废弃字段 %s' % bad)

    for i, l in enumerate(lines, 1):
        if i in in_fence_lines:
            continue
        if re.search(r'信息截至|截至 20\d\d|教材提炼|待核验|教学假设', l):
            warn(label, i, '过程性标注：%s' % l.strip()[:40])


def main():
    if not os.path.isdir(TEXTBOOK):
        print('[FATAL] 找不到 %s' % TEXTBOOK)
        return 2

    if md_lib is None:
        print('[WARN] 未安装 python-markdown，已跳过渲染后字面 ** 检查（pip install markdown）')

    chapter_headings = build_chapter_headings()
    checked = 0

    for fn in sorted(os.listdir(TEXTBOOK)):
        if not fn.endswith('.md'):
            continue
        path = os.path.join(TEXTBOOK, fn)
        kind = 'chapter' if fn.startswith('第') else 'guide'
        lint_file('textbook/' + fn, path, kind, chapter_headings)
        checked += 1

    if os.path.isdir(LABS):
        for fn in sorted(os.listdir(LABS)):
            if not fn.endswith('.md'):
                continue
            path = os.path.join(LABS, fn)
            kind = 'lab_readme' if fn.lower() == 'readme.md' else 'lab'
            lint_file('labs/' + fn, path, kind, chapter_headings)
            checked += 1

    if os.path.isfile(DATASETS_README):
        lint_file('labs/lab-datasets/README.md', DATASETS_README, 'lab_readme', chapter_headings)
        checked += 1

    def show(title, items):
        print('=' * 76)
        print('%s：%d' % (title, len(items)))
        print('=' * 76)
        if not items:
            return
        shown = items if VERBOSE else items[:30]
        for label, line, msg in shown:
            print('  %-46s L%-5s %s' % (label[:46], line or '-', msg))
        if len(items) > len(shown):
            print('  … 另有 %d 条（用 -v 看全部）' % (len(items) - len(shown)))

    print('style-lint.py: 已检查 %d 个文件（textbook/ + labs/ + lab-datasets/README.md）' % checked)
    show('ERROR（必须修）', ERRORS)
    print()
    show('WARN（建议修）', WARNS)
    print()
    if ERRORS:
        print('✗ 体例检查未通过：%d 个 ERROR，%d 个 WARN' % (len(ERRORS), len(WARNS)))
        return 1
    print('✓ 体例检查通过（0 ERROR，%d WARN）' % len(WARNS))
    return 0


if __name__ == '__main__':
    sys.exit(main())
