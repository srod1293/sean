---
title: Multimodal Prompting with Google's Project Gemini
id: LRN-034
object_type: learning-record
date_completed: 2025-02-03
training_provider: LinkedIn Learning
instructor: unknown
source_type:
  - certificate PDF
  - supplied course notes
source_url:
duration: 15 minutes
career_domains:
  - prompt engineering
  - multimodal AI
  - AI application development
  - cloud AI
skills:
  - Gemini model capability comparison
  - multimodal application prototyping
  - structured multimodal prompting
  - Google AI Studio prototyping
  - AI-generated sample code adaptation
  - local-versus-cloud model selection
tools:
  - Google Gemini
  - Gemini Nano
  - Gemini Pro
  - Gemini Ultra
  - Gemini Pro Vision
  - Google Bard
  - Google AI Studio
  - Vertex AI
  - Google Cloud
  - Python
tags:
  - multimodal-ai
  - google-gemini
  - prompt-engineering
  - google-ai-studio
  - vertex-ai
  - ai-application-development
status: completed
---

# Multimodal Prompting with Google's Project Gemini

## Executive Summary

This LinkedIn Learning course introduces multimodal prompting through Google’s Project Gemini as it was presented during the course period.

Multimodal systems can work with several forms of information, including text, images, audio, video, code, and structured data. The course explains how combining these inputs can provide an AI model with more context than a text-only request and enable workflows such as interpreting a graph, analyzing an image, generating code, or combining information from several sources.

The course surveys the Gemini Nano, Pro, and Ultra model variants and explains their intended differences in size, capability, execution environment, and application complexity. It also demonstrates early access through Google Bard, Gemini Pro Vision, Google AI Studio, and Vertex AI.

Application-development examples include combining images with text, using structured prompts and examples, generating starter Python code, and modifying generated code for a specific workflow.

The product names, availability, release expectations, integrations, and pricing described in the lesson represent the platform state shown in the course. They may not match current Google AI products.

## Source Overview

- **Provider:** LinkedIn Learning
- **Learner:** Sean Rogers
- **Completion date:** February 3, 2025 at 01:36 PM UTC
- **Duration:** 15 minutes
- **Certificate skills:** AI Prompting; Multimodal Prompting; Artificial Intelligence
- **Certificate ID:** `87f28be41b01383bce1f6ad092448899eb30f7edee79a7031247ffde04d80240`
- **Instructor:** Not reliably identified in the supplied materials

The certificate confirms the learner, course title, completion date, duration, certificate ID, and top skills. The supplied notes provide the substantive course content summarized in this record.

The certificate is signed by Shea Hanson, Head of Learning Content Strategy. That signature is not sufficient evidence that Shea Hanson taught the course.

## Learning Objectives

- Explain how multimodal prompting differs from single-modality interaction.
- Identify the types of inputs that a multimodal model may process.
- Describe how combining modalities can improve contextual understanding.
- Compare the Gemini Nano, Pro, and Ultra models as presented by the course.
- Recognize possible reasons for selecting a local or cloud-hosted model.
- Explain how Gemini was initially made accessible through Google Bard.
- Identify integrations demonstrated through Maps, YouTube, and Google Workspace.
- Use text and image inputs together in a Gemini Pro Vision workflow.
- Describe the roles of Google AI Studio and Vertex AI.
- Develop a structured multimodal prompt using examples and source material.
- Generate starter application code from an AI Studio prototype.
- Review and adapt AI-generated code for a specific application need.
- Identify limitations and uncertainties associated with an evolving AI platform.

## Source-Supported Learning

### Why Multimodal AI Matters

Traditional AI systems are often designed around one primary type of input. A text model processes text, an image model processes images, and an audio model processes sound.

A multimodal system can work across more than one of these information types. Depending on the model and interface, possible inputs may include:

- text;
- images;
- audio;
- video;
- code;
- diagrams;
- graphs; and
- structured data.

Combining inputs gives the model additional context. A photograph can supplement a written question, a graph can accompany a request for analysis, or an audio recording can provide information not present in a transcript alone.

The availability of each input type depends on the specific model, interface, and product version.

### Context Across Modalities

The course presents multimodal processing as a way to cross-reference information from different sources.

For example, a model might:

- inspect a graph and explain the apparent trend;
- use information from an image when answering a written question;
- interpret a photograph and place it into a broader activity timeline;
- analyze information from several media formats;
- generate code based on a visual representation; or
- produce a revised chart after processing the underlying data.

