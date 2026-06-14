# THE LOT — macOS Setup Guide

Welcome to THE LOT.

This guide is written for people who have never used:

* Python
* Ollama
* Terminal
* Local AI

Take your time and follow the steps in order.

Most users can be running THE LOT in 10–20 minutes.

---

# What Is THE LOT?

THE LOT is a local AI workbench for:

* Planning
* Summarizing
* Decision Making
* Writing
* Brainstorming

THE LOT runs entirely on your Mac.

Your prompts stay on your machine.

Your outputs stay on your machine.

No accounts.

No subscriptions.

No API keys.

No cloud AI.

---

# Privacy First

THE LOT does NOT:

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

THE LOT requires:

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

# Step 1 — Check Your Mac's Memory

The AI model you choose depends on how much memory your Mac has.

1. Click the Apple logo in the upper-left corner.
2. Click:

About This Mac

3. Look for:

Memory

or

Unified Memory

You may see:

8 GB

16 GB

24 GB

32 GB

or more.

---

# Model Recommendations

## 8 GB Memory

Recommended:

ollama pull llama3.2:1b

Benefits:

* Small download
* Fast responses
* Lower memory usage

---

## 16 GB Memory

Recommended:

ollama pull qwen3:8b

or

ollama pull llama3.1:8b

Benefits:

* Better writing
* Better planning
* Better summaries
* Better reasoning

---

## 24 GB Or More

Recommended:

ollama pull qwen3:8b

or

ollama pull llama3.1:8b

or another preferred Ollama model

THE LOT automatically detects installed models.

No configuration files need to be edited.

---

# Step 2 — Install Python

Python is required for THE LOT to run.

1. Open Safari.
2. Visit:

https://www.python.org/downloads/

3. Download the latest macOS version.
4. Run the installer.
5. Complete the installation.

---

# Verify Python Installed Correctly

Open Terminal.

If you do not know how:

1. Click the magnifying glass in the upper-right corner.
2. Type:

Terminal

3. Press Enter.

A Terminal window will open.

Type:

python3 --version

Press Enter.

Success looks similar to:

Python 3.14.0

Any version 3.10 or newer is fine.

---

# Step 3 — Install Ollama

Ollama runs AI models locally on your Mac.

1. Open Safari.
2. Visit:

https://ollama.com/download

3. Download the macOS version.
4. Run the installer.
5. Finish installation.
6. Launch Ollama.

You should see the Ollama icon in your menu bar after it starts.

---

# Important: Ollama Is NOT A Model

This is the most common setup mistake.

Installing Ollama does NOT install an AI model.

You must install a model separately.

Think of it like this:

Ollama = Engine

AI Model = Driver

You need both.

---

# Step 4 — Install An AI Model

Open Terminal.

---

## 8 GB Memory

Type:

ollama pull llama3.2:1b

Press Enter.

---

## 16 GB Memory

Type:

ollama pull qwen3:8b

Press Enter.

or

ollama pull llama3.1:8b

Press Enter.

---

## 24 GB Or More

Type:

ollama pull qwen3:8b

Press Enter.

or

ollama pull llama3.1:8b

Press Enter.

or install another preferred Ollama model.

---

# Verify The Model Installed

In Terminal type:

ollama list

Press Enter.

Success looks similar to:

NAME

qwen3:8b

or

llama3.2:1b

If you see your model listed, you are ready for THE LOT.

---

# Step 5 — Unzip THE LOT

Locate the downloaded ZIP file.

Double-click it.

macOS will create an extracted folder.

Open that folder.

You should see:

run_the_lot.command

---

# Step 6 — Open Terminal

Click the magnifying glass in the upper-right corner.

Type:

Terminal

Press Enter.

Terminal will open.

---

# Step 7 — Navigate To The LOT_Chatbox Folder

Open the extracted THE LOT folder.

Then open:

LOT_Chatbox

You should see:

run_the_lot.command

Open Terminal.

Type:

cd

Press Space once.

Now drag the LOT_Chatbox folder directly into the Terminal window.

The path will automatically appear.

Press Enter.

You should now be inside the LOT_Chatbox folder.

You can verify this by typing:

