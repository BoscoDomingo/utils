---
name: create-tickets
description: Create task(s) in the default ticketing system for this repo with appropriate assignments, status, project, milestone, tags, and subtasks.
disable-model-invocation: true
metadata:
  author: "@BoscoDomingo"
---

# Create Ticket(s)

Create a task in the default ticketing system for this repo based on the current conversation.
If the conversation describes more than one separate piece of work, create a separate ticket for each and announce every one using the post-creation format.
If no clear task is identified, do not create a ticket.

Keep description brief and human readable, but information dense and comprehensive.
Reference relevant conversation context and any related tickets or documentation if applicable.

## Default values

Assign to me, To-Do status, assign to the right project (and milestone if applicable), tag it and break down into subtasks (if needed).

In case of doubt, ask for clarification before creating the ticket.

## Post-creation

Announce the title, id and URL once the task has been created:

```markdown
Created "<ticket-title>": ID `<ticket-id>` | [Link](<ticket-url>).
```