This approach resembles how a person may combine a map, photograph, written instructions, and prior knowledge when making a decision.

The model’s interpretation is not guaranteed to be accurate. Important observations, extracted values, emotional interpretations, and generated conclusions require validation.

### Visual and Audio Interpretation

The notes describe multimodal models as potentially capable of identifying information such as:

- visible objects;
- patterns in charts;
- apparent emotional signals;
- spoken content;
- environmental context; and
- relationships among several inputs.

Emotional interpretation is particularly uncertain. A facial expression, vocal characteristic, or image does not establish a person’s internal state with certainty.

Prompts should separate:

1. directly observable information;
2. model interpretation;
3. uncertainty; and
4. conclusions requiring external evidence.

### Example: Graph-to-Code Workflow

One example described by the course involves an AI system viewing a graph, interpreting the represented information, producing code to update the data, and generating a revised graph.

This illustrates a multimodal workflow that combines:

- visual interpretation;
- data understanding;
- code generation;
- data transformation; and
- visualization.

Every stage can introduce an error. The user should verify the source graph, extracted values, generated code, calculations, and resulting visualization.

### Example: Contextual Hike Assistance

The course uses a hiking scenario to illustrate contextual reasoning.

A user might provide a plant photograph while on a hike. The AI could attempt to identify the plant and help organize information from the trip into a shareable timeline.

A more complex workflow could combine:

- photographs;
- location information;
- a map;
- written notes;
- weather information; and
- trip-planning questions.

Plant identification and outdoor guidance should not be relied upon for safety-critical decisions without an authoritative source.

## The Gemini Model Family as Presented in the Course

### Gemini Nano

The course describes Gemini Nano as the smallest model in the family.

Its intended characteristics included:

- support for relatively simple tasks;
- local execution on compatible devices;
- summarization;
- reading comprehension; and
- reduced dependence on a remote cloud service.

Local execution can be relevant when latency, connectivity, or data handling is important.

Local processing does not automatically make an application secure. Device security, application permissions, storage, logging, and data retention still require consideration.

### Gemini Pro

Gemini Pro is presented as more capable than Nano and appropriate for broader conversational and application tasks.

The notes describe:

- a version used by Google Bard;
- text-oriented and multimodal variants;
- access through Google AI Studio; and
- access through Vertex AI on Google Cloud.

The course uses Gemini Pro Vision to demonstrate prompts containing both text and images.

### Gemini Ultra

The course describes Gemini Ultra as the anticipated most advanced member of the family.

At the time represented by the notes, Ultra and a related advanced Bard experience were discussed as future releases. Those statements should be preserved as historical course content rather than interpreted as current availability.

### Selecting a Model

The model variants illustrate several factors that may influence model selection:

- task complexity;
- required modalities;
- local versus cloud execution;
- latency;
- privacy requirements;
- expected response quality;
- application scale;
- development environment;
- operating cost; and
- available infrastructure.

The largest model is not automatically the best model for every task. A smaller model may be more appropriate when the workflow is narrow, latency-sensitive, resource-constrained, or designed for local execution.

## Early Access Through Google Bard

### Gemini Integration with Bard

The course describes Google Bard as an early interface for experiencing Gemini.

The version demonstrated used a fine-tuned, text-oriented form of Gemini Pro. Full multimodal support was described as a future capability rather than something available through every Bard interaction shown in the course.

This distinction is important because the capabilities of a model family may differ from the capabilities exposed by a particular product interface.

### Google-Service Connections

The Bard demonstration included connections to Google services such as:

- Google Maps;
- YouTube;
- Google Drive;
- Gmail; and
- other Google Workspace applications.

These connections could support workflows such as:

- obtaining directions;
- finding related videos;
- retrieving permitted workspace information;
- planning a trip; and
- combining several sources into one response.

An integration should not be assumed to provide unrestricted access. Actual access depends on permissions, account configuration, product availability, and user authorization.

### Hiking-Trip Example

The course demonstrates using Bard to assist with a hiking trip.

The workflow includes retrieving information such as:

- directions;
- weather-related information;
- route tips; and
- relevant YouTube videos.

This example illustrates orchestration across services rather than native multimodal processing alone. A system may combine a language model with external tools, search services, maps, or user-authorized accounts.

Information obtained through connected services should be checked against authoritative and current sources before it affects travel or safety decisions.

## Developer Access

### Google AI Developer Resources

The course directs developers to Google’s AI developer resources and presents two primary development environments:

