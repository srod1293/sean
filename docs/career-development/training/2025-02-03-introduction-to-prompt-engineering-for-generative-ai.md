---
title: Introduction to Prompt Engineering for Generative AI
id: LRN-032
object_type: learning-record
date_completed: 2025-02-03
training_provider: LinkedIn Learning
instructor: unknown
source_type:
  - certificate PDF
  - supplied course notes
source_url:
duration: 1 hour 3 minutes
career_domains:
  - prompt engineering
  - generative AI
  - AI literacy
  - responsible AI
skills:
  - prompt engineering fundamentals
  - tokenization concepts
  - few-shot prompting
  - multimodal prompting
  - generative AI capability evaluation
  - responsible generative AI use
  - API key security awareness
tools:
  - ChatGPT
  - Google Gemini
  - Microsoft Copilot
  - GitHub Copilot
  - Anthropic Claude
  - DALL-E
  - Midjourney
  - Stable Diffusion
  - OpenAI API
tags:
  - prompt-engineering
  - generative-ai
  - ai-literacy
  - multimodal-ai
  - responsible-ai
status: completed
---

# Introduction to Prompt Engineering for Generative AI

## Executive Summary

This LinkedIn Learning course introduces prompt engineering as the practice of constructing effective inputs for generative-AI systems. It explains how language models process tokens and generate responses, surveys several text and image generation tools, and demonstrates techniques such as role assignment, delimiters, iterative questioning, few-shot prompting, and detailed image prompts.

The course also introduces multimodal AI, model fine-tuning, and API-based interaction. Throughout the material, it emphasizes evaluating model capabilities, critically reviewing generated output, protecting API keys and sensitive information, checking tool terms and privacy policies, and considering the ethical implications of AI-generated content.

## Source Overview

- **Provider:** LinkedIn Learning
- **Learner:** Sean Rogers
- **Completion date:** February 3, 2025 at 02:33 PM UTC
- **Duration:** 1 hour 3 minutes
- **Certificate skills:** AI Prompting; Prompt Engineering; Artificial Intelligence (AI)
- **Certificate ID:** `bb42408cb948e8334b07447c8aba098973f64479322abd57369921a80fba3f3a`
- **Instructor:** Not reliably identified in the supplied materials

The certificate confirms completion, duration, and top skills. The accompanying course notes supply the substantive lesson content summarized below.

The certificate is signed by Shea Hanson, Head of Learning Content Strategy. This signature is not sufficient evidence that Shea Hanson instructed the course.

## Learning Objectives

- Explain the purpose of prompt engineering in generative-AI interactions.
- Describe how language models use tokens and token prediction.
- Construct prompts with clear roles, instructions, context, constraints, and output expectations.
- Use examples to guide a model through few-shot prompting.
- Compare general capabilities of several text, image, code, and multimodal AI tools.
- Assess when a language model may or may not be appropriate for a problem.
- Recognize ethical, privacy, intellectual-property, and security considerations.
- Explain the basic purposes of model fine-tuning and API access.
- Protect API credentials by keeping them out of source code and prompts.

## Source-Supported Learning

### Generative AI and Prompt Engineering

Generative AI refers to systems capable of producing new content, including text, images, audio, video, and code. Prompt engineering is the process of designing the input supplied to such a system so that the resulting output is more relevant, accurate, structured, and useful.

An effective prompt does more than name a topic. It can define the role the model should adopt, describe the task, provide relevant context, establish constraints, identify the intended audience, and specify the desired output format.

Prompt quality does not guarantee factual accuracy. Generated responses still require review, validation, and refinement.

### Tokens and Tokenization

Language models process text as tokens rather than simply treating every written word as one unit. A token may represent:

- a complete word;
- part of a word;
- punctuation;
- a contraction component; or
- another recurring text unit recognized by the model’s tokenizer.

Tokenization is the process of dividing input into those units. Different models may tokenize the same text differently.

