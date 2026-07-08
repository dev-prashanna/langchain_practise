# LangChain Learning Examples

[![Python](https://img.shields.io/badge/Python-3.10+-yellow)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![LangChain](https://img.shields.io/badge/LangChain-0.1+-orange)](https://www.langchain.com/)

Hands-on examples and experiments with LangChain for building LLM-powered applications.

## Overview

This repository contains practice examples for learning LangChain, a framework for building applications with large language models (LLMs). Each example demonstrates different LangChain features and patterns.

## Project Structure

```
langchain_practise/
├── examples/
│   ├── day1/                  # Day 1: Embeddings and API basics
│   │   ├── embedding_demo.py  # Sentence embeddings example
│   │   ├── grok_demo.py       # Grok API integration
│   │   ├── grok_raw.py        # Raw API calls
│   │   └── .env               # API keys (gitignored)
│   │
│   └── day2/                  # Day 2: Chatbots and streaming
│       ├── chatbot.py         # Conversational agent
│       ├── stream.py          # Streaming responses
│       └── .env               # API keys (gitignored)
│
├── .gitignore                 # Git ignore rules
├── LICENSE                    # MIT License
└── README.md                  # This file
```

## Examples

### Day 1: Embeddings and API Basics

| File | Description |
|------|-------------|
| `embedding_demo.py` | Generate sentence embeddings using sentence-transformers |
| `grok_demo.py` | Interact with Grok API using LangChain |
| `grok_raw.py` | Direct API calls without LangChain wrapper |

### Day 2: Chatbots and Streaming

| File | Description |
|------|-------------|
| `chatbot.py` | Build a conversational chatbot with memory |
| `stream.py` | Stream LLM responses in real-time |

## Installation

### Prerequisites

- Python 3.10+
- API keys for LLM services (OpenAI, Grok, etc.)

### Setup

```bash
# Clone the repository
git clone https://github.com/dev-prashanna/langchain_practise.git
cd langchain_practise

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/macOS
# venv\Scripts\activate   # Windows

# Install dependencies
pip install langchain langchain-openai langchain-community sentence-transformers python-dotenv
```

### Environment Variables

Create `.env` files in each example folder with your API keys:

```env
OPENAI_API_KEY=your-openai-key
GROK_API_KEY=your-grok-key
```

## Usage

### Running Examples

```bash
# Day 1: Embeddings
python examples/day1/embedding_demo.py

# Day 1: Grok API
python examples/day1/grok_demo.py

# Day 2: Chatbot
python examples/day2/chatbot.py

# Day 2: Streaming
python examples/day2/stream.py
```

## Key Concepts

### Embeddings

Convert text to numerical vectors for similarity search and clustering.

```python
from langchain.embeddings import OpenAIEmbeddings

embeddings = OpenAIEmbeddings()
vector = embeddings.embed_query("Hello world")
```

### Chat Models

Conversational AI with message history.

```python
from langchain.chat_models import ChatOpenAI
from langchain.schema import HumanMessage

chat = ChatOpenAI()
response = chat([HumanMessage(content="Hello!")])
```

### Streaming

Real-time response generation.

```python
for chunk in chat.stream([HumanMessage(content="Tell me a story")]):
    print(chunk.content, end="", flush=True)
```

## Learning Resources

- [LangChain Documentation](https://docs.langchain.com/)
- [LangChain GitHub](https://github.com/langchain-ai/langchain)
- [OpenAI API Documentation](https://platform.openai.com/docs)
- [Sentence Transformers](https://www.sbert.net/)

## Future Work

- [ ] Add RAG (Retrieval-Augmented Generation) examples
- [ ] Implement agent with tool use
- [ ] Add vector store integration
- [ ] Create multi-modal examples
- [ ] Add evaluation and testing patterns

## License

This project is licensed under the MIT License -- see the [LICENSE](LICENSE) file for details.

## Author

**Prashanna Tiwari**
- GitHub: [@dev-prashanna](https://github.com/dev-prashanna)
- LinkedIn: [Prashanna Tiwari](https://www.linkedin.com/in/prashanna-tiwari-1b9a01398/)