- Google AI Studio; and
- Vertex AI on Google Cloud.

A Google account was required for the demonstrated access.

Statements in the notes about free tiers, charges, availability, and supported models describe the course period and require current verification before use.

### Google AI Studio

Google AI Studio, described in the course as previously associated with the MakerSuite name, provides an environment for experimenting with models and prompts.

The demonstrated capabilities include:

- starting from sample workflows;
- entering prompts;
- adding text and image inputs;
- creating structured prompts;
- creating chat prompts;
- testing model responses;
- adjusting configuration;
- generating starter code; and
- selecting a programming language.

AI Studio supports rapid prototyping before a workflow is integrated into a larger application.

### Vertex AI

Vertex AI is presented as the more comprehensive Google Cloud environment.

It may be relevant when a team already uses Google Cloud or requires capabilities associated with:

- managed cloud infrastructure;
- application deployment;
- enterprise access controls;
- model integration;
- monitoring;
- scaling; or
- broader data and AI services.

The course does not provide enough evidence to establish production deployment expertise from this lesson alone.

## Gemini Pro Vision Demonstration

### Combining Text and Images

The course demonstrates a prompt that contains both written instructions and uploaded images.

A basic multimodal interaction may involve:

1. entering the written task;
2. attaching one or more images;
3. explaining the relationship between the images and the request;
4. identifying the desired output;
5. submitting the prompt;
6. reviewing the model’s interpretation; and
7. refining the prompt when necessary.

Simply attaching an image may not provide enough direction. The user should explain what the model should inspect and how the visual information should influence the answer.

### Prompt Design for Image Inputs

A useful multimodal prompt may specify:

- which image is relevant;
- what visual elements should be examined;
- whether visible text should be extracted;
- whether the model should describe or classify the image;
- what outside information may be used;
- the required output structure;
- how uncertainty should be expressed; and
- what conclusions should not be inferred.

The image itself may also introduce privacy, copyright, or confidentiality concerns.

### Potential and Limitations

The notes describe Gemini Pro Vision as an early but promising capability.

Possible limitations include:

- incorrect object identification;
- missed image details;
- inaccurate text extraction;
- unsupported inference;
- inconsistent response structure;
- difficulty processing low-quality images; and
- differences between model and interface versions.

A successful demonstration does not establish reliable performance for every image or application.

## Building Applications with Gemini

### AI Studio Starting Options

The course describes several ways to begin application development in AI Studio.

These include:

- sample workflows;
- free-form prompts;
- structured prompts;
- chat prompts; and
- generated code.

The choice depends on whether the application is intended to process a single request, follow a repeatable input-output pattern, or maintain a conversation.

### Structured Prompts

A structured prompt provides a repeatable relationship among:

- instructions;
- input fields;
- examples;
- source material; and
- expected output.

The course demonstrates adding examples to help the model understand the required result.

Structured prompts may improve consistency when an application repeatedly performs the same type of transformation.

Examples should cover representative cases rather than only one ideal input.

### Moth-Image Example

The notes describe an example using an image of a moth together with written information from Wikipedia.

The combined inputs are used to guide a structured output.

This demonstrates how an application can use:

- an uploaded image;
- supplied reference text;
- task instructions;
- examples; and
- a defined output pattern.

The model should be instructed whether the reference text is authoritative, whether outside knowledge is permitted, and how conflicting information should be handled.

### Generating Starter Code

AI Studio can generate sample application code in languages such as Python.

The generated material may include:

- package-installation instructions;
- imports;
- client configuration;
- prompt content;
- model settings;
- safety settings;
- request handling; and
- response processing.

Generated code is a starting point. It is not automatically secure, correct, maintainable, or suitable for production.

### Adapting Generated Code

The notes describe using Bard to modify the generated code for a more specific requirement, such as passing a file name into the Python application.

This illustrates an iterative AI-assisted development process:

1. prototype the prompt;
2. generate starter code;
3. identify a missing requirement;
4. request a code modification;
5. inspect the revised implementation;
6. test the application; and
7. document the final behavior.

The developer remains responsible for validating:

- file handling;
- path validation;
- error handling;
- input limits;
- dependency versions;
- authentication;
- secret management;
- user permissions;
- model configuration; and
- output handling.

### Safety Settings

The course notes mention generated configuration and safety settings.

Safety controls should be treated as one part of a broader application design. They do not replace:

- input validation;
- access control;
- logging policies;
- human review;
- data governance;
- testing;
- monitoring; or
- incident handling.

