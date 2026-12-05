bl_info = {
	"name": "FatCat Forge",
	"description": "Tools for easy create and export low-poly game assets",
	"author": "FatCat",
	"version": (2024, 3, 3),
	"blender": (4, 2, 0),
	"location": "3D View > Sidebar (N) > FatCat Forge",
	"category": "Object",
	"wiki_url": "https://github.com/mike-wazouski-ai",
	"tracker_url": "https://github.com/mike-wazouski-ai",
	"doc_url": "https://github.com/mike-wazouski-ai",
}

from . import props
from . import preferences
from . import utils
from . import origin_tools
from . import rename_tools
from . import uv_tools
from . import import_export_tools
from . import material_tools
from . import other_tools

modules_names = (
	props,
	origin_tools,
	rename_tools,
	uv_tools,
	import_export_tools,
	material_tools,
	other_tools,
	preferences
)

def register():
	for module_name in modules_names:
		module_name.register()

def unregister():
	for module_name in reversed(modules_names):
		module_name.unregister()