The course notes use examples such as splitting “everyday” into “every” and “day,” or “joyful” into “joy” and “ful.” Understanding tokens helps explain context limits, prompt length, response length, and usage costs in systems that charge or impose limits by token count.

### How Large Language Models Generate Text

Large language models generate text by predicting likely next tokens based on the preceding context. The model assigns probabilities to possible continuations and repeatedly selects tokens to construct a response.

Training on large text collections enables a model to identify linguistic patterns and produce coherent text. This predictive mechanism does not mean the model possesses guaranteed factual knowledge or human understanding. Its output should be evaluated against reliable evidence, particularly for consequential tasks.

### Core Prompt-Engineering Techniques

#### Assign a Role or Persona

A prompt can begin by assigning the model a relevant role, such as a technical writer, graphic designer, business analyst, or marketing specialist. The role supplies a perspective and can influence terminology, emphasis, and output structure.

A role is most useful when paired with a concrete task and sufficient context. A persona alone does not ensure a high-quality response.

#### Give Clear Context and Instructions

A strong prompt explains:

- what the user is trying to accomplish;
- why the task matters;
- what information the model should use;
- what constraints apply;
- what the response should contain; and
- how the result should be formatted.

Specific instructions reduce ambiguity and make the response easier to assess.

#### Use Delimiters

Delimiters can separate source text, code, examples, requirements, and instructions within a complex prompt. Markdown code fences, triple quotation marks, headings, or labeled sections can help the model distinguish content from directions.

Delimiters are particularly useful when asking a model to summarize, transform, analyze, or review a block of supplied material.

#### Ask the Model to Gather Requirements

Instead of providing an incomplete request and accepting the first response, a user can instruct the model to ask questions before producing the final output.

The notes demonstrate asking an AI system to request information one question at a time until it has enough detail to design a logo. This technique can improve requirement discovery and reduce unsupported assumptions.

The user still needs to confirm that the model’s questions cover the important business, technical, ethical, and operational constraints.

#### Use Few-Shot Prompting

Few-shot prompting teaches a task by supplying several examples of the desired input-output pattern. The model then applies the demonstrated pattern to a new input.

The course illustrates this technique through hashtag generation: example paragraphs are paired with example hashtags, allowing the model to infer the expected transformation.

Few-shot prompts can improve consistency when:

- a required format is difficult to explain abstractly;
- a particular tone or classification scheme is needed;
- edge cases need to be demonstrated; or
- output must follow an established pattern.

Examples should be accurate, representative, and free of sensitive information because poor examples can reinforce poor results.

### Conversational and Voice-Based Prompting

The course demonstrates voice interaction as an alternative to typed prompts. Conversational input can be useful when speaking is faster or more natural than typing.

Voice interaction does not remove the need for prompt structure. The user should still clarify the task, answer follow-up questions carefully, and review the resulting output.

Interface details and availability described by the course reflect the product versions demonstrated at the time of recording and may change.

### Comparing Generative-AI Tools

The course surveys several AI platforms rather than treating one tool as suitable for every task.

#### ChatGPT

The material describes ChatGPT as supporting conversational interaction and multiple input types. It demonstrates role assignment, delimiters, voice interaction, image prompting, and iterative refinement.

The course also introduces reinforcement learning with human feedback as a method used to improve instruction-following behavior.

#### Google Gemini

The notes emphasize Gemini’s ability to work with multiple input types and extended context. The demonstrated prompting pattern asks the model to gather requirements one question at a time before creating an output.

#### Microsoft Copilot and GitHub Copilot

Microsoft Copilot is presented in the context of Microsoft productivity applications, including generating an initial presentation structure. GitHub Copilot is introduced as a coding assistant that can provide code suggestions within a development environment.

AI-generated presentations and code remain drafts requiring human review for accuracy, security, accessibility, maintainability, and suitability.

