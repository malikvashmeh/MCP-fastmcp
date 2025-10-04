#!/usr/bin/env python3
"""
FastAPI MCP Server with Gemini CLI Integration
A FastAPI application that serves as an MCP server with custom tools.
"""

import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from fastmcp import FastMCP
import uvicorn
from datetime import datetime
from typing import Dict, Any, List, Optional
import random
import re

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("fastapi_mcp_server")

# Create FastMCP instance
mcp = FastMCP("FastAPI MCP Server")

# Pydantic models for tool inputs/outputs
class WeatherInput(BaseModel):
    city: str = Field(default="New York", description="City name to get weather for")

class WeatherOutput(BaseModel):
    city: str
    temperature: str
    condition: str
    humidity: str
    timestamp: str

class AddNumbersInput(BaseModel):
    a: float = Field(description="First number to add")
    b: float = Field(description="Second number to add")

class AddNumbersOutput(BaseModel):
    operation: str
    a: float
    b: float
    result: float
    timestamp: str

class MultiplyNumbersInput(BaseModel):
    a: float = Field(description="First number to multiply")
    b: float = Field(description="Second number to multiply")

class MultiplyNumbersOutput(BaseModel):
    operation: str
    a: float
    b: float
    result: float
    timestamp: str

class FibonacciInput(BaseModel):
    n: int = Field(description="Number of Fibonacci terms to calculate", ge=1, le=50)

class FibonacciOutput(BaseModel):
    result: List[int]
    count: int
    timestamp: str

class QuoteInput(BaseModel):
    category: Optional[str] = Field(default="inspirational", description="Quote category")

class QuoteOutput(BaseModel):
    quote: str
    author: str
    category: str
    timestamp: str

class ConvertUnitsInput(BaseModel):
    value: float = Field(description="Value to convert")
    from_unit: str = Field(description="Source unit")
    to_unit: str = Field(description="Target unit")

class ConvertUnitsOutput(BaseModel):
    value: float
    from_unit: str
    to_unit: str
    converted_value: float
    timestamp: str

class AnalyzeTextInput(BaseModel):
    text: str = Field(description="Text to analyze")

class AnalyzeTextOutput(BaseModel):
    word_count: int
    char_count: int
    sentence_count: int
    avg_word_length: float
    timestamp: str

# FastAPI models
class ToolCallRequest(BaseModel):
    name: str
    arguments: Dict[str, Any] = {}

class ServerInfo(BaseModel):
    name: str
    version: str
    mcp_endpoint: str
    available_tools: List[str]
    uptime: str

# Global variables
start_time = datetime.now()

# Custom MCP Tools with proper Pydantic models
@mcp.tool()
def get_time() -> str:
    """Get the current server time in ISO format."""
    return datetime.now().isoformat()

@mcp.tool()
def get_weather(params: WeatherInput) -> WeatherOutput:
    """Get weather information for a city (mock data)."""
    weather_data = {
        "New York": {"temperature": "22°C", "condition": "Sunny", "humidity": "65%"},
        "London": {"temperature": "15°C", "condition": "Cloudy", "humidity": "80%"},
        "Tokyo": {"temperature": "18°C", "condition": "Rainy", "humidity": "75%"},
        "Paris": {"temperature": "20°C", "condition": "Partly Cloudy", "humidity": "70%"},
        "Sydney": {"temperature": "25°C", "condition": "Sunny", "humidity": "60%"},
        "Berlin": {"temperature": "12°C", "condition": "Overcast", "humidity": "85%"}
    }
    
    city_data = weather_data.get(params.city, {"temperature": "20°C", "condition": "Unknown", "humidity": "50%"})
    return WeatherOutput(
        city=params.city,
        temperature=city_data["temperature"],
        condition=city_data["condition"],
        humidity=city_data["humidity"],
        timestamp=datetime.now().isoformat()
    )

@mcp.tool()
def add_numbers(params: AddNumbersInput) -> AddNumbersOutput:
    """Add two numbers together."""
    result = params.a + params.b
    return AddNumbersOutput(
        operation="addition",
        a=params.a,
        b=params.b,
        result=result,
        timestamp=datetime.now().isoformat()
    )

@mcp.tool()
def multiply_numbers(params: MultiplyNumbersInput) -> MultiplyNumbersOutput:
    """Multiply two numbers together."""
    result = params.a * params.b
    return MultiplyNumbersOutput(
        operation="multiplication",
        a=params.a,
        b=params.b,
        result=result,
        timestamp=datetime.now().isoformat()
    )

