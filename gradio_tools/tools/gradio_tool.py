from __future__ import annotations

import time
from abc import abstractmethod
from typing import Any, List, Tuple, Union

import gradio_client as grc
import huggingface_hub
from gradio_client.client import Job
from gradio_client.utils import QueueError

try:
    import langchain as lc

    LANGCHAIN_INSTALLED = True
except (ModuleNotFoundError, ImportError):
    LANGCHAIN_INSTALLED = False


class GradioTool:
    def __init__(
        self,
        name: str,
        description: str,
        src: str,
        hf_token: str | None = None,
        duplicate: bool = True,
    ) -> None:
        self.name = name
        self.description = description
        if hf_token and self._is_space(src) and duplicate:
            self.client = grc.Client.duplicate(from_id=src, hf_token=hf_token)
            self.src = self.client.space_id
        else:
            self.src = src
            self.client = grc.Client(self.src, hf_token=hf_token)
        self.description += (
            "If the output is the string QUEUE_FULL you "
            "should try this action again and never stop until you "
            "don't see this message."
        )
        self._block = None

    @staticmethod
    def _is_space(src: str) -> bool:
        pass

    @abstractmethod
    def create_job(self, query: str) -> Job:
        pass

    @abstractmethod
    def postprocess(self, output: Union[Tuple[Any], Any]) -> str:
        pass

    def run(self, query: str):
        pass

    # Optional gradio functionalities
    def _block_input(self, gr) -> List["gr.components.Component"]:
        pass

    def _block_output(self, gr) -> List["gr.components.Component"]:
        pass

    def block_input(self) -> List["gr.components.Component"]:
        pass

    def block_output(self) -> List["gr.components.Component"]:
        pass

    def block(self):
        """Get the gradio Blocks of this tool for visualization."""
        pass

    # Optional langchain functionalities
    @property
    def langchain(self) -> "langchain.agents.Tool":  # type: ignore
        pass

    def __repr__(self) -> str:
        return f"GradioTool(name={self.name}, src={self.src})"
