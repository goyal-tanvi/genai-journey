Promt : it is a request body to LLM call , a well structure request body is equal to well designed API Contract : predictible in , predictable out 

Good Prome have 5 below point: 

Part	                     What it does	                     Backend parallel
Role / system	          Sets behavior and rules	         Service config or auth context
Task	                  What to do, in one clear sentence	 The endpoint's purpose
Context	                  Facts the model needs	                 Request payload
Constraints	          Length, tone, what to avoid	         Validation rules
Output format	          JSON, bullets, table	                 Response schema

Model reads these in order and predict the next token .
System msg carry = standing rules
User msg carry = current req


Example :
python
prompt = """You are a support assistant for a bank.   # role
Summarize the complaint below in 2 sentences.          # task
Do not include account numbers.                        # constraint
Return JSON: {"summary": "...", "urgency": "low|high"} # format

Complaint: My card was charged twice for 500 rupees."""  # context


Production note :
Treat prompts as code: store them in files, version them in git, 
and keep them out of string concatenation scattered across services.


Cheat sheet for notes.md

Prompt = role + task + context + constraints + format
System message = standing rules; user message = current request
Specific beats clever
State the output format so code can parse it
Keep user text apart from rules (injection)


Correct. Rules go in the system message, user text stays separate and clearly marked. That is what makes prompt injection harder, 
the same idea as parameterized queries in SQL. One caveat: separation reduces the risk but does not remove it, so you still validate the output.

Java parallel: map.computeIfAbsent(key, k -> new ArrayList<>()).add(w).
In Python, groups.setdefault(key, []).append(w) does the same in one line.

Token is chunk of text longer text means more token and you pay for input token and o/t token .