#!/usr/bin/env python3
"""
Setup script to help configure the .env file for GPT-RAG application
"""

import os
import shutil
from pathlib import Path

def setup_env_file():
    """Setup the .env file from .env.example"""
    project_root = Path(__file__).parent
    env_example = project_root / ".env.example"
    env_file = project_root / ".env"
    
    print("🚀 GPT-RAG Environment Setup")
    print("=" * 40)
    
    # Check if .env already exists
    if env_file.exists():
        print(f"⚠️  .env file already exists at: {env_file}")
        response = input("Do you want to overwrite it? (y/N): ").strip().lower()
        if response not in ['y', 'yes']:
            print("Setup cancelled.")
            return
    
    # Copy .env.example to .env
    if env_example.exists():
        shutil.copy2(env_example, env_file)
        print(f"✅ Created .env file from template")
    else:
        print("❌ .env.example file not found!")
        return
    
    # Get OpenAI API key from user
    print("\n📝 Please provide your OpenAI API key:")
    print("   You can get it from: https://platform.openai.com/api-keys")
    
    api_key = input("Enter your OpenAI API key: ").strip()
    
    if api_key:
        # Read the .env file
        with open(env_file, 'r') as f:
            content = f.read()
        
        # Replace the placeholder with actual API key
        content = content.replace('your-actual-openai-api-key-here', api_key)
        
        # Write back to .env file
        with open(env_file, 'w') as f:
            f.write(content)
        
        print(f"✅ Updated .env file with your API key")
    else:
        print("⚠️  No API key provided. You'll need to edit .env manually.")
    
    print(f"\n📄 Environment file location: {env_file}")
    print("\n🎉 Setup complete! You can now run the GPT-RAG application.")
    print("\nNext steps:")
    print("1. Review and edit .env file if needed")
    print("2. Run: python app.py")

if __name__ == "__main__":
    setup_env_file()