#### Anthropic Claude

Claude is used to demonstrate few-shot prompting and code generation. The examples show how a model can infer an output pattern from demonstrations and produce an initial software artifact from a natural-language request.

A functioning demonstration does not establish that generated code is secure, production-ready, or free from defects.

### Multimodal AI

Multimodal AI can process or combine more than one type of input, such as text, images, audio, or video.

Course examples include:

- providing an image of ingredients and requesting a recipe;
- supplying a visual application wireframe and requesting code; and
- combining conversational requirements with image generation.

These workflows can accelerate interpretation and prototyping, but users should verify that the model correctly recognized the supplied media and did not invent missing details.

### AI-Generated Images and Videos

The course introduces DALL-E, Midjourney, and Stable Diffusion as examples of systems that generate images from text descriptions. It also discusses emerging text-to-video capabilities.

Useful image prompts can include:

- subject and setting;
- intended use;
- visual style;
- composition;
- aspect ratio;
- color direction;
- elements to include; and
- elements to avoid.

The notes demonstrate requesting a conference-booth concept for a sustainable AI-chip company and specifying a minimal design. They also describe image-generation parameters for aspect ratio and exclusions in the interface shown during the course.

Generated image output should be reviewed for visual errors, inappropriate content, unwanted text, resemblance to protected brands, and suitability for the intended audience.

### Ethical, Legal, and Privacy Considerations

The course identifies several concerns associated with generated media:

- whether artists and creators receive appropriate attribution or compensation;
- whether generated work resembles protected designs or logos;
- how synthetic images or video could be used to mislead;
- whether users understand the tool’s privacy terms;
- whether submitted content may be retained or used by a service; and
- whether generated material is appropriate for publication.

The material recommends reviewing terms of use and privacy notices and applying critical judgment before using generated content.

The notes raise these issues as considerations rather than providing legal conclusions. Formal legal, copyright, or organizational-policy questions require appropriate authoritative guidance.

### Creating a Custom GPT

The course demonstrates configuring a specialized GPT for a recurring task, such as generating meetup invitations.

The described process includes:

1. defining the assistant’s purpose;
2. specifying the information it should collect;
3. establishing its interaction style;
4. testing its behavior;
5. refining its instructions; and
6. sharing it when collaboration is appropriate.

A custom assistant can reduce repetition and standardize a workflow. Its instructions, knowledge sources, access permissions, and outputs still require governance and testing.

### Model Fine-Tuning

Fine-tuning is described as continuing the training of an existing model with task-specific examples. The goal is to improve performance for a particular type of work.

Potential benefits described by the course include:

- stronger task-specific behavior;
- shorter prompts;
- more consistent outputs;
- possible use of a smaller model; and
- lower recurring resource use in suitable scenarios.

Fine-tuning can require substantial preparation and computing resources. High-quality training examples, evaluation data, privacy controls, and ongoing monitoring are important to the result.

Fine-tuning is different from ordinary prompting. Prompting supplies instructions at interaction time, while fine-tuning changes model behavior through additional training.

### Interacting with a Language Model Through an API

The course introduces the basic workflow for programmatic language-model interaction:

1. create a developer account;
2. obtain an API key;
3. install the relevant software library;
4. configure system and user messages;
5. send a request from an application;
6. receive and process the response; and
7. refine the implementation based on results.

The demonstrated message structure distinguishes a system instruction from user-provided content. This separation helps establish the assistant’s intended behavior and the immediate task.

The course uses Python as an example implementation language and demonstrates modifying sample code before running it in a code editor.

### API-Key Security

An API key should be treated as a credential. The notes specifically warn against hardcoding it directly into a script.

Safer handling includes:

- loading the key from an environment variable or approved secrets manager;
- excluding secret files from version control;
- avoiding credentials in screenshots, prompts, documentation, and logs;
- limiting key permissions where supported;
- rotating a key if exposure is suspected; and
- following organizational security requirements.

