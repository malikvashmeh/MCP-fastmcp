#!/usr/bin/env python3
"""
Standalone MCP Server for Gemini CLI Integration
This script runs the MCP server in stdio mode for Gemini CLI.
"""

import asyncio
import logging
from fastmcp import FastMCP
from pydantic import BaseModel, Field
from datetime import datetime
from typing import Dict, Any, List, Optional
import random
import re

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("mcp_server")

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

async def main():
    """Run the MCP server in stdio mode."""
    logger.info("🚀 Starting MCP Server for Gemini CLI...")
    logger.info("📋 Available tools: get_time, get_weather, add_numbers, multiply_numbers, calculate_fibonacci, get_quote, convert_units, analyze_text")
    
    # Run the MCP server in stdio mode
    await mcp.run_stdio()

if __name__ == "__main__":
    asyncio.run(main())

