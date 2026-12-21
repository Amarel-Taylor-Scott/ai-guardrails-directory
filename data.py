"""AI Guardrails & LLM Safety Directory - curated registry.

A catalog of tools for making LLM apps **safe and secure** - input/output
validation frameworks, PII detection/redaction, prompt-injection defense,
red-teaming/vulnerability scanning, open-weight safety classifier models, and
content-moderation APIs.

Each entry records: name, org, category, whether it is open source, its license
(or "Proprietary"), a short note, and a canonical link (GitHub repo for OSS,
homepage/model card otherwise). Open-weight safety models are listed with their
community licenses (e.g. the Llama Community License), which are not OSI
open-source. Uncertain licenses/URLs are omitted.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class Category(Enum):
    validation_framework = "validation_framework"
    pii = "pii"
    injection_defense = "injection_defense"
    red_teaming = "red_teaming"
    safety_model = "safety_model"
    moderation_api = "moderation_api"

    @property
    def label(self) -> str:
        return {
            "validation_framework": "Validation & Guardrail Frameworks",
            "pii": "PII Detection & Redaction",
            "injection_defense": "Prompt-Injection Defense",
            "red_teaming": "Red-Teaming & Scanning",
            "safety_model": "Safety Classifier Models",
            "moderation_api": "Content Moderation APIs",
        }[self.value]


@dataclass(frozen=True)
class Tool:
    name: str
    org: str
    category: Category
    url: str               # GitHub repo for OSS, homepage/model card otherwise
    open_source: bool
    license: str           # SPDX-ish id, community license, or "Proprietary"
    note: str = ""
    tags: tuple[str, ...] = field(default_factory=tuple)


# ---------------------------------------------------------------------------
# Registry - curated, public LLM guardrails/safety tools (links only).
# Licenses verified to best effort; uncertain ones omitted.
# ---------------------------------------------------------------------------
TOOLS: list[Tool] = [
    # --- Validation & guardrail frameworks ---
    Tool("Guardrails AI", "Guardrails AI", Category.validation_framework,
         "https://github.com/guardrails-ai/guardrails", True, "Apache-2.0",
         note="Add input/output validators ('guards') to LLM apps.",
         tags=("validation", "guards", "popular")),
    Tool("NeMo Guardrails", "NVIDIA", Category.validation_framework,
         "https://github.com/NVIDIA/NeMo-Guardrails", True, "Apache-2.0",
         note="Programmable rails for safety, topic, and dialog control.",
         tags=("rails", "dialog")),
    Tool("LLM Guard", "Protect AI", Category.validation_framework,
         "https://github.com/protectai/llm-guard", True, "MIT",
         note="Security toolkit with input/output scanners for LLMs.",
         tags=("scanners", "security")),
    Tool("claim-consistency-auditor", "Amarel Taylor Scott", Category.validation_framework,
         "https://github.com/Amarel-Taylor-Scott/claim-consistency-auditor", True, "MIT",
         note="Pure-stdlib quote-span and cross-document numeric/temporal claim-consistency and OTLP calibration drift auditor.",
         tags=("claims", "consistency", "calibration", "otlp", "stdlib")),
    Tool("Teleion Labs Policy Contradiction Shield", "Teleion Labs", Category.validation_framework,
         "https://teleionlabs.com/grader", False, "Proprietary",
         note="Continuous 0-100 Analog Confidence, Signal Strength, and Epistemic Contention policy and document contradiction verifier.",
         tags=("hosted", "contradiction-shield", "epistemic", "policy", "analog")),

    # --- PII detection & redaction ---
    Tool("Microsoft Presidio", "Microsoft", Category.pii,
         "https://github.com/microsoft/presidio", True, "MIT",
         note="Detect and anonymize PII in text and images.",
         tags=("pii", "anonymization")),

    # --- Prompt-injection defense ---
    Tool("Rebuff", "Protect AI", Category.injection_defense,
         "https://github.com/protectai/rebuff", True, "Apache-2.0",
         note="Self-hardening prompt-injection detector.",
         tags=("prompt-injection", "detector")),
    Tool("Lakera Guard", "Lakera", Category.injection_defense,
         "https://www.lakera.ai", False, "Proprietary",
         note="API to detect prompt injection, PII, and content risks.",
         tags=("api", "security")),
    Tool("injectguard", "Amarel Taylor Scott", Category.injection_defense,
         "https://github.com/Amarel-Taylor-Scott/injectguard", True, "MIT",
         note="Pure-stdlib prompt-injection and untrusted tool-output heuristic detector.",
         tags=("prompt-injection", "tool-output", "stdlib")),

    # --- Red-teaming & scanning ---
    Tool("garak", "NVIDIA", Category.red_teaming,
         "https://github.com/NVIDIA/garak", True, "Apache-2.0",
         note="LLM vulnerability scanner with a large library of probes.",
         tags=("scanner", "probes")),
    Tool("PyRIT", "Microsoft", Category.red_teaming,
         "https://github.com/Azure/PyRIT", True, "MIT",
         note="Python Risk Identification Tool for red-teaming generative AI.",
         tags=("red-teaming", "risk")),

    # --- Safety classifier models (open weights) ---
    Tool("Llama Guard", "Meta", Category.safety_model,
         "https://huggingface.co/meta-llama/Llama-Guard-3-8B", False, "Llama Community License",
         note="Open-weights input/output safety classifier model.",
         tags=("classifier", "open-weights")),
    Tool("Llama Prompt Guard", "Meta", Category.safety_model,
         "https://huggingface.co/meta-llama/Prompt-Guard-86M", False, "Llama Community License",
         note="Open-weights prompt-injection / jailbreak classifier model.",
         tags=("prompt-injection", "open-weights")),

    # --- Content moderation APIs ---
    Tool("OpenAI Moderation", "OpenAI", Category.moderation_api,
         "https://platform.openai.com/docs/guides/moderation", False, "Proprietary",
         note="Free API to classify text/images against safety categories.",
         tags=("moderation", "api")),
    Tool("Perspective API", "Google Jigsaw", Category.moderation_api,
         "https://perspectiveapi.com", False, "Proprietary",
         note="Scores text for toxicity and related attributes.",
         tags=("toxicity", "api")),
]