## Practical Business Applications

The course suggests that multimodal Gemini capabilities could support business workflows involving several information formats.

Potential examples include:

- analyzing documents and images together;
- interpreting product or equipment photographs;
- generating descriptions from visual references;
- reviewing charts and supporting data;
- creating structured reports;
- assisting with field observations;
- generating starter application code;
- combining Google-service information;
- prototyping customer-support workflows; and
- developing internal knowledge tools.

A technically possible workflow is not automatically appropriate for organizational data. Data classification, privacy rules, contractual restrictions, and approved-platform policies must be considered.

## Skills Learned or Strengthened

- Explaining the purpose of multimodal prompting
- Identifying text, image, audio, video, and code modalities
- Comparing Gemini Nano, Pro, and Ultra as presented by the course
- Evaluating local and cloud model characteristics
- Distinguishing model capabilities from interface capabilities
- Prototyping text-and-image prompts
- Using examples in structured prompts
- Exploring Google AI Studio
- Recognizing potential Vertex AI use cases
- Generating starter Python code from a prompt prototype
- Reviewing and modifying AI-generated application code
- Identifying multimodal validation requirements
- Recognizing that product roadmaps and access details can become outdated

## Certifications or Credentials

The supplied LinkedIn Learning certificate confirms completion of **Multimodal Prompting with Google’s Project Gemini** on February 3, 2025.

The certificate identifies the following top skills:

- AI Prompting
- Multimodal Prompting
- Artificial Intelligence

This is a course-completion certificate. The supplied evidence does not establish a separate Google certification, cloud credential, professional certification, or software-development qualification.

## Interpretation

The course presents multimodal AI as a shift from isolated model interactions toward systems capable of combining several forms of evidence.

The most important capability is not simply accepting an image alongside text. The larger change is the ability to coordinate visual, written, audio, code, data, and tool-based information within one application workflow.

A second theme is model selection. The Nano, Pro, and Ultra descriptions illustrate how developers may choose among models based on task complexity, execution environment, latency, privacy, cost, and required capabilities.

A third theme is the transition from experimentation to application development. AI Studio supports prompt prototyping and starter-code generation, while a cloud platform such as Vertex AI may support broader operational requirements.

The course also demonstrates that AI-generated code creates a review obligation. Code produced from a successful prompt can still mishandle files, expose secrets, omit validation, or fail under realistic inputs.

## Career Relevance

### Potential Future Roles

This learning may support responsibilities associated with:

- AI-enabled business analysis;
- prompt engineering;
- multimodal application design;
- AI product analysis;
- cloud solution analysis;
- automation analysis;
- digital transformation;
- technical product management;
- AI operations;
- low-code or no-code development; and
- junior AI application prototyping.

Course completion alone does not establish qualification for these roles. Applied experience and measurable evidence would still be required.

### Resume and Interview Evidence

Suggested resume language to validate before use:

> Completed LinkedIn Learning training in Google Gemini multimodal prompting, covering Gemini model selection, text-and-image workflows, structured prompts, Google AI Studio, Vertex AI concepts, and AI-generated Python application prototypes.

Potential interview examples could discuss:

- choosing between local and cloud model execution;
- defining how an image should affect a text response;
- creating a structured prompt with examples;
- distinguishing a model’s capabilities from those exposed by a chatbot;
- generating starter code from an AI Studio prototype;
- reviewing an AI-generated file-handling change; or
- identifying outdated assumptions in an AI product demonstration.

A stronger accomplishment statement would require evidence of applying these practices to a real project.

### Portfolio or GitHub Opportunities

Possible portfolio artifacts include:

- a platform-neutral multimodal prompt template;
- a comparison of local and cloud model-selection criteria;
- a structured image-classification prompt using public-domain images;
- a sanitized Google AI Studio prototype;
- a reviewed Python example based on generated starter code;
- a multimodal workflow architecture diagram;
- an AI-generated-code review checklist;
- a Gemini and ChatGPT multimodal workflow comparison; or
- a test matrix for image-and-text prompts.

No portfolio project is confirmed by the supplied course materials.

### Performance-Review Evidence

Confirmed evidence is limited to completion of the course.

Potential future evidence could include:

- development of a multimodal proof of concept;
- improved evaluation of AI platforms;
- creation of reusable structured prompts;
- faster development of an initial application prototype;
- detection of defects in AI-generated code;
- documentation of model-selection criteria; or
- clearer validation requirements for multimodal workflows.

