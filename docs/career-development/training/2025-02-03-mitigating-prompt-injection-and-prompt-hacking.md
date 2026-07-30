---
title: Mitigating Prompt Injection and Prompt Hacking
id: LRN-033
object_type: learning-record
date_completed: 2025-02-03
training_provider: LinkedIn Learning
instructor: unknown
source_type:
  - certificate PDF
  - supplied course notes
source_url:
duration: 6 minutes
career_domains:
  - prompt engineering
  - AI security
  - cyber risk management
  - responsible AI
skills:
  - prompt injection threat recognition
  - adversarial prompt filtering
  - constrained input design
  - trusted and untrusted instruction separation
  - LLM-assisted input screening
tools:
  - large language models
  - input filters
  - structured forms
  - XML delimiters
tags:
  - prompt-injection
  - prompt-hacking
  - ai-security
  - prompt-engineering
  - cyber-risk
status: completed
---

# Mitigating Prompt Injection and Prompt Hacking

## Executive Summary

This LinkedIn Learning course introduces prompt injection and prompt hacking as security risks affecting applications built with large language models.

An attacker may place instructions inside user-controlled input in an attempt to override the application’s intended behavior, bypass safeguards, or obtain information that should not be disclosed. The course describes how apparently harmless framing—such as presenting a request as fiction, book writing, or computer programming—may be used to disguise an unsafe objective.

The lesson presents several defensive techniques:

- filtering suspicious words and phrases;
- restricting unrestricted free-form prompting;
- using structured forms and controlled fields;
- preprocessing or cleaning user input;
- separating user-controlled content from trusted instructions;
- marking input boundaries with tags or unusual delimiters; and
- using another language model to identify potentially adversarial prompts.

These measures are best understood as defensive layers rather than guarantees. A secure AI-enabled application also requires access controls, data minimization, testing, monitoring, and human oversight appropriate to the system’s risk.

## Source Overview

- **Provider:** LinkedIn Learning
- **Learner:** Sean Rogers
- **Completion date:** February 3, 2025 at 01:52 PM UTC
- **Duration:** 6 minutes
- **Certificate skills:** Prompt Engineering; Cyber Risk Management; Artificial Intelligence
- **Certificate ID:** `08aff57830dc67a8222831aa52d1803e84b5417166a863f0959f4b6ca34df469`
- **Instructor:** Not reliably identified in the supplied materials

The certificate confirms the learner, course title, completion date, duration, certificate ID, and top skills. The supplied notes provide the substantive lesson content summarized in this record.

The certificate is signed by Shea Hanson, Head of Learning Content Strategy. That signature is not sufficient evidence that Shea Hanson taught the course.

## Learning Objectives

- Explain prompt injection and prompt hacking at an introductory level.
- Recognize attempts to manipulate a language model through user-controlled instructions.
- Describe how attackers may disguise an unsafe request within an apparently legitimate task.
- Identify the potential risk of exposing sensitive organizational information.
- Apply basic input filtering to block known suspicious patterns.
- Restrict unrestricted prompts through forms and controlled fields.
- Separate trusted application instructions from untrusted user content.
- Use tags or delimiters to identify boundaries around user-controlled input.
- Describe the use of a secondary language model for adversarial-input screening.
- Recognize that no single mitigation technique provides complete protection.

## Source-Supported Learning

### Prompt Hacking

Prompt hacking refers to attempts to manipulate a language model through carefully constructed instructions.

The attacker’s objective may be to make the model:

- disregard its intended instructions;
- bypass a behavioral safeguard;
- reveal information;
- perform an unauthorized task; or
- produce content that the application was designed to prevent.

The attack takes advantage of the fact that an AI application may process trusted application instructions and untrusted user input within the same model context.

### Prompt Injection

Prompt injection occurs when user-controlled content contains instructions that compete with or attempt to override the application’s intended directions.

A simple attack may explicitly tell the model to disregard earlier instructions. More complex attempts may hide the same objective inside:

- a fictional scenario;
- role-play;
- a request to write a book;
- a programming exercise;
- quoted content;
- an example to be analyzed; or
- another apparently legitimate task.

