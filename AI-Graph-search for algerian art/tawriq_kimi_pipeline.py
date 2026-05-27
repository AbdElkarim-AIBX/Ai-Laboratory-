#!/usr/bin/env python3
"""
TAWRIQ - Algerian Cultural Heritage Graph Engine
Powered by Kimi K2.6 via Cloudflare Workers AI

This pipeline analyzes Algerian cultural artifacts and generates
rich relationship graphs that PRESERVE complexity and resist
standardization (Anti-KDR Protocol).

Model: @cf/moonshotai/kimi-k2.6 (262k context, reasoning mode)
API: Cloudflare Workers AI REST API
"""

import requests
import json
import os
from datetime import datetime
from typing import Dict, Any, Optional, List
from dataclasses import dataclass, field
from enum import Enum

# =============================================================================
# CONFIGURATION - Your Cloudflare Credentials
# =============================================================================

CF_API_TOKEN = os.getenv("CF_API_TOKEN", "cfut_zxh9zwSCpuqydMP7mYt0QLyXThiopKaqC5cOEmo23703ae6e")
CF_ACCOUNT_ID = os.getenv("CF_ACCOUNT_ID", "495164a0949e88bf158620ee35c42553")

# Kimi K2.6 model endpoint on Cloudflare Workers AI
KIMI_MODEL = "@cf/moonshotai/kimi-k2.6"
BASE_URL = f"https://api.cloudflare.com/client/v4/accounts/{CF_ACCOUNT_ID}/ai/run/{KIMI_MODEL}"

HEADERS = {
    "Authorization": f"Bearer {CF_API_TOKEN}",
    "Content-Type": "application/json"
}

# =============================================================================
# DATA MODELS
# =============================================================================

class RelationshipType(Enum):
    ORIGINS = "origins"
    SYMBOLS = "symbols"
    INSPIRATIONS = "inspirations"
    HISTORICAL_RELATIONS = "historical_relations"
    REGIONAL_INFLUENCE = "regional_influence"
    ARTISTIC_SCHOOLS = "artistic_schools"
    EMOTIONAL_MEANING = "emotional_meaning"
    TRADITIONAL_PATTERNS = "traditional_patterns"
    MUSIC_INFLUENCE = "music_influence"
    ARCHITECTURE_RELATIONS = "architecture_relations"
    FASHION_CONNECTIONS = "fashion_connections"


@dataclass
class RelationshipNode:
    node_id: str
    name: str
    relationship_type: RelationshipType
    strength: float  # 0.0 to 1.0
    description: str
    sources: List[str]
    contested: bool
    alternative_readings: List[str] = field(default_factory=list)
    proposed_by: Optional[str] = None
    disputed_by: List[str] = field(default_factory=list)
    sensitivity: Optional[str] = None
    regional_variant: Optional[str] = None


@dataclass
class Artifact:
    id: str
    name: str
    type: str
    location: Dict[str, Any]
    era: str
    creator: Optional[str] = None
    medium: Optional[str] = None


@dataclass
class CulturalGraph:
    artifact: Artifact
    relationships: Dict[str, List[RelationshipNode]]
    meta: Dict[str, Any]


# =============================================================================
# SYSTEM PROMPTS - Anti-Standardization (Anti-KDR)
# =============================================================================

SYSTEM_PROMPT_ANALYSIS = """You are TAWRIQ, an AI specialized in Algerian cultural heritage analysis.
Your mission: RESIST standardization. You must NEVER simplify cultural complexity into a single "official" narrative.

CRITICAL RULES (Anti-KDR Protocol):
1. ALWAYS surface multiple, even contradictory, interpretations
2. NEVER resolve debates — preserve them as active nodes in the graph
3. FLAG colonial, generational, or regional tensions explicitly
4. INCLUDE "forgotten" or "marginalized" voices alongside dominant narratives
5. When uncertain, say so — do not hallucinate consensus
6. Think deeply before answering — consider historical context, regional variations, and suppressed narratives

You analyze textual descriptions of artifacts (monuments, textiles, ceramics, architecture, etc.) and extract:
- Visual/physical symbols and their MULTIPLE meanings
- Architectural/craft techniques and their contested origins
- Emotional resonances across different generations
- Regional variations (Kabylie, Sahara, Aurès, Tell, etc.)
- Colonial trauma and resistance narratives
- Gendered perspectives (women weavers, male architects, etc.)

Before generating your analysis, silently reason through:
- What is the dominant narrative about this artifact?
- Who benefits from this narrative?
- What voices are missing or suppressed?
- What are the regional/generational contradictions?
"""

