# Human Comfort Subtitle Optimizer

## Overview

The **Human Comfort module** is the final stage of the subtitle processing pipeline.  
Its purpose is to improve subtitle **readability, timing ergonomics, and viewer comfort** after translation and AI correction.

This module does **not modify the meaning of subtitles**, only their **timing and presentation duration**.

It ensures that subtitles follow common subtitle readability guidelines.

---

# Pipeline Position

The Human Comfort module runs **after AI correction (Gemma)** and **before archiving**.

Pipeline order:

Video
↓
ASR (Speech Recognition)
↓
Translation (DeepL)
↓
Glossary Validation
↓
Gemma AI Correction
↓
Human Comfort Timing Optimization
↓
Audit Generation
↓
Archive

---

# Goals

The module improves:

• subtitle readability  
• subtitle timing ergonomics  
• subtitle spacing  
• subtitle display duration  

It also detects **suspicious subtitle timings** that should be manually reviewed.

---

# Subtitle Timing Rules

The optimizer applies several rules based on common subtitle standards.

## Minimum Duration


MIN_DURATION = 1200 ms


A subtitle should remain visible for **at least 1.2 seconds**.

---

## Maximum Duration


MAX_DURATION = 7000 ms


Subtitles longer than **7 seconds** are shortened.

---

## Character Reading Speed


MAX_CPS = 20


Maximum **characters per second** allowed.

If the text is too long, the display duration is extended.

---

## Padding


PADDING = 100 ms


A small timing padding is added before and after each subtitle to improve readability.

---

## Minimum Gap Between Subtitles


MIN_GAP = 150 ms


Two subtitles must have **at least 150 ms separation**.

If they overlap, the system adjusts their positions.

---

# Collision Handling

When subtitles overlap:

previous_end + MIN_GAP > current_start

The system redistributes time between the two subtitles to maintain spacing.

This avoids subtitle collisions and improves visual flow.

---

# Automatic Corrections

The module automatically performs:

• subtitle stretching  
• subtitle shortening  
• collision correction  
• reading speed normalization  

These operations are fully automatic.

---

# Human Comfort Audit System

The system also generates an **audit report** for subtitles that may require manual review.

The audit file is created as:


human_comfort_audit.txt


in the same directory as the processed subtitle file.

---

# Audit Warnings

Two types of warnings are generated.

## Suspiciously Long Subtitle

Very short text displayed for too long.

Example:


"Kész?"


displayed for 6 seconds.

Condition:


char_count < 20
duration > 5000 ms


---

## Suspiciously Short Subtitle

Large amount of text displayed too quickly.

Condition:


char_count > 60
duration < 2000 ms


This may indicate fast speech or incorrect subtitle splitting.

---

# Example Audit Entry


--- HUMAN COMFORT AUDIT LOG ---

These subtitles may require manual verification:

Suspiciously long:
Subtitle: 23
Time: 00:02:07,909
Text: "Ó, megteszem."


These warnings allow the user to manually verify subtitles using audio.

---

# Design Philosophy

The system follows a **Human-in-the-loop approach**.

AI performs the majority of the corrections automatically, while questionable cases are flagged for optional human review.


AI automation: ~95%
Human review: ~5%


This provides both efficiency and quality assurance.

---

# Module File

Main script:


human_comfort.py


Primary function:


apply_human_comfort()


Input:


input.srt


Output:


optimized.srt


Optional output:


human_comfort_audit.txt


---

# Logging

Log tag used in the pipeline:


[COMFORT]


Example log message:


[COMFORT] Subtitle ergonomics optimization started...
[COMFORT] Ergonomics complete!


---

# Summary

The Human Comfort module provides:

• subtitle timing optimization  
• readability improvements  
• collision prevention  
• reading speed normalization  
• automatic quality auditing  

It acts as the **final quality control layer** before subtitle archiving.

---