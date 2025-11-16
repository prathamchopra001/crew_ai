# CrewAI Agent Workflow

This project uses CrewAI to create a multi-agent workflow for researching and writing articles on a given topic.

## Setup

1. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

2. **Set up environment variables:**

   Create a `.env` file in the root of the project and add your `SERPER_API_KEY`:

   ```
   SERPER_API_KEY="your_api_key"
   ```

## Usage

To run the agent workflow, execute the `app.py` script:

```bash
python app.py
```

You will be prompted to enter a topic for the research agent. The agents will then work together to research the topic and generate a blog post in a markdown file.