@mcp.tool()
def get_server_info() -> Dict[str, Any]:
    """Get information about this MCP server."""
    uptime = datetime.now() - start_time
    return {
        "name": "FastAPI MCP Server",
        "version": "1.0.0",
        "uptime_seconds": uptime.total_seconds(),
        "available_tools": ["get_time", "get_weather", "add_numbers", "multiply_numbers", "get_server_info", "calculate_fibonacci", "get_quote", "convert_units", "analyze_text"],
        "status": "running",
        "timestamp": datetime.now().isoformat()
    }

@mcp.tool()
def calculate_fibonacci(params: FibonacciInput) -> FibonacciOutput:
    """Calculate Fibonacci sequence up to n terms."""
    if params.n == 1:
        return FibonacciOutput(result=[0], count=1, timestamp=datetime.now().isoformat())
    elif params.n == 2:
        return FibonacciOutput(result=[0, 1], count=2, timestamp=datetime.now().isoformat())
    
    fib = [0, 1]
    for i in range(2, params.n):
        fib.append(fib[i-1] + fib[i-2])
    
    return FibonacciOutput(
        result=fib,
        count=len(fib),
        timestamp=datetime.now().isoformat()
    )

@mcp.tool()
def get_quote(params: QuoteInput) -> QuoteOutput:
    """Get an inspirational quote."""
    quotes = {
        "inspirational": [
            ("The only way to do great work is to love what you do.", "Steve Jobs"),
            ("Innovation distinguishes between a leader and a follower.", "Steve Jobs"),
            ("Life is what happens to you while you're busy making other plans.", "John Lennon")
        ],
        "motivational": [
            ("Success is not final, failure is not fatal: it is the courage to continue that counts.", "Winston Churchill"),
            ("The future belongs to those who believe in the beauty of their dreams.", "Eleanor Roosevelt"),
            ("Don't watch the clock; do what it does. Keep going.", "Sam Levenson")
        ],
        "wisdom": [
            ("The only true wisdom is in knowing you know nothing.", "Socrates"),
            ("Knowledge is power.", "Francis Bacon"),
            ("The unexamined life is not worth living.", "Socrates")
        ]
    }
    
    category_quotes = quotes.get(params.category, quotes["inspirational"])
    quote, author = random.choice(category_quotes)
    
    return QuoteOutput(
        quote=quote,
        author=author,
        category=params.category,
        timestamp=datetime.now().isoformat()
    )

@mcp.tool()
def convert_units(params: ConvertUnitsInput) -> ConvertUnitsOutput:
    """Convert between different units."""
    conversions = {
        ("celsius", "fahrenheit"): lambda x: (x * 9/5) + 32,
        ("fahrenheit", "celsius"): lambda x: (x - 32) * 5/9,
        ("meters", "feet"): lambda x: x * 3.28084,
        ("feet", "meters"): lambda x: x / 3.28084,
        ("kilometers", "miles"): lambda x: x * 0.621371,
        ("miles", "kilometers"): lambda x: x / 0.621371,
        ("kilograms", "pounds"): lambda x: x * 2.20462,
        ("pounds", "kilograms"): lambda x: x / 2.20462
    }
    
    conversion_key = (params.from_unit.lower(), params.to_unit.lower())
    if conversion_key in conversions:
        converted_value = conversions[conversion_key](params.value)
    else:
        # Default: no conversion
        converted_value = params.value
    
    return ConvertUnitsOutput(
        value=params.value,
        from_unit=params.from_unit,
        to_unit=params.to_unit,
        converted_value=converted_value,
        timestamp=datetime.now().isoformat()
    )

@mcp.tool()
def analyze_text(params: AnalyzeTextInput) -> AnalyzeTextOutput:
    """Analyze text and return statistics."""
    words = params.text.split()
    sentences = re.split(r'[.!?]+', params.text)
    sentences = [s.strip() for s in sentences if s.strip()]
    
    word_count = len(words)
    char_count = len(params.text)
    sentence_count = len(sentences)
    avg_word_length = sum(len(word) for word in words) / word_count if word_count > 0 else 0
    
    return AnalyzeTextOutput(
        word_count=word_count,
        char_count=char_count,
        sentence_count=sentence_count,
        avg_word_length=round(avg_word_length, 2),
        timestamp=datetime.now().isoformat()
    )

