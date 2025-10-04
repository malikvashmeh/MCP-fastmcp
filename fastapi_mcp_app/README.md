# 🚀 FastAPI MCP Server

A **FastAPI application that serves as an MCP (Model Context Protocol) server** with custom tools, demonstrating how to build a web API that also functions as an MCP server for AI assistants and other MCP clients.

## ✨ Features

- **FastAPI Web Server**: RESTful API with automatic documentation
- **MCP Server**: Model Context Protocol server for AI assistant integration
- **Custom Tools**: 6 built-in MCP tools (time, weather, math, fibonacci)
- **Dual Architecture**: Single application serving both HTTP and MCP protocols
- **Easy Integration**: Ready for Gemini CLI and other MCP clients

## 🏗️ Architecture

```
┌─────────────────────────────────────┐
│           FastAPI App                │
│  ┌─────────────────────────────────┐ │
│  │        FastMCP Server            │ │ ← MCP Protocol Handler
│  │  - 6 Custom Tools                │ │
│  │  - MCP Protocol Endpoints        │ │
│  └─────────────────────────────────┘ │
│  ┌─────────────────────────────────┐ │
│  │      FastAPI Routes              │ │ ← Web API Layer
│  │  - /health, /info, /tools        │ │
│  │  - /docs (Swagger UI)            │ │
│  └─────────────────────────────────┘ │
└─────────────────────────────────────┘
                │
                │ MCP Protocol (/mcp)
                ▼
┌─────────────────────────────────────┐
│         MCP Clients                  │
│  - Gemini CLI                        │
│  - AI Assistants                     │
│  - Other MCP Clients                │
└─────────────────────────────────────┘
```

## 🛠️ Installation

### Prerequisites

- Python 3.8+
- pip

### Setup

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd fastapi_mcp_app
   ```

2. **Create virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## 🚀 Quick Start

### Start the Server

```bash
python app.py
```

The server will start on `http://localhost:8000` and display:

```
🚀 Starting FastAPI MCP Server
==================================================
📋 Available MCP Tools:
  - get_time: Get the current server time in ISO format.
  - get_weather: Get weather information for a city (mock data).
  - add_numbers: Add two numbers together.
  - multiply_numbers: Multiply two numbers together.
  - get_server_info: Get information about this MCP server.
  - calculate_fibonacci: Calculate Fibonacci sequence up to n terms.

🌐 FastAPI Endpoints:
  - Root: http://localhost:8000/
  - Health: http://localhost:8000/health
  - Info: http://localhost:8000/info
  - Tools: http://localhost:8000/tools
  - API Docs: http://localhost:8000/docs

🔗 MCP Endpoints:
  - HTTP: http://localhost:8000/mcp
  - WebSocket: ws://localhost:8000/mcp/ws

🎯 Connect MCP clients to: http://localhost:8000/mcp
==================================================
```

### Test the Server

```bash
# Test FastAPI endpoints
curl http://localhost:8000/
curl http://localhost:8000/health
curl http://localhost:8000/tools

# Test MCP tools
curl -X POST http://localhost:8000/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name": "get_time", "arguments": {}}'

curl -X POST http://localhost:8000/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name": "get_weather", "arguments": {"city": "Tokyo"}}'

curl -X POST http://localhost:8000/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name": "add_numbers", "arguments": {"a": 15, "b": 27}}'
```

### Run Automated Tests

```bash
python test_client.py
```

## 📊 Available MCP Tools

### 1. `get_time()`
- **Description**: Get the current server time in ISO format
- **Parameters**: None
- **Example**: `get_time()`

### 2. `get_weather(city)`
- **Description**: Get weather information for a city (mock data)
- **Parameters**: `city` (string, optional, defaults to "New York")
- **Example**: `get_weather("London")`

### 3. `add_numbers(a, b)`
- **Description**: Add two numbers together
- **Parameters**: `a` (float), `b` (float)
- **Example**: `add_numbers(5, 3)`

### 4. `multiply_numbers(a, b)`
- **Description**: Multiply two numbers together
- **Parameters**: `a` (float), `b` (float)
- **Example**: `multiply_numbers(4, 7)`

### 5. `get_server_info()`
- **Description**: Get information about this MCP server
- **Parameters**: None
- **Example**: `get_server_info()`

### 6. `calculate_fibonacci(n)`
- **Description**: Calculate Fibonacci sequence up to n terms
- **Parameters**: `n` (integer)
- **Example**: `calculate_fibonacci(10)`

## 🤖 Gemini CLI Integration

### Prerequisites

- **Node.js 18+**: Required for Gemini CLI
- **Python 3.8+**: Required for FastMCP
- **npm**: Package manager for Node.js

### Installation

#### 1. Install Gemini CLI

```bash
# Install Gemini CLI globally
npm install -g @google/gemini-cli

# Verify installation
gemini --version
```

#### 2. Setup FastAPI MCP Server

```bash
# Install Python dependencies
pip install -r requirements.txt

# Run the setup script (optional)
./setup_gemini.sh
```

### Configuration

The project includes a pre-configured Gemini CLI setup:

