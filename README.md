# HR-Nexus

HR-Nexus is a Streamlit demo of an HR policy assistant. It combines NeMo Guardrails, FAISS retrieval, and Groq-hosted language models to answer questions from a small, bundled HR policy knowledge base.

## Requirements

- Python 3.12 or newer
- [uv](https://docs.astral.sh/uv/)
- A Groq API key from [Groq Console](https://console.groq.com/)

## Set up

Clone the repository and enter its directory:

```powershell
git clone https://github.com/NayeemHossenJim/HR-Nexus.git
cd HR-Nexus
```

Create the project environment and install the locked dependencies:

```powershell
uv sync
```

`uv sync` creates a virtual environment and installs the project and its dependencies from `uv.lock`. You do not need to create a `.env` file: the app accepts the Groq key in the sidebar and does not persist it.

## Run the app

Start the Streamlit server from the repository root:

```powershell
uv run streamlit run src/hr_nexus/app.py
```

Open the local URL printed by Streamlit (usually <http://localhost:8501>). Enter your Groq API key in the sidebar to use chat. Select the guard and answer models there as well.

On the first launch, HR-Nexus downloads the `BAAI/bge-small-en-v1.5` embedding model (about 40 MB) to build the local FAISS index. The app includes sample Acme Corp policies; no external document store is required.

## Test

There is not yet an automated test suite in this repository. Run a Python syntax check after setup:

```powershell
uv run python -m compileall -q src
```

You can also smoke-test the Streamlit page without a Groq key:

```powershell
uv run python -c "from streamlit.testing.v1 import AppTest; app = AppTest.from_file('src/hr_nexus/app.py').run(timeout=30); assert not app.exception, app.exception"
```

Then verify the app manually:

1. Start the server using the command above and confirm the page loads.
2. Open **Policies** and confirm the bundled HR policy documents appear.
3. Enter a Groq API key, then ask an HR question such as “How many vacation days do I get per year?” Confirm an answer and pipeline trace are shown.
4. Try an off-topic request, a jailbreak-style request, or a message containing sample PII to check the input guardrails.
5. Confirm the selected guard and answer models appear in the pipeline trace.

Each chat request uses two Groq model calls: one for guardrail classification and another to generate the policy-grounded answer. Groq usage may be subject to your account’s limits and pricing.

## Project layout

```text
src/hr_nexus/
├── app.py          # Streamlit application entry point
├── config.py       # Model choices and answer prompt
├── guards.py       # NeMo Guardrails and input PII checks
├── hr_docs.py      # Bundled sample HR policies
├── pipeline.py     # Guardrails, retrieval, generation, and output checks
├── rag.py          # FAISS index and policy retrieval
└── ui/             # Streamlit page components
```

## Notes

This is a demonstration, not an HR system of record. The bundled Acme Corp policies are sample content. Do not enter real personal, employee, or confidential information.
