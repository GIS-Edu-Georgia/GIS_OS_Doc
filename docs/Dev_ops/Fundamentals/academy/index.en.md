# Academy

Learning modules from the basics of DevOps to practice. Each lesson stands on its own, but the modules are built in sequence.

<div class="academy-progress" data-lessons="linux/fundamentals,linux/filesystem,linux/permissions,linux/users-groups,linux/processes,linux/package-management" markdown>
**Your progress:** the number of lessons completed in this browser will appear here (JavaScript is required; the data is stored only in your browser).
</div>

## The learning path

```mermaid
flowchart LR
    L["Linux<br>(ready)"] --> N["Networking<br>(planned)"]
    N --> B["Bash<br>(planned)"]
    B --> G["Git<br>(planned)"]
    G --> D["Docker<br>(planned)"]
    D --> C["CI/CD<br>(planned)"]
    C --> M["Monitoring<br>(planned)"]
    M --> K["Kubernetes<br>(planned)"]
```

## Modules

| Module | Status | Existing material |
|---|---|---|
| **[Linux](linux/index.md)** | ✅ ready (6 lessons) | [FHS](../linux/filesystem-hierarchy.md), [Cheat Sheet](../linux/cheatsheet.md), quiz: Linux |
| Networking | 🗓️ planned | [Task 2](../tasks/task2.md), [Task 3](../tasks/task3.md), [Task 22](../tasks/task22.md), quiz: Networking |
| Bash | 🗓️ planned | [Task 11](../tasks/task11.md), [Task 12](../tasks/task12.md), quiz: Bash |
| Git | 🗓️ planned | [Task 18](../tasks/task18.md), quiz: Git |
| Docker | 🗓️ planned | [Task 14](../tasks/task14.md), [Task 15](../tasks/task15.md), quiz: Docker |
| CI/CD | 🗓️ planned | [Task 19](../tasks/task19.md), quiz: CI/CD |
| Monitoring | 🗓️ planned | [Task 13](../tasks/task13.md), [Task 20](../tasks/task20.md) |
| Kubernetes | 🗓️ planned | quiz: Kubernetes |

!!! note "What "planned" means"
    Separate lessons for these modules do not exist yet. The links point to **already existing** tasks and quizzes that partly cover the topic.

## Related

- [Quizzes](../quiz.md): 10 topics and a mixed test
- [Production: the lab architecture](../production/index.md)
- [Learning resources and certifications](../resources.md)
