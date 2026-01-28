#!/usr/bin/env python3
"""
Fly Your Tech - Complete System Test
"""

import requests
import json
import time

BASE_URL = "http://localhost:8000"
HEADERS = {"Content-Type": "application/json"}

def print_header(text):
    print(f"\n{'='*60}")
    print(f"{text}")
    print(f"{'='*60}")

def test_backend():
    print_header("1  Testing Backend Server")
    try:
        r = requests.get(f"{BASE_URL}/", timeout=5)
        if r.status_code == 200:
            print(" Backend is running!")
            return True
        else:
            print(f" Backend error: {r.status_code}")
            return False
    except:
        print(" Backend not running!")
        return False

def test_health():
    print_header("2  Testing Health Endpoint")
    try:
        r = requests.get(f"{BASE_URL}/health", timeout=5)
        if r.status_code == 200:
            data = r.json()
            print(f" Status: {data.get('status', 'N/A')}")
            print(f" Service: {data.get('service', 'N/A')}")
            return True
        else:
            print(f" Health check failed: {r.status_code}")
            return False
    except Exception as e:
        print(f" Error: {e}")
        return False

def test_tools():
    print_header("3  Testing Tools Endpoint")
    try:
        r = requests.get(f"{BASE_URL}/tools", timeout=5)
        if r.status_code == 200:
            data = r.json()
            tools = data.get('tools', [])
            print(f" Found {len(tools)} tools")
            for tool in tools:
                print(f"   - {tool.get('name')}: {tool.get('description')[:50]}...")
            return len(tools) >= 3
        else:
            print(f" Tools endpoint failed: {r.status_code}")
            return False
    except Exception as e:
        print(f" Error: {e}")
        return False

def test_chat():
    print_header("4  Testing All 3 Tools via Chat")
    
    tests = [
        ("What services do you offer?", "Knowledge Tool"),
        ("Show me customer leads", "Lead Tool"),
        ("Schedule an email", "Scheduler Tool")
    ]
    
    passed = 0
    for query, tool_name in tests:
        try:
            print(f"\nTesting: {tool_name}")
            print(f"Query: '{query}'")
            
            r = requests.post(
                f"{BASE_URL}/chat",
                json={"message": query},
                headers=HEADERS,
                timeout=10
            )
            
            if r.status_code == 200:
                data = r.json()
                response = data.get('response', '')
                if response and len(response) > 10:
                    print(f" {tool_name} working! ({len(response)} chars)")
                    passed += 1
                else:
                    print(f" {tool_name} empty response")
            else:
                print(f" {tool_name} HTTP error: {r.status_code}")
                
        except Exception as e:
            print(f" {tool_name} error: {e}")
    
    return passed >= 2

def main():
    print("\n FLY YOUR TECH - SYSTEM TEST")
    print("Make sure backend is running: python3 -m uvicorn app:app --reload\n")
    
    tests = [
        ("Backend", test_backend),
        ("Health", test_health),
        ("Tools", test_tools),
        ("Chat Tools", test_chat)
    ]
    
    results = []
    for name, func in tests:
        try:
            result = func()
            results.append((name, result))
            time.sleep(1)
        except KeyboardInterrupt:
            print("\nTest interrupted")
            return
    
    # Summary
    print_header(" TEST SUMMARY")
    passed = sum(1 for _, r in results if r)
    total = len(results)
    
    print(f"\n Tests Passed: {passed}/{total}")
    for name, result in results:
        status = "" if result else ""
        print(f"{status} {name}")
    
    if passed == total:
        print("\n PERFECT! Everything working! Ready for Loom demo!")
    elif passed >= 2:
        print("\n  Mostly working. Check failed tests.")
    else:
        print("\n Needs fixing before recording.")
    
    return passed == total

if __name__ == "__main__":
    main()
