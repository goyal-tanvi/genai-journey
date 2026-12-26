Q what does system msg hold?
Ans it holds standing rules : the role , tone, constraint ,output formate
and it stays top of evry call

LLM is stateless: app keeps the message list
Roles: system, user, assistant
Each turn: append user, send all, append reply
History grows -> cost and limit grow
Trim: sliding window, summary, external store


Each turn: append the user message, send the whole list, append the reply to the list. The list grows, and so does the cost. The context window (T2) is the hard limit.

Ways to keep it under control

Strategy	How	                          Tradeoff
Full history	Send everything	                  Simple, but cost and limit grow
Sliding window	Keep the last N messages	  Cheap, forgets early facts
Summary	Replace old turns with a short summary	  Keeps gist, summary can lose details
External store	Save facts in a database, fetch   what's relevant	More work (comes with RAG and Redis in A1)

