from typing import TYPE_CHECKING, List

from gradio_client.client import Job

from gradio_tools.tools.gradio_tool import GradioTool

if TYPE_CHECKING:
    import gradio as gr


class ClipInterrogatorTool(GradioTool):
    def __init__(
        self,
        name="ClipInterrogator",
        description=(
            "A tool for reverse engineering a prompt from a source image. "
            "Use this tool to create a prompt for StableDiffusion that matches the "
            "input image. The imput is a path to an image. The output is a text string."
        ),
        src="pharma/CLIP-Interrogator",
        hf_token=None,
        duplicate=True,
    ) -> None:
        super().__init__(name, description, src, hf_token, duplicate)

    def create_job(self, query: str) -> Job:
        pass

    def postprocess(self, output: str) -> str:
        pass

    def _block_input(self, gr) -> List["gr.components.Component"]:
        pass