ls

Press Enter.

You should see files such as:

run_the_lot.command

README.md

system_prompt.txt

engine

ui

If you see run_the_lot.command listed, you are in the correct folder.

# Step 8 — Remove Apple's Quarantine Flag

Type:

xattr -dr com.apple.quarantine .

Press Enter.

Important:

You will usually see no output.

No output is normal.

No output usually means it worked successfully.

---

# Step 9 — Allow The Launcher To Run

Type:

chmod +x run_the_lot.command

Press Enter.

Important:

You will usually see no output.

No output is normal.

No output usually means it worked successfully.

---

# Step 10 — Launch THE LOT

Type:

./run_the_lot.command

Press Enter.

THE LOT should now open.

---

# Important

If the Terminal window remains open after THE LOT launches:

Leave it open while using THE LOT.

Closing Terminal may close THE LOT.

This is normal.

---

# First Successful Launch

When THE LOT opens:

1. Confirm the status shows:

Connected

2. Confirm a model appears in the model selector.

3. Enter a prompt.

Example:

Create a simple business plan for a lawn care company.

4. Select:

PLAN

5. Click:

RUN

or press:

Enter

THE LOT should generate output.

---

# Success Checklist

You should see:

✓ Connected status

✓ A model listed in the selector

✓ A response generated successfully

✓ Output saved successfully

If all four happen, THE LOT is working correctly.

---

# Understanding Status Messages

## Connected

✓ Ollama is running

✓ A model is installed

✓ Ready to generate

---

## No Models Installed

Ollama is running.

No AI model has been installed yet.

Install a model using:

ollama pull qwen3:8b

or

ollama pull llama3.2:1b

Then restart THE LOT.

---

## Ollama Not Available

THE LOT cannot communicate with Ollama.

Common causes:

* Ollama is not installed
* Ollama is not running
* Ollama is still starting

Launch Ollama and wait a few seconds.

Then try again.

---

## Disconnected During Generation

Ollama stopped responding during generation.

Restart Ollama.

Then restart THE LOT.

---

# Where Outputs Are Saved

Generated files are stored in:

LOT_Chatbox/output/

You can also click:

OPEN OUTPUT

inside THE LOT.

---

# Troubleshooting

## THE LOT Does Not Open

Verify:

✓ Python is installed

✓ Ollama is installed

✓ An AI model is installed

✓ You ran:

xattr -dr com.apple.quarantine .

✓ You ran:

chmod +x run_the_lot.command

✓ You launched:

./run_the_lot.command

---

## Python Missing

Open Terminal.

Type:

python3 --version

If macOS reports Python is missing:

Install Python from:

https://www.python.org/downloads/

Then try again.

---

## Ollama Not Connected

Open Terminal.

Type:

ollama list

Press Enter.

If the command works:

Ollama is installed.

If the command fails:

Restart Ollama or reinstall it.

---

## No Models Installed

Open Terminal.

Type:

ollama list

If no models appear, install one:

ollama pull qwen3:8b

or

ollama pull llama3.2:1b

---

## Launcher Does Not Open

Make sure you are inside the LOT_Chatbox folder.

Run:

xattr -dr com.apple.quarantine .

Then:

chmod +x run_the_lot.command

Then:

./run_the_lot.command

---

## THE LOT Opens Then Closes

Most commonly caused by:

* Python missing
* Ollama missing
* Ollama not running
* No model installed

Verify all four.

---

## Performance Feels Slow

This is usually caused by:

* Using a model that is too large for your Mac
* Limited available memory
* Other applications consuming memory

For 8 GB systems:

Use:

ollama pull llama3.2:1b

For 16 GB systems:

Use:

ollama pull qwen3:8b

or

ollama pull llama3.1:8b

---

## OPEN OUTPUT Does Not Work

Open manually:

THE LOT

→ LOT_Chatbox

→ output

Your generated files will be there.

---

# Most Startup Problems Are Caused By

1. Python is not installed

2. Ollama is not installed

3. Ollama is not running

4. No AI model is installed

5. The quarantine command was not run

6. The launcher permission command was not run

Once those items are working, THE LOT should launch normally.
