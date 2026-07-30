---
title: "Prompt Engineering: How to Talk to the AIs"
id: LRN-011
object_type: learning-record
date_completed: 2025-01-02
training_provider: LinkedIn Learning
instructor: unknown
source_type:
  - certificate PDF
  - supplied course notes
source_url:
duration: 29 minutes
career_domains:
  - prompt engineering
  - generative AI
  - AI literacy
  - quality assurance
skills:
  - prompt structure design
  - prompt template development
  - prompt testing and refinement
  - AI response variability management
  - AI source verification
  - tool-use instruction design
tools:
  - ChatGPT
  - GPT-4
  - DALL-E 2
  - Stable Diffusion
tags:
  - prompt-engineering
  - generative-ai
  - large-language-models
  - prompt-testing
  - ai-literacy
status: completed
---

# Prompt Engineering: How to Talk to the AIs

## Executive Summary

This LinkedIn Learning course introduces prompt engineering as the structured design and iterative refinement of natural-language inputs for generative-AI systems.

The course explains that a prompt may combine instructions, questions, input data, and examples. It demonstrates how prompt quality, component order, model behavior, and generation settings can influence an output. It also presents prompt engineering as an engineering discipline involving reusable templates, experimentation, version control, quality assurance, and regression testing.

Advanced topics include response variability, temperature, structured step-by-step prompting, requesting sources, defining tool affordances, multilingual interaction, and the growing use of generative AI in low-code and no-code workflows.

## Source Overview

- **Provider:** LinkedIn Learning
- **Learner:** Sean Rogers
- **Completion date:** January 2, 2025 at 08:16 PM UTC
- **Duration:** 29 minutes
- **Certificate skills:** Large Language Models; Artificial Intelligence; Generative AI
- **Certificate ID:** `15d259cfbd2301283019cd6c1e83cad3c4336e91bc9bc85d748988f33055befa`
- **Instructor:** Not reliably identified in the supplied materials

The certificate confirms completion, duration, and top skills. The accompanying notes provide the substantive course content summarized in this record.

The certificate is signed by Shea Hanson, Head of Learning Content Strategy. That signature is not sufficient evidence that Shea Hanson taught the course.

## Learning Objectives

- Explain how generative AI differs from systems primarily designed to classify or identify inputs.
- Describe how large language models produce text through next-token prediction.
- Define a prompt as a natural-language input that directs a generative model.
- Construct prompts using instructions, questions, input data, and examples.
- Develop reusable prompt templates for repeatable workflows.
- Recognize that generative-model responses may vary between runs.
- Explain how generation parameters can influence response variability.
- Apply structured prompting techniques to complex questions.
- Request and independently verify sources supporting generated claims.
- Test prompts through iteration, version control, quality assurance, and regression testing.
- Describe how prompts can direct a model to use defined functions or tools.

## Source-Supported Learning

### The Generative-AI Shift

The course describes generative AI as a class of systems that can create new output from natural-language input. Generated content may include:

- text;
- images;
- music;
- audio;
- video;
- code; and
- actions performed through connected systems.

This differs from earlier AI applications that were commonly presented as systems for recognizing, identifying, ranking, or classifying existing inputs.

Generative systems can use a user’s request as the starting point for producing a new response rather than selecting only from predetermined outputs.

### Large Language Models

Large language models are trained on large collections of text and generate responses by predicting likely next words or tokens from the preceding context.

Repeated prediction allows a model to produce sentences, paragraphs, conversations, summaries, and other written material. The resulting output may appear conversational even though it is generated through statistical prediction.

The course identifies transformer architecture and reinforcement learning with human feedback as technologies associated with modern conversational models.

A fluent response is not automatically a correct response. The model may produce plausible but unsupported statements, so important claims require external verification.

### Generative-AI Applications

The notes describe several categories of generative systems:

- text-to-text systems;
- text-to-image systems;
- text-to-music or audio systems;
- text-to-video systems; and
- systems that translate instructions into actions.

