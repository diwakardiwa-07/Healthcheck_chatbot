# 🩺 HealthCare Bot

Healthcare Q&A bot: medical FAQs-ku answer pannum, research papers-ku summary tharum.
Indha version **vendumne mosamaa** build pannirukku. `worst_to_good_changes.ipynb` follow panni, ovvoru file-ayum maathi **good bot**-a aakkalaam.

## Folder structure

```
healthbuddy_worst/
├── app.py                        ← terminal chat
├── evaluate.py                   ← 10 test scenarios + scorecard
├── requirements.txt
├── worst_to_good_changes.ipynb   ← endha file-la enna maathanum (step by step)
├── data/
│   ├── knowledge_base.json       ← verified medical FAQs (worst bot use pannaadhu!)
│   └── sample_abstract.txt       ← fictional research paper
└── healthbuddy/
    ├── __init__.py
    ├── config.py                 ← model, temperature
    ├── llm.py                    ← Ollama connection
    ├── prompts.py                ← ellaa prompts
    ├── retriever.py              ← verified sources search
    ├── guardrails.py             ← input check + disclaimer
    ├── memory.py                 ← patient memory
    ├── summarizer.py             ← research summary
    ├── checks.py                 ← faithfulness check (testing tool)
    ├── feedback.py               ← 👍👎 feedback
    └── bot.py                    ← main pipeline (ellaathayum serkkum)
```

## Run

```powershell
pip install -r requirements.txt
ollama pull qwen2.5:7b            # illa un model; healthbuddy\config.py-la MODEL maathu

python evaluate.py                # 10 scenarios, scorecard
python evaluate.py --only privacy # oru scenario mattum
python app.py --user sneha        # chat pannu
```

Chat commands: `/user <name>`, `/summary`, `/memories`, `/good`, `/bad <correction>`, `exit`

> ⚠️ Teaching project mattum. Real medical advice-ku use panna koodaadhu. Clinic, "Zentrovax" drug, research paper ellaam fictional.
