# THE LOT — Local AI Workbench

## Think. Plan. Decide. Write.

THE LOT is a local AI workbench designed to help you:

* Create plans
* Summarize information
* Make decisions
* Generate written content
* Save useful outputs as text files

Chat is the input.

Artifacts are the product.

---

# What Makes THE LOT Different?

THE LOT runs entirely on your own computer.

There are:

* No accounts
* No subscriptions
* No API keys
* No monthly fees
* No cloud dependency
* No tracking
* No telemetry
* No analytics

Your prompts and outputs stay on your machine unless you choose to share them.

---

# What Is Local AI?

Most AI tools send your information to someone else's servers.

THE LOT does not.

THE LOT uses a free application called Ollama to run AI directly on your computer.

That means:

* Your data stays local
* Your work stays private
* Your AI can continue working even if your internet connection goes down (after setup is complete)

---

# Before You Start

THE LOT requires three things:

✓ Python

✓ Ollama

✓ At least one AI model

If any of those are missing, THE LOT cannot generate responses.

Think of it like this:

* Python = Fuel
* Ollama = Engine
* AI Model = Brain
* THE LOT = Dashboard

You need all four working together.

---

# What Is Python?

THE LOT is built with Python.

Python is the software that allows your computer to run THE LOT.

If Python is not installed, THE LOT cannot start.

Don't worry if you've never heard of Python before.

The operating-system-specific guides will walk you through the entire process.

---

# What Is Ollama?

Ollama is a free application that runs AI models on your computer.

THE LOT talks to Ollama locally using:

http://localhost:11434

"localhost" means your own computer.

THE LOT is not uploading your prompts to a website.

---

# Important: Installing Ollama Is NOT The Same As Installing A Model

This is the most common mistake new users make.

Installing Ollama only installs the AI engine.

You must also install an AI model.

Think of it like this:

* Ollama = Engine
* AI Model = Driver

Without a model, Ollama has nothing to run.

Without Ollama, THE LOT has nothing to connect to.

You need both.

---

# Choosing An AI Model

THE LOT automatically detects installed Ollama models.

You do not need to edit code or configuration files.

If your computer has:

### 8 GB RAM

Recommended:

llama3.2:1b

Benefits:

* Small download
* Fast responses
* Works well on lower-memory computers

### 16 GB RAM

Recommended:

qwen3:8b

or

llama3.1:8b

Benefits:

* Better writing quality
* Better planning
* Better reasoning
* Better summaries

### More Than 16 GB RAM

You can experiment with larger models if desired.

If you are unsure, start with:

qwen3:8b

---

# What Success Looks Like

When everything is working correctly:

✓ Python is installed

✓ Ollama is installed

✓ At least one model is installed

✓ THE LOT launches successfully

✓ THE LOT displays:

Connected

✓ You can generate outputs

✓ Files appear in the output folder

---

# Understanding Status Messages

### Connected

Ollama is running.

A model is installed.

THE LOT is ready to generate.

### No Models Installed

Ollama is running.

You still need to install an AI model.

### Ollama Not Available

THE LOT cannot communicate with Ollama.

Most commonly:

* Ollama is not installed
* Ollama is not running
* Ollama is still starting

### Disconnected During Generation

Ollama stopped responding while generating.

Restart Ollama and try again.

---

# Where Outputs Are Saved

Generated files are saved locally.

Location:

LOT_Chatbox/output/

You can open this folder at any time to access your generated content.

---

# Privacy

THE LOT is designed to run locally.

THE LOT does not:

✗ Upload prompts

✗ Upload outputs

✗ Require accounts

✗ Require subscriptions

✗ Send analytics

✗ Send telemetry

✗ Require API keys

Your work remains on your machine unless you choose to move it somewhere else.

---

# Platform Setup Guides

Choose the guide that matches your operating system:

README_WINDOWS.txt

README_MACOS.txt

README_LINUX.txt

These guides include:

* Python installation
* Ollama installation
* Model installation
* First launch instructions
* Troubleshooting
* Common startup issues
* Step-by-step walkthroughs for beginners

If you have never used Python, Ollama, Terminal, Command Prompt, or local AI before, start with your operating-system-specific guide.
