#!/bin/bash

# Setup script for Gemini CLI integration with FastAPI MCP Server

echo "🤖 Setting up Gemini CLI integration..."
echo "======================================"

# Check if Node.js is installed
if ! command -v node &> /dev/null; then
    echo "❌ Node.js is not installed. Please install Node.js 18+ first."
    echo "   Visit: https://nodejs.org/"
    exit 1
fi

# Check Node.js version
NODE_VERSION=$(node -v | cut -d'v' -f2 | cut -d'.' -f1)
if [ "$NODE_VERSION" -lt 18 ]; then
    echo "❌ Node.js version 18+ is required. Current version: $(node -v)"
    exit 1
fi

echo "✅ Node.js version: $(node -v)"

# Check if npm is available
if ! command -v npm &> /dev/null; then
    echo "❌ npm is not available."
    exit 1
fi

echo "✅ npm version: $(npm -v)"

# Install Gemini CLI globally
echo "📦 Installing Gemini CLI..."
npm install -g @google/gemini-cli

if [ $? -eq 0 ]; then
    echo "✅ Gemini CLI installed successfully"
else
    echo "❌ Failed to install Gemini CLI"
    exit 1
fi

# Check if Python virtual environment exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found. Please run setup first:"
    echo "   python3 -m venv venv"
    echo "   source venv/bin/activate"
    echo "   pip install -r requirements.txt"
    exit 1
fi

echo "✅ Virtual environment found"

# Activate virtual environment and check dependencies
source venv/bin/activate

# Check if fastmcp is installed
if ! python -c "import fastmcp" 2>/dev/null; then
    echo "❌ fastmcp is not installed. Installing..."
    pip install fastmcp
fi

echo "✅ All dependencies are ready"

# Create .gemini directory if it doesn't exist
if [ ! -d ".gemini" ]; then
    mkdir -p .gemini
    echo "✅ Created .gemini directory"
fi

# Check if settings.json exists
if [ ! -f ".gemini/settings.json" ]; then
    echo "❌ .gemini/settings.json not found"
    exit 1
fi

echo "✅ Gemini configuration found"

echo ""
echo "🎉 Setup complete!"
echo ""
echo "📋 Next steps:"
echo "1. Start the FastAPI server: python app.py"
echo "2. In another terminal, run: gemini chat"
echo "3. Try commands like:"
echo "   - 'Call my FastAPI MCP server's get_time tool'"
echo "   - 'What's the weather in Tokyo?'"
echo "   - 'Add 15 and 27'"
echo "   - 'Get me an inspirational quote'"
echo ""
echo "🔗 MCP Server will be available at: http://localhost:8000/mcp"
echo "📚 API Documentation: http://localhost:8000/docs"

