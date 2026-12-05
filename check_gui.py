#!/usr/bin/env python3
"""检查 GUI 结构是否完整，不依赖截图。"""
from __future__ import annotations

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")


def main() -> int:
    """入口：结构正常返回 0。"""
    import sfs_pack_tool_gui as gui

    app = gui.QApplication.instance() or gui.QApplication([])
    win = gui.App()
    checks: list[tuple[str, bool]] = []

    checks.append(("主窗口可创建", win is not None))
    checks.append(("页面数为 4", hasattr(win, "pages") and win.pages.count() == 4))
    checks.append(("体检入口存在", hasattr(win, "start_doctor")))
    checks.append(("安全修复入口存在", hasattr(win, "start_fix")))
    checks.append(("摘脚本入口存在", hasattr(win, "start_strip_scripts")))
    checks.append(("Toolkit 路径变量存在", hasattr(win, "toolkit_dir_var")))

    try:
        dialog = gui.StripScriptDialog(win, [], win.t, "demo.pack")
        checks.append(("摘脚本弹窗可创建", dialog.list_widget.count() == 0 and dialog.isVisible() is False))
        dialog.close()
    except Exception as exc:
        checks.append((f"摘脚本弹窗可创建（错误：{exc}）", False))

    ok = True
    for name, passed in checks:
        print(("[ OK ] " if passed else "[FAIL] ") + name)
        ok &= passed
    win.close()
    app.quit()
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
