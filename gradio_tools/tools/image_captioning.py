from __future__ import annotations

from typing import TYPE_CHECKING, List

from gradio_client.client import Job

from gradio_tools.tools.gradio_tool import GradioTool

if TYPE_CHECKING:
    import gradio as gr


class ImageCaptioningTool(GradioTool):
    """Tool for captioning images."""

    def __init__(
        self,
        name="ImageCaptioner",
        description=(
            "An image captioner. Use this to create a caption for an image. "
            "Input will be a path to an image file. "
            "The output will be a caption of that image."
        ),
        src="gradio-client-demos/BLIP-2",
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

    def _block_output(self, gr) -> List["gr.components.Component"]:
        pass
