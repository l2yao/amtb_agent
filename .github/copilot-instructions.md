# AMTB Agent - Project Setup Instructions

This is a LangGraph-based web browser agent for Q&A tasks.

## Project Setup Checklist

- [x] Verify that the copilot-instructions.md file in the .github directory is created.
- [x] Project type: Python project with LangGraph
- [x] Scaffold the Project
- [x] Customize the Project - Core agent, tools, and examples implemented
- [x] Install Required Extensions - No VS Code extensions required
- [x] Compile the Project - All dependencies installed and imports verified
- [x] Create and Run Task - VS Code tasks configured in .vscode/tasks.json
- [x] Launch the Project - Ready to run
- [x] Ensure Documentation is Complete - README.md and QUICKSTART.md created

## Project Completion Summary

All components successfully created and configured:
- LangGraph agent with state management
- Web browser tools (search, fetch webpage)
- OpenAI LLM integration
- Full test suite
- Complete documentation
- VS Code tasks for running/testing

## Quick Start

1. Copy `.env.example` to `.env` and add your `OPENAI_API_KEY`
2. Run: `python examples.py`
3. Or use VS Code task: `Ctrl+Shift+B`
