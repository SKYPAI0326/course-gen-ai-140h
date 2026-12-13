#!/usr/bin/env python3
# 補上 PRAC5 頁缺少的 sectionDots 填充 JS。
# 區塊取自 repo 標準實作 part3/CH3-1.html（自動掃 .lesson-section 生圓點 + IntersectionObserver）。
# 插入點：檔案最後一個 </body> 之前。idempotent — 已有則跳過。
import sys, pathlib

BLOCK = """<script>
(function(){
  const sections = Array.from(document.querySelectorAll('.lesson-section'));
  const nav = document.getElementById('sectionDots');
  if (!sections.length || !nav) return;
  sections.forEach((sec, i) => {
    const btn = document.createElement('button');
    btn.className = 'sdot';
    btn.title = sec.querySelector('.section-heading')?.textContent?.trim().slice(0, 20) || ('第 ' + (i+1) + ' 節');
    btn.addEventListener('click', () => sec.scrollIntoView({ behavior: 'smooth', block: 'start' }));
    nav.appendChild(btn);
  });
  const dotIo = new IntersectionObserver(entries => {
    entries.forEach(e => {
      e.target.classList.add('visible');
      const i = sections.indexOf(e.target);
      if (i >= 0) nav.children[i]?.classList.toggle('active', e.isIntersecting);
    });
    nav.classList.toggle('visible', Array.from(nav.children).some(d => d.classList.contains('active')));
  }, { threshold: .15 });
  sections.forEach(s => dotIo.observe(s));
})();
</script>
"""

base = pathlib.Path(__file__).resolve().parent.parent  # part5/
for n in range(1, 13):
    f = base / f"PRAC5-{n}.html"
    html = f.read_text(encoding="utf-8")
    if "getElementById('sectionDots')" in html:
        print(f"PRAC5-{n}: 已有 JS，跳過")
        continue
    idx = html.rfind("</body>")
    if idx == -1:
        print(f"PRAC5-{n}: 找不到 </body>，跳過")
        continue
    new = html[:idx] + BLOCK + html[idx:]
    f.write_text(new, encoding="utf-8")
    print(f"PRAC5-{n}: 已插入 sectionDots JS")