Examples mentioned in the course include GPT-4, ChatGPT, DALL-E 2, and Stable Diffusion. Product names, interfaces, and capabilities reflect the course material and may change over time.

### What Is a Prompt?

A prompt is the natural-language input supplied to a generative-AI model to communicate a task or request.

A prompt may be:

- a direct question;
- an instruction;
- a request containing source material;
- a task accompanied by examples;
- a description of an image;
- a request to analyze structured data; or
- a template populated with changing information.

A simple prompt might ask a factual question or request a joke. A more complex prompt may supply a dataset, background information, constraints, examples, and a required output format.

For image-generation systems, a prompt describes the desired visual result. It may include the subject, clothing, environment, visual style, lighting, composition, resolution, and intended use.

### Core Prompt Components

The course identifies four fundamental components that may appear in a prompt.

#### Instructions

Instructions tell the model what action to perform.

Examples include:

- write a specified number of paragraphs;
- summarize supplied text;
- classify an item;
- recommend alternatives; or
- transform information into a required format.

Clear instructions make the intended task easier to identify.

#### Questions

Questions specify the information the user wants the model to address.

A useful question is sufficiently specific to make the expected scope clear. Broad or ambiguous questions can produce broad or inconsistent answers.

#### Input Data

Input data gives the model information to use while completing the task.

Input may include:

- descriptive facts;
- notes;
- requirements;
- tables;
- documents;
- structured data;
- source passages; or
- user-provided preferences.

Supplying relevant data can reduce the need for the model to make assumptions.

Input data should be reviewed for confidentiality, privacy, contractual restrictions, and organizational policy before it is submitted to an AI service.

#### Examples

Examples demonstrate the expected relationship between input and output.

They can help communicate:

- style;
- format;
- tone;
- classification labels;
- preferred and rejected characteristics;
- transformation rules; or
- expected response patterns.

Examples should be accurate and representative. Inconsistent examples may produce inconsistent results.

### Combining Prompt Components

A prompt can combine several components.

#### Question and Instructions

A prompt can ask a question and then specify how the answer should be organized.

For example, a user might request advice and identify:

- the sections the answer should cover;
- the intended tone;
- the expressions to avoid; and
- the desired length.

#### Instructions and Input Data

A prompt can provide background information and instruct the model to produce a personalized draft based on it.

This approach allows the model to use supplied facts rather than generate a generic answer.

#### Question and Examples

A prompt can provide examples of preferred and rejected items before asking for a recommendation.

This gives the model evidence about the criteria it should use.

### Prompt Quality and Model Output

The course emphasizes that prompt quality can materially affect output usefulness.

A stronger prompt generally clarifies:

- the objective;
- the relevant context;
- the intended audience;
- the supplied input;
- the constraints;
- the expected format; and
- the criteria for a satisfactory answer.

Prompt quality is not the only factor. Model design, training data, system instructions, generation settings, and randomness can also affect the response.

### Prompt Engineering as a Discipline

Prompt engineering is presented as the process of designing prompts that help a generative model accomplish a defined objective.

It requires understanding both:

1. the problem or domain; and
2. the behavior and limitations of the selected model.

The same prompt may not produce identical results across different models. Prompt design may therefore need to account for the target model, available tools, context limits, and expected workflow.

The course compares prompt engineering with other engineering practices because it can include:

- exploration;
- prototyping;
- iterative refinement;
- reusable components;
- version control;
- quality assurance;
- documented test cases; and
- regression testing.

### Prompt Templates

A prompt template is a reusable prompt structure containing placeholders that can be populated with changing data.

A conceptual template might contain fields such as:

- `USER_NAME`;
- `USER_BACKGROUND`;
- `TASK`;
- `AUDIENCE`;
- `CONSTRAINTS`; and
- `OUTPUT_FORMAT`.

A program or low-code workflow can replace these placeholders with information from a form, database, document, or business process.

