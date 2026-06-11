# prompts.py

def role_prompt(topic, level):

    return f"""
You are an expert computer science professor.

Explain the topic: {topic}

The explanation should be suitable for a {level} learner.

Include:
1. Definition
2. Example
3. Real-world application
"""

def few_shot_prompt(topic):

    return f"""
Topic: Loop

Explanation:
A loop repeatedly executes a block of code.

Topic: Function

Explanation:
A function is a reusable block of code.

Topic: {topic}

Explanation:
"""

def cot_prompt(topic):

    return f"""
Explain {topic}.

Think step by step.

Follow:

1. Definition
2. Why it is needed
3. How it works
4. Example
5. Applications
"""

def structured_prompt(topic):

    return f"""
Explain {topic}.

Return output strictly in JSON format.

{{
    "topic":"",
    "definition":"",
    "example":"",
    "applications":[]
}}
"""

def zero_shot_prompt(topic):

    return f"""
Explain {topic}.
"""