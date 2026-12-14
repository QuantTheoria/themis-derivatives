# Themis Python 0.1.0

独立的衍生品估值与风险分析 Python 项目。第一阶段聚焦解析估值、统一计算口径与开源工程基础，不依赖 Java、C++ DLL 或第三方运行时库。支持普通欧式期权、现金/资产二元期权、远期、固定末期现金流、五项基础 Greeks、隐含波动率、确定性利率曲线、历史定盘、定盘与支付日期分离。

Windows PowerShell（已安装 Python 3.10）：

```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e '.[dev]'
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe examples\quickstart.py
.\.venv\Scripts\python.exe -m themis examples\dated.json
```

也可以直接执行 `powershell -ExecutionPolicy Bypass -File scripts/verify.ps1`，完成依赖安装、测试、打包检查。开发依赖安装需要网络或本地软件包缓存。

- [原理与口径](docs/models.md)
- [API 说明](docs/api.md)
- [研发路线](docs/roadmap.md)
- [Git 发布指引](docs/release.md)

该版本属于研发基础版，并非完整商业估值引擎。后续将逐步实现 MC、PDE、雪球、障碍、区间累计、Wing/Dupire、VaR 等。公开发布前应确认权属与许可，禁止提交私有参考资产。