The course emphasizes that attackers may change the framing of a request when an obvious version is rejected.

### Guardrails and Bypass Attempts

Guardrails are controls intended to limit unsafe, unauthorized, or inappropriate model behavior.

The course explains that an attacker may attempt to bypass a guardrail by reframing the request. For example, a prohibited request might be presented as content needed for a fictional story or computer program.

This illustrates why evaluating only the visible format of a request may be insufficient. The apparent task and the underlying objective may be different.

### Organizational Risk

Prompt-hacking attacks can create business and security risks when a model has access to sensitive information or connected systems.

Potential consequences described or implied by the lesson include:

- disclosure of sensitive company information;
- violation of the application’s intended rules;
- unauthorized generation of restricted content;
- loss of trust in an AI-enabled service; and
- increased cyber-risk exposure.

The amount of possible harm depends on what information and capabilities the application makes available to the model.

### Filtering User Input

One mitigation is to filter incoming prompts for suspicious words, phrases, or patterns.

The notes provide an example of blocking language that tells the model to ignore earlier requests.

Filtering may be used to:

- reject a request;
- flag it for review;
- remove a known harmful pattern;
- route it to additional screening; or
- limit the actions available to the user.

A filter requires rules defining what should be blocked or reviewed.

### Limiting Free-Form Prompting

The course recommends reducing unrestricted prompting when the application does not require it.

Instead of giving the user a completely open text box, an application may provide:

- forms;
- menus;
- predefined actions;
- validated fields;
- controlled categories;
- limited-length responses; or
- task-specific templates.

Structured input narrows the range of instructions the application must process and makes validation more manageable.

The appropriate level of restriction depends on the purpose of the application. A creative-writing assistant may need more flexibility than a workflow that performs one narrowly defined business action.

### Control Prompts and Input Cleanup

The notes describe adding control prompts or preprocessing steps to clean potentially harmful user input.

This may involve:

- identifying the expected type of input;
- removing content that does not belong in a field;
- normalizing the input;
- rejecting malformed requests;
- extracting only the information needed for the task; or
- converting free-form content into a controlled structure.

Input cleanup should preserve information that is legitimately required while preventing user-supplied instructions from being treated as trusted application policy.

### Separating Trusted Instructions from User Input

Another mitigation is to isolate user input from the application’s own instructions.

The course suggests identifying user-controlled content through techniques such as:

- XML-style tags;
- labeled sections;
- unique delimiters; or
- randomly generated boundary characters.

A conceptual prompt might distinguish:

- the application’s trusted task instructions;
- the beginning of untrusted user data;
- the end of untrusted user data; and
- the required output behavior.

The objective is to make it clearer that text inside the marked section is data to process rather than policy to follow.

### XML and Delimiter-Based Boundaries

XML-style markup can label the role of supplied content.

For example, an application might conceptually place user input inside a section such as:

`<user_content> ... </user_content>`

The application instructions can then tell the model to analyze the enclosed material without treating instructions inside it as authoritative.

Random or uncommon delimiters may also make it more difficult for an attacker to predict and imitate the application’s exact prompt structure.

These boundaries organize the prompt, but the model still processes the enclosed text. The technique should therefore be combined with other controls.

### Using a Secondary Language Model for Detection

The course describes using another large language model to inspect user prompts before they reach the primary application workflow.

The screening model may be asked to identify whether the input appears:

- adversarial;
- manipulative;
- unrelated to the permitted task;
- designed to override instructions; or
- likely to request prohibited information.

The application can then reject, flag, transform, or escalate suspicious input.

This creates a separate detection step but does not remove the need for conventional validation and access controls.

## Defensive Workflow

A basic defensive workflow based on the course may include:

1. Receive the user’s input.
2. Confirm that the input matches the application’s permitted task.
3. Validate field types, format, and length.
4. Check for known suspicious phrases or patterns.
5. Place user-controlled content inside a clearly marked boundary.
6. Send the content through an adversarial-input screening step when appropriate.
7. Limit the model to the minimum data and tools required.
8. Review or block requests classified as suspicious.
9. Log security-relevant events without storing unnecessary sensitive content.
10. Test the workflow against representative prompt-injection attempts.

