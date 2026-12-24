"""Register both bundled source node families when cloned into custom_nodes/.

If this repository were named Comfyui-ImageFixer, its root __init__.py would
be discovered as a ComfyUI node package. Otherwise simply copy the two explicit
source node packages from the repository root into ComfyUI/custom_nodes/.
"""
import importlib

_refine = importlib.import_module("Comfyui-ImageFixer")
_post = importlib.import_module("Comfyui-ImageFixer-Postprocess")
NODE_CLASS_MAPPINGS = {**_refine.NODE_CLASS_MAPPINGS, **_post.NODE_CLASS_MAPPINGS}
NODE_DISPLAY_NAME_MAPPINGS = {
    **_refine.NODE_DISPLAY_NAME_MAPPINGS,
    **_post.NODE_DISPLAY_NAME_MAPPINGS,
}
__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]
