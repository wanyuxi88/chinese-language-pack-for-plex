# -*- coding: utf-8 -*-
"""Android 译文校验：占位符一致性、空译文、首尾空白、条目数对账（仅标准库）

Android 端的消息在运行时由 intl-messageformat 解析，占位符与原文不一致会直接抛错，
所以这里对 {name} 做严格比对。

用法（仓库根目录）：
    python tools/check_android.py
    python tools/check_android.py -v
退出码：0 通过；1 有失败项
"""
import csv
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ZH = os.path.join(ROOT, 'Android Clients', 'zh.json')
CAT = os.path.join(ROOT, 'Android Clients', 'catalog.csv')

def icu_vars(s):
    """提取 ICU 消息的顶层变量名。

    {name}            -> name
    {name, plural, ...} -> name，并继续解析 selector{body} 序列；
                           body 是分支正文，只有 body 内部的 {var} 才算变量，
                           所以 {count, plural, one {library}} 里的 library 不会被误报。
    标识符只认 ASCII。
    """
    out, i, n = set(), 0, len(s)

    def ident(p):
        q = p
        while q < n and (s[q] == '_' or (s[q].isascii() and s[q].isalnum())):
            q += 1
        return q

    while i < n:
        if s[i] != '{':
            i += 1
            continue
        j = i + 1
        while j < n and s[j] == ' ':
            j += 1
        k = ident(j)
        name = s[j:k]
        if not name:
            i += 1
            continue
        m = k
        while m < n and s[m] == ' ':
            m += 1
        if m < n and s[m] == '}':
            out.add(name)
            i = m + 1
            continue
        if m < n and s[m] == ',':
            out.add(name)
            p = m + 1
            while p < n:
                while p < n and s[p] in ' \t,':     # 跳过类型名与分隔符
                    p += 1
                if p >= n:
                    break
                if s[p] == '}':                      # 消息结束
                    p += 1
                    break
                q = p
                while q < n and s[q] not in '{,}':   # selector
                    q += 1
                if q >= n:
                    break
                if s[q] != '{':                      # 不是 selector{body}
                    p = q
                    continue
                depth, r = 1, q + 1                  # 找 body 的配对 }
                while r < n and depth:
                    if s[r] == '{':
                        depth += 1
                    elif s[r] == '}':
                        depth -= 1
                    r += 1
                out |= icu_vars(s[q + 1:r - 1])
                p = r
            i = p
            continue
        i = k
    return out


errors, warns = [], []
verbose = '-v' in sys.argv


def err(msg):
    errors.append(msg)


def warn(msg):
    warns.append(msg)


def main():
    if not os.path.exists(ZH):
        print('缺少 Android Clients/zh.json')
        return 1
    with open(ZH, encoding='utf-8') as fh:
        zh = json.load(fh)

    en = {}
    if os.path.exists(CAT):
        with open(CAT, encoding='utf-8-sig', newline='') as fh:
            for row in csv.DictReader(fh):
                en[row['id']] = row['english']

    for k, v in zh.items():
        if not isinstance(v, str):
            err('%s 译文不是字符串' % k)
            continue
        if not v.strip():
            err('%s 译文为空' % k)
            continue
        if v != v.strip():
            warn('%s 译文首尾有空白：%r' % (k, v))
        src = en.get(k)
        if not src or src == '(英文缺失)':
            continue
        want, got = icu_vars(src), icu_vars(v)
        if want != got:
            err('%s 占位符不一致 原文=%s 译文=%s  (%r -> %r)'
                % (k, sorted(want), sorted(got), src[:40], v[:40]))

    missing = [k for k in en if k not in zh]
    if missing:
        warn('catalog 有而 zh.json 缺 %d 条：%s' % (len(missing), missing[:5]))
    extra = [k for k in zh if en and k not in en]
    if extra:
        warn('zh.json 有而 catalog 缺 %d 条：%s' % (len(extra), extra[:5]))

    print('Android 端 %d 条（对照 %d 条）' % (len(zh), len(en)))
    print('占位符不一致 %d    空译文 %d    警告 %d' % (len(errors), 0, len(warns)))
    for e in errors:
        print('  错误 ' + e)
    if verbose:
        for w in warns:
            print('  警告 ' + w)
    elif warns:
        print('  （-v 查看警告明细）')
    print('RESULT ' + ('PASS' if not errors else 'FAIL'))
    return 0 if not errors else 1


if __name__ == '__main__':
    sys.exit(main())