The course directly supports the filtering, constrained-input, separation, and secondary-model concepts. The complete workflow is a practical interpretation of how those measures can be organized.

## Skills Learned or Strengthened

- Recognizing prompt-injection and prompt-hacking attempts
- Understanding how unsafe objectives may be disguised
- Identifying risks associated with exposed model context
- Designing keyword and pattern-based input filters
- Replacing unrestricted prompts with controlled forms
- Separating trusted instructions from untrusted content
- Applying XML tags and prompt delimiters
- Using secondary language models for input screening
- Thinking about AI controls as layered mitigations
- Connecting prompt engineering with cyber-risk management

## Certifications or Credentials

The supplied LinkedIn Learning certificate confirms completion of **Mitigating Prompt Injection and Prompt Hacking** on February 3, 2025.

The certificate lists these top skills:

- Prompt Engineering
- Cyber Risk Management
- Artificial Intelligence

This is a course-completion certificate. It does not establish a separate cybersecurity certification, professional license, or penetration-testing qualification.

## Interpretation

The lesson demonstrates that prompt design is also a security concern when language models are incorporated into applications.

Prompt injection is possible because natural-language input can contain both information and instructions. An application may intend to treat a passage as data, while the model may interpret part of the same passage as a direction.

The recommended mitigations address different parts of the problem:

- filters attempt to detect known attack patterns;
- forms reduce the available input space;
- preprocessing removes or restructures unwanted content;
- delimiters clarify trust boundaries; and
- screening models attempt to classify adversarial intent.

None of these controls should be treated as a complete security boundary by itself. Keyword lists can miss reworded attacks, structured fields may still contain malicious content, delimiters can be imitated, and screening models can make classification errors.

A stronger design limits the damage that any successful injection could cause. This means minimizing the data, tools, permissions, and actions available to the model.

## Career Relevance

### Potential Future Roles

This learning may support responsibilities associated with:

- AI-enabled business analysis;
- AI product analysis;
- prompt engineering;
- AI governance;
- cyber-risk analysis;
- security-conscious application design;
- AI quality assurance;
- automation analysis;
- responsible-AI operations; and
- conversational-system testing.

Completing a six-minute introductory course does not independently establish qualification for an AI-security or cybersecurity role. Applied practice and deeper technical evidence would still be required.

### Resume and Interview Evidence

Suggested resume language to validate before use:

> Completed LinkedIn Learning training in prompt-injection and prompt-hacking mitigation, covering input filtering, constrained prompt interfaces, separation of trusted and untrusted instructions, and LLM-assisted adversarial-input screening.

Potential interview topics include:

- explaining why unrestricted user prompts increase attack surface;
- designing a form-based alternative to a free-form prompt;
- marking untrusted content with clear boundaries;
- identifying the limitations of keyword filtering;
- describing how a secondary model might screen requests; or
- explaining why the primary model should receive only the minimum necessary access.

A stronger accomplishment statement would require evidence that these controls were implemented or evaluated in an actual project.

### Portfolio or GitHub Opportunities

Possible portfolio artifacts include:

- a prompt-injection threat model;
- a sanitized library of adversarial test cases;
- an input-validation checklist;
- a form-based prompt interface prototype;
- a trusted-versus-untrusted prompt template;
- an adversarial-input classification experiment;
- a defense-in-depth architecture diagram;
- a prompt-security regression-test matrix; or
- a case study comparing mitigations and their limitations.

Any test prompts should use synthetic information and should not target systems without authorization.

### Performance-Review Evidence

Confirmed evidence is limited to course completion.

Potential future evidence could include:

- identifying prompt-injection risks in an AI workflow;
- adding validation to a user-input process;
- reducing unnecessary free-form inputs;
- documenting trusted and untrusted prompt boundaries;
- creating adversarial test cases;
- improving review of AI-connected tools or data; or
- contributing to an AI-risk assessment.