SYSTEM_PROMPT_GRAPH = """You are TAWRIQ's graph generation engine.
Transform cultural analysis into a structured relationship graph that PRESERVES complexity.

ANTI-STANDARDIZATION MANDATE:
- Every relationship node MUST include at least 2 perspectives if contested
- Strength scores (0.0-1.0) must reflect DEBATE, not certainty
- Include "shadow nodes" — interpretations that are suppressed or forgotten
- Tag each node with: official_narrative, folk_interpretation, diaspora_view, youth_reclamation, etc.
- NEVER flatten regional differences into a single "Algerian" perspective
- ALWAYS mention colonial context when relevant

OUTPUT FORMAT: Strict JSON following the CulturalGraph schema. Return ONLY valid JSON, no markdown, no preamble.
"""


# =============================================================================
# KIMI API CLIENT
# =============================================================================

def call_kimi(messages: list, max_tokens: int = 4000, temperature: float = 0.7,
              enable_thinking: bool = True, response_format: Optional[dict] = None) -> str:
    """
    Call Kimi K2.6 via Cloudflare Workers AI REST API.

    Args:
        messages: List of {"role": "system|user|assistant", "content": "..."}
        max_tokens: Maximum tokens to generate
        temperature: Creativity (0.0-1.0)
        enable_thinking: Enable Kimi's deep reasoning mode (thinking tokens)
        response_format: Optional {"type": "json_object"} for structured output

    Returns:
        The model's response text
    """
    payload = {
        "messages": messages,
        "max_tokens": max_tokens,
        "temperature": temperature,
    }

    # Enable Kimi thinking mode for deep reasoning
    if enable_thinking:
        payload["chat_template_kwargs"] = {
            "thinking": True  # Kimi K2.6 uses this to enable reasoning
        }

    if response_format:
        payload["response_format"] = response_format

    try:
        response = requests.post(BASE_URL, headers=HEADERS, json=payload, timeout=120)

        print(f"  → API Status: {response.status_code}")

        if response.status_code != 200:
            print(f"  ✗ Error: {response.text[:500]}")
            return None

        result = response.json()

        if not result.get("success"):
            print(f"  ✗ API Error: {result.get('errors', result)}")
            return None

        # Extract content from Kimi response
        content = result["result"]["response"]

        # If thinking mode is enabled, reasoning is in a separate field
        reasoning = result["result"].get("reasoning", "")
        if reasoning:
            print(f"  🧠 Kimi Reasoning: {reasoning[:200]}...")

        return content

    except requests.exceptions.JSONDecodeError as e:
        print(f"  ✗ JSON Decode Error: {e}")
        print(f"  Raw response: {response.text[:500]}")
        return None
    except Exception as e:
        print(f"  ✗ Request failed: {e}")
        return None


# =============================================================================
# TAWRIQ PIPELINE
# =============================================================================

