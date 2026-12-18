# Presenter — AI-Powered Presentation Generator

Presenter is a command-line application that creates a presentation from a topic. Instead of writing every slide manually, the user supplies a topic and the application plans the slide sequence, reviews the outline, and generates individual slides and speaker notes. The project also includes a rendering pipeline for Mermaid diagrams, browser-based slides, and PDF export.

## Features

- Generates a presentation outline with a title and one central idea for each slide.
- Reviews the outline and revises it once if the AI reviewer suggests changes.
- Produces Markdown slide content and narration text using structured LLM responses.
- Uses an event-driven LlamaIndex workflow with six configured slide-composition workers.
- Passes neighboring slide information to the slide writer to help maintain a logical flow.
- Reuses saved slide content and narration when available.
- Renders Mermaid diagrams and assembles slides into an HTML presentation, with a PDF export step.

## Technologies

Python, LlamaIndex, OpenAI (GPT-4o-mini), Pydantic, asyncio, Markdown, Mermaid CLI, Markdown Slides (mdslides), and DeckTape.

## Project structure

```text
presenter_project/
├── README.md
└── presenter/
    ├── agents/
    │   ├── slide_maker.py
    │   ├── structure_creater.py
    │   ├── structure_updater.py
    │   └── structure_validator.py
    ├── models.py
    ├── requirements.txt
    ├── run.py
    ├── utils.py
    └── workflow.py
```

## Setup

Use Python 3.11 and install Node.js and npm. The original dependency list uses older pinned LlamaIndex packages; use a separate Python environment to avoid conflicts with other projects.

From the repository root:

```bash
cd presenter
python -m pip install -r requirements.txt
```

Install the external rendering tools. Markdown Slides is available from its [upstream repository](https://github.com/dadoomer/markdown-slides) (installation requires Git).

```bash
python -m pip install git+https://gitlab.com/da_doomer/markdown-slides.git
npm install -g @mermaid-js/mermaid-cli decktape
```

Create a `.env` file inside `presenter/`:

```dotenv
OPENAI_API_KEY=your_api_key_here
```

Keep the API key private. OpenAI API requests may incur usage charges.

### Rendering configuration

The original `workflow.py` contains machine-specific Windows paths for `mmdc.cmd` and `decktape.cmd`. Replace these with paths appropriate to your computer or resolve the commands using `shutil.which`. On Windows, `where mmdc` and `where decktape` can help locate the executables.

The DeckTape argument list also contains adjacent string literals (`"new" "--screenshots"`), which Python concatenates. Replace the export invocation with a simpler command equivalent to:

```bash
decktape reveal path/to/output/index.html path/to/presentation.pdf
```

Check the installed DeckTape version's help for any additional flags. The HTML and PDF rendering tools must be installed and configured before the complete workflow can run.

## Usage

From inside the `presenter/` directory:

```bash
python run.py "Introduction to Cloud Computing"
```

Other example topics include `"Fundamentals of Machine Learning"` and `"Network Security and Intrusion Detection"`.

The workflow writes generated files under `presentations/<topic>/`. When rendering succeeds, open `output/index.html` in a browser or view `presentation.pdf`. The Markdown template and per-slide narration files are also available. The project generates narration text, not synthesized audio, and does not export native PowerPoint files.

## How the workflow works

```mermaid
flowchart TD
    A[Enter presentation topic] --> B[Create slide outline]
    B --> C[Review outline]
    C -->|Needs revision| D[Refine outline]
    C -->|Accept| E[Compose slides]
    D --> E
    E --> F[Combine Markdown and speaker notes]
    F --> G[Render Mermaid diagrams]
    G --> H[Render HTML slides]
    H --> I[Export PDF]
```

## Current limitations

- The application is a command-line tool, not a web application.
- The outline is revised once when needed; there is no repeated validation loop.
- Generated facts, diagrams and narration should be reviewed before presenting.
- The original export code requires the path and argument fixes described above.
- Output folders are based on the topic and can reuse earlier generated content. Use trusted local output folders only, as the workflow loads a pickled outline when one exists.
- There are no sample rendered presentations in the provided source archive. Full rendering depends on external services and tools.

## Future improvements

A graphical interface, configurable AI models, slide templates, source citations and native PowerPoint export would make the tool more flexible.