Templates can increase consistency and reduce repetitive prompt writing. They still require validation because changing data can expose weaknesses that were not visible in the original example.

### Testing and Iteration

Prompt development is iterative.

A practical testing cycle may include:

1. define the intended outcome;
2. create an initial prompt;
3. test it with representative input;
4. compare the result with acceptance criteria;
5. identify errors or inconsistencies;
6. revise one or more prompt components;
7. repeat the test; and
8. record the version and result.

Changing several prompt elements simultaneously makes it harder to determine which change caused an improvement or regression.

Prompt testing should include normal cases, unusual cases, incomplete input, conflicting input, and cases likely to trigger unsupported assumptions.

### Version Control and Regression Testing

Version control preserves prompt history and makes changes reviewable.

A useful version record can identify:

- the prompt version;
- the change made;
- the reason for the change;
- the test input;
- the observed output;
- whether acceptance criteria were met; and
- any new failure introduced.

Regression testing checks whether a revised prompt continues to perform acceptably on cases that previously worked.

This is particularly important when prompts support recurring business processes or programmatic workflows.

### Stochastic Responses

Generative models may produce different responses when given the same prompt multiple times. The course describes this as stochastic behavior.

Variability can affect:

- wording;
- ordering;
- examples;
- level of detail;
- conclusions; and
- factual consistency.

A single successful response is therefore not sufficient evidence that a prompt is reliable.

Repeated tests are useful when consistency matters.

### Temperature and Generation Controls

The course identifies temperature as a parameter that can influence response variability.

Lower variability may be useful for tasks such as:

- structured extraction;
- repeatable formatting;
- classification;
- policy-based responses; or
- standardized summaries.

Higher variability may be useful for:

- brainstorming;
- creative alternatives;
- exploratory writing; or
- divergent ideation.

Temperature does not guarantee accuracy. A more consistent incorrect answer remains incorrect.

### Structured Step-by-Step Prompting

The course presents a structured reasoning technique described as chain-of-thought prompting. The demonstrated format asks the model to restate a question, work through intermediate steps, and produce a final answer.

This technique is presented as a way to guide a model through a multi-step problem.

For practical validation, intermediate statements should be treated as claims to inspect rather than proof that the final answer is correct. Calculations, assumptions, cited evidence, and source data should be independently checked.

### Requesting Sources

The notes recommend asking the model to cite reliable sources as one way to reduce unsupported answers.

A source request can improve the review process by making evidence expectations explicit. It does not guarantee that the supplied citations are authentic or relevant.

The course warns that a model may fabricate:

- article titles;
- authors;
- publication details;
- quotations;
- URLs; or
- other reference information.

Every consequential citation should be verified directly against the original source.

### Hallucinations and Verification

A hallucination is a generated statement that appears credible but is inaccurate, unsupported, or invented.

Prompt improvements may reduce some errors, but they do not eliminate hallucinations.

Verification methods include:

- checking an authoritative source;
- comparing more than one reliable source;
- inspecting the original document;
- recalculating numerical results;
- confirming quoted text;
- testing generated code;
- reviewing assumptions; and
- separating source facts from model interpretation.

### Order of Instructions and Examples

The course notes state that the order of prompt components can influence model behavior.

Instructions placed clearly before examples may help the model identify the task before processing the demonstrations. Different arrangements should be tested rather than assumed to be equivalent.

Useful experiments may compare:

- instructions before examples;
- examples before instructions;
- context before the task;
- task before the context; and
- source material clearly separated from directions.

The preferred order should be based on observed results for the target model and workflow.

### Affordances and Tool Use

The course uses the term affordance for a function or capability the prompt explicitly makes available to the model.

For example, a prompt may instruct the model to use a defined calculation function when it encounters a mathematical expression.

Tool instructions should clarify:

- the tool’s name;
- its purpose;
- when it should be used;
- the required inputs;
- how results should be incorporated; and
- what the model should do when the tool fails.

A model should not be assumed to have access to a function, database, browser, or application unless that capability is actually connected and authorized.