# Lifespan context manager
@asynccontextmanager
async def lifespan(app: FastAPI):
    """Manage application lifespan events."""
    logger.info("🚀 FastAPI MCP Server starting up...")
    logger.info("✅ Server ready!")
    yield
    logger.info("🛑 FastAPI MCP Server shutting down...")

# Create FastAPI app
app = FastAPI(
    title="FastAPI MCP Server",
    description="A FastAPI application that serves as an MCP server with custom tools",
    version="1.0.0",
    lifespan=lifespan
)

# FastAPI Routes
@app.get("/")
async def root():
    """Root endpoint with server information."""
    uptime = datetime.now() - start_time
    return {
        "message": "FastAPI MCP Server is running",
        "mcp_endpoint": "/mcp",
        "docs": "/docs",
        "uptime": f"{uptime.total_seconds():.2f} seconds",
        "available_tools": ["get_time", "get_weather", "add_numbers", "multiply_numbers", "get_server_info", "calculate_fibonacci", "get_quote", "convert_units", "analyze_text"]
    }

@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "uptime": str(datetime.now() - start_time)
    }

@app.get("/info")
async def get_info():
    """Get detailed server information."""
    uptime = datetime.now() - start_time
    return ServerInfo(
        name="FastAPI MCP Server",
        version="1.0.0",
        mcp_endpoint="/mcp",
        available_tools=["get_time", "get_weather", "add_numbers", "multiply_numbers", "get_server_info", "calculate_fibonacci", "get_quote", "convert_units", "analyze_text"],
        uptime=f"{uptime.total_seconds():.2f} seconds"
    )

@app.get("/tools")
async def list_tools():
    """List all available MCP tools."""
    try:
        tools = await mcp._list_tools()
        return {
            "tools": [
                {
                    "name": tool.name,
                    "description": tool.description,
                    "input_schema": getattr(tool, 'input_schema', {})
                }
                for tool in tools
            ]
        }
    except Exception as e:
        logger.error(f"Error listing tools: {e}")
        return {"error": str(e), "tools": []}

@app.post("/tools/call")
async def call_tool(request: ToolCallRequest):
    """Call an MCP tool directly via REST API."""
    try:
        tools = await mcp._list_tools()
        tool = next((t for t in tools if t.name == request.name), None)
        
        if not tool:
            raise HTTPException(status_code=404, detail=f"Tool '{request.name}' not found")
        
        result = await mcp._mcp_call_tool(request.name, request.arguments)
        
        return {
            "result": result,
            "success": True,
            "tool": request.name,
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        logger.error(f"Error calling tool {request.name}: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# Mount the MCP server on FastAPI
app.mount("/mcp", mcp.http_app)

if __name__ == "__main__":
    print("🚀 Starting FastAPI MCP Server")
    print("=" * 50)
    print("📋 Available MCP Tools:")
    print("  - get_time: Get the current server time in ISO format.")
    print("  - get_weather: Get weather information for a city (mock data).")
    print("  - add_numbers: Add two numbers together.")
    print("  - multiply_numbers: Multiply two numbers together.")
    print("  - get_server_info: Get information about this MCP server.")
    print("  - calculate_fibonacci: Calculate Fibonacci sequence up to n terms.")
    print("  - get_quote: Get an inspirational quote.")
    print("  - convert_units: Convert between different units.")
    print("  - analyze_text: Analyze text and return statistics.")
    
    print("\n🌐 FastAPI Endpoints:")
    print("  - Root: http://localhost:8000/")
    print("  - Health: http://localhost:8000/health")
    print("  - Info: http://localhost:8000/info")
    print("  - Tools: http://localhost:8000/tools")
    print("  - API Docs: http://localhost:8000/docs")
    print("\n🔗 MCP Endpoints:")
    print("  - HTTP: http://localhost:8000/mcp")
    print("  - WebSocket: ws://localhost:8000/mcp/ws")
    print("\n🎯 Connect MCP clients to: http://localhost:8000/mcp")
    print("\n🤖 Gemini CLI Integration:")
    print("  - Install: npm install -g @google/gemini-cli")
    print("  - Configure: Create .gemini/settings.json")
    print("  - Run: gemini chat")
    print("=" * 50)
    
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="info")