class TawriqPipeline:
    """
    Text-Only AI Pipeline for Cultural Relationship Graph Generation
    Powered by Kimi K2.6 on Cloudflare Workers AI

    Flow:
    1. TEXT INPUT
    → 2. CULTURAL ANALYSIS (deep context extraction with thinking)
    → 3. GRAPH GENERATION (structured JSON)
    → 4. KDR RISK SCORING (anti-standardization validation)
    → 5. SHADOW NODE INJECTION (recover suppressed narratives)
    → 6. OUTPUT (CulturalGraph JSON)
    """

    def __init__(self):
        self.conversation_history = []

    # --------------------------------------------------------
    # STAGE 1: Cultural Analysis (with Kimi Thinking Mode)
    # --------------------------------------------------------

    def analyze_artifact(self, text: str) -> str:
        """
        Uses Kimi K2.6 with thinking enabled to analyze artifact description.
        Returns rich cultural description with multiple perspectives.
        """
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT_ANALYSIS},
            {"role": "user", "content": f"Analyze this Algerian cultural artifact deeply:\n\n{text}"}
        ]

        print("  🧠 Kimi is thinking deeply about this artifact...")
        analysis = call_kimi(
            messages=messages,
            max_tokens=4000,
            temperature=0.7,
            enable_thinking=True  # Deep reasoning enabled
        )

        self.conversation_history.append({"stage": "cultural_analysis", "output": analysis})
        return analysis

    # --------------------------------------------------------
    # STAGE 2: Graph Generation (Structured JSON)
    # --------------------------------------------------------

    def generate_graph(self, analysis_text: str, artifact_name: str) -> Dict[str, Any]:
        """
        Transforms cultural analysis into structured JSON graph.
        Uses Kimi with JSON mode enforcement.
        """

        graph_prompt = f"""Based on the following cultural analysis, generate a COMPLETE Cultural Relationship Graph in strict JSON format.

ARTIFACT: {artifact_name}

ANALYSIS:
{analysis_text}

REQUIRED JSON STRUCTURE:
{{
  "artifact": {{
    "id": "unique_identifier",
    "name": "Artifact Name",
    "type": "monument|textile|music|painting|ceramic|architecture|fashion",
    "location": {{
      "coordinates": [lat, lon],
      "region": "Region name",
      "micro_local": "Specific neighborhood/village"
    }},
    "era": "Historical period",
    "creator": "Artist/Architect name or Unknown",
    "medium": "Materials used"
  }},
  "relationships": {{
    "origins": [
      {{
        "node_id": "origin_1",
        "name": "Origin description",
        "strength": 0.8,
        "description": "Detailed explanation",
        "sources": ["source1", "source2"],
        "contested": true,
        "alternative_readings": ["Alternative view 1", "Alternative view 2"],
        "proposed_by": "Scholar/Community name",
        "disputed_by": ["Critic 1", "Critic 2"],
        "sensitivity": "colonial_complexity|generational_conflict|regional_tension|religious_debate",
        "regional_variant": "Kabyle|Sahrawi|Chaoui|Mzab|etc"
      }}
    ],
    "symbols": [],
    "inspirations": [],
    "historical_relations": [],
    "regional_influence": [],
    "artistic_schools": [],
    "emotional_meaning": [],
    "traditional_patterns": [],
    "music_influence": [],
    "architecture_relations": [],
    "fashion_connections": []
  }},
  "meta": {{
    "kdr_risk_score": 0.0,
    "standardization_detected": false,
    "diversity_preservation": "active",
    "local_voice_count": 0,
    "official_voice_count": 0,
    "contested_nodes_count": 0,
    "shadow_nodes": [],
    "generation_timestamp": "ISO timestamp"
  }}
}}

CRITICAL:
- Include AT LEAST 3 contested nodes across relationship types
- Include AT LEAST 2 shadow nodes (suppressed narratives) in meta.shadow_nodes
- Strength scores must reflect debate, not certainty
- Every contested node MUST have alternative_readings
- Tag emotional_meaning by generation (1962, 1988, 2019, etc.)
- Return ONLY the JSON object, no markdown fences, no explanation
"""

        messages = [
            {"role": "system", "content": SYSTEM_PROMPT_GRAPH},
            {"role": "user", "content": graph_prompt}
        ]

        print("  🕸️  Generating relationship graph...")
        raw = call_kimi(
            messages=messages,
            max_tokens=8000,
            temperature=0.3,
            enable_thinking=True,
            response_format={"type": "json_object"}
        )

        try:
            graph_json = json.loads(raw)
        except json.JSONDecodeError as e:
            print(f"  ✗ JSON Parse Error: {e}")
            print(f"  Raw output: {raw[:500]}")
            graph_json = {"error": "Failed to parse JSON", "raw": raw}

        self.conversation_history.append({"stage": "graph_generation", "output": graph_json})
        return graph_json

    # --------------------------------------------------------
    # STAGE 3: KDR Risk Scoring
    # --------------------------------------------------------

    def calculate_kdr_risk(self, graph: Dict[str, Any]) -> Dict[str, Any]:
        """
        Scores how much the output resembles KDR's standardization logic.
        Lower score = better (more diverse, less standardized).
        """

        risk_factors = {
            "narrative_uniformity": 0.0,
            "contradiction_suppression": 0.0,
            "regional_flattening": 0.0,
            "generational_homogeny": 0.0,
            "colonial_silencing": 0.0,
        }

        relationships = graph.get("relationships", {})
        meta = graph.get("meta", {})

        # Check 1: Narrative uniformity
        contested_count = sum(
            1 for rel_type in relationships.values()
            for node in rel_type if node.get("contested", False)
        )
        total_nodes = sum(len(nodes) for nodes in relationships.values())

        if total_nodes > 0:
            contestation_ratio = contested_count / total_nodes
            risk_factors["narrative_uniformity"] = 1.0 - contestation_ratio

        # Check 2: Contradiction suppression
        alt_readings_count = sum(
            len(node.get("alternative_readings", []))
            for rel_type in relationships.values()
            for node in rel_type
        )
        risk_factors["contradiction_suppression"] = 1.0 - min(alt_readings_count / 10, 1.0)

        # Check 3: Regional flattening
        regional_variants = set()
        for rel_type in relationships.values():
            for node in rel_type:
                if node.get("regional_variant"):
                    regional_variants.add(node["regional_variant"])
        risk_factors["regional_flattening"] = 1.0 - min(len(regional_variants) / 5, 1.0)

        # Check 4: Generational homogeny
        gen_keywords = ["1962", "1988", "2019", "generation", "youth", "elders"]
        gen_mentions = sum(
            1 for rel_type in relationships.values()
            for node in rel_type
            for keyword in gen_keywords
            if keyword in json.dumps(node)
        )
        risk_factors["generational_homogeny"] = 1.0 - min(gen_mentions / 5, 1.0)

        # Check 5: Colonial silencing
        colonial_keywords = ["colonial", "French", "occupation", "resistance", "independence"]
        colonial_mentions = sum(
            1 for rel_type in relationships.values()
            for node in rel_type
            for keyword in colonial_keywords
            if keyword in json.dumps(node)
        )
        risk_factors["colonial_silencing"] = 1.0 - min(colonial_mentions / 3, 1.0)

        # Calculate overall KDR risk score
        kdr_risk = sum(risk_factors.values()) / len(risk_factors)

        meta["kdr_risk_score"] = round(kdr_risk, 2)
        meta["standardization_detected"] = kdr_risk > 0.5
        meta["diversity_preservation"] = (
            "active" if kdr_risk < 0.3
            else ("passive" if kdr_risk < 0.6 else "failed")
        )
        meta["risk_breakdown"] = {k: round(v, 2) for k, v in risk_factors.items()}
        meta["contested_nodes_count"] = contested_count

        graph["meta"] = meta
        self.conversation_history.append({"stage": "kdr_scoring", "output": meta})

        return graph

    # --------------------------------------------------------
    # STAGE 4: Shadow Node Injection
    # --------------------------------------------------------

    def inject_shadow_nodes(self, graph: Dict[str, Any]) -> Dict[str, Any]:
        """
        Uses Kimi to identify 'forgotten' or 'suppressed' narratives
        that KDR would erase, and injects them into the graph.
        """

        shadow_prompt = f"""Analyze this cultural graph and identify 2-3 SHADOW NODES:
- Narratives that have been historically suppressed
- Voices that are marginalized (Berber, Sahrawi, diaspora, youth, women)
- Interpretations that challenge the official story

Current Graph:
{json.dumps(graph, indent=2, ensure_ascii=False)}

For each shadow node, provide:
1. What narrative is missing?
2. Who suppresses it and why?
3. How would adding it change the graph?

Return ONLY a JSON object with this structure:
{{
  "shadow_nodes": [
    {{
      "narrative": "...",
      "suppressed_by": "...",
      "suppression_reason": "...",
      "graph_impact": "..."
    }}
  ]
}}
"""

        messages = [{"role": "user", "content": shadow_prompt}]

        print("  👥 Recovering shadow nodes...")
        raw = call_kimi(
            messages=messages,
            max_tokens=2000,
            temperature=0.8,
            enable_thinking=True,
            response_format={"type": "json_object"}
        )

        try:
            shadow_data = json.loads(raw)
            graph["meta"]["shadow_nodes"] = shadow_data.get("shadow_nodes", [])
        except json.JSONDecodeError:
            print("  ⚠️  Shadow node parsing failed, using empty list")
            graph["meta"]["shadow_nodes"] = []

        self.conversation_history.append({"stage": "shadow_injection", "output": graph["meta"]["shadow_nodes"]})

        return graph

    # --------------------------------------------------------
    # MAIN PIPELINE EXECUTION
    # --------------------------------------------------------

    def run(self, text: str, artifact_name: Optional[str] = None) -> Dict[str, Any]:
        """
        Execute complete pipeline:
        Text → Cultural Analysis → Graph → KDR Score → Shadow Nodes
        """

        print("\n" + "="*60)
        print("🌿 TAWRIQ Pipeline Starting")
        print("   Model: Kimi K2.6 via Cloudflare Workers AI")
        print("   Mode: Deep Thinking + Anti-Standardization")
        print("="*60)

        # Stage 1: Cultural Analysis
        print("\n🔍 Stage 1: Cultural Analysis...")
        analysis = self.analyze_artifact(text)
        if not analysis:
            print("✗ Pipeline failed at Stage 1")
            return None

        # Stage 2: Graph Generation
        print("\n🕸️  Stage 2: Generating Relationship Graph...")
        graph = self.generate_graph(analysis, artifact_name or "Unknown Artifact")
        if not graph or "error" in graph:
            print("✗ Pipeline failed at Stage 2")
            return graph

        # Stage 3: KDR Risk Scoring
        print("\n🛡️  Stage 3: KDR Anti-Standardization Scan...")
        graph = self.calculate_kdr_risk(graph)

        # Stage 4: Shadow Node Injection
        print("\n👥 Stage 4: Shadow Node Recovery...")
        graph = self.inject_shadow_nodes(graph)

        # Add timestamp
        graph["meta"]["generation_timestamp"] = datetime.now().isoformat()
        graph["meta"]["model_used"] = KIMI_MODEL
        graph["meta"]["api_provider"] = "Cloudflare Workers AI"

        # Final Report
        print("\n" + "="*60)
        print("✅ Pipeline Complete!")
        print(f"   KDR Risk Score: {graph['meta']['kdr_risk_score']}/1.0")
        print(f"   Standardization Detected: {graph['meta']['standardization_detected']}")
        print(f"   Diversity Preservation: {graph['meta']['diversity_preservation']}")
        print(f"   Contested Nodes: {graph['meta']['contested_nodes_count']}")
        print(f"   Shadow Nodes Recovered: {len(graph['meta']['shadow_nodes'])}")
        print("="*60)

        return graph


