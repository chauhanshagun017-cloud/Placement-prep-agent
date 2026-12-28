# PlacementPrep Agent

Finds resume skill gaps and gives feedback on mock interview answers.
Tools: Docling (reads the resume), Qdrant (searches notes), Groq API (writes), Ragas (tests), Streamlit (web page).

## Step by step (Windows)

1. Install Python 3.12 from python.org. Tick **Add Python to PATH**.
2. Install VS Code. Unzip or place these files in a folder called `placementprep` and open it (File > Open Folder).
3. Open Terminal > New Terminal and run these one by one:

       python -m venv venv
       venv\Scripts\activate
       pip install -r requirements.txt

   If activate is blocked, choose "Command Prompt" as the terminal type. Installing can take a long time.
   On Mac/Linux use `source venv/bin/activate`.
4. Get an API key at https://console.groq.com/keys
5. In the same terminal (Command Prompt), set it:

       set GROQ_API_KEY=paste_your_key_here

   PowerShell: `$env:GROQ_API_KEY="paste_your_key_here"`. Mac/Linux: `export GROQ_API_KEY=...`
   Set it again each time you open a new terminal. Never write the key inside a code file.
6. Run `streamlit run app.py`. A page opens in your browser. The first run downloads models, so wait.
7. Upload your resume, paste a job description, then try the mock interview.
8. Add your own interview notes to `notes.md`, one blank line between topics. Restart the app.
9. Run `python evaluate.py`. Write down the average score.
10. Create a repository on github.com, choose "uploading an existing file", and drag in these files (not the `venv` folder).

## Understand each file

- `core.py`: the logic. Start reading here.
- `app.py`: the web page.
- `evaluate.py`: the quality test.

## Privacy

Resume text is sent to Groq's API. Remove phone numbers and addresses, especially on a free tier.