No actual API key was included in the supplied materials.

## Skills Learned or Strengthened

- Defining roles, tasks, context, constraints, and output formats in prompts
- Structuring complex prompts with delimiters
- Iteratively refining AI-generated output
- Asking a model to gather missing requirements
- Teaching output patterns through few-shot examples
- Understanding tokens and next-token prediction
- Comparing AI tools according to task and input type
- Creating more detailed text-to-image prompts
- Recognizing multimodal AI use cases
- Distinguishing prompting from model fine-tuning
- Understanding the basic structure of an AI API interaction
- Protecting API keys and sensitive information
- Evaluating generated output for accuracy, ethics, privacy, and suitability

## Certifications or Credentials

The supplied LinkedIn Learning certificate confirms completion of **Introduction to Prompt Engineering for Generative AI** on February 3, 2025.

The certificate identifies the following top skills:

- AI Prompting
- Prompt Engineering
- Artificial Intelligence (AI)

This is a course-completion certificate. The supplied evidence does not represent a separate professional certification or licensure.

## Interpretation

The course presents prompt engineering as a combination of communication design, requirements definition, experimentation, and quality control. Effective prompting is not limited to finding clever wording. It requires a clear understanding of the intended outcome, the context the model needs, the constraints it must observe, and the criteria by which the response will be judged.

A second theme is tool selection. Different platforms may support different modalities, context lengths, integrations, interfaces, or workflow patterns. The user should select a tool based on the problem, approved data-handling practices, and required output rather than assuming every model is interchangeable.

A third theme is human accountability. Generative AI can accelerate ideation, drafting, analysis, image creation, and coding, but the user remains responsible for validating factual claims, reviewing generated code, protecting data, and deciding whether the output is appropriate to use.

## Career Relevance

### Potential Future Roles

This learning may support responsibilities associated with:

- business analyst;
- AI-enabled business analyst;
- product analyst;
- process analyst;
- digital-transformation analyst;
- technical writer;
- automation analyst;
- AI product or operations specialist; and
- prompt or conversational-experience designer.

Completing an introductory course does not independently establish qualification for these roles. Applied work and measurable evidence would still be required.

### Resume and Interview Evidence

Suggested resume language to validate before use:

> Completed LinkedIn Learning training in prompt engineering for generative AI, covering prompt structure, few-shot learning, multimodal workflows, language-model fundamentals, responsible AI use, and API-key security.

A stronger future accomplishment statement would require evidence of applying these techniques to a real workflow and measuring the result.

Potential interview examples could discuss:

- improving a weak prompt by adding context, constraints, and an output format;
- using examples to make an AI classification or transformation more consistent;
- asking a model to gather requirements before generating a deliverable;
- comparing tools for a particular text, image, code, or multimodal task;
- recognizing an unsupported or unsafe generated response; or
- securing an API key through an environment variable rather than source code.

### Portfolio or GitHub Opportunities

Possible portfolio artifacts include:

- a reusable prompt-design checklist;
- before-and-after examples showing prompt refinement;
- a few-shot classification demonstration using synthetic data;
- a multimodal prototype based on non-sensitive sample content;
- an AI-output evaluation rubric;
- a responsible-AI review checklist;
- a sample API application that loads credentials securely;
- a comparison of prompting and fine-tuning use cases; or
- a sanitized case study documenting human review of AI-generated work.

Suggested artifacts should use original, public-domain, licensed, or synthetic material and should not expose operational credentials or confidential information.

### Performance-Review Evidence

Confirmed evidence from the supplied materials is limited to course completion.

Potential future evidence could include:

- reduced drafting time;
- improved consistency of repeatable outputs;
- clearer requirements gathered before AI generation;
- creation of reusable prompt templates;
- better detection of unsupported AI responses;
- secure implementation of an API-based workflow; or
- responsible adoption of multimodal tools.