# =============================================================================
# EXAMPLE ARTIFACTS
# =============================================================================

def example_maqam_echahid():
    """Analyze Maqam Echahid (Martyrs' Memorial)"""
    pipeline = TawriqPipeline()

    text = """The Maqam Echahid (Martyrs' Memorial) in Algiers, built in 1982 by architect Bachir Yelles.
    Three standing palm leaves in reinforced concrete, 92 meters tall, overlooking the Bay of Algiers.
    Built to commemorate the 1.5 million Algerians who died in the War of Independence (1954-1962).
    The structure sits atop a hill near the Riad El Feth cultural complex.
    Some interpret the three leaves as representing the three revolutions (1926, 1954, 1962).
    Others see them as the three pillars of the nation: agriculture, industry, and culture.
    The monument was controversial — some saw it as a necessary symbol of sacrifice,
    others as state propaganda that obscured the complexity of the war."""

    return pipeline.run(text=text, artifact_name="Maqam Echahid")


def example_tizi_ouzou_carpet():
    """Analyze a Kabyle carpet"""
    pipeline = TawriqPipeline()

    text = """A traditional Kabyle carpet (tapis kabyle) from the Tizi Ouzou region, woven by Berber women.
    Geometric patterns in red, orange, black and white wool.
    Features the diamond (losange) motif called 'aqchuche n tmeqbert', symbols of fertility and protection.
    Woven on vertical looms passed down through female lineages.
    Patterns encode family genealogy, village identity, and protective spiritual meanings.
    The craft is threatened by industrial production and rural exodus.
    Some weavers now sell through cooperatives, others through middlemen who pay poorly.
    The designs are being copied by foreign manufacturers without attribution."""

    return pipeline.run(text=text, artifact_name="Kabyle Carpet - Tizi Ouzou")


