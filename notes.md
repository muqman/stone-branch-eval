session one:

- set up project with venv and installed uac-api
- 
## Key Concepts to Explain in Presentation

### PAT (Personal Access Token)
- Like a password but for programs instead of humans
- Stonebranch gave me a long random string
- I pass it to my code as token= and the API lets me in
- Never hardcode it — keep it in an environment variable so it's
  not visible when screen sharing or pushed to Git

### API
- Stonebranch UAC is software running on their server
- An API is how my Python code "knocks on the door" and asks questions
- I send a request like "give me all tasks", it sends back data (JSON)
- The uac-api package handles the messy HTTP stuff so I just call
  clean Python methods instead

### Why I used inspect/dir() instead of just reading docs
- The uac-api package has almost no written documentation
- Instead of guessing, I used Python's built-in tools to look inside it
- vars(uac)     → showed me everything attached to the controller object
                  (that's how I found uac.tasks)
- dir(uac.tasks) → showed me all methods I could call
                  (that's how I found list_tasks and get_task)
- inspect.getsource() → showed me the actual source code of a method
                  (that's how I found what parameters it accepts
                  and what API endpoint it hits underneath)
- Analogy I can use: like buying an appliance with no manual —
  dir() shows you the buttons, inspect lets you open the back panel

### The key thing I discovered from inspect
- list_tasks() only returns summary info
- To get agent name and command I need a second call: get_task()
- This means my code does two steps: list all tasks, then fetch
  each one's full details


  ## Token Security Decision
- Used os.environ instead of hardcoding the token
- Reason: I'm screen sharing during the demo and submitting to Git
- If token was in the code, anyone who sees the screen or repo has it
- export UAC_TOKEN= sets it for the terminal session only


## Challenge: Server Response Time
- Server connects fine (TCP + TLS handshake succeeds)
- But responses are slow — added timeout handling to code
- Real world lesson: always handle slow/unresponsive APIs gracefully
- Solution: ssl_verify and timeout parameters on the connection