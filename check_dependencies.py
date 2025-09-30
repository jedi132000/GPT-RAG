#!/usr/bin/env python3
"""
Dependency Check Script for GPT-RAG Enhanced Platform
Validates all required packages are installed with correct versions
"""

import sys
import subprocess
import importlib
import pkg_resources
from typing import Dict, List, Tuple

def check_package(package_name: str, min_version: str = None) -> Tuple[bool, str]:
    """Check if a package is installed and meets minimum version requirements"""
    try:
        # Try to import the package
        importlib.import_module(package_name.replace('-', '_'))
        
        # Check version if specified
        if min_version:
            try:
                installed_version = pkg_resources.get_distribution(package_name).version
                if pkg_resources.parse_version(installed_version) >= pkg_resources.parse_version(min_version):
                    return True, f"✅ {package_name}: {installed_version} (>= {min_version})"
                else:
                    return False, f"❌ {package_name}: {installed_version} (requires >= {min_version})"
            except pkg_resources.DistributionNotFound:
                return False, f"❌ {package_name}: Not found in distribution"
        else:
            try:
                installed_version = pkg_resources.get_distribution(package_name).version
                return True, f"✅ {package_name}: {installed_version}"
            except pkg_resources.DistributionNotFound:
                return True, f"✅ {package_name}: Available (version unknown)"
                
    except ImportError as e:
        return False, f"❌ {package_name}: Import failed - {str(e)}"

def main():
    """Main dependency check function"""
    print("🔍 GPT-RAG Enhanced Platform - Dependency Check")
    print("=" * 60)
    
    # Define required packages with minimum versions
    required_packages = {
        # Core AI/ML packages
        "typing_extensions": "4.8.0",
        "langchain": "0.1.0",
        "langchain-core": "0.1.0", 
        "langchain-community": "0.0.10",
        "langchain-openai": "0.0.5",
        "langchain-chroma": "0.1.0",
        "langgraph": "0.0.20",
        "chromadb": "0.4.0",
        "openai": "1.0.0",
        
        # Web UI
        "gradio": "4.0.0",
        
        # Environment
        "python-dotenv": "1.0.0",
        
        # Document Processing
        "pypdf2": "3.0.0",
        "pandas": "2.0.0",
        "openpyxl": "3.1.0",
        
        # Additional packages
        "beautifulsoup4": "4.12.0",
        "markdown": "3.5.0",
        "psutil": "5.9.0",
        "pydantic": "2.0.0",
        "requests": "2.31.0",
        "ujson": "5.8.0",
        "numpy": "1.24.0"
    }
    
    # Optional packages
    optional_packages = {
        "python-dateutil": "2.8.0",
    }
    
    print("\n📦 Checking Required Packages:")
    print("-" * 40)
    
    failed_packages = []
    passed_count = 0
    
    for package, min_version in required_packages.items():
        success, message = check_package(package, min_version)
        print(message)
        if success:
            passed_count += 1
        else:
            failed_packages.append(package)
    
    print(f"\n📦 Checking Optional Packages:")
    print("-" * 40)
    
    for package, min_version in optional_packages.items():
        success, message = check_package(package, min_version)
        print(message)
    
    # Summary
    print("\n" + "=" * 60)
    print("📊 DEPENDENCY CHECK SUMMARY")
    print("=" * 60)
    
    total_required = len(required_packages)
    print(f"✅ Passed: {passed_count}/{total_required} required packages")
    
    if failed_packages:
        print(f"❌ Failed: {len(failed_packages)} packages")
        print("\n🔧 To fix missing packages, run:")
        print("pip install -r requirements.txt")
        print("\nOr install individual packages:")
        for pkg in failed_packages:
            min_ver = required_packages.get(pkg, "")
            if min_ver:
                print(f"pip install {pkg}>={min_ver}")
            else:
                print(f"pip install {pkg}")
        
        print(f"\n❌ Some dependencies are missing. Please install them before running the application.")
        return 1
    else:
        print("🎉 All required dependencies are installed and up to date!")
        print("\n🚀 You can now run:")
        print("  python app.py simple    - Simple UI")
        print("  python app.py beautiful - Beautiful UI")  
        print("  python app.py advanced  - Advanced UI (Full Features)")
        print("  python app.py web       - Web UI")
        return 0

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)