These outcomes should not be claimed until they are demonstrated and documented.

## Suggested Applications

- Compare the same non-sensitive text-and-image task across two approved AI platforms.
- Create a model-selection worksheet covering local execution, cloud execution, latency, privacy, and cost.
- Build a structured prompt using a public-domain image and verified reference text.
- Ask the model to separate visible observations from inferred conclusions.
- Generate starter Python code and review every file, credential, and error-handling operation.
- Create test cases for missing images, unreadable images, conflicting text, and unsupported file types.
- Document which course product details are historical and which are confirmed by current documentation.
- Create a platform-neutral multimodal workflow rather than relying on one model name.

## Projects Where This Learning Could Be Applied

Suggested projects include:

- a multimodal requirements-analysis prototype;
- an image-supported equipment-inspection workflow using synthetic data;
- a chart-and-text analysis demonstration;
- a public-plant-image classification experiment with clear safety limitations;
- a structured prompt library for visual business-analysis tasks;
- a local-versus-cloud model-selection guide;
- a reviewed Gemini starter-code example;
- a Google AI Studio prototype using non-sensitive inputs; or
- a cross-platform multimodal capability comparison.

No completed application project is confirmed by the supplied materials.

## Career Accomplishments Supported by This Lesson

Confirmed accomplishment:

- Completed the LinkedIn Learning course **Multimodal Prompting with Google’s Project Gemini** on February 3, 2025.

Possible future evidence requiring confirmation:

- developed a Gemini-based multimodal prototype;
- compared Gemini model options for a business use case;
- created a structured text-and-image prompt;
- reviewed and corrected AI-generated Python code;
- evaluated local and cloud AI execution; or
- documented multimodal application requirements.

## Development Goals

Possible development opportunities:

- Create a small structured multimodal prompt using approved public material.
- Define acceptance criteria for image interpretation.
- Compare local and cloud model-selection factors.
- Review generated Python code for file and secret handling.
- Build a test set for text-and-image prompts.
- Document assumptions that depend on a product roadmap.
- Compare a Google AI workflow with an equivalent workflow on another platform.
- Verify current Google documentation before implementing course-specific steps.

These are suggested opportunities and are not confirmed personal goals.

## Suggested Reflections

- Which business tasks genuinely require more than one input modality?
- When would local model execution be preferable to a cloud service?
- How should an application distinguish visible evidence from model inference?
- What acceptance criteria should apply to an image-and-text workflow?
- Which parts of generated starter code require the most careful review?
- How can a prototype be made less dependent on a specific model name?
- Which course statements describe historical product plans rather than current capabilities?
- What evidence would demonstrate practical multimodal application skill?

## Questions and Knowledge Gaps

- The course instructor was not reliably identified.
- No course URL was supplied.
- The notes are summaries rather than a verbatim transcript.
- The exact images, prompts, source text, and output used in the demonstrations were not supplied.
- The generated Python sample was not supplied for review.
- The exact model settings and safety configuration were not provided.
- Statements about Bard, Gemini Pro Vision, Nano, Pro, Ultra, future releases, pricing, and free tiers reflect the course period.
- No applied workplace project or measurable outcome was supplied.
- No current Google product documentation was included.
- No evidence of a production deployment was supplied.

## Recommended Next Steps

1. Select one low-risk text-and-image task.
2. Define the expected output and acceptance criteria.
3. Use public-domain, licensed, or synthetic source material.
4. Create a structured prompt with instructions, examples, and an output format.
5. Test normal, incomplete, conflicting, and low-quality inputs.
6. Separate observations, interpretations, and uncertainties.
7. Generate starter code only after the prompt behavior is understood.
8. Review file handling, dependencies, authentication, and error handling.
9. Compare the result with another approved multimodal platform.
10. Verify current Google product documentation before implementing the workflow.

## Source Notes and Limitations

This record is based on a one-page LinkedIn Learning completion certificate and user-supplied course notes.

The certificate verifies the course title, learner, completion date, duration, certificate ID, and top skills. The notes were consolidated and paraphrased to create a reusable learning record.

The original certificate and raw notes are not proposed for repository storage.

Statements about Google Bard, Gemini Nano, Gemini Pro, Gemini Ultra, Gemini Pro Vision, Google AI Studio, MakerSuite, Vertex AI, Google-service integrations, future releases, availability, and pricing describe the course material. They should not be treated as current product documentation without separate verification.
