# Deep Research Agent - Task 2
## Student Submission

### 1. Task Introduction
This project implements a deep research system with 3 core modules:
1. Routing: Classify user questions into 5 domains (Scientific, Historical, Financial, General, Fallback)
2. Parallelization: Run 3 sub-tasks in parallel with best-of-3
3. Reflection: 3-loop self-optimization (Producer-Critic)

### 2. Modules
- Routing
- Parallelization (Map-Reduce + Best-of-N)
- Reflection (Producer-Critic)

### 3. Running Example
Question: What are the environmental impacts of lithium batteries?
Routing Result: Scientific
Parallel Time: 3.8s
Reflection Iterations: 3