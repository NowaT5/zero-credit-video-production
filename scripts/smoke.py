"""Create original fixtures and render a four-second MP4 in a NEW folder."""
import importlib.util
from pathlib import Path
import sys
spec=importlib.util.spec_from_file_location('tests', Path(__file__).parents[1]/'tests/test_pipeline.py')
t=importlib.util.module_from_spec(spec); spec.loader.exec_module(t)
root=Path(sys.argv[1]).resolve()
root.mkdir(parents=True, exist_ok=False)
t.fixture(root)
t.p.write(root/'dependencies.json', t.p.dependencies())
t.p.render(root/'storyboard.json', root/'render')
print(root/'render/final.mp4')
