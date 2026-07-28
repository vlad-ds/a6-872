#!/usr/bin/env python3
"""Preprocess the a6_872 paper markdown: code-span math-ification for pandoc."""
import re, sys

GREEK = {'delta':r'\delta','Delta':r'\Delta','beta':r'\beta','kappa':r'\kappa',
         'eta':r'\eta','mu':r'\mu','alpha':r'\alpha','sigma':r'\sigma','phi':r'\phi',
         'tau':r'\tau','Gamma':r'\Gamma','Omega':r'\Omega','Lambda':r'\Lambda',
         'chi':r'\chi','lambda':r'\lambda','Pi':r'\Pi','omega':r'\omega'}
OPS = [('<=', r'\le '), ('>=', r'\ge '), ('!=', r'\ne '), ('==>', r'\Rightarrow '),
       ('=/=>', r'\not\Rightarrow '), ('->', r'\to '), ('<->', r'\leftrightarrow '),
       ('...', r'\dots '), ('..', r'\,..\,'), ('*', r'\cdot ')]

CODEY = re.compile(r'(\.py|\.md|\.cpp|\.json|\.txt|\.sh|\.cff|/|--|__|@PY|http|verify_|check_|src|audits?|ledger|ship|runs|docs|data|tools|README|AUDIT|GAPS|ERRATA|CLAIM|LITERATURE|BULK|SHA|sha256|python|pytest|git|drop_l0|thm:|lemma:|cellclass:|gap:|rung:|table:|finding:|defect:|scope:|corpus:|measure:|obs:|plan:|pred:|proof:|receipt:|risk:|schema:|tool:|update:|wip:|fix:|bound:|conflict:)')

def sub_token(m):
    t = m.group(0)
    if t in GREEK: return GREEK[t]
    if len(t) > 1 and not t.isdigit():
        return r'\mathrm{%s}' % t
    return t

def mathify(s):
    # split off subscripts: word_sub -> base + _{sub}
    def subscript(m):
        base, sub = m.group(1), m.group(2)
        b = GREEK.get(base, base if len(base)==1 else r'\mathrm{%s}'%base)
        sub2 = GREEK.get(sub, sub if len(sub)<=1 or sub.isdigit() else r'\mathrm{%s}'%sub)
        return '%s_{%s}' % (b, sub2)
    s = re.sub(r'\b([A-Za-z]+)_([A-Za-z0-9]+)\b', subscript, s)
    s = re.sub(r'(?<=[A-Za-z0-9}])\*', r'^{*}', s)   # v* etc: superscript star, not product
    for a,b in OPS: s = s.replace(a,b)
    # remaining bare words
    s = re.sub(r'(?<!\\)\b([A-Za-z][A-Za-z]+)\b(?!\})', sub_token, s)
    # single letters left as-is (math italic). Fix \mathrm{...} that got greek inside? none.
    s = s.replace('%', r'\%').replace('#', r'\#').replace('&', r'\&')
    s = re.sub(r' {6,}', r' \\qquad ', s)
    return s.strip()

def convert_span(m):
    body = m.group(1)
    if CODEY.search(body):
        return r'\texttt{%s}' % body.replace('\\','\\textbackslash{}').replace('_', r'\_').replace('#',r'\#').replace('%',r'\%').replace('&',r'\&').replace('{',r'\{').replace('}',r'\}').replace('^',r'\^{}').replace('~',r'\~{}')
    return '$%s$' % mathify(body)

EQLINE = re.compile(r'^[\sA-Za-z0-9_()+\-=<>|.,:*/{}\[\]!]+$')
def is_eqblock(lines):
    joined = ' '.join(lines)
    if CODEY.search(joined): return False
    if not any('=' in l or '<=' in joined or '>=' in joined for l in lines): return False
    return all((not l.strip()) or EQLINE.match(l) for l in lines)

def process(text):
    out, i = [], 0
    lines = text.split('\n')
    n = len(lines)
    while i < n:
        line = lines[i]
        if line.startswith('```'):
            j = i+1
            while j < n and not lines[j].startswith('```'): j += 1
            block = lines[i+1:j]
            if is_eqblock(block):
                out.append(r'\begin{quote}\begin{gather*}')
                rows = [mathify(l.strip()) for l in block if l.strip()]
                out.append((' \\\\\n').join(rows))
                out.append(r'\end{gather*}\end{quote}')
            else:
                out.append('```')
                out.extend(block)
                out.append('```')
            i = j+1
            continue
        # inline spans
        line = re.sub(r'`([^`]+)`', convert_span, line)
        line = line.replace('∎', r'$\blacksquare$')
        out.append(line)
        i += 1
    return '\n'.join(out)

src = open(sys.argv[1]).read()
open(sys.argv[2],'w').write(process(src))
print("preprocessed OK")
