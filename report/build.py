from pathlib import Path
import re
import shutil
import subprocess
import time
import zipfile

root = Path(__file__).resolve().parent
build = root / 'build'
build.mkdir(exist_ok=True)
source = sorted(root.glob('*.tex'))
baseline = None
start = time.monotonic()
for stage in range(1, 5):
    print(f'XeLaTeX {stage}/4，目录和引用稳定后结束', flush=True)
    process = subprocess.Popen(['xelatex', '-no-shell-escape', '-interaction=nonstopmode',
                                '-halt-on-error', '-output-directory=build', 'main.tex'], cwd=root)
    while True:
        try:
            status = process.wait(timeout=15)
            break
        except subprocess.TimeoutExpired:
            print(f'已运行 {time.monotonic()-start:.0f} 秒，仍在编译，剩余时间取决于字体加载。', flush=True)
    if status:
        raise SystemExit(status)
    current = [(build / f'main.{ext}').read_bytes() for ext in ('aux', 'toc', 'out')]
    if current == baseline:
        break
    baseline = current
else:
    raise SystemExit('目录或引用尚未稳定，请检查 build/main.log')
log = (build / 'main.log').read_text(encoding='utf8', errors='replace')
errors = re.findall(r'^.*(?:Warning:|Overfull|Missing character|^!).*$', log, re.M)
if errors:
    raise SystemExit('\n'.join(errors))
shutil.copyfile(build / 'main.pdf', root / 'main.pdf')
with zipfile.ZipFile(root.parent / 'LaTeX源码.zip', 'w', zipfile.ZIP_DEFLATED) as archive:
    for path in [*source, root / 'build.py']:
        archive.write(path, 'report/' + path.name)
print(f'编译与源码打包结束，共 {time.monotonic()-start:.1f} 秒。')
