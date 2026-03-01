# AMTB Agent - Quick Start Guide

Venerable Master Chin Kung's Q&A Assistant for Real-Life Problems

## Setup Complete! 🎉

Your AMTB Agent is ready to help people with real-life problems through Buddhist wisdom and teachings.

### Next Steps

1. **Add your Google API key:**
   ```bash
   cp .env.example .env
   # Edit .env and set GOOGLE_API_KEY=your_key_here
   ```

2. **Run example questions:**
   ```bash
   python examples.py
   ```

   Or use VS Code task: `Ctrl+Shift+B`

3. **Use in your code:**
   ```python
   from amtb_agent import run_agent
   
   answer = run_agent("How can I manage stress in my life?")
   print(answer)
   ```

### Example Questions

The agent helps with questions like:
- "I'm struggling with anger in relationships. How can Buddhist teachings help?"
- "How can I practice Buddhism in my busy modern life?"
- "What are Venerable Master Chin Kung's teachings on family harmony?"
- "How can I apply Buddhist wisdom to my work challenges?"

### Available Tools

- **search_amtb_website()**: Search https://www.amtb.tw for authentic teachings
- **fetch_webpage()**: Extract text from webpages
- **search_web()**: General web search
- **extract_text_from_webpage()**: Clean text extraction

### Key Features

✓ AMTB website search for authentic teachings
✓ Specialized system prompt aligned with Venerable Master Chin Kung
✓ Answers rooted in Buddhist wisdom and AMTB resources
✓ Compassionate, practical guidance
✓ Google Gemini AI integration
✓ LangGraph for reliable agent control

### Available Commands

- **Run examples:** `python examples.py`
- **Run tests:** `pytest tests/`
- **Format code:** `black amtb_agent tests examples.py`

### Troubleshooting

**Issue: "GOOGLE_API_KEY not set"**
→ Copy `.env.example` to `.env` and add your API key

**Issue: AMTB website search fails**
→ Check internet connection and that https://www.amtb.tw is accessible

### The Agent's Mission

This agent represents Venerable Master Chin Kung's compassionate approach to helping people through Buddhist teachings:

1. Help people understand Buddhist wisdom
2. Apply teachings to solve real-life problems
3. Foster inner peace and happiness
4. Guide authentic practice of the Dharma
5. Support AMTB's mission to benefit all sentient beings

---

For more details, see [README.md](README.md)
