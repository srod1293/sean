---
title: "Claude Skills Explained: How to Create Reusable AI Workflows"
id: LRN-066
object_type: learning-record
date_completed: 2026-07-23
training_provider: "How I AI"
instructor: "Claire Vo"
source_type:
  - "video"
  - "public timestamped transcript"
  - "episode show notes"
source_url: "https://www.youtube.com/watch?v=MZZCW179nKM"
duration: "27 minutes 20 seconds"
career_domains:
  - "AI workflow design"
  - "prompt engineering"
  - "AI-enabled automation"
skills:
  - "Reusable AI workflow design"
  - "Claude Agent Skills authoring"
  - "Task-specific instruction design"
  - "Context and reference-file management"
  - "AI workflow validation"
tools:
  - "Claude"
  - "Claude Code"
  - "Cursor"
  - "Python"
tags:
  - "claude-skills"
  - "agent-skills"
  - "reusable-ai-workflows"
  - "prompt-engineering"
  - "workflow-automation"
  - "context-management"
  - "python-validation"
status: "completed"
---

# Claude Skills Explained: How to Create Reusable AI Workflows

## Executive Summary

Sean Rogers reviewed Claire Vo's *How I AI* mini-episode on Claude Skills on
July 23, 2026. The record is grounded primarily in a publicly accessible,
timestamped script of the 27-minute video rather than only in a summary or
chapter outline.

The episode presents Claude Skills as reusable, task-specific instruction
packages that Claude can load when relevant. Vo contrasts this approach with
projects or persistent custom contexts, which may carry broad information into
every associated conversation. A Skill instead captures a repeatable procedure
for a particular task and can include detailed instructions, examples,
templates, reference files, and executable scripts.

The practical demonstrations focus on converting a recurring process into a
reusable asset. Vo creates a meta-Skill for generating other Skills, uses it to
build a changelog-to-newsletter workflow, creates a demo-notes-to-follow-up
email workflow, validates generated Skill files with Python, tests them in
Claude Code, and uploads a zipped Skill to Claude's web interface.

The central career-development lesson is that effective AI automation begins
with explicit process design. A dependable reusable workflow requires a
well-defined trigger, bounded purpose, clear inputs, detailed steps, expected
outputs, examples, and validation criteria.

## Source Basis and Reliability

This record uses the following evidence:

1. A public, timestamped LilysAI script covering approximately 00:01 through
   27:20 of the video.
2. The episode page and show notes published through *How I AI* on Lenny's
   Newsletter.
3. Anthropic's official Agent Skills documentation to verify exact technical
   terminology where the automated transcript contains captioning errors.

The LilysAI script is a third-party automated transcript, not an official
producer-certified transcript. It contains predictable recognition errors,
including inconsistent spellings of Claude, Claude Code, ChatPRD, YAML, and the
required `SKILL.md` filename. The transcript remains useful because it is
public, detailed, and timestamped, but exact technical spellings in this record
are normalized against Anthropic's documentation.

No full transcript is reproduced in this repository entry.

## Learning Objectives

The episode aims to explain:

- what Claude Skills are;
- how Skills differ from projects and other persistent context mechanisms;
- how a Skill is structured;
- how reference files and scripts can extend a Skill;
- how to create Skills with Claude and Cursor;
- how to test Skills with Claude Code;
- how to upload a Skill to Claude's web interface; and
- how to identify recurring professional tasks suitable for reuse.

## Source-Supported Learning

### 1. Skills support task-specific, on-demand workflows

At approximately 01:53-03:48, Vo describes Claude Skills as sets of
instructions and context that Claude can call for a specific task. She frames
the problem as one of reusable workflows: users often have recurring
instructions they want available when relevant without pasting the same prompt
into every conversation.

Vo contrasts Skills with projects and custom GPT-style contexts. Her stated
distinction is that projects tend to retain general-purpose context across
their associated conversations, while Skills are designed around specific
tasks, examples, and procedures that can be invoked when needed.

The practical implication is that a Skill should represent a bounded
capability, not an entire working environment.

### 2. A Skill is a folder-based instruction package

At approximately 03:48-10:50, the episode explains that a Skill is built from
a folder containing a primary Markdown instruction file and, when needed,
supporting files.

Anthropic's official documentation confirms that the required primary file is
named `SKILL.md`. It contains YAML front matter and Markdown instructions. The
description helps Claude decide when the Skill is relevant, while the body
defines the procedure Claude should follow.

