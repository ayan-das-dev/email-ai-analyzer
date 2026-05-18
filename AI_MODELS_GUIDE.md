## 🤖 AI Model Configuration Guide

Your Email AI Analyzer now supports **intelligent model fallback**! 

### How It Works

The app tries models in this order:

```
1️⃣  openai/gpt-4o-mini      ← Fast & cost-effective (RECOMMENDED)
                              ↓ (if fails)
2️⃣  anthropic/claude-3.5     ← High quality summaries
                              ↓ (if fails)
3️⃣  openai/gpt-4o            ← More powerful
                              ↓ (if fails)
4️⃣  openai/gpt-5.2           ← Latest model (if available)
```

**What this means:**
- If your preferred model has rate limits or fails, the app automatically tries the next one
- You always get summaries (high reliability)
- No manual intervention needed

---

### Configuration

#### In `.env` file:

```
# Set your preferred model
SUMMARIZATION_MODEL=openai/gpt-4o-mini
```

#### Available Options:

| Model | Speed | Quality | Cost | Best For |
|-------|-------|---------|------|----------|
| `openai/gpt-4o-mini` | ⚡⚡⚡ | ⭐⭐⭐ | 💰 | **Job summaries** ✓ |
| `anthropic/claude-3.5-sonnet` | ⚡⚡ | ⭐⭐⭐⭐ | 💰💰 | Complex analysis |
| `openai/gpt-4o` | ⚡⚡ | ⭐⭐⭐⭐ | 💰💰 | High quality |
| `openai/gpt-5.2` | ⚡ | ⭐⭐⭐⭐⭐ | 💰💰💰 | Latest features |

---

### Recommendations

#### For Your Job Search 🎯
**Best:** `openai/gpt-4o-mini`
- Fast summaries
- Perfect for job emails
- Low API costs
- Highly reliable

#### For High Quality
**Best:** `anthropic/claude-3.5-sonnet`
- Better understanding of nuances
- Great for complex job descriptions
- Still very affordable

#### For Best Overall
**Best:** `openai/gpt-4o`
- Balanced speed & quality
- Good for all email types
- Reasonable cost

---

### How to Change Models

**Option 1: Update .env file**
```
SUMMARIZATION_MODEL=anthropic/claude-3.5-sonnet
```

**Option 2: Edit config.py directly**
```python
# Change this line:
SUMMARIZATION_MODEL = os.getenv("SUMMARIZATION_MODEL", AVAILABLE_MODELS[0])

# To:
SUMMARIZATION_MODEL = "anthropic/claude-3.5-sonnet"
```

Then restart the app: `streamlit run app.py`

---

### What Happens When Models Fail

```
Try Model 1
├─ Success? ✓ Use it!
├─ Rate limited? → Try Model 2
├─ API error? → Try Model 2
└─ Invalid key? → Error (can't fallback)

Try Model 2
├─ Success? ✓ Use it!
├─ Rate limited? → Try Model 3
└─ Error? → Try Model 3

... and so on until one works
```

**Important:** Your API key must be valid. The fallback only works for rate limiting and model availability, not authentication errors.

---

### Cost Comparison (approx per 1M tokens)

| Model | Input Cost | Output Cost |
|-------|-----------|------------|
| gpt-4o-mini | $0.15 | $0.60 |
| claude-3.5-sonnet | $3 | $15 |
| gpt-4o | $5 | $15 |
| gpt-5.2 | $10 | $30 |

For summarizing emails, gpt-4o-mini is excellent and most economical!

---

### Monitoring Which Model Is Used

The app logs which model actually processed each email. Check the console output:

```
Model 'openai/gpt-4o-mini' succeeded ✓
Model 'anthropic/claude-3.5-sonnet' succeeded ✓
```

Or check `app.py` - it stores `summarizer.current_model`

---

### Pro Tips

1. **Start with gpt-4o-mini** - Best value for job emails
2. **Use claude-3.5 if** you need better understanding
3. **Switch if you see rate limiting** - Fallback handles it automatically
4. **Monitor your API usage** - Track costs in Openrouter dashboard
5. **Batch processing helps** - Summarizing 10 emails costs less per email

---

### Troubleshooting

**Q: All models are failing?**
A: Check your API key in .env is correct and valid

**Q: Model X is not available?**
A: Different regions may have different models. Try another one.

**Q: Why use fallback if I have a preferred model?**
A: Rate limits! If you hit a limit on one model, fallback keeps things running

**Q: Can I add more models?**
A: Yes! Edit `AVAILABLE_MODELS` in config.py:
```python
AVAILABLE_MODELS = [
    "your/model",
    "other/model",
    ...
]
```

---

### Summary

✅ Uses smart model fallback
✅ Recommends gpt-4o-mini for your use case
✅ Automatically tries alternatives if one fails
✅ You can customize in .env
✅ No additional setup needed

**Best for job summaries:** `openai/gpt-4o-mini` 🎯

---

Last updated: 2024
Version: 1.0 with Model Fallback
