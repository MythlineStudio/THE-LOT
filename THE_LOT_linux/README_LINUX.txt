# THE LOT — Linux Setup Guide

Welcome to THE LOT.

This guide is written for people who have never used Linux, Terminal, Python, Ollama, or local AI before.

Linux distributions can vary slightly, but the instructions below work for most common distributions including:

* Ubuntu
* Debian
* Linux Mint
* Pop!_OS
* Fedora

If your Linux distribution uses slightly different commands, the general process is still the same.

---

# What Is THE LOT?

THE LOT is a local AI workbench for:

* Planning
* Summarizing
* Decision making
* Writing
* Brainstorming

THE LOT runs entirely on your own computer.

Your prompts and outputs stay on your machine.

---

# Privacy First

THE LOT does not:

✗ Upload your prompts

✗ Upload your outputs

✗ Require an account

✗ Require a subscription

✗ Send analytics

✗ Send telemetry

✗ Require API keys

Everything runs locally using Ollama.

---

# Before You Start

THE LOT requires three things:

✓ Python

✓ Ollama

✓ At least one AI model

If any of those are missing, THE LOT cannot generate responses.

Think of it like this:

Python = Fuel

Ollama = Engine

AI Model = Brain

THE LOT = Dashboard

All four work together.

---

# Step 1 — Check Your Computer's Memory (RAM)

The AI model you choose depends on how much memory your computer has.

Open Terminal.

If you do not know how:

1. Open your applications menu.
2. Search for:

Terminal

3. Open it.

You should see a window containing text and a blinking cursor.

Type:

free -h

Press Enter.

Look for a line that starts with:

Mem:

You may see something like:

16Gi

or

8Gi

---

# Which Model Should I Use?

## If You Have 8 GB RAM

Recommended:

llama3.2:1b

Benefits:

* Smaller download
* Faster responses
* Lower memory usage

---

## If You Have 16 GB RAM

Recommended:

qwen3:8b

or

llama3.1:8b

Benefits:

* Better writing
* Better planning
* Better reasoning
* Better summaries

---

## If You Are Unsure

Install:

qwen3:8b

THE LOT automatically detects installed models.

You do not need to edit configuration files.

---

# Step 2 — Install Python

Python is the software that allows Linux to run THE LOT.

If Python is missing, THE LOT cannot start.

---

## Ubuntu / Debian / Mint / Pop!_OS

Open Terminal.

Type:

sudo apt update

Press Enter.

Then type:

sudo apt install python3 python3-tk

Press Enter.

If prompted, type:

Y

Then press Enter.

---

## Fedora

Open Terminal.

Type:

sudo dnf install python3 python3-tkinter

Press Enter.

If prompted, approve the installation.

---

# Verify Python Installed Correctly

Open Terminal.

Type:

python3 --version

Press Enter.

Success looks similar to:

Python 3.13.7

Any version 3.10 or newer is fine.

---

# What Is Tkinter?

Tkinter is the graphical window system used by THE LOT.

Without Tkinter, the application window cannot open.

Most standard Python installations include it.

If THE LOT will not launch, Tkinter is one of the first things to verify.

---

# Step 3 — Install Ollama

Ollama is the software that runs AI models locally.

Open your web browser.

Visit:

https://ollama.com/download

Follow the Linux installation instructions provided by Ollama.

After installation completes, start Ollama.

---

# Important: Ollama Is NOT A Model

This is the most common mistake new users make.

Installing Ollama does NOT install an AI model.

You must install a model separately.

Think of it like this:

Ollama = Engine

AI Model = Driver

You need both.

---

# Step 4 — Install Your First AI Model

Open Terminal.

---

## For 8 GB RAM

Type:

ollama pull llama3.2:1b

Press Enter.

---

## For 16 GB RAM

Type:

ollama pull qwen3:8b

Press Enter.

or

ollama pull llama3.1:8b

Press Enter.

---

# What Success Looks Like

You should see messages similar to:

pulling manifest

pulling layers

downloading...

Large models may take several minutes to download.

This is normal.

When the download reaches 100%, the model is installed.

---

# Verify Your Model Installed

Open Terminal.

Type:

ollama list

Press Enter.

Success looks similar to:

NAME

qwen3:8b

or

llama3.2:1b

If you see your model listed, you're ready.

---

# Step 5 — Launch THE LOT

1. Unzip THE LOT.

2. Open the THE LOT folder.

3. Open Terminal.

4. Navigate into the THE LOT folder.

An easy way to do this:

Type:

cd

Press Space once.

Then drag the THE LOT folder into the Terminal window.

Press Enter.

Linux will automatically fill in the correct path.

---

# Make The Launcher Executable

The first time only, type:

chmod +x Linux_Launch.sh

Press Enter.

Your screen should look similar to:

user@computer:~/THE_LOT$ chmod +x Linux_Launch.sh

You will usually see no response.

No response is normal.

No response usually means it worked.

---

# Launch THE LOT

Type:

./Linux_Launch.sh

Press Enter.

THE LOT should open.

If Python is missing, the launcher may provide guidance.

---

# First Successful Launch

When THE LOT opens:

1. Type a prompt.

Example:

Create a simple business plan for a lawn care company.

2. Select:

PLAN

3. Click:

RUN

or press:

Enter

If everything is working correctly, THE LOT will generate a response.

---

# Understanding Status Messages

## Connected

✓ Ollama is running

✓ A model is installed

✓ Ready to generate

---

## No Models Installed

Ollama is running.

You still need to install a model.

Return to Step 4.

---

## Ollama Not Available

THE LOT cannot communicate with Ollama.

Most commonly:

* Ollama is not installed
* Ollama is not running
* Ollama is still starting

Start Ollama and try again.

---

## Disconnected During Generation

Ollama stopped responding while generating.

Restart Ollama and try again.

---

# Where Outputs Are Saved

Generated files are stored in:

LOT_Chatbox/output/

You can also use:

OPEN OUTPUT

inside THE LOT.

---

# Common Questions

## Permission Denied

Linux is blocking the launcher from running.

Open Terminal.

Type:

chmod +x Linux_Launch.sh

Press Enter.

Then try again.

---

## Python Not Found

Install Python using your distribution's package manager.

Then restart THE LOT.

---

## Tkinter Missing

Ubuntu / Debian:

sudo apt install python3-tk

Fedora:

sudo dnf install python3-tkinter

Then restart THE LOT.

---

## Ollama Is Installed But THE LOT Says Disconnected

Open Terminal.

Type:

ollama list

Press Enter.

If the command works, Ollama is running.

If it fails, restart Ollama.

---

## I Installed Ollama But THE LOT Says No Models Installed

You installed the engine.

You still need the AI model.

Example:

ollama pull qwen3:8b

Then restart THE LOT.

---

## OPEN OUTPUT Does Not Work

Some Linux desktop environments do not support automatic folder opening.

If this happens:

1. Open the THE LOT folder.
2. Open:

LOT_Chatbox

3. Open:

output

Your generated files will be there.

---

# Most Startup Problems Are Caused By

1. Python is not installed

2. Tkinter is not installed

3. Ollama is not installed

4. Ollama is not running

5. No AI model is installed

Once those five items are working, THE LOT should launch normally.
