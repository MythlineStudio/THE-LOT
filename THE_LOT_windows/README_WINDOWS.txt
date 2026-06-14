# THE LOT — Windows Setup Guide

Welcome to THE LOT.

This guide is written for people who have never installed Python, Ollama, AI models, or local AI software before.

Take your time and follow each step in order.

Most users can be up and running in about 10–20 minutes.

---

# What Is THE LOT?

THE LOT is a local AI workbench for:

* Planning
* Summarizing
* Decision making
* Writing
* Brainstorming

THE LOT runs on your own computer.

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

✗ Require an API key

Everything runs locally on your computer using Ollama.

---

# Before You Start

THE LOT requires three things:

✓ Python

✓ Ollama

✓ At least one AI model

If any of these are missing, THE LOT cannot generate responses.

Think of it like this:

Python = Fuel

Ollama = Engine

AI Model = Brain

THE LOT = Dashboard

All four work together.

---

# Step 1 — Check Your Computer's Memory (RAM)

The AI model you choose depends on how much memory your computer has.

To check:

1. Press:

Ctrl + Shift + Esc

2. Click:

Performance

3. Click:

Memory

You will see a number like:

8.0 GB

or

16.0 GB

---

# Which Model Should I Use?

## If You Have 8 GB RAM

Recommended:

llama3.2:1b

Benefits:

* Small download
* Fast responses
* Lower memory usage
* Great for older laptops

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

You do not need to edit any files.

---

# Step 2 — Install Python

Python is the software that allows Windows to run THE LOT.

If Python is missing, THE LOT cannot start.

1. Open your web browser.

2. Visit:

https://www.python.org/downloads/

3. Download the latest Windows version.

4. Open the installer.

IMPORTANT:

Before clicking Install, check the box that says:

Add python.exe to PATH

5. Click:

Install Now

6. Wait for installation to finish.

7. Close the installer.

---

# Verify Python Installed Correctly

Click Start.

Type:

Command Prompt

Open Command Prompt.

You should see something similar to:

C:\Users\YourName>

Type:

python --version

Press Enter.

Success looks similar to:

Python 3.13.7

Any version 3.10 or newer is fine.

---

# Step 3 — Install Ollama

Ollama is the software that runs AI models locally.

1. Open your browser.

2. Visit:

https://ollama.com/download

3. Download Ollama for Windows.

4. Run the installer.

5. Finish installation.

6. Start Ollama.

You may see an Ollama icon appear in your system tray.

That is normal.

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

Click Start.

Type:

Command Prompt

Open Command Prompt.

You should see something similar to:

C:\Users\YourName>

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

# If Windows Says "ollama is not recognized"

Some Windows systems do not recognize Ollama immediately.

If you see an error, try:

"%LOCALAPPDATA%\Programs\Ollama\ollama.exe" pull llama3.2:1b

or

"%LOCALAPPDATA%\Programs\Ollama\ollama.exe" pull qwen3:8b

Press Enter.

This method was successfully tested during development.

---

# What Success Looks Like

You should see messages similar to:

pulling manifest

pulling layers

downloading...

The download may take several minutes.

Large models take longer.

When the download reaches 100%, the model is installed.

---

# Verify Your Model Installed

In Command Prompt type:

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

3. Double-click:

Windows_Launch.bat

The launcher will automatically check for Python.

If Python is missing, it will attempt to help guide you to installation.

---

# Windows SmartScreen Warning

You may see a warning that Windows does not recognize the application.

This is normal for unsigned software.

If you see:

Windows protected your PC

Click:

More Info

Then click:

Run Anyway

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

Open Ollama and wait a few seconds.

Then try again.

---

## Disconnected During Generation

Ollama stopped responding while generating.

Restart Ollama and try again.

---

# Where Outputs Are Saved

Generated files are saved in:

LOT_Chatbox\output

You can also click:

OPEN OUTPUT

inside THE LOT.

---

# Common Questions

## Nothing Happens When I Double-Click The Launcher

Try right-clicking and selecting:

Run As Administrator

If that does not work, verify Python is installed.

---

## Python Is Installed But THE LOT Cannot Find It

Restart your computer.

Then launch THE LOT again.

The launcher can also detect Python in several common installation locations even if PATH was not configured correctly.

---

## Ollama Is Installed But THE LOT Says Disconnected

Open Command Prompt.

Type:

ollama list

Press Enter.

If the command works, Ollama is running.

If it fails, restart Ollama.

---

## I Installed Ollama But THE LOT Says No Models Installed

You installed the engine.

Now install the model.

Example:

ollama pull qwen3:8b

Then restart THE LOT.

---

## The Download Seems Slow

This is normal.

AI models can be several gigabytes in size.

The first download may take several minutes depending on your internet connection.

---

# Most Startup Problems Are Caused By

1. Python is not installed

2. Ollama is not installed

3. Ollama is not running

4. No AI model is installed

Once those four items are working, THE LOT should launch normally.