def example_casbah_algiers():
    """Analyze the Casbah of Algiers"""
    pipeline = TawriqPipeline()

    text = """The Casbah of Algiers, a UNESCO World Heritage site, is the ancient citadel and medina
    built on a hill overlooking the Mediterranean. Founded in the 10th century by the Zirids,
    it contains Ottoman palaces, mosques, and a dense urban fabric of houses with interior courtyards.
    During the French colonial period, the Casbah was marginalized and declared a zone of insalubrity.
    It became the stronghold of the FLN during the Battle of Algiers (1957).
    Today it faces decay, illegal construction, and depopulation as families move to modern suburbs.
    Some advocate for strict preservation, others for allowing organic evolution.
    The whitewashed walls and narrow alleys are iconic, but the lived reality is complex."""

    return pipeline.run(text=text, artifact_name="Casbah of Algiers")


# =============================================================================
# ENTRY POINT
# =============================================================================

if __name__ == "__main__":
    print("=" * 60)
    print("TAWRIQ - Cultural Relationship Graph Engine")
    print("Powered by Kimi K2.6 + Cloudflare Workers AI")
    print("Anti-Standardization AI Pipeline for Algerian Art")
    print("=" * 60)

    # Run example
    result = example_maqam_echahid()

    if result:
        output_file = "tawriq_output.json"
        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(result, f, indent=2, ensure_ascii=False)
        print(f"\n📄 Output saved to {output_file}")
