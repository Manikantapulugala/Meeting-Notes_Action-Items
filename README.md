<h1 align="center">📝 Meeting Notes → Action Items AI</h1>

<p align="center">
  <b>
    AI-powered Meeting Notes Summarization System that converts unstructured
    meeting conversations into structured action items using Google Gemini,
    LangChain, Pydantic, and Streamlit.
  </b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python" />
  <img src="https://img.shields.io/badge/Streamlit-UI-red?style=for-the-badge&logo=streamlit" />
  <img src="https://img.shields.io/badge/LangChain-Framework-green?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Gemini-2.5_Flash-orange?style=for-the-badge&logo=google" />
  <img src="https://img.shields.io/badge/Langfuse-Observability-purple?style=for-the-badge" />
</p>

---

<h2>📌 Overview</h2>

<p>
An AI-powered <b>Meeting Notes Summarization System</b> that converts
unstructured meeting conversations into structured action items.
</p>

<p>The application intelligently extracts:</p>

<ul>
  <li>✅ Tasks</li>
  <li>✅ Owners / Assignees</li>
  <li>✅ Deadlines</li>
  <li>✅ Priorities</li>
  <li>✅ Structured outputs for better tracking</li>
</ul>

<p>
Additionally, <b>Langfuse observability</b> is integrated to monitor:
</p>

<ul>
  <li>LLM prompts & responses</li>
  <li>Token usage</li>
  <li>Latency</li>
  <li>Workflow tracing</li>
  <li>Debugging pipeline failures</li>
</ul>

---

<h2>🚀 Features</h2>

<h3>📌 Meeting Notes Processing</h3>
<p>
Convert unstructured meeting notes into actionable tasks.
</p>

<h3>🤖 LLM-Powered Extraction</h3>
<p>
Uses <b>Gemini 2.5 Flash</b> to intelligently understand meeting context
and extract meaningful action items.
</p>

<h3>🧠 Structured Output Parsing</h3>
<p>
Uses <b>PydanticOutputParser</b> to generate reliable and validated
structured outputs.
</p>

<h3>📊 LLM Observability</h3>

<p>Integrated with <b>Langfuse</b> for:</p>

<ul>
  <li>Prompt tracing</li>
  <li>Response monitoring</li>
  <li>Latency tracking</li>
  <li>Token analysis</li>
  <li>Workflow debugging</li>
</ul>

<h3>🎨 Interactive UI</h3>
<p>
Built using <b>Streamlit</b> for a simple and user-friendly interface.
</p>

---

<h2>🏗️ Project Architecture</h2>

<pre>
Meeting Notes Input
        │
        ▼
ChatPromptTemplate
        │
        ▼
Google Gemini (LLM)
        │
        ▼
Pydantic Output Parser
        │
        ▼
Structured Action Items
        │
        ▼
Langfuse Observability
</pre>

---

<h2>🛠️ Tech Stack</h2>

<table>
  <tr>
    <th>Technology</th>
    <th>Purpose</th>
  </tr>
  <tr>
    <td>Python</td>
    <td>Backend Development</td>
  </tr>
  <tr>
    <td>Streamlit</td>
    <td>User Interface</td>
  </tr>
  <tr>
    <td>LangChain</td>
    <td>LLM Orchestration</td>
  </tr>
  <tr>
    <td>Google Gemini 2.5 Flash</td>
    <td>Language Model</td>
  </tr>
  <tr>
    <td>Pydantic</td>
    <td>Structured Parsing</td>
  </tr>
  <tr>
    <td>Langfuse</td>
    <td>LLM Observability</td>
  </tr>
  <tr>
    <td>Python Dotenv</td>
    <td>Environment Variables</td>
  </tr>
</table>

---

<h2>📂 Project Structure</h2>

<pre>
Meeting-Notes_Action-Items/
│── main.py                 # Streamlit app entry point
│── model.py                # Gemini model configuration
│── prompt.py               # Prompt templates
│── parser.py               # Pydantic parser
│── requirements.txt        # Dependencies
│── .gitignore              # Ignored files
│── README.md               # Documentation
</pre>

---

<h2>▶️ Run Application</h2>

<pre>
streamlit run main.py
</pre>

<hr>

<h2>💡 Example</h2>

<h3>Input Meeting Notes</h3>

<pre>
John will complete the dashboard by Friday.
Sarah will prepare the presentation for next week's meeting.
Mike will coordinate with the backend team.
</pre>

<h3>AI Generated Output</h3>

<pre>
[
  {
    "task": "Complete dashboard",
    "owner": "John",
    "deadline": "Friday"
  },
  {
    "task": "Prepare presentation",
    "owner": "Sarah",
    "deadline": "Next week"
  },
  {
    "task": "Coordinate with backend team",
    "owner": "Mike"
  }
]
</pre>
