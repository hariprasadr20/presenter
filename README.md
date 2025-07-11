# Presenter: AI-Powered Presentation Generator

**Presenter** is an innovative, AI-powered application designed to streamline and revolutionize the way presentations are created. By leveraging advanced natural language understanding and automated content generation, it enables users to generate high-quality presentations effortlessly — from slide content to compelling narratives — all with minimal manual input.

## 🚀 Features

- **Automated Content Generation**  
  Generate concise, relevant slide content using advanced language models (e.g., GPT-4o-mini).

- **Intelligent Structure Validation**  
  Ensure logical flow and adherence to presentation best practices through AI-driven structure checks.

- **Compelling Narrative Creation**  
  Craft impactful talking points and narrative guides for each slide.

- **User-Friendly Interface**  
  Intuitive and responsive design optimized for smooth navigation and interaction.

- **Customizable Output**  
  Adjust tone, complexity, and style to suit your audience or presentation format.

## 🧠 Technologies & Tools

| Technology       | Purpose                                                           | Version               |
|------------------|-------------------------------------------------------------------|------------------------|
| OpenAI API       | Natural language processing & content generation                  | 1.0 / latest stable   |
| Python           | Core application logic                                            | 3.11.10 / latest      |
| Pydantic         | Data validation & config management                               | 2.10.0 / latest       |
| llama_index      | AI workflow and structure management                              | 0.2.0 / latest        |
| Typer            | CLI development                                                   | 0.10.0 / latest       |
| Mermaid.js       | Visual diagrams & flowcharts (markdown)                           | 11.4.0 / latest       |
| VS Code          | Code editing environment                                          | —                    |
| Python venv      | Dependency & environment management                               | —                    |
| Git + GitHub     | Version control & code hosting                                    | —                    |
| Markdown + Word  | Project documentation and formatting                              | —                    |

## 🛠 Installation

1. **Clone the Repository**
   ```bash
   git clone https://github.com/Hariprasadreddyguntaka/presenter_project.git
   cd presenter_project
   ```

2. **Set Up Virtual Environment**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3. **Install Dependicies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure OpenAI API**
   Create a .env file and add your API key:
   ```ini 
     OPENAI_API_KEY=your_api_key_here
   ```

5. **Run the Application**
   ```bash
   python run.py "Your_topic_for_ppt_creation"
   ```

## 📦 Usage
Once you run the file, the Presenter will automatically generating slides, content, and narratives and then ectracting it into markdown and .html file.

## 🔐 Security & Performance
- Fast and efficient response times for real-time slide generation
- Local environment deployment to ensure privacy and control over your data
- Structured feedback and logging for debugging and UX enhancement

## 👥 Target Users
- Educators and Academic Professionals
- Business Presenters and Corporate Trainers
- Public Speakers and Coaches