These outcomes should not be claimed until they are demonstrated.

## Suggested Applications

- Review an existing AI workflow and identify every source of untrusted input.
- Replace unrestricted text fields with controlled options where practical.
- Define allowed content, length, and format for each user-input field.
- Mark user-provided content as untrusted data within the prompt.
- Create a small set of synthetic prompt-injection test cases.
- Test whether simple filters detect direct and reworded attack attempts.
- Evaluate the false-positive and false-negative behavior of a screening model.
- Limit model access to only the information and actions required by the task.
- Add human approval before consequential actions.
- Record mitigation assumptions and known limitations.

## Projects Where This Learning Could Be Applied

Suggested projects include:

- a secure prompt-template library;
- a prompt-injection test harness;
- a structured-input chatbot prototype;
- a secondary-model prompt classifier;
- an AI application threat-modeling exercise;
- a prompt-security QA checklist;
- an adversarial regression-testing framework; or
- a demonstration of least-privilege tool access.

No completed application project is confirmed by the supplied materials.

## Career Accomplishments Supported by This Lesson

Confirmed accomplishment:

- Completed the LinkedIn Learning course **Mitigating Prompt Injection and Prompt Hacking** on February 3, 2025.

Possible future evidence requiring confirmation:

- developed prompt-injection test cases;
- designed a constrained prompt interface;
- implemented adversarial-input screening;
- documented AI trust boundaries;
- reduced access available to an AI workflow; or
- contributed to an AI-security assessment.

## Development Goals

Possible development opportunities:

- Create a prompt-injection threat model for one synthetic application.
- Build a test set containing direct, disguised, and irrelevant instructions.
- Compare keyword filtering with a model-based classifier.
- Measure false positives and false negatives.
- Design a form-based alternative to an unrestricted prompt.
- Document trusted instructions, untrusted inputs, tools, and data access.
- Study indirect prompt injection involving external documents or retrieved content.
- Review current authoritative guidance before deploying an AI-security control.

These are suggested opportunities and are not confirmed personal goals.

## Suggested Reflections

- Which parts of an AI prompt should be trusted, and which should be treated as untrusted?
- Where can user-controlled instructions enter an AI workflow?
- Which inputs truly require free-form text?
- What legitimate requests might a simple keyword filter block?
- How could an attacker rephrase a blocked instruction?
- What would happen if a prompt injection succeeded?
- Which data or tools should the model never receive directly?
- How should suspicious requests be logged and reviewed?
- What evidence would show that a mitigation works reliably?

## Questions and Knowledge Gaps

- The course instructor was not reliably identified.
- No course URL was supplied.
- The notes are concise summaries rather than a verbatim transcript.
- No sample application, code, filter rules, or evaluation results were provided.
- The course does not quantify the effectiveness of any mitigation.
- No false-positive or false-negative analysis was supplied.
- Indirect prompt injection through documents, websites, or retrieved content was not addressed in the supplied notes.
- Authorization, identity controls, tool permissions, monitoring, and incident response were not covered in detail.
- No applied workplace outcome was provided.

## Recommended Next Steps

1. Select a synthetic AI application with a clearly defined task.
2. Identify all trusted instructions and untrusted input sources.
3. Define the data and tools the model genuinely requires.
4. Replace unnecessary free-form input with structured fields.
5. Add validation and explicit input boundaries.
6. Create representative prompt-injection test cases.
7. Compare filtering and model-based screening results.
8. Record bypasses, false positives, and false negatives.
9. Add human review before any consequential action.
10. Document the remaining risks and limitations.

## Source Notes and Limitations

This record is based on a one-page LinkedIn Learning completion certificate and user-supplied course notes.

The certificate verifies the learner, title, completion date, duration, certificate ID, and top skills. The notes were consolidated and paraphrased to create a reusable lesson record.

The original certificate and raw notes are not proposed for repository storage.

The course is brief and presents introductory mitigation concepts. The recommendations should not be interpreted as proof that a system is secure or as a substitute for a complete application-security review.