The Skill folder may also contain:

- examples;
- templates;
- detailed reference material;
- additional instructions;
- scripts; and
- other resources required by the workflow.

This structure turns a prompt into a maintainable workflow asset.

### 3. Metadata helps Claude discover when to use a Skill

At approximately 09:05-09:28, Vo explains that metadata at the beginning of
the file includes the Skill's name and description. The description is
important because it helps the agent determine when the Skill should be
called.

This means Skill authoring includes activation design. A useful description
should state both what the Skill does and the situations in which it applies.
An ambiguous description can cause missed activation or inappropriate use.

### 4. Detailed instructions define reliable execution

At approximately 09:28-14:44, the episode shows that the main body of a Skill
can include much more than a single prompt. Vo's generated PRD Skill contained:

- conditions describing when to use the Skill;
- decision logic for different situations;
- document templates;
- writing guidance;
- example formats;
- questions the agent could ask for missing information;
- output requirements;
- examples; and
- links to additional resources.

The lesson is that reusable instructions should anticipate decisions,
exceptions, missing inputs, and quality expectations. A well-designed Skill is
closer to an operating procedure than a prompt fragment.

### 5. Relative file references support progressive context loading

At approximately 04:57-05:35 and 10:02-10:37, Vo explains that a Skill can
link to files within its own folder by using relative paths. Supporting files
may contain examples, templates, or additional context.

This allows the core `SKILL.md` file to remain focused while more detailed
material is loaded only when required. It also makes the workflow easier to
maintain because templates and examples can be updated separately from the
main procedure.

### 6. Executable scripts can improve consistency and validation

At approximately 05:52-06:48 and 17:39-18:18, Vo discusses bundling executable
Python scripts with a Skill. Her Cursor-generated Skill included a validation
script that checked YAML, file formatting, file existence, and some content
conditions.

Vo's reasoning is that relying on the model to generate fresh code each time
can introduce variability. A reviewed script can perform the same validation
or transformation consistently across runs.

This is particularly relevant for workflows involving:

- data analysis;
- data cleaning;
- technical implementation;
- structural validation;
- file checks; or
- repeatable calculations.

Scripts do not remove the need for review, but they can make objective checks
more repeatable.

### 7. Skill creation is itself a reusable workflow

At approximately 11:02-18:22, Vo first experiments with Claude's built-in
Skill-creation capability. She finds the generated structure instructive but
the workflow inefficient because it creates unnecessary files and fails to
provide the complete package conveniently.

She then creates an empty local folder in Cursor, provides the relevant
documentation, and asks Cursor to create a Skill for creating other Skills.
The resulting meta-Skill includes a main `SKILL.md`, examples, templates, and a
validation script.

The broader principle is recursive process improvement: once a repeatable
method is understood, the method for building that workflow can also be
standardized.

### 8. Claude Code can discover and use local Skills

At approximately 18:40-21:33, Vo starts Claude Code in the directory containing
her Skills. Claude Code finds the Skill-creation instructions and uses them to
create a new changelog-to-newsletter Skill.

The completed Skill is then activated from contextual language rather than an
exact command. Vo provides a changelog, and Claude infers that the available
Skill should convert it into a user-facing newsletter.

This demonstration reinforces the importance of descriptive metadata and
clear scope. Natural invocation depends on Claude being able to match the
user's request to the Skill's stated purpose.

### 9. Skills should be tested and iteratively refined

At approximately 21:44-22:08, Vo reviews the generated newsletter and notes
that its style is too heavy on emojis. She describes revising the Skill over
time until it consistently follows the desired format and structure.

A Skill therefore should not be treated as finished after its first successful
run. It should be tested with representative inputs, reviewed for failure
patterns, and improved as new edge cases appear.

### 10. Practical examples favor stable inputs and outputs

The episode demonstrates two recurring workflows:

#### Changelog to newsletter

The input is a technically written product changelog. The output is a
user-facing product newsletter following a consistent format and tone. Vo
identifies this as a strong Skill candidate because it has a repeatable input,
repeatable transformation, and repeatable output.

#### Demo notes to follow-up email

The input is a set of customer-demo notes. The output is a personalized
follow-up email for a trial prospect. The Skill can ask for the required notes
and apply a consistent communication structure.

Both examples show that strong Skill candidates have a bounded purpose, a
recognizable trigger, and a stable output pattern.

### 11. Web deployment requires a valid packaged Skill

