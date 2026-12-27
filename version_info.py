"""Writes the details Windows shows under Properties > Details for TubeLoader.exe. Used by build.bat."""
import re
import sys
from pathlib import Path

version = re.search(r'^VERSION = "(.+?)"', Path("TubeLoader.pyw").read_text("utf-8"), re.M)[1]
nums = tuple(([int(n) for n in version.split(".")] + [0] * 4)[:4])
fields = {"CompanyName": "BuiltByWestL", "FileDescription": "Tube Loader", "FileVersion": version,
          "InternalName": "TubeLoader", "LegalCopyright": "MIT License. Copyright (c) 2026 BuiltByWestL",
          "OriginalFilename": "TubeLoader.exe", "ProductName": "Tube Loader", "ProductVersion": version}
strings = ", ".join(f"StringStruct({k!r}, {v!r})" for k, v in fields.items())
Path(sys.argv[1]).write_text(
    f"VSVersionInfo(ffi=FixedFileInfo(filevers={nums}, prodvers={nums}), kids=["
    f"StringFileInfo([StringTable('040904B0', [{strings}])]), "
    "VarFileInfo([VarStruct('Translation', [1033, 1200])])])\n", "utf-8")
