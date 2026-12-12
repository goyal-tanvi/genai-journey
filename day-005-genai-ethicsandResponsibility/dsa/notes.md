Ethics and responsible AI :

* traet model is like untrusted 3 party which is usually right but can leak , sometimes can confidently wrong .

Risk	                Plain English	                                  Backend parallel

Bias	                Output reflects skewed training data	           Bad data in, bad decisions out
Hallucination	        Confident wrong answer	                           Silent data corruption
Privacy leak	        Sensitive data sent to a third party	           PII in logs
Prompt injection	Input tricks the model into ignoring your rules	   SQL injection
Copyright and misuse	Generated content may infringe or be abused	    Licensing and abuse prevention


Responsible practice: do not send PII unless needed, add human review for
 high-stakes decisions, validate outputs, log usage, and be transparent that users talk to AI.


Risks: bias, hallucination, privacy, injection
Prompt injection ~ SQL injection
Mask PII before external calls
Human review for high-stakes output
Log and audit, with PII masked