At approximately 24:19-25:57, Vo demonstrates uploading a Skill to Claude's
web interface. The folder is zipped and uploaded through the capabilities
area. Her first attempt fails because the Skill name does not meet the naming
requirements; after changing it to lowercase, hyphenated formatting, the
upload succeeds.

The operational lesson is to validate package structure, naming, and required
files before distribution.

## Skills Learned or Strengthened

This learning activity supports development in:

- **Reusable AI workflow design** — converting a repeated task into a defined,
  reusable procedure.
- **Task-specific instruction design** — separating a bounded operating
  procedure from broad persistent context.
- **Claude Agent Skills authoring** — understanding the role of `SKILL.md`,
  YAML metadata, Markdown instructions, and supporting resources.
- **Activation and scope design** — describing when a Skill should be used and
  when it should not.
- **Context management** — organizing templates, examples, and detailed
  references through relative file links.
- **AI workflow validation** — using scripts and review criteria to reduce
  output variability.
- **Iterative AI quality improvement** — refining reusable instructions based
  on observed output failures.
- **Workflow documentation** — treating automation as a documented,
  maintainable professional process.

These are strengthened through structured learning. This video review alone
does not establish production-level mastery.

## Career Relevance

The episode is relevant to roles involving:

- AI product management;
- business analysis;
- process improvement;
- knowledge management;
- workflow automation;
- technical product ownership;
- solution design;
- quality assurance; and
- digital transformation.

For business-analysis and product work, Skills provide a way to preserve
repeatable methods for activities such as requirements review, stakeholder
summaries, structured research, document quality checks, decision briefs, and
status communications.

For AI governance, the folder structure creates a reviewable artifact. Teams
can inspect the instructions, examples, scripts, and validation logic instead
of relying on an undocumented prompt held by one person.

## Reflection

My main takeaway is that a reusable AI workflow is an operational asset, not
just a saved prompt. The workflow must explain its purpose, activation
conditions, required inputs, decision points, output standard, supporting
resources, and quality checks.

The episode also reinforces that AI automation should follow process
understanding. Before creating a Skill, I need to be able to describe the task
clearly enough that another person could follow it. Ambiguity in the underlying
process will become ambiguity in the automated result.

A second important lesson is that validation should be layered. Natural
language instructions can guide judgment and style, while scripts can enforce
objective structural rules. Human review remains necessary for correctness,
appropriateness, and context.

## Suggested Application

A suitable first application is a **career-development record Skill** that
turns a supplied learning resource into repository-ready Markdown while
preserving evidence boundaries.

The Skill could:

1. Identify the source type and available evidence.
2. Distinguish transcripts from summaries, descriptions, and certificates.
3. Extract only source-supported learning.
4. Separate factual learning from interpretation and suggested application.
5. Apply the repository's YAML and Markdown structure.
6. Check for missing metadata and unsupported claims.
7. Produce intended paths and index additions.
8. Require human approval before repository publication.

This is a proposed follow-on activity, not a completed implementation.

## Development Goals

- Select one recurring, low-risk workflow with stable inputs and outputs.
- Write explicit activation and non-activation conditions.
- Create a minimal `SKILL.md` before adding supporting files.
- Add one representative example and one edge case.
- Define objective validation checks.
- Test the Skill with at least five varied inputs.
- Record false activations, missed activations, and output defects.
- Refine the Skill based on observed failures.
- Document any production use separately as applied learning.

## Evidence Boundaries

This record supports claims that Sean reviewed a detailed video and public
timestamped transcript about Claude Skills and extracted the documented
concepts and demonstrations.

It does not claim that Sean:

- created or deployed a Claude Skill;
- used Cursor or Claude Code to build a Skill;
- wrote a Python validation script;
- uploaded a Skill to Claude;
- measured productivity gains;
- implemented the demonstrated workflows at work; or
- achieved independent proficiency in Agent Skills development.

Any completed Skill, test results, or workplace application should be recorded
as a separate applied-learning artifact.

## Source References

- Original video:
  https://www.youtube.com/watch?v=MZZCW179nKM
- Public timestamped script:
  https://lilys.ai/en/notes/claude-skills-20251103/claude-skills-reusable-ai-workflows
- Episode show notes:
  https://www.lennysnewsletter.com/p/claude-skills-explained
- Anthropic Agent Skills overview:
  https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- Anthropic Claude Code Skills documentation:
  https://docs.anthropic.com/en/docs/claude-code/skills
