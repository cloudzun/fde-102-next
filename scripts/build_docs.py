# -*- coding: utf-8 -*-
"""构建 FDE-102 统一文档站点：同步 textbook/、labs/、resources/、wizards/ 与静态资源到 docs/。
用法: python scripts/build_docs.py   （本地与 CI 通用）
"""
import glob
import os
import re
import shutil

# 仓库根 = 本文件(scripts/build_docs.py)的上两级目录
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")

SKIP_SUBSTR = ("讲师版",)
SKIP_NAMES = {"__pycache__", ".DS_Store", "Thumbs.db"}


def should_skip(name):
    return name in SKIP_NAMES or any(s in name for s in SKIP_SUBSTR)


def ignore_filter(_dirpath, names):
    return [n for n in names if should_skip(n)]


def copy_file(src, dst_dir):
    name = os.path.basename(src)
    if should_skip(name):
        return False
    os.makedirs(dst_dir, exist_ok=True)
    shutil.copy2(src, os.path.join(dst_dir, name))
    return True


def count_files(directory):
    total = 0
    if not os.path.isdir(directory):
        return 0
    for _root, _dirs, files in os.walk(directory):
        total += len(files)
    return total


def natural_key(path_or_name):
    name = os.path.basename(path_or_name)
    m = re.search(r"(\d+)", name)
    return (int(m.group(1)) if m else 999, name)


def main():
    # 清空重建 docs/
    if os.path.isdir(DOCS):
        shutil.rmtree(DOCS)
    for sub in ("textbook", "labs", "resources", "wizards", "assets", "javascripts"):
        os.makedirs(os.path.join(DOCS, sub), exist_ok=True)

    counts = {}

    # 1. 教材正文（00 导读 + 第01–16章）及教材内嵌资源
    tb_md = 0
    for f in sorted(glob.glob(os.path.join(ROOT, "textbook", "*.md")), key=natural_key):
        if copy_file(f, os.path.join(DOCS, "textbook")):
            tb_md += 1
    tb_assets = os.path.join(ROOT, "textbook", "assets")
    tb_assets_count = 0
    if os.path.isdir(tb_assets):
        shutil.copytree(tb_assets, os.path.join(DOCS, "textbook", "assets"), ignore=ignore_filter)
        tb_assets_count = count_files(os.path.join(DOCS, "textbook", "assets"))
    counts["textbook_md"] = tb_md
    counts["textbook_assets"] = tb_assets_count

    # 2. 实验手册 labs/*.md + labs/lab3-policy-docs/（含 Lab3-policy-docs.zip）
    lab_md = 0
    for f in sorted(glob.glob(os.path.join(ROOT, "labs", "*.md"))):
        if copy_file(f, os.path.join(DOCS, "labs")):
            lab_md += 1
    policy_docs = os.path.join(ROOT, "labs", "lab3-policy-docs")
    policy_count = 0
    if os.path.isdir(policy_docs):
        dst_policy = os.path.join(DOCS, "labs", "lab3-policy-docs")
        shutil.copytree(policy_docs, dst_policy, ignore=ignore_filter)
        policy_count = count_files(dst_policy)
    counts["labs_md"] = lab_md
    counts["lab3_policy_docs"] = policy_count

    # 3. 随书资源 resources/（environment / templates / certification / index / README.md）
    res_src = os.path.join(ROOT, "resources")
    res_count = 0
    if os.path.isdir(res_src):
        dst_res = os.path.join(DOCS, "resources")
        shutil.rmtree(dst_res)
        shutil.copytree(res_src, dst_res, ignore=ignore_filter)
        res_count = count_files(dst_res)
    counts["resources"] = res_count

    # 4. 交互向导 wizards/（index.md 与全部 *.html）
    wiz_src = os.path.join(ROOT, "wizards")
    wiz_md = 0
    wiz_html = 0
    if os.path.isdir(wiz_src):
        wiz_idx = os.path.join(wiz_src, "index.md")
        if os.path.isfile(wiz_idx) and copy_file(wiz_idx, os.path.join(DOCS, "wizards")):
            wiz_md += 1
        for f in sorted(glob.glob(os.path.join(wiz_src, "*.html"))):
            if copy_file(f, os.path.join(DOCS, "wizards")):
                wiz_html += 1
    counts["wizards_md"] = wiz_md
    counts["wizards_html"] = wiz_html

    # 5. 根文档：index.md、CHANGELOG.md（若存在）
    root_docs = 0
    for name in ("index.md", "CHANGELOG.md"):
        src = os.path.join(ROOT, name)
        if os.path.isfile(src) and copy_file(src, DOCS):
            root_docs += 1
    counts["root_docs"] = root_docs

    # 6. 静态资源：assets/extra.css、assets/vendor/、javascripts/*.js
    extra_css = os.path.join(ROOT, "assets", "extra.css")
    asset_count = 0
    if os.path.isfile(extra_css) and copy_file(extra_css, os.path.join(DOCS, "assets")):
        asset_count += 1
    vendor = os.path.join(ROOT, "assets", "vendor")
    if os.path.isdir(vendor):
        dst_vendor = os.path.join(DOCS, "assets", "vendor")
        shutil.copytree(vendor, dst_vendor, ignore=ignore_filter)
        asset_count += count_files(dst_vendor)
    counts["assets"] = asset_count

    js_dir = os.path.join(ROOT, "javascripts")
    js_count = 0
    if os.path.isdir(js_dir):
        for f in sorted(glob.glob(os.path.join(js_dir, "*.js"))):
            if copy_file(f, os.path.join(DOCS, "javascripts")):
                js_count += 1
    counts["javascripts"] = js_count

    # 7. 安全网复检：确认 docs/ 下不含“讲师版”
    leaked = []
    for r, _d, files in os.walk(DOCS):
        for fn in files:
            if any(s in fn for s in SKIP_SUBSTR):
                leaked.append(os.path.join(r, fn))
    if leaked:
        raise RuntimeError(f"build_docs.py: 检测到讲师版文件泄漏到 docs/: {leaked}")

    total = count_files(DOCS)
    print("build_docs.py: 同步完成（已跳过任何匹配“讲师版”的文件）")
    print(f"  - textbook/       : {counts['textbook_md']} 个 Markdown + {counts['textbook_assets']} 个素材")
    print(f"  - labs/           : {counts['labs_md']} 个 Markdown + {counts['lab3_policy_docs']} 个政策语料文件")
    print(f"  - resources/      : {counts['resources']} 个文件")
    print(f"  - wizards/        : {counts['wizards_md']} 个索引页 + {counts['wizards_html']} 个交互向导 HTML")
    print(f"  - 根文档          : {counts['root_docs']} 个（index.md / CHANGELOG.md）")
    print(f"  - assets/ & js/   : {counts['assets']} 个静态资源 + {counts['javascripts']} 个 JS 脚本")
    print(f"  - docs/ 总计      : {total} 个文件")


if __name__ == "__main__":
    main()
