import os
import folder_paths
from comfy_api.latest import IO, UI
from comfy_extras.nodes_save_3d import mesh_item_to_glb_bytes

class SaveGLBAsImage(IO.ComfyNode):
    @classmethod
    def define_schema(cls):
        return IO.Schema(node_id="SaveGLBAsImage", display_name="Save GLB (as image output)",
            category="3d", is_output_node=True,
            inputs=[IO.Mesh.Input("mesh"), IO.String.Input("filename_prefix", default="3d/wanqing")])
    @classmethod
    def execute(cls, mesh, filename_prefix):
        full, filename, counter, subfolder, _ = folder_paths.get_save_image_path(
            filename_prefix, folder_paths.get_output_directory())
        glb = mesh_item_to_glb_bytes(mesh, 0)
        assert glb, "empty mesh"
        f = f"{filename}_{counter:05}_.glb"
        with open(os.path.join(full, f), "wb") as fh: fh.write(glb)
        print(f"SaveGLBAsImage wrote {f} {len(glb)} bytes subfolder={subfolder}")
        return IO.NodeOutput(ui={"images": [UI.SavedResult(f, subfolder, IO.FolderType.output)]})

class WanqingGLBExtension:
    async def get_node_list(self): return [SaveGLBAsImage]

async def comfy_entrypoint(): return WanqingGLBExtension()
NODE_CLASS_MAPPINGS = {"SaveGLBAsImage": SaveGLBAsImage}
