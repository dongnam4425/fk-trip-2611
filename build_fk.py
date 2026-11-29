"""src/template.html + src/trip-data.js 를 합쳐 index.html 을 만든다. (Python 만으로)
Motion 라이브러리는 지금 index.html 안에 들어 있는 것을 그대로 다시 쓴다.
사용법: python3 build_fk.py  [motion.js 경로(선택)]
"""
import sys, pathlib
root = pathlib.Path(__file__).resolve().parent
src = root / "src"
out = root / "index.html"
t = (src / "template.html").read_text(encoding="utf-8")
seed = (src / "trip-data.js").read_text(encoding="utf-8")
if len(sys.argv) > 1:
    motion = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
else:
    idx = out.read_text(encoding="utf-8")
    mark = '<div id="root"></div>\n<script>'
    a = idx.index(mark) + len(mark)
    b = idx.index("</script>\n<script>\n{", a)
    motion = idx[a:b]
t = t.replace("<script>/*MOTION*/</script>", "<script>" + motion + "</script>", 1)
t = t.replace("/*SEED*/", seed, 1)
out.write_text(t, encoding="utf-8")
print("index.html 생성 완료")
