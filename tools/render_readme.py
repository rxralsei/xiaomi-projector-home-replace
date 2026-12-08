import markdown

src = r"C:\Users\22967\Desktop\Projector\README.draft.md"
dst = r"C:\Users\22967\Desktop\Projector\README.preview.html"

with open(src, "r", encoding="utf-8") as f:
    text = f.read()

html_body = markdown.markdown(
    text,
    extensions=["tables", "fenced_code", "sane_lists"],
    output_format="html5",
)

head = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>README Preview</title>
<style>
  body {
    max-width: 860px;
    margin: 40px auto;
    padding: 0 24px 120px;
    font-family: -apple-system, "Segoe UI", "Microsoft YaHei", "PingFang SC", sans-serif;
    font-size: 16px;
    line-height: 1.75;
    color: #1f2328;
    background: #ffffff;
  }
  h1 { font-size: 2em; border-bottom: 1px solid #d0d7de; padding-bottom: .3em; margin-top: 0; }
  h2 { font-size: 1.5em; border-bottom: 1px solid #d0d7de; padding-bottom: .3em; margin-top: 2em; }
  h3 { font-size: 1.2em; margin-top: 1.5em; }
  code {
    background: rgba(175,184,193,0.2);
    padding: .2em .4em;
    border-radius: 6px;
    font-size: 85%;
    font-family: "Cascadia Code", Consolas, "Courier New", monospace;
  }
  pre {
    background: #f6f8fa;
    padding: 16px;
    border-radius: 6px;
    overflow: auto;
    line-height: 1.45;
  }
  pre code { background: transparent; padding: 0; font-size: 90%; }
  blockquote {
    margin: 1em 0;
    padding: 0 1em;
    color: #59636e;
    border-left: .25em solid #d0d7de;
  }
  table { border-collapse: collapse; margin: 1em 0; display: block; overflow: auto; }
  th, td { border: 1px solid #d0d7de; padding: 6px 13px; }
  th { background: #f6f8fa; font-weight: 600; }
  tr:nth-child(2n) td { background: #f6f8fa; }
  a { color: #0969da; }
  hr { border: 0; border-top: 1px solid #d0d7de; margin: 2em 0; }
  ul, ol { padding-left: 2em; }
  li { margin: .35em 0; }
  strong { font-weight: 600; }
</style>
</head>
<body>
"""

tail = """
</body>
</html>
"""

with open(dst, "w", encoding="utf-8") as f:
    f.write(head + html_body + tail)

print("OK ->", dst)
