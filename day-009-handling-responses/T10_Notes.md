T10  gurdrail

Never pass model's output straight to database , o on email, or a tool call.


Layer	            Checks	                        Example
Input guardrail	    What goes in	        Block PII, strip injection attempts, length limit
Output validation   What comes back	        Schema, types, ranges, allowed values
Fallback	    What happens on failure	Retry once, then default or human review


If regulare / repeatative failure occure === so send it to human review queue instead of silently guessing .

Que Why isn't valid JSON enough?
ans Valid json only says formate is parsed , but it will not tell you if content is safe , correct , in range.
or
Valid JSON only says the format parses. It says nothing about whether the content is safe, in range or right.
