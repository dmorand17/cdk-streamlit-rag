# CDK Streamlit RAG

A Retrieval-Augmented Generation (RAG) chat application deployed on AWS using CDK. Combines Amazon Kendra for document retrieval with Amazon Bedrock (Claude v2 / Titan) as the LLM backend, wrapped in a Streamlit frontend.

## Architecture

- **Amazon Kendra** — indexes your documents and handles semantic search/retrieval
- **Amazon Bedrock** — generates answers using Claude v2 or Titan, grounded in Kendra results
- **Streamlit** — chat UI served from a Docker container
- **AWS CDK (Python)** — infrastructure as code for the full stack

## Prerequisites

- Python 3.9+
- [uv](https://github.com/astral-sh/uv) (package manager)
- AWS CDK v2: `npm install -g aws-cdk`
- AWS credentials configured (`aws configure` or env vars)
- Docker (for building the frontend image)
- AWS account bootstrapped for CDK: `cdk bootstrap`

## Setup

```bash
# Create and activate virtual environment
uv venv
source .venv/bin/activate

# Install dependencies
uv pip install -r requirements.txt
uv pip install -r requirements-dev.txt  # dev/test dependencies
```

## Usage

### Synthesize the CloudFormation template

```bash
cdk synth
```

### Deploy

```bash
cdk deploy
```

### Run the Streamlit frontend locally

```bash
cd frontend
streamlit run app.py bedrock_claudev2
# or
streamlit run app.py bedrock_titan
```

### Docker

```bash
docker build -t cdk-streamlit-rag .
docker run -p 8501:8501 cdk-streamlit-rag
```

## Project Structure

```
.
├── app.py                      # CDK app entry point
├── cdk.json                    # CDK configuration
├── cdk_streamlit_rag/
│   ├── cdk_streamlit_rag_stack.py          # Main CDK stack
│   └── kendra_chat_bedrock_claudev2.py     # Bedrock Claude chain
├── frontend/
│   └── app.py                  # Streamlit chat UI
├── Dockerfile                  # Container definition
├── requirements.txt            # Runtime dependencies
└── requirements-dev.txt        # Dev/test dependencies
```

## Useful CDK Commands

| Command | Description |
|---|---|
| `cdk ls` | List all stacks |
| `cdk synth` | Synthesize CloudFormation template |
| `cdk deploy` | Deploy stack to AWS |
| `cdk diff` | Compare deployed stack with local state |
| `cdk destroy` | Tear down the stack |

## License

MIT
