    LLM = stateless token predictor
Token ≈ word chunk; context window = max tokens in+out
Temperature: 0=deterministic, 1=creative
Hallucination = confident wrong answer
Cost = input tokens + output tokens


Context window : max token model can see at once / max token in+out

Concept 	Plain English	                                Backend parallel
Token	        A word-chunk (not always a full word)              Byte chunk in a stream
Context window	Max tokens model can "see" at once	   Request size limit
Temperature	How random/creative the output is	   Jitter in retry logic
Prompt	        Your input to the model	                           Request body
Completion	Model's output	                           Response body
Hallucination	Model confidently gives wrong answer	   Silent data corruption