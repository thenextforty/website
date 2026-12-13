# Preview the website

From the repository root, start `python3 .agents/workflows/website.py preview -- "/"` in a persistent terminal process. Use the supplied site route if given. The server allocates a free loopback port and prints the URL after confirming it serves the requested page. Keep the server running and open the printed URL in the user's browser. Prefer a browser tool that shares the checkout's network, or use the local machine's default browser. Return the URL and mention if the environment could only start the server.

For changed pages, check root-relative navigation and assets and check English and Spanish where available. When previewing the intake page, tell the contributor it uses a live Google Apps Script endpoint and leave the form unsubmitted. Reload to see later edits. Stop a preview only by ending the server process started for it.