These outcomes should not be claimed until they are observed and documented.

## Suggested Applications

- Use a standard prompt template containing role, objective, context, source material, constraints, audience, and output format.
- Ask the model to identify missing information before producing a final deliverable.
- Use delimiters when submitting long notes, requirements, or code.
- Build a small set of few-shot examples for a repeatable classification or transformation task.
- Compare the same low-risk task across two approved tools and document differences.
- Create a checklist for reviewing generated text, images, and code.
- Use synthetic or generalized information when experimenting with public AI services.
- Store API keys outside source code and confirm that secret files are excluded from version control.

## Projects Where This Learning Could Be Applied

Suggested projects include:

- a structured prompt library for business-analysis activities;
- an AI-assisted requirements-question generator;
- a meeting-notes summarization workflow using sanitized sample data;
- a prompt-quality evaluation worksheet;
- a prototype that converts a simple wireframe into starter code;
- an image-prompt template for professional visual concepts;
- a secure Python demonstration using an AI API; or
- a custom GPT designed for a narrow, reviewable workflow.

No completed application project is confirmed by the supplied course materials.

## Career Accomplishments Supported by This Lesson

Confirmed accomplishment:

- Completed the LinkedIn Learning course **Introduction to Prompt Engineering for Generative AI** on February 3, 2025.

Possible future evidence, requiring confirmation:

- applied prompt-engineering methods to a professional workflow;
- designed a reusable AI assistant or prompt library;
- implemented a secure API integration;
- improved the quality or speed of a recurring task; or
- established responsible-AI review practices.

## Development Goals

Possible development opportunities:

- Create and test a reusable prompt template.
- Practice few-shot prompting with a measurable evaluation set.
- Develop a rubric for factual accuracy, completeness, safety, and format compliance.
- Build a small API demonstration using environment-based secret handling.
- Compare prompt-only and fine-tuned approaches conceptually for one use case.
- Document an applied example using synthetic or non-sensitive data.
- Review current organizational policies before using AI with workplace information.

These are suggested opportunities and are not confirmed personal goals.

## Suggested Reflections

- Which elements of a prompt most strongly affect output quality for my work?
- When should I ask the model to gather requirements before answering?
- Which tasks benefit from examples more than written instructions?
- What evidence would show that an AI-assisted workflow is genuinely better?
- Which information should never be placed into a public AI tool?
- How will I verify generated text, images, or code before using it?
- When would fine-tuning provide enough value to justify its added complexity?
- Which course examples may need to be updated because the tools have changed?

## Questions and Knowledge Gaps

- The course instructor was not reliably identified in the supplied certificate or notes.
- No course URL was supplied.
- The notes contain repeated summaries that were consolidated in this record.
- The certificate verifies completion and top skills but does not independently verify every detail in the notes.
- Product interfaces, subscription requirements, access methods, and model capabilities may have changed since the course was completed.
- No applied workplace outcome or measurable performance improvement has yet been confirmed.
- No practical API exercise or code artifact was supplied for review.

## Recommended Next Steps

1. Select one low-risk, repeatable task that does not involve confidential information.
2. Write an initial prompt and define objective evaluation criteria.
3. Add role, context, constraints, delimiters, and a required output format.
4. Test whether follow-up questions or few-shot examples improve the result.
5. Record errors, unsupported assumptions, and revisions.
6. Save a sanitized before-and-after example as possible applied-learning evidence.
7. For API practice, use an environment variable and verify that no credential appears in source control or logs.

## Source Notes and Limitations

This record is based on a one-page LinkedIn Learning completion certificate and user-supplied course notes.

The original certificate and raw notes are not proposed for repository storage. The notes were deduplicated and paraphrased to produce a reusable lesson record rather than a reproduction of the training material.

Statements about specific tools, interfaces, subscriptions, models, and access methods describe the supplied course material. They should not be treated as current product documentation without separate verification.
