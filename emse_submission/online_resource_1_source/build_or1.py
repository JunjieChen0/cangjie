"""Build Online Resource 1 (LaTeX) from the JSS supplementary Markdown and the EMSE handoff files.

Usage: python build_or1.py <supp_md> <handoff_dir> <old_main_tex> <out_dir>
"""
import re
import shutil
import sys
from pathlib import Path

BS = chr(92)
SUPP_MD, HANDOFF, OLD_MAIN, OUT = (Path(a) for a in sys.argv[1:5])

# Section numbers of the EMSE main text (from main.aux of the writing author's source).
MAIN_REFS = {
    "sec:residual": "Section~5.3",
    "sec:rq2": "Section~4.2",
    "sec:heldout": "Section~6.5",
    "sec:threats": "Section~7",
    "sec:internal": "Section~7.2",
    "sec:budget15": "Section~4.2.1",
    "tab:models": "Table~1",
}

# ---------------------------------------------------------------- inline Markdown
SPECIAL = {"#": BS + "#", "$": BS + "$", "%": BS + "%", "&": BS + "&", "_": BS + "_",
           "{": BS + "{", "}": BS + "}", "~": BS + "textasciitilde{}", "^": BS + "textasciicircum{}",
           BS: BS + "textbackslash{}", "<": BS + "textless{}", ">": BS + "textgreater{}"}


def esc(t):
    return "".join(SPECIAL.get(c, c) for c in t)


def esc_code(t):
    out, run = [], 0
    for c in t:
        out.append(SPECIAL.get(c, c))
        run = run + 1 if c.isalnum() else 0
        if c in "_/.-,|=" or run >= 12:
            out.append(BS + "allowbreak{}")
            run = 0
    return BS + "texttt{" + "".join(out) + "}"


TOKEN = re.compile(r"`([^`]+)`|\[([^\]]+)\]\(([^)]+)\)|\*\*(.+?)\*\*|(?<![*\w])\*([^*\s][^*]*?)\*(?![*\w])")


def inl(t):
    out, pos = [], 0
    for m in TOKEN.finditer(t):
        out.append(esc(t[pos:m.start()]))
        code, ltext, url, bold, ital = m.groups()
        if code is not None:
            out.append(esc_code(code))
        elif ltext is not None:
            out.append(link(ltext, url))
        elif bold is not None:
            out.append(BS + "textbf{" + inl(bold) + "}")
        else:
            out.append(BS + "emph{" + inl(ital) + "}")
        pos = m.end()
    out.append(esc(t[pos:]))
    return "".join(out)


def link(text, url):
    if url.startswith("http"):
        return BS + "href{" + url + "}{" + inl(text) + "}"
    if url.startswith("data/"):
        code = esc_code(url)
        if text.strip("`") == url:
            return code + " (Online Resource~2)"
        return inl(text) + " (Online Resource~2, " + code + ")"
    if url == "figures/cost_replay_diff.pdf":
        return "Figure~" + BS + "ref{fig:cost-diff}"
    raise ValueError("unhandled link " + url)


# ---------------------------------------------------------------- tables
def split_row(line):
    line = line.strip()[1:-1]
    cells = re.split(r"(?<!\\)\|", line)
    return [c.strip().replace(BS + "|", "|") for c in cells]


def plain_len(c):
    c = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", c)
    return len(c.replace("`", "").replace("**", ""))


def table(lines):
    head = split_row(lines[0])
    aligns = ["r" if s.strip().endswith(":") else "l" for s in split_row(lines[1])]
    rows = [split_row(l) for l in lines[2:]]
    n = len(head)
    rows = [r + [""] * (n - len(r)) for r in rows]
    maxl = [max(plain_len(r[i]) for r in [head] + rows) for i in range(n)]
    capped = [min(m, 70) for m in maxl]
    total = sum(capped) + 2 * n
    landscape = total > 125
    size = BS + "footnotesize" if total <= 170 else BS + "scriptsize"
    char_cm = 0.155 if size.endswith("footnotesize") else 0.135
    width_cm = 23.6 if landscape else 16.0
    long_cols = [i for i in range(n) if capped[i] > 16]
    fixed = sum(maxl[i] * char_cm + 0.25 for i in range(n) if i not in long_cols)
    spare = max(width_cm - fixed - 0.25 * len(long_cols), 2.0 * max(len(long_cols), 1))
    need = sum(maxl[i] * char_cm for i in long_cols)
    spec = []
    for i in range(n):
        if i in long_cols and need > spare:
            w = max(spare * capped[i] / sum(capped[j] for j in long_cols), 1.4)
            spec.append(">{" + BS + "raggedright" + BS + "arraybackslash}p{%.2fcm}" % w)
        else:
            spec.append(aligns[i])
    hdr = " & ".join(BS + "textbf{" + inl(h) + "}" for h in head) + " " + BS + BS
    body = [" & ".join(inl(c) for c in r) + " " + BS + BS for r in rows]
    tex = [BS + "begingroup" + size, BS + "setlength{" + BS + "tabcolsep}{3pt}",
           BS + "begin{longtable}{@{}" + "".join(spec) + "@{}}", BS + "toprule", hdr, BS + "midrule",
           BS + "endfirsthead", BS + "toprule", hdr, BS + "midrule", BS + "endhead",
           BS + "bottomrule", BS + "endfoot"] + body + [BS + "end{longtable}", BS + "endgroup"]
    return "\n".join(tex), landscape