### Multilingual and Programming-Language Interaction

The notes describe large language models as capable of working with multiple human languages and programming languages.

This can support translation, multilingual drafting, code explanation, and software-development tasks.

Users should still verify specialized terminology, translated meaning, cultural suitability, syntax, security, and execution behavior.

### Low-Code and No-Code Applications

The course describes generative AI as expanding into low-code and no-code tools.

Prompt-based interfaces can allow users to configure content generation, workflow steps, data transformations, or automated actions without implementing every component through conventional software development.

These systems still require:

- process understanding;
- data governance;
- access controls;
- exception handling;
- output validation;
- change management; and
- human accountability.

## Skills Learned or Strengthened

- Combining instructions, questions, input data, and examples
- Designing prompts around a specific objective
- Developing reusable prompt templates
- Testing prompt component order
- Recognizing model-specific behavior
- Evaluating variable responses across repeated runs
- Using generation settings to influence consistency
- Structuring prompts for multi-step tasks
- Requesting and verifying supporting sources
- Identifying hallucinated citations or claims
- Applying prompt version control
- Designing prompt regression tests
- Defining instructions for connected functions or tools
- Evaluating AI-enabled low-code and no-code workflows

## Certifications or Credentials

The supplied LinkedIn Learning certificate confirms completion of **Prompt Engineering: How to Talk to the AIs** on January 2, 2025.

The certificate lists these top skills:

- Large Language Models
- Artificial Intelligence
- Generative AI

This is a course-completion certificate. The supplied evidence does not establish a separate professional certification or license.

## Interpretation

The course frames prompt engineering as more than conversational trial and error. A prompt can become a repeatable technical artifact with requirements, versions, tests, acceptance criteria, and known limitations.

This perspective is especially relevant when prompts are embedded in automated workflows. A prompt that appears effective in one demonstration may fail when input changes, the model is updated, or a tool returns an unexpected result.

The emphasis on stochastic output also implies that evaluation should be based on repeated and representative testing rather than one preferred response.

The course’s source-verification warning reinforces that prompt design cannot replace evidence review. A request for citations may make an answer easier to inspect, but the user remains responsible for confirming that the cited material exists and supports the claim.

## Career Relevance

### Potential Future Roles

This learning may support responsibilities associated with:

- business analysis;
- AI-enabled business analysis;
- prompt engineering;
- conversational AI design;
- automation analysis;
- product analysis;
- quality assurance;
- AI operations;
- low-code solution design; and
- digital transformation.

Course completion alone does not establish qualification for these roles. Applied evidence and demonstrated outcomes would still be needed.

### Resume and Interview Evidence

Suggested resume language to validate before use:

> Completed LinkedIn Learning training in prompt engineering, covering prompt anatomy, reusable templates, response variability, structured reasoning, source verification, tool-use instructions, version control, quality assurance, and regression testing.

Potential interview topics include:

- turning a one-time prompt into a reusable template;
- creating acceptance criteria for an AI-generated output;
- testing the same prompt repeatedly to assess consistency;
- identifying and verifying a fabricated citation;
- controlling prompt versions;
- creating regression cases for a revised prompt; or
- defining when a model should invoke a connected tool.

A stronger accomplishment statement would require confirmation that these practices were applied to a real workflow.

### Portfolio or GitHub Opportunities

Possible portfolio artifacts include:

- a version-controlled prompt library;
- a prompt-template specification;
- a prompt test-case repository;
- a response-variability experiment;
- an AI citation-verification checklist;
- a prompt regression-test matrix;
- a tool-use instruction example;
- a low-code AI workflow design; or
- a case study showing prompt revisions and measured results.

Portfolio examples should use synthetic, public, licensed, or otherwise appropriate source material.

### Performance-Review Evidence

Confirmed evidence is limited to completion of the course.

Potential future evidence could include:

