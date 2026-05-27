# 🌿 TAWRIQ - Algerian Cultural Heritage Graph Engine

**Powered by Kimi K2.6 via Cloudflare Workers AI**

An AI pipeline that analyzes Algerian cultural artifacts and generates rich, complex relationship graphs that **resist standardization** and preserve cultural diversity (Anti-KDR Protocol).

---

## 🚀 What's New: Kimi K2.6 on Cloudflare Workers AI

This version replaces Groq with **Kimi K2.6** (Moonshot AI) running on **Cloudflare Workers AI**:

| Feature | Kimi K2.6 | Benefit |
|---------|-----------|---------|
| **Thinking Mode** | `chat_template_kwargs.thinking: true` | Deep reasoning before answering |
| **Context Window** | 262,144 tokens | Fits entire cultural analyses |
| **Reasoning Output** | Separate `reasoning` field | See how Kimi thinks |
| **JSON Mode** | Native structured output | Reliable graph generation |
| **Price** | $0.95/M input, $4.00/M output | Cost-effective |

---

## 📁 Project Structure

```
tawriq_kimi_cloudflare/
│
├── tawriq_kimi_pipeline.py      # Full-featured pipeline
├── tawriq_colab_ready.py        # Single-file Colab version
├── requirements.txt             # Minimal dependencies
├── README.md                    # This file
├── .env.example                 # Environment variables template
└── examples/                    # Example artifact descriptions
    ├── maqam_echahid.txt
    ├── kabyle_carpet.txt
    └── casbah_algiers.txt
```

---

## 🔧 Installation

### Local Machine
```bash
pip install -r requirements.txt
```

### Google Colab
```python
!pip install requests -q
```

---

## 🔑 Configuration

### Option 1: Hardcode (for quick testing)
Edit the script and set:
```python
CF_API_TOKEN = "cfut_zxh9zwSCpuqydMP7mYt0QLyXThiopKaqC5cOEmo23703ae6e"
CF_ACCOUNT_ID = "495164a0949e88bf158620ee35c42553"
```

### Option 2: Environment Variables (recommended)
```bash
export CF_API_TOKEN="your_token"
export CF_ACCOUNT_ID="your_account_id"
```

### Option 3: .env file
```bash
cp .env.example .env
# Edit .env with your credentials
```

---

## 🖥️ Usage

### Command Line
```bash
python tawriq_kimi_pipeline.py
```

### In Python
```python
from tawriq_kimi_pipeline import TawriqPipeline

pipeline = TawriqPipeline()

text = """Description of your Algerian cultural artifact..."""

result = pipeline.run(text=text, artifact_name="Your Artifact Name")

# Save to JSON
import json
with open("output.json", "w") as f:
    json.dump(result, f, indent=2)
```

### Google Colab (One Cell)
1. Open [Google Colab](https://colab.research.google.com)
2. Upload `tawriq_colab_ready.py`
3. Or copy-paste the entire script into one cell
4. Run!

---

## 🧠 How Kimi Thinking Mode Works

When `enable_thinking=True`, Kimi K2.6:

1. **Silently reasons** through the problem before generating output
2. Returns reasoning in a separate field (visible in logs)
3. Produces deeper, more nuanced cultural analysis
4. Better at detecting suppressed narratives and contradictions

Example reasoning output:
```
🧠 Kimi Reasoning: The dominant narrative frames this as a unifying symbol,
but I should examine who is excluded — the Berber communities who see...
```

---

## 📊 Pipeline Stages

| Stage | What Happens | Kimi Feature Used |
|-------|-------------|-------------------|
| 1. Cultural Analysis | Deep context extraction | **Thinking mode** + system prompt |
| 2. Graph Generation | Structured JSON output | **JSON mode** + low temperature |
| 3. KDR Risk Scoring | Anti-standardization validation | Local calculation |
| 4. Shadow Nodes | Recover suppressed narratives | **Thinking mode** + creative temp |

---

## 🎨 Example Artifacts Included

1. **Maqam Echahid** — Martyrs' Memorial, Algiers
2. **Kabyle Carpet** — Tizi Ouzou textile heritage
3. **Casbah of Algiers** — UNESCO World Heritage site

---

## 📈 KDR Risk Score

Measures how "standardized" (flattened) the output is:

| Score | Status | Meaning |
|-------|--------|---------|
| 0.0 - 0.3 | 🟢 Active | Rich diversity preserved |
| 0.3 - 0.6 | 🟡 Passive | Some flattening detected |
| 0.6 - 1.0 | 🔴 Failed | Heavy standardization |

Factors checked:
- Narrative uniformity (contested nodes ratio)
- Contradiction suppression (alternative readings)
- Regional flattening (variant count)
- Generational homogeny (generation mentions)
- Colonial silencing (colonial context mentions)

---

## 🔍 API Reference

### Cloudflare Workers AI Endpoint
```
POST https://api.cloudflare.com/client/v4/accounts/{ACCOUNT_ID}/ai/run/@cf/moonshotai/kimi-k2.6
```

### Headers
```
Authorization: Bearer {CF_API_TOKEN}
Content-Type: application/json
```

### Payload (with thinking)
```json
{
  "messages": [
    {"role": "system", "content": "You are TAWRIQ..."},
    {"role": "user", "content": "Analyze this artifact..."}
  ],
  "max_tokens": 4000,
  "temperature": 0.7,
  "chat_template_kwargs": {
    "thinking": true
  }
}
```

---

## ⚠️ Troubleshooting

| Error | Cause | Fix |
|-------|-------|-----|
| `401 Unauthorized` | Invalid API token | Check token in Cloudflare dashboard |
| `404 Not Found` | Wrong model name | Use `@cf/moonshotai/kimi-k2.6` |
| `JSONDecodeError` | API returned HTML | Check credentials and retry |
| `timeout` | Request too long | Increase timeout or reduce max_tokens |
| Empty reasoning | Thinking not enabled | Set `chat_template_kwargs.thinking: true` |

---

## 📚 Resources

- [Kimi K2.6 on Workers AI](https://developers.cloudflare.com/workers-ai/models/kimi-k2.6/)
- [Cloudflare Workers AI Docs](https://developers.cloudflare.com/workers-ai/)
- [Kimi K2.6 Announcement](https://developers.cloudflare.com/changelog/post/2026-04-20-kimi-k2-6-workers-ai/)

---

## 🤝 Credits

- **Model:** Kimi K2.6 by Moonshot AI
- **Platform:** Cloudflare Workers AI
- **Concept:** Anti-KDR Cultural Heritage Preservation
- **Heritage:** Algerian cultural diversity 🇩🇿