# ---------------------------------------------------------------- Markdown sections
def md_blocks(text):
    blocks, cur, kind = [], [], None
    for line in text.splitlines():
        k = "blank" if not line.strip() else "table" if line.startswith("|") else "head" if line.startswith("#") else "para"
        if k == "head":
            if cur:
                blocks.append((kind, cur))
            blocks.append(("head", [line]))
            cur, kind = [], None
        elif k == "blank":
            if cur:
                blocks.append((kind, cur))
            cur, kind = [], None
        else:
            if kind not in (None, k):
                blocks.append((kind, cur))
                cur = []
            cur.append(line)
            kind = k
    if cur:
        blocks.append((kind, cur))
    return blocks


FIG_S1 = re.compile(r"^\*\*Supplementary Figure S1\. (.+?)\*\* \(\[vector PDF\]\(figures/cost_replay_diff\.pdf\)\)\. (.*)$")


def figure(path, caption, label, num):
    return "\n".join([BS + "renewcommand{" + BS + "thefigure}{" + num + "}",
                      BS + "begin{figure}[!htbp]", BS + "centering",
                      BS + "includegraphics[width=" + BS + "linewidth]{" + path + "}",
                      BS + "caption{" + caption + BS + "label{" + label + "}}", BS + "end{figure}"])


def render_blocks(blocks):
    """Return a list of (tex, landscape_flag) chunks."""
    chunks = []
    for kind, lines in blocks:
        if kind == "head":
            level = len(re.match(r"#+", lines[0]).group(0))
            if level == 3:
                chunks.append((BS + "subsection*{" + inl(lines[0][level:].strip()) + "}", False))
            continue
        if kind == "table":
            chunks.append(table(lines))
            continue
        para = " ".join(lines)
        m = FIG_S1.match(para)
        if m:
            cap = inl(m.group(1)) + ". " + inl(m.group(2))
            chunks.append((figure("figures/cost_replay_diff.pdf", cap, "fig:cost-diff", "S3"), False))
            continue
        chunks.append((inl(para), False))
    return chunks


def join_chunks(chunks):
    out, in_land = [], False
    for tex, land in chunks:
        if land and not in_land:
            out.append(BS + "landscapebegin")
            in_land = True
        if not land and in_land:
            out.append(BS + "landscapeend")
            in_land = False
        out.append(tex)
    if in_land:
        out.append(BS + "landscapeend")
    return "\n\n".join(out)


# ---------------------------------------------------------------- handoff LaTeX
def handoff(text, table_nums=(), figure_num=None):
    t = text
    for lab, repl in MAIN_REFS.items():
        t = t.replace("Section~" + BS + "ref{" + lab + "}", repl + " of the main text")
        t = t.replace("Table~" + BS + "ref{" + lab + "}", repl + " of the main text")
        assert BS + "ref{" + lab + "}" not in t, lab
    t = re.sub(re.escape(BS) + r"label\{sec:[^}]*\}", "", t)
    t = re.sub(re.escape(BS) + r"(?:sub)*section\{([^}]*)\}", lambda m: BS + "subsection*{" + m.group(1) + "}", t)
    nums = list(table_nums)

    def tab(m):
        return BS + "renewcommand{" + BS + "thetable}{" + nums.pop(0) + "}\n" + m.group(0)

    t = re.sub(re.escape(BS) + r"begin\{table\}", tab, t)
    assert not nums, "unused table numbers"
    if figure_num:
        t = t.replace(BS + "begin{figure}",
                      BS + "renewcommand{" + BS + "thefigure}{" + figure_num + "}\n" + BS + "begin{figure}", 1)
    return t.strip()


def read(name):
    return (HANDOFF / name).read_text(encoding="utf-8")