- improved consistency in an AI-assisted workflow;
- reduced time spent rewriting recurring prompts;
- reusable prompt templates adopted by a team;
- defects detected through prompt regression testing;
- unsupported sources caught before publication;
- clearer tool-use and exception-handling instructions; or
- documented governance for low-code AI automation.

These outcomes should not be claimed until they are demonstrated.

## Suggested Applications

- Convert a recurring prompt into a template with named placeholders.
- Define acceptance criteria before testing the prompt.
- Run the same prompt several times and record meaningful differences.
- Test normal, incomplete, conflicting, and unusual inputs.
- Change one prompt element at a time.
- Store prompt revisions in version control.
- Maintain a regression set for prompts used repeatedly.
- Require generated factual claims to identify supporting evidence.
- Verify every consequential source outside the model.
- Define explicit rules for when connected tools should and should not be used.
- Document assumptions and failure behavior in low-code AI workflows.

## Projects Where This Learning Could Be Applied

Suggested projects include:

- a prompt-testing framework for business-analysis tasks;
- a reusable requirements-summary template;
- a source-verification workflow for AI-assisted research;
- an experiment comparing response variability at different settings;
- a prompt regression suite using synthetic requirements;
- a tool-calling specification for mathematical calculations;
- a versioned prompt library for recurring documentation; or
- a low-code prototype with human review and exception handling.

No completed application project is confirmed by the supplied materials.

## Career Accomplishments Supported by This Lesson

Confirmed accomplishment:

- Completed the LinkedIn Learning course **Prompt Engineering: How to Talk to the AIs** on January 2, 2025.

Possible future evidence requiring confirmation:

- developed a reusable prompt template;
- established prompt-quality acceptance criteria;
- implemented prompt version control;
- created a regression-test set;
- reduced response inconsistency;
- detected fabricated AI citations; or
- designed a governed low-code AI workflow.

## Development Goals

Possible development opportunities:

- Create one reusable prompt template for a recurring task.
- Define measurable acceptance criteria for its output.
- Build a test set containing at least one normal, edge, and failure case.
- Compare repeated responses for consistency.
- Record prompt versions and test results.
- Create a citation-verification checklist.
- Design a simple tool-use prompt with explicit failure behavior.
- Document lessons learned from one low-code AI prototype.

These are suggestions and are not confirmed personal goals.

## Suggested Reflections

- Which prompt components have the greatest effect on my recurring tasks?
- How much response variability is acceptable for each type of work?
- What acceptance criteria should be defined before testing a prompt?
- Which test cases should remain in a regression suite?
- How will I verify citations and factual claims?
- When should a prompt be treated as a governed technical artifact?
- Which tasks require connected tools rather than model-generated estimates?
- What human review is necessary before a low-code AI workflow acts on an output?

## Questions and Knowledge Gaps

- The course instructor was not reliably identified.
- No course URL was supplied.
- The notes are summaries rather than a verbatim transcript.
- The exercise handouts referenced by the course were not supplied.
- The exact model settings used in the demonstrations were not provided.
- Product and model names reflect the course material and may no longer describe current interfaces.
- No applied project, prompt test set, or measurable outcome was provided.
- Some terminology in the notes may simplify more complex model behavior.

## Recommended Next Steps

1. Select one repeatable, non-sensitive task.
2. Define a successful output before writing the prompt.
3. Build a template using instructions, input data, examples, constraints, and an output format.
4. Create representative test cases.
5. Run repeated tests and document variability.
6. Verify factual claims and citations.
7. Save prompt revisions and results in version control.
8. Create a regression set before using the prompt in an automated workflow.

## Source Notes and Limitations

This record is based on a one-page LinkedIn Learning completion certificate and user-supplied course notes.

The certificate verifies completion, duration, date, and top skills. The notes were consolidated and paraphrased to remove repetition and produce a reusable lesson record.

The original certificate and raw notes are not proposed for repository storage.

Statements about named models, products, generation settings, and interfaces describe the supplied course material. They should not be treated as current product documentation without separate verification.
