from genlayer import gl

class AIJudge(gl.Contract):

    def __init__(self, topic: str):
        self.topic = topic

    def judge(self, user_input: str) -> str:
        prompt = f"""
You are an expert evaluator.

Topic: {self.topic}

User Answer:
{user_input}

Rules:
- If the answer is correct or relevant → return "PASS"
- If incorrect or irrelevant → return "FAIL"
- Return ONLY one word: PASS or FAIL
"""

        result = gl.nondet.exec_prompt(prompt)

        result = result.strip().upper()

        if "PASS" in result:
            return "PASS"
        else:
            return "FAIL"