**`.gemini/settings.json`**:
```json
{
  "mcpServers": {
    "fastapi-mcp": {
      "command": "python",
      "args": ["mcp_server.py"],
      "cwd": ".",
      "timeout": 30000,
      "trust": true
    }
  }
}
```

### Usage

#### Method 1: Standalone MCP Server (Recommended for Gemini CLI)

```bash
# Start the standalone MCP server
python mcp_server.py

# In another terminal, start Gemini CLI
gemini chat
```

#### Method 2: FastAPI + MCP Server

```bash
# Start the FastAPI MCP server
python app.py

# In another terminal, start Gemini CLI
gemini chat
```

### Testing Gemini CLI Integration

Once Gemini CLI is running, try these commands:

```
# Get current time
"Call my FastAPI MCP server's get_time tool"

# Get weather information
"What's the weather in Tokyo?"

# Perform calculations
"Add 15 and 27"
"Multiply 6 by 7"
"Calculate the first 10 Fibonacci numbers"

# Get inspirational quotes
"Get me an inspirational quote"
"Give me a motivational quote"

# Convert units
"Convert 100 Celsius to Fahrenheit"
"Convert 5 kilometers to miles"

# Analyze text
"Analyze this text: Hello world! This is a test."
```

### Available MCP Tools for Gemini CLI

1. **`get_time()`** - Get current server time
2. **`get_weather(city)`** - Get weather for a city
3. **`add_numbers(a, b)`** - Add two numbers
4. **`multiply_numbers(a, b)`** - Multiply two numbers
5. **`calculate_fibonacci(n)`** - Calculate Fibonacci sequence
6. **`get_quote(category)`** - Get inspirational quotes
7. **`convert_units(value, from_unit, to_unit)`** - Convert between units
8. **`analyze_text(text)`** - Analyze text statistics
9. **`get_server_info()`** - Get server information

## 📡 API Endpoints

### FastAPI Routes

- **`GET /`** - Root endpoint with server information
- **`GET /health`** - Health check endpoint
- **`GET /info`** - Detailed server information
- **`GET /tools`** - List all available MCP tools
- **`POST /tools/call`** - Call an MCP tool directly
- **`GET /docs`** - Interactive Swagger UI documentation

### MCP Endpoints

- **`POST /mcp`** - MCP protocol endpoint
- **`WebSocket /mcp/ws`** - MCP WebSocket endpoint

## 🔧 Development

### Adding New Tools

To add your own MCP tools, decorate functions with `@mcp.tool()`:

```python
@mcp.tool()
def my_custom_tool(param1: str, param2: int) -> dict:
    """Description of what this tool does."""
    return {
        "result": f"Processed {param1} with {param2}",
        "timestamp": datetime.now().isoformat()
    }
```

### Project Structure

```
fastapi_mcp_app/
├── app.py                 # Main FastAPI MCP server
├── test_client.py         # Test client for the server
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── .gitignore            # Git ignore rules
└── venv/                 # Virtual environment (created locally)
```

## 🐛 Troubleshooting

### Common Issues

1. **Port Already in Use**
   ```bash
   # Kill processes using port 8000
   lsof -ti:8000 | xargs kill -9
   ```

2. **FastMCP Import Errors**
   ```bash
   # Reinstall FastMCP
   pip uninstall fastmcp
   pip install fastmcp
   ```

3. **MCP Connection Issues**
   - Ensure the server is running on `http://localhost:8000/mcp`
   - Check firewall settings
   - Verify the MCP endpoint is accessible

### Debug Mode

Enable debug logging:

```python
logging.basicConfig(level=logging.DEBUG)
```

## 📝 Example Usage

### Python Client

```python
import httpx

async def call_mcp_tool():
    async with httpx.AsyncClient() as client:
        response = await client.post(
            "http://localhost:8000/tools/call",
            json={"name": "get_time", "arguments": {}}
        )
        return response.json()
```

### curl Examples

```bash
# Get current time
curl -X POST http://localhost:8000/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name": "get_time", "arguments": {}}'

# Get weather for Tokyo
curl -X POST http://localhost:8000/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name": "get_weather", "arguments": {"city": "Tokyo"}}'

# Add numbers
curl -X POST http://localhost:8000/tools/call \
  -H "Content-Type: application/json" \
  -d '{"name": "add_numbers", "arguments": {"a": 15, "b": 27}}'
```

## 🚀 Deployment

### Production Deployment

1. **Use Gunicorn with Uvicorn workers**
   ```bash
   pip install gunicorn
   gunicorn app:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
   ```

2. **Docker Deployment**
   ```dockerfile
   FROM python:3.11-slim
   WORKDIR /app
   COPY requirements.txt .
   RUN pip install -r requirements.txt
   COPY . .
   EXPOSE 8000
   CMD ["python", "app.py"]
   ```

3. **Environment Variables**
   ```bash
   export PORT=8000
   export HOST=0.0.0.0
   export LOG_LEVEL=info
   ```

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📞 Support

If you encounter any issues or have questions:

1. Check the [Troubleshooting](#-troubleshooting) section
2. Open an issue on GitHub
3. Check the FastMCP documentation: https://gofastmcp.com

---

**Built with ❤️ using FastAPI and FastMCP**