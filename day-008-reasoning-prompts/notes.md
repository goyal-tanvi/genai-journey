T8 :
CoT = show steps before the answer (more tokens)
ToT = explore branches, keep the best (many calls)
ReAct = Thought -> Action -> Observation loop (tools)
Self-consistency = N runs, majority vote (needs temp > 0)
Mark the final answer so code can parse it


in python programming :
!=           compare values
is not       compare object identity(only works for small int)

Range method in python program :
range(a, b, step)(where a kaha se start  , b kaha tak , kiya karna h )
ex : range(n-1, -1, -1)  (here a is n-1 means start frrom n-1 , b =-1 means it will go to -1 , step=-1 means piche chalega)
                          (here loop will run from n-1  to 0 )
if we try to run like rnge(n-1, 0, -1) so it will skip index 0/stop before 0
