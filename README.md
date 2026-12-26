This is what i have learned about the MCP:-
i. Host (application)
ii. MCP server (contains or exposes tools, prompts and )
iii. MCP client

in the mcp client and mcp servers, before the mcp clients are made, the host sees the json file that contains the information about the mcp servers like the name, commands, args, env etc or url header etc. for local and remote. 
Then based upon the number of serve, host created the same number of clientSession object in loop and does 1 to 1 mapping with the server.
Now the client launches the mcp servers, if it is a local mcp server then client start and run the mcp server with the help of the executalble command and args with env for application env data, spawns the mcp server as the child process for the client and makes a pipe stdio for stdin and stdout between it and the server. Http in the case of the remote mcp servers.
For the child process, if the host is closed then all the child process will be closed.

Now, after the connection is done it performs the handshake with the transport layeer it has established. In the handshake client will tell the host about the intfomation about the protocal and version and server will respond to it and after knwoing about each other the client will make the notification/initialized to make the server a signla that the client is ready for the operation and session is made active and then. 
Immediately the client ask for the tools, rpompts and resources list and gives the to the host and then, the host uses them to provide the llm knowledge about the mcp servers and their services chema includimng three.

Then when in use the llm will make the tool call then the host will then check the client that is mapped to the server that is needed then the client will send the json message to the client and get the answer in the respnse.

In points:
this is what i have understoond
### **MCP Client and Server Lifecycle (Your Understanding)**

1\. **Host reads the MCP configuration file** before creating MCP clients.

2\. The configuration file contains information about MCP servers, such as:
- Server name
- Executable command
- Arguments (`args`)
- Environment variables (`env`)
- Remote server URL
- HTTP headers

3\. **Host creates MCP ClientSession objects** based on the number of configured MCP servers.

4\. The host maintains a **1-to-1 mapping between each client session and its corresponding MCP server.**

5\. **MCP clients establish connections with their respective servers:**
- For local MCP servers, the client launches the server using the executable command, arguments, and environment variables.
- For remote MCP servers, the client establishes an HTTP connection using the configured URL and headers.

6\. **For local MCP servers:**
- The client spawns the MCP server as a child process.
- It establishes communication using `stdin` and `stdout` pipes.
- `stdin` sends messages to the server.
- `stdout` receives messages from the server.
- When the host shuts down properly, it terminates its child processes.

7\. **After establishing the transport, the MCP initialization handshake begins.**

8\. During initialization:
- The client sends an `initialize` request containing its protocol version, capabilities, and client information.
- The server responds with its supported protocol version, capabilities, and server information.
- The client sends the `notifications/initialized` notification to indicate that initialization is complete.

9\. **After initialization, the client discovers the server's capabilities** by requesting:
- Available tools
- Available resources
- Available prompts

10\. The MCP server returns the corresponding definitions and schemas to the client.

11\. **The host maintains the discovered information** and makes relevant tool definitions, resource information, and prompt information available to the LLM when needed.

12\. **When the user sends a request:**
- The host provides the relevant context and available tool definitions to the LLM.
- The LLM decides whether a tool needs to be called.
- The LLM generates a tool call containing the tool name and arguments.

13\. **The host receives the tool call** and identifies which MCP server provides the requested tool.

14\. The host looks up the client session mapped to that MCP server.

15\. **The MCP client sends a JSON-RPC request** through its established transport to the corresponding MCP server.

16\. **The MCP server executes the requested tool** and sends the execution result back to the client.

17\. The client passes the result back to the host.

18\. **The host provides the tool execution result to the LLM**, which uses it to generate the final response to the user.


## How can we make the client for our application:
##### if i make the client manager by myself which:
##### reads config file
##### lauches the server and establishes the transport layer
##### stores them in the dynamic context manager like AsyncExitStack
##### creates the client session ans assign the transport (mapping of client and server)
##### initializes the connection or performs handshaking
##### makes a proper session which holds the lcinet and server mapped together
##### tools, prompts and resoiurces calling
##### calls the tool
##### remove all the launched servers as child process and closes the client session

##### we use mcp sdk for the above task so that we can do it manually
##### the host will create the session when the backend starts or the application starts and
##### stays till the lifespan of the application
##### the host will cover the llm and client which will ensure that the llm will get the details about servers
##### proper client gets the proper tool calling operation

##### with the help of the fastmcp Client, we can do almost half of this in 2-3 lnes of code
##### with the help of the langchain-mcp-adapter we can do create the bridge for the server and langgraph application