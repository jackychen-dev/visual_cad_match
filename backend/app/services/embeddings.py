from __future__ import annotations

from dataclasses import dataclass, field
import io

import torch
from PIL import Image

import open_clip


@dataclass
class EmbeddingsService:

    model_name:  str = "ViT-B-32"
    pretrained: str = "laion2b_s34b_b79k"
    device: str = "cuda" if torch.cuda.is_available() else "cpu" 

    _model: torch.nn.Module | None = field(default=None, init=False, repr=False)
    _preprocess: object | None = field(default=None, init=False, repr=False)
    _tokenizer: object | None = field(default=None, init=False, repr=False)
 
    def _ensure_loaded(self) -> None:
        if self._model is not None: #if model is already loaded, return
            return

        model, _, preprocess = open_clip.create_model_and_transforms( #downloads clip model from open_clip
            self.model_name,
            pretrained=self.pretrained, #pretrained model from open_clip
            device=self.device, #device to run the model on
        )
        model.eval() #set model to evaluation mode using clip for predictions not training 

        self._model = model #store model in class
        self._preprocess = preprocess #store preprocess in class
        self._tokenizer = open_clip.get_tokenizer(self.model_name) #store tokenizer in class
 

    def embed_image(self, image_bytes: bytes) -> list[float]:
        self._ensure_loaded()
        assert self._model is not None and self._preprocess is not None

        img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
        x = self._preprocess(img).unsqueeze(0)

        with torch.no_grad():
            feats = self._model.encode_image(x.to(self.device))
            feats = feats / feats.norm(dim=-1, keepdim=True).clamp_min(1e-12)

        return feats[0].detach().cpu().float().tolist()

    def embed_text(self, text: str) -> list[float]:
        self._ensure_loaded()
        assert self._model is not None and self._tokenizer is not None

        tokens = self._tokenizer([text])

        with torch.no_grad():
            feats = self._model.encode_text(tokens.to(self.device))
            feats = feats / feats.norm(dim=-1, keepdim=True).clamp_min(1e-12)

        return feats[0].detach().cpu().float().tolist()
      


