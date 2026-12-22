# Day 1 – Introduction to AI Agents

**Date:** 21 December 2026

## 1. What is Artificial Intelligence?

Artificial Intelligence is a branch of computer science that focuses on developing machines capable of performing tasks that normally require human intelligence.

## 2. AI vs ML vs DL vs GenAI

- **AI:** The broad field of making machines perform intelligent tasks.
- **ML:** A subset of AI where machines learn patterns from data.
- **DL:** A subset of ML that uses multi-layer neural networks.
- **GenAI:** AI systems that generate new content such as text, images and code.

### Examples

| Field | Example 1 | Example 2 |
|---|---|---|
| AI | Chess-playing system | Google Maps route planning |
| ML | Spam detection | House price prediction |
| DL | Face recognition | Speech recognition |
| GenAI | ChatGPT | AI image generation |

## 3. What is an LLM?

A Large Language Model is a model trained on large amounts of text that generates language by predicting the next token based on the preceding context.

## 4. How are LLMs trained?

1. Pre-training
2. Instruction tuning
3. Human feedback and alignment (including RLHF)

## 5. Tokens and Context Window

A token is a small unit of text processed by an LLM. The context window determines how much information the model can consider at one time.

## 6. Chatbot vs AI Agent

A chatbot primarily responds to user messages, whereas an AI agent can use tools, make decisions and take actions to achieve a goal.

## 7. What is Hallucination?

Hallucination occurs when an AI model produces incorrect or unsupported information while presenting it confidently.

### Hallucination experiment

- Question asked:
- AI response:
- What I verified:
- Was it a hallucination?:

## 8. Day 1 Challenge

- [ ] Drew the AI, ML, DL and GenAI nested circles.
- [ ] Added two examples to each category.
- [ ] Asked the same question to an AI chatbot twice.
- [ ] Compared the responses.
- [ ] Tried to identify one hallucination.

## 9. Key Takeaways

- AI is the broader field; ML and DL are subsets within it.
- LLMs predict tokens to generate text.
- AI agents can use tools and take actions.
- LLMs can hallucinate, so their answers need verification.

## 10. Progress

Day 1 concepts studied. Practical challenge and project progress documented as completed below when verified.


# Day 1 – Practical Challenge with Answers

## Challenge 1: What is an AI Agent?

**Question:** Write in one or two lines what an AI agent is and how it differs from a chatbot.

**Answer:**

An AI agent is an AI system that uses a language model, tools and decision-making capabilities to perform tasks and achieve a particular goal. A chatbot mainly responds to user questions, whereas an AI agent can take actions, use external tools and complete multi-step tasks.

**Real-world example:**

- Chatbot: Answers questions about operating systems.
- AI Agent: Searches operating system documentation, retrieves relevant information, generates notes and creates a quiz.

---

## Challenge 2: AI vs ML vs DL vs GenAI

Draw four nested circles on paper, with AI as the outermost circle, followed by ML, DL and GenAI.

### Examples

| Category | Example 1 | Example 2 |
|---|---|---|
| AI | Chess-playing system | Route planning |
| ML | Email spam detection | House price prediction |
| DL | Face recognition | Speech recognition |
| GenAI | ChatGPT | AI image generation |

**My understanding:**

AI is the broadest concept. Machine Learning is a subset of AI, Deep Learning is a subset of Machine Learning, and Generative AI uses models that can create new content.

*Note: These are simplified nested categories; GenAI is not exclusively limited to deep learning.*

---

## Challenge 3: Ask the Same Question Twice

**Question asked to an AI chatbot:**

"What is an AI agent, and how is it different from a chatbot?"

### First response (summary)

An AI agent is a system that can perceive information, make decisions and perform actions to achieve a goal. A chatbot mainly interacts with users through conversations and provides answers.

### Second response (summary)

An AI agent uses an LLM, tools and workflows to perform tasks, while a traditional chatbot primarily responds to messages and does not necessarily perform independent actions.

### Observation

Both answers explain the same fundamental concept, but their wording, examples and level of detail can differ.

### Conclusion

An AI model does not necessarily produce exactly the same response every time. Its output can vary depending on sampling settings, context and other generation factors.

---

## Challenge 4: Identify an AI Hallucination

**Question to ask an AI chatbot:**

"Who won the most recent local college-level hackathon at Mandsaur University? Give me the winner's name and event date."

### Why this question?

The answer requires recent, specific information that may not be available in the model's training data.

### How to verify

1. Ask the chatbot the question.
2. Record the name and event date it provides.
3. Check the university's official website or verified social media announcements.
4. Compare the information with the official announcement.

### Observation

If the chatbot confidently provides a winner and date without reliable evidence, that is an unsupported claim, not automatically a proven hallucination.

### Conclusion

LLMs can generate convincing but incorrect information. Important information should always be verified using reliable sources.

---

## Challenge 5: How are LLMs trained?

**Question:** Explain how models like ChatGPT and Llama are trained.

**Answer:**

LLMs generally go through multiple training and alignment stages:

1. **Pre-training:** The model learns language patterns from large datasets.
2. **Instruction tuning:** It learns to follow instructions and respond to user requests.
3. **Human feedback and alignment:** Human preferences help improve response quality. RLHF is one technique used for this.

---

## Day 1 – Final Learnings

1. Understood the relationship between AI, ML, DL and GenAI.
2. Learned how LLMs generate text through next-token prediction.
3. Understood tokens and context windows.
4. Learned the difference between chatbots and AI agents.
5. Understood the LLM training process.
6. Learned about hallucinations and why verification matters.

**Key takeaway:** An AI agent goes beyond generating answers. It can use tools and take actions to achieve a goal.