def s26_s27():
    paras = [p.strip() for p in read("S26_S27_Execution_and_Services.tex").split("\n\n") if p.strip()]
    assert len(paras) == 19, len(paras)
    to27 = {5, 6, 7, 12, 18}
    s26 = [paras[i] for i in range(19) if i not in to27]
    s27 = [paras[i] for i in sorted(to27)]
    s26.insert(s26.index(paras[13]), BS + "subsection*{Execution checks and initial code}")
    s26.insert(0, BS + "subsection*{Experimental matrix and run exceptions}")
    s27.insert(0, BS + "subsection*{Fifteen-call follow-up, service routes, and reruns}")
    return handoff("\n\n".join(s26)), handoff("\n\n".join(s27))


def old_pooled_paragraphs():
    lines = OLD_MAIN.read_text(encoding="utf-8").splitlines()
    a, b = lines[730], lines[732]
    assert a.startswith(BS + "textbf{Pooled Holm correction and permutation resolution.}"), a[:60]
    assert b.startswith("In G/A/R/B, the 10,000-draw Monte Carlo pool"), b[:60]
    return a + "\n\n" + b


def build():
    md = SUPP_MD.read_text(encoding="utf-8")
    parts = re.split(r"(?m)^## (Table S\d+\..*)$", md)
    preamble_md, secs = parts[0], list(zip(parts[1::2], parts[2::2]))
    assert len(secs) == 30
    s26x, s27x = s26_s27()
    extra = {
        "S5": [handoff(read("S5_Original_30_Endpoints.tex"), ["S5a"])],
        "S10": [BS + "subsection*{Ten-call trajectory}\n\n" + handoff(read("Ten_Call_Trajectory.tex"), figure_num="S1")],
        "S21": [handoff(read("S21_Original_Interaction_Scope.tex"))],
        "S24": [handoff(read("Offline_Retriever_Selection.tex"), ["S24a"])],
        "S25": [BS + "subsection*{Robustness details}\n\n" + handoff(read("S25_Robustness.tex"))],
        "S26": [s26x],
        "S27": [s27x, BS + "subsection*{Fifteen-call trajectories}\n\n"
                + handoff(read("Fifteen_Call_Trajectory.tex"), figure_num="S2")],
        "S29": [handoff(read("S29_Rule_Source_and_Ceiling_Checks.tex"), ["S29a"]),
                handoff(old_pooled_paragraphs()),
                handoff(read("S29_Pooled_Holm_Table.tex"), ["S29b"])],
        "S30": [handoff(read("S30_Cost_Analysis.tex"))],
    }
    illustrative = handoff(read("Illustrative_Repairs.tex")).replace(BS + "subsection*{Illustrative repairs}", "", 1).strip()

    intro_paras = [l for k, l in md_blocks(preamble_md) if k == "para"]
    assert intro_paras[0][0].startswith("Tables S1–S30 document"), intro_paras[0][0][:40]
    intro = ("Tables S1--S30 and Figures S1--S3 document the study design, results, execution audit, and "
             "sensitivity analyses. Some sections also contain detailed methods, checks, and examples that the "
             "main text summarizes; tables added to a section are numbered with a letter suffix (for example, "
             "Table~S24a). The machine-readable outputs and a file index that identifies the source of each table "
             "are provided as Online Resource~2.\n\n" + inl(" ".join(intro_paras[1])))

    body = []
    for title, content in secs:
        num = re.match(r"Table (S\d+)\.", title).group(1)
        chunks = render_blocks(md_blocks(content))
        if any(land for _, land in chunks):
            # one landscape run per section avoids near-empty portrait pages before wide tables
            chunks = [(tex, True) for tex, _ in chunks]
        head = BS + "section*{" + inl(title) + "}" + BS + "addcontentsline{toc}{section}{" + inl(title) + "}"
        chunks[0] = (head + "\n\n" + chunks[0][0], chunks[0][1])
        for e in extra.get(num, []):
            chunks.append((e, False))
        chunks.append((BS + "FloatBarrier", False))
        body.append(join_chunks(chunks))
        if num == "S14":
            t = "Illustrative repairs"
            body.append(BS + "section*{" + t + "}" + BS + "addcontentsline{toc}{section}{" + t + "}\n\n"
                        + illustrative + "\n\n" + BS + "FloatBarrier")

    tpl = (Path(__file__).parent / "or1_template.tex").read_text(encoding="utf-8")
    doc = tpl.replace("%%INTRO%%", intro).replace("%%BODY%%", "\n\n".join(body))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "figures").mkdir(exist_ok=True)
    (OUT / "ESM_1.tex").write_text(doc, encoding="utf-8")
    shutil.copy(HANDOFF / "figures" / "fig5_rounds10_curve.pdf", OUT / "figures")
    shutil.copy(HANDOFF / "figures" / "budget15_curves.pdf", OUT / "figures")
    shutil.copy(SUPP_MD.parent / "figures" / "cost_replay_diff.pdf", OUT / "figures")


if __name__ == "__main__":